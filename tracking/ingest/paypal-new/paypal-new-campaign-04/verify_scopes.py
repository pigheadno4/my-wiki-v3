"""Verify review scopes and approval transfers across completed P04 passes."""
import json
from verify import CAMPAIGN, ROOT, read, digest, check, Path
from paypal_topic_review import Change, Passage, TopicPlan, rechecks, digest as text_hash


def verify():
    mr = CAMPAIGN / "merge-review"
    events = [json.loads(s) for s in (CAMPAIGN / "events.jsonl").read_text().splitlines()]
    tags = [x["tag"] for x in events if x["op"] in ("merge_end", "merge_correction_end")]
    partitions = read(CAMPAIGN / "partitions.json")
    histories = []
    for tag in tags:
        path = mr / ("pass-" + tag + ".json")
        check(digest(path)[:12] == tag, tag)
        table = {}
        for record in read(path):
            folder = ROOT / record["folder"]
            check(digest(folder / "input.json") == record["input_sha256"] and
                  digest(folder / "answer.json") == record["sha256"], folder)
            order = read(folder / "input.json")
            answer = read(folder / "answer.json")
            group = record["target"]
            check(order["partition"] == partitions[group] and order["group"] == group, group)
            check(order["partition_sha256"] == digest(CAMPAIGN / "partitions.json"), group)
            check(answer["verdict"] == record["verdict"], group)
            table[group] = record, order, answer
        check(set(table) == set(partitions), tag)
        histories.append(table)
    carry = []
    for tag, before, after in zip(tags[:-1], histories[:-1], histories[1:], strict=True):
        decisions = read(mr / ("rechecks-" + tag + ".json"))
        reviewed = set()
        reused = []
        for topic, transition in decisions.items():
            def body(pin):
                item = read(mr / "topic-versions" / (pin + ".json"))
                check(item["path"] == topic and text_hash(item["body"]) == pin, topic)
                return item["body"]
            left, right = body(transition["previous"]), body(transition["current"])
            groups = [g for g, part in partitions.items() if part["primary"] == topic]
            p = partitions[groups[0]]["plan"]
            def passage(o):
                return Passage(**dict(o, readers=tuple(o["readers"])))
            plan = TopicPlan(topic, tuple(p["groups"]), tuple(map(passage, p["passages"])))
            previous, current, confirmed, pending = {}, {}, {}, set()
            for g in groups:
                item, order, answer = before[g]
                next_item, next_order, next_answer = after[g]
                previous[g], current[g] = order["dependencies"], next_order["dependencies"]
                check(transition["prior"][g] == item["input_sha256"], g)
                check(order["staged"] == transition["previous"] and next_order["staged"] == transition["current"], g)
                check(plan.key(left, g, previous[g]) == order["scope_key"], g)
                check(plan.key(right, g, current[g]) == next_order["scope_key"] == transition["keys"][g], g)
                if answer["verdict"] != "approved" or answer["required_changes"]:
                    pending.add(g)
                elif answer["scope_confirmed"]:
                    confirmed[g] = order["scope_key"]
            changes = {passage(row["passage"]): Change(**dict(row["decision"], readers=tuple(row["decision"]["readers"])))
                       for row in transition["changes"]}
            required = rechecks(plan, left, right, previous, current, confirmed, changes, pending)
            check(sorted(required) == transition["recheck"] and confirmed == transition["confirmed"], topic)
            for g in groups:
                if after[g][0]["folder"] == before[g][0]["folder"]:
                    check(g not in required and after[g] == before[g] and g in confirmed, g)
                    reused.append(g)
                else:
                    reviewed.add(g)
        check(len(reused) + len(reviewed) == len(partitions), tag)
        carry.append(dict(after_pass=tag, fresh=sorted(reviewed), reused=sorted(reused)))
    check(sum(len(p["reused"]) for p in carry) == sum(e["op"] == "merge_carried" for e in events), "carry count")
    check(digest(mr / "summary.json") == digest(mr / ("pass-" + tags[-1] + ".json")), "final")
    return carry


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
