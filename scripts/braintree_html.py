"""Convert a verified Braintree docs article to Markdown, never the surrounding site."""
import hashlib
import json
import re
import shutil
import subprocess
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit

VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta',
        'param', 'source', 'track', 'wbr'}
SKIP = {'style', 'script', 'button', 'svg', 'nav', 'nextpage', 'seealso', 'title'}
SDK_LABELS = {'dotnet': '.NET', 'java': 'Java', 'node': 'Node.js', 'php': 'PHP',
              'python': 'Python', 'ruby': 'Ruby', 'javascript': 'JavaScript',
              'android': 'Android', 'ios': 'iOS'}
TICK = chr(96)


def digest(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def normalize(text):
    return ' '.join(text.split())


class Element:
    def __init__(self, tag, attrs=()):
        self.tag = tag
        self.attrs = dict(attrs)
        self.classes = (self.attrs.get('class') or '').split()
        self.children = []

    def find(self, tag=None, css=None):
        for child in self.children:
            if isinstance(child, Element):
                if (not tag or child.tag == tag) and (not css or css in child.classes):
                    yield child
                yield from child.find(tag, css)

    def one(self, tag=None, css=None):
        matches = list(self.find(tag, css))
        if len(matches) != 1:
            raise ValueError(f'expected one {css or tag} inside {self.tag}')
        return matches[0]

    def text(self):
        if self.tag == 'br':
            return '\n'
        return ''.join(c if isinstance(c, str) else c.text() for c in self.children)


class ArticleParser(HTMLParser):
    """Parse the server-rendered article fragment, rejecting malformed nesting."""
    def __init__(self):
        super().__init__()
        self.root = Element('root')
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        el = Element(tag, attrs)
        self.stack[-1].children.append(el)
        if tag not in VOID:
            self.stack.append(el)

    def handle_startendtag(self, tag, attrs):
        self.stack[-1].children.append(Element(tag, attrs))

    def handle_endtag(self, tag):
        if len(self.stack) < 2 or self.stack[-1].tag != tag:
            raise ValueError('malformed article markup')
        self.stack.pop()

    def handle_data(self, text):
        self.stack[-1].children.append(text)

    def parse(self, fragment):
        self.feed(fragment)
        self.close()
        if len(self.stack) != 1:
            raise ValueError('incomplete article markup')
        return self.root


def read_tabs(url):
    """Load only when a code example has alternatives absent from the static DOM."""
    node = shutil.which('node')
    if not node:
        raise RuntimeError('Node.js and Playwright required for alternate code tabs')
    script = Path(__file__).with_name('braintree_tabs.cjs')
    command = [node, str(script), url + '/']
    cli = shutil.which('playwright-cli')
    if cli:
        command.append(str(Path(cli).resolve().parent))
    result = subprocess.run(command, capture_output=True, text=True, timeout=90)
    if result.returncode:
        raise RuntimeError('Could not read all code tabs: ' + result.stderr.strip()[:280])
    return json.loads(result.stdout)


def code_block(language, code):
    if not code.strip():
        raise ValueError('empty code example')
    longest = max((len(x) for x in re.findall(TICK + '+', code)), default=0)
    fence = TICK * max(3, longest + 1)
    language = re.sub('[^a-zA-Z0-9_+-]', '', language.removeprefix('language-'))
    ending = '' if code.endswith('\n') else '\n'
    return f'\n\n{fence}{language}\n{code}{ending}{fence}\n\n'


class Markdown:
    def __init__(self, url, groups):
        self.url = url
        self.groups = groups
        self.counts = Counter(field_rows=0, tables=0, default_blocks=0, alternate_blocks=0, tab_sets=0)
        self.examples = []

    def contents(self, element):
        return ''.join(self.render(child) for child in element.children)

    def link(self, path):
        if not path:
            return ''
        url = urljoin(self.url + '/', path)
        if urlsplit(url).scheme not in ('http', 'https', 'mailto'):
            return ''
        return url.translate(str.maketrans({' ': '%20', '(': '%28', ')': '%29', '<': '%3C', '>': '%3E'}))

    def examples_for(self, el):
        labels = [x.text().strip() for x in el.find('li', 'styles_tab_list_item')]
        if not labels:
            raise ValueError('no code labels')
        code = el.one('pre').one('code')
        first = {'label': labels[0], 'lang': code.attrs.get('class', ''), 'code': code.text()}
        choices = [first]
        if len(labels) > 1:
            i = self.counts['tab_sets']
            if i >= len(self.groups) or [x['label'] for x in self.groups[i]] != labels:
                raise ValueError('missing or mismatched code tabs')
            live = self.groups[i]
            before = normalize(first['code'])
            after = normalize(live[0]['code'])
            if before != after:
                # Email placeholders are sometimes resolved by the site's own JavaScript.
                if '[email protected]' not in before or re.sub(
                        r'[a-zA-Z0-9_.-]+@[a-zA-Z0-9_.-]+', '[email protected]', after) != before:
                    raise ValueError('default code example changed while reading tabs')
                choices[0] = live[0]
            choices.extend(live[1:])
            self.counts['tab_sets'] += 1
        self.counts['default_blocks'] += 1
        self.counts['alternate_blocks'] += len(choices) - 1
        self.examples.extend(item['code'] for item in choices)
        return ''.join('\n\n**' + item['label'] + '**' + code_block(item['lang'], item['code'])
                       for item in choices)

    def field(self, el):
        field = el.one(css='api-field')
        name = field.one('code').text()
        kind = next(field.find(css='type'), None)
        type_name = normalize(kind.text()) if kind else ''
        detail = ' · ' + type_name if type_name else ''
        heading = '#####' if 'indent-1' in el.classes else '####'
        definition = self.contents(el.one(css='api-definition')).strip()
        self.counts['field_rows'] += 1
        return f'\n\n{heading} {TICK}{name}{TICK}{detail}\n\n{definition}\n\n'

    def table(self, el):
        rows = []
        for row in el.find('tr'):
            cells = [self.contents(c).strip().replace('|', '\\|') for c in row.children
                     if isinstance(c, Element) and c.tag in ('td', 'th')]
            rows.append([re.sub(r'\s*\n+\s*', '<br>', cell) for cell in cells])
        width = max(map(len, rows), default=0)
        if not width:
            raise ValueError('empty table')
        if not next(el.find('th'), None):
            rows.insert(0, [''] * width)
        rows.insert(1, ['---'] * width)
        self.counts['tables'] += 1
        return '\n\n' + '\n'.join('| ' + ' | '.join(r + [''] * (width - len(r))) + ' |'
                                   for r in rows) + '\n\n'

    def render(self, el):
        if isinstance(el, str):
            return re.sub(r'\s+', ' ', el).replace('<', '&lt;')
        tag, classes = el.tag, el.classes
        if tag in SKIP or 'page-header__picker' in classes or 'hash-link' in classes:
            return ''
        if 'styles_tab_container' in classes:
            return self.examples_for(el)
        if 'api-table-row' in classes:
            return self.field(el)
        if tag == 'table':
            return self.table(el)
        if tag == 'pre':
            raise ValueError('unknown code block layout')
        if tag == 'br':
            return '  \n'
        if tag == 'hr':
            return '\n\n---\n\n'
        if tag in ('img', 'iframe'):
            src = self.link(el.attrs.get('src'))
            if not src or 'icon--fallback' in classes or 'icon' in src.lower():
                return ''
            label = normalize(el.text()) or el.attrs.get('alt') or el.attrs.get('title') or 'Image'
            return f'\n\n[{label}]({src})\n\n'
        if tag == 'a':
            text = self.contents(el)
            href = self.link(el.attrs.get('href'))
            if not href or not text.strip() or '__cf_email__' in classes:
                return text
            return f'[{text.strip()}]({href})'
        if tag == 'code' or 'langAttribute' in classes:
            # Some SDK references put entire examples and field tables inside <code>.
            if next(el.find('div'), None):
                return self.contents(el)
            raw = el.text()
            fence = TICK * (1 + max(map(len, re.findall(TICK + '+', raw)), default=0))
            return fence + raw + fence
        if tag in ('ul', 'ol'):
            lines = []
            for child in el.children:
                if isinstance(child, Element) and child.tag == 'li':
                    marker = str(len(lines) + 1) + '. ' if tag == 'ol' else '- '
                    lines.append(marker + self.contents(child).strip().replace('\n', '\n' + ' ' * len(marker)))
                elif isinstance(child, Element) or child.strip():
                    raise ValueError('unsupported list structure')
            return '\n\n' + '\n'.join(lines) + '\n\n'
        if tag == 'languagematcher':
            return ' **' + el.attrs.get('lang', '') + '** ' + self.contents(el) + ' '
        text = self.contents(el)
        if tag in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6'):
            return '\n\n' + '#' * int(tag[1]) + ' ' + text.strip() + '\n\n' if text.strip() else ''
        if tag in ('strong', 'em') or any('pp-alert__title' in c for c in classes):
            style = '*' if tag == 'em' else '**'
            return ' ' + style + text.strip() + style + ' ' if text.strip() else ''
        if tag in ('div', 'p', 'section', 'article', 'root') or any('pp-alert__content' in c for c in classes):
            return '\n\n' + text.strip() + '\n\n' if text.strip() else ''
        return text

    def convert(self, article):
        text = self.render(article).strip()
        # Keep code whitespace intact, even when normalizing surrounding prose.
        parts = re.split(r'(?ms)(^\x60{3,}[^\n]*\n.*?^\x60{3,}[ \t]*$)', text)
        for i in range(0, len(parts), 2):
            parts[i] = re.sub(r'\n{3,}', '\n\n', re.sub(r'[ \t]+\n', '\n', parts[i]))
        body = ''.join(parts).strip() + '\n'
        if body.startswith('## '):
            body = body[1:]
        if (self.counts['tab_sets'] != len(self.groups)
                or self.counts['field_rows'] != sum(1 for _ in article.find(css='api-table-row'))
                or self.counts['tables'] != sum(1 for _ in article.find('table'))
                or self.counts['default_blocks'] != sum(1 for _ in article.find('pre'))
                or any(code not in body for code in self.examples)):
            raise ValueError('incomplete article conversion')
        if (not body.startswith('# ') or len(body.strip()) < 100
                or not re.search(r'(?m)^[^#\s|*-].*\w', body)
                or re.match(r'#\s*(404\b|page not found|access denied|no document found)', body, re.I)):
            raise ValueError('empty, title-only, or error article')
        return body


def extract(html, url, slug, sdk, *, tab_reader=None):
    """Convert only the matching Remix document. The caller verifies the HTTP and canonical URLs."""
    match = re.search(r'window\.__remixContext\s*=\s*', html)
    if not match:
        raise ValueError('missing Braintree document metadata')
    try:
        data = json.JSONDecoder().raw_decode(html, match.end())[0]
        content = data['state']['loaderData']['routes/braintree/docs/$']['content']
        actual = content['slug']
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError('missing Braintree document slug') from exc
    if not isinstance(actual, str) or actual.rstrip('/') != '/' + slug:
        raise ValueError('HTML slug does not match the requested document')
    start = '<div class="main-article-content">'
    if html.count(start) != 1:
        raise ValueError('missing or ambiguous Braintree article')
    fragment, end, _ = html.split(start, 1)[1].partition('<nav class="right-nav-container">')
    if not end:
        raise ValueError('incomplete Braintree article')
    article = ArticleParser().parse(fragment)
    if sdk:
        name, _, version = sdk.partition('/')
        expected = (SDK_LABELS[name] + ' ' + version).strip()
        active = [(urljoin(url + '/', a.attrs.get('href') or '').rstrip('/'), normalize(label.text()))
                  for a in article.find('a') for label in a.find(css='is-active')
                  if 'sdk-picker__link' in label.classes]
        if active != [(url, expected)]:
            raise ValueError('active SDK does not match the requested variant')
    elif next(article.find(css='page-header__picker'), None):
        raise ValueError('refusing SDK content at an unqualified URL')
    has_tabs = any(len(labels(n)) > 1 for n in article.find(css='styles_tab_container'))
    groups = (tab_reader or read_tabs)(url) if has_tabs else []
    converter = Markdown(url, groups)
    body = converter.convert(article)
    facts = dict(converter.counts, slug=actual, sdk=sdk, fragment_sha256=digest(fragment),
                 body_sha256=digest(body), code_sha256=[digest(c) for c in converter.examples])
    return body, facts


def labels(el):
    return [x.text().strip() for x in el.find('li', 'styles_tab_list_item')]
