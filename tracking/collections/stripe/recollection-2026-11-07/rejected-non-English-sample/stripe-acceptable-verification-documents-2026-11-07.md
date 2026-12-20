<!-- Source URL: https://docs.stripe.com/acceptable-verification-documents -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# 国別の受付可能な確認書類

本人、住所、および法人の確認書類として Stripe が受け付けている書類をご確認ください。

本人、住所、および法人の確認書類として Stripe が受け付ける書類を対応国別にまとめたリストをご確認ください。

## 共通の要件

- 本人確認書類 (パスポートや運転免許証が含まれますが、これらに限定されません) は、原本の書類から 1 手順だけで作成したものにする必要があります。
  - 書類のコピーおよびスキャンは PDF 形式で、原本の書類から直接取得されたものでなければなりません。加工、変換、他のファイルへの埋め込みはできません。
  - 紙媒体の書類の写真は JPEG 形式または PNG 形式で、未編集、無加工の写真でなければなりません。
  - スクリーンショットは受け付けられません
- 書類の裏面に必須情報が記載されており、API を使用してこの書類を提出する場合には、`document_back` パラメーターを使用して裏面の画像を含めてください。
- 写真付き身分証明書の写真およびスキャン画像はカラーであること
- Photos of paper documents must be in color, but scans of paper documents (not Photo IDs) can be black and white
- 画像は低品質であってはなりません。
- 期限切れではない本人確認書類および法人確認書類を提出する必要があります。
- 書類は判読可能で、有効なアップロードファイル形式である必要があります。
- 書類をトリミングすること、および重要な情報が掲載されたページを省略することはできません。また、すべての枠線が写っているようにする必要があります。
- 居住国とアカウントの国が異なる場合、本人確認のためにパスポートが必要です。
- 1 つの書類で複数の要件を同時に満たすことはできません。たとえば、本人確認書類と住所確認書類の両方を提出する場合は、2 つの異なる書類を提出する必要があります。

## 本ページの使用方法

Stripe から確認リクエストを受け取った場合は、次の手順に従います。

1. 下のドロップダウンから国を選択してください
2. 提出が必要な書類の種類を選択してください。
   - **身分証明書**: パスポート、運転免許証、または政府発行の身分証明書
   - **住所に関する書類**: 公共料金請求書、銀行明細書、またはその他の住所証明書
   - **会社または法人の書類**: 会社登録、税務書類、または会社設立書類
   - **銀行口座の書類**: 銀行明細書または口座の確認
   - **登録ステータス**: 非営利または慈善団体の登録書類
   - **関係書類**: 所有権または取締役であることを証明する書類
   - **管理運営文書**: 事業体の定款、パートナーシップ契約、または組織規定

## 要件を表示する国を選択してください

#### Item 1

#### Item 1

必要な情報:

- 設定と一致する正式な氏名
- 設定と一致する生年月日
- 本人の写真 (免除が適用される場合を除く)

#### ブラジル

必要な情報:

- Stripe プロフィールの登録情報と一致する個人の納税者番号
- 設定と一致する正式な氏名
- 設定と一致する生年月日
- 本人の写真 (免除が適用される場合を除く)

記載されている公的な本人確認書類がない場合や、提出した書類が却下された場合は、[Stripe サポートに連絡](https://support.stripe.com/contact)してください。

#### Item 2

必要な情報:

- 設定と一致する正式な氏名
- 設定と一致する個人の住所
- 許容範囲内の日付の書類 (上記の国セクションで指定されている場合)

## 越境本人確認要件

該当する国で住所確認書類が記載されていない場合や、[受理可能な書類](https://docs.stripe.com/acceptable-verification-documents.md?country=US&document-type=address)がない場合は、以下の書類を受け付けています。

- 公共料金の請求書 (過去 6 カ月以内に発行されたもの)
- 銀行明細書 (過去 6 カ月以内に発行されたもの)

ただし、以下の例外にご注意ください。

- アメリカ人がアメリカ国外のアカウントに追加される場合、アメリカの運転免許証は住所を証明する書類としてご利用いただけます。
- クレジットカード明細書は、中国に拠点を置くオーナーおよび取締役が住所を証明する書類としてご利用いただけます。
- シンガポールを拠点とする Stripe アカウントの場合、住所を証明する書類として CN ID カードをご利用いただけます。
- トルコ居住者証明書は、トルコ在住のアカウント代表者が受付可能な住所確認フォームです。

記載されている住所確認書類を提出できない場合は、[Stripe サポートにお問い合わせください](https://support.stripe.com/contact)。

#### Item 3

必要な情報:

- 設定と一致する会社の正式な法人名
- 設定と一致する、現地の税務当局発行の納税者番号 (カナダを除く)
- 特に指定がない限り、設定に登録されている会社住所と一致します。

#### Item 1

#### Item 2

- すべての書類は、過去 12 カ月以内に発行または公証人によって認証されたものである必要があります。

#### Item 3

- Stripe は、ビジネスが税務上の目的で EIN と SSN のどちらを使用しているかに応じて、ビジネスの確認方法が異なります。
- **ビジネスに EIN がある場合**(複数メンバーの LLC、非公開 / 公開パートナーシップ、非公開 / 公開法人、非法人社団、非営利団体、政府機関): IRS Letter 147C、IRS SS-4 Confirmation Letter、IRS Fax Transmission Letter、または EIN Assistance Letter などの書類が受理されます。
- **SSN を使用する場合**(個人、個人事業主、社員が 1 名の LLC): Stripe は、DBA(商号)やビジネス名ではなく、所有者として記載されている個人を確認します。
- 書類上のビジネス名は、IRS に登録されている法人名 (商号) と正確に一致している必要があります。
- SS-4 申請書は SS-4 Confirmation Letter とは異なります。確認書は、SS-4 申請書が正常に提出された後に IRS から送信されます。
- 最新の Form W-9 または確定申告書を確認して、ビジネスに EIN と SSN のどちらを使用しているかを判断します。

該当する事業体タイプが記載されていない場合、上記の書類を提出できない場合、または書類が却下され、その理由が不明な場合は、[Stripe サポートにお問い合わせ](https://support.stripe.com/contact)ください。

#### Item 4

必要な情報:

- 口座名義人
- 銀行口座番号

#### Item 5

#### Item 6

#### Item 1

必要な情報:

- 法人名
- 取締役、株主、会社代表者の全員の氏名と役職 (該当する場合)

#### シンガポール

必要な情報:

- 法人名と UEN
- **発行日**:すべての書類は、過去 12 カ月以内に発行または公証人によって認証されたものである必要があります。
- **UBO の確認**:すべての会社代表者の氏名と役職、および該当する場合は所有額
- **代表者の権限の確認**:代表者の氏名および役職、また委任状を使用する場合は、承認者の氏名、役職、本人確認書類が追加で必要です。

#### Item 7

定款は、ルール、構造、管理者の責任など、事業体の管理方法を定めた法的文書です。

#### Item 1

#### シンガポール

組織に該当する文書をアップロードします。

- **企業**: 修正事項を含め、ACRA に提出したものと同じ最新の定款をアップロードします。カスタマイズされた定款がある場合は、その文書をアップロードします。2016 年 1 月 3 日より前に設立された場合は、その後代わりとなる定款を採用していない限り、基本定款および附属定款 (M&AA)をアップロードします。
- **パートナーシップ**: パートナーシップ契約をアップロードします。
- **慈善団体および非営利組織**: 組織規定をアップロードします。これは、定款 (ACRA に登録されている有限責任保証会社の場合)、または定款または規則 (内務省傘下の Registry of Societies に登録されている団体の場合) のいずれかです。

### サポート記事

#### Item 1

- [パスポート、ID、または運転免許証のアップロード要件](https://support.stripe.com/questions/passport-id-or-drivers-license-upload-requirement)

#### Item 2

- [本人確認および住所確認用の書類](https://support.stripe.com/questions/documents-for-identity-and-home-address-verification)

#### Item 3

- [ダッシュボードから納税番号情報を更新](https://support.stripe.com/questions/update-tax-id-information-from-the-dashboard)
- [Stripe アカウントを確認する方法を教えてください](https://support.stripe.com/questions/what-do-i-need-to-do-to-verify-my-stripe-account)

#### Item 4

- [銀行口座の所有権の確認](https://support.stripe.com/questions/bank-account-ownership-verification)

#### Item 5

- [非営利団体に対する代表権の要件](https://support.stripe.com/questions/beneficial-ownership-requirements-for-nonprofit-organizations)

#### Item 6

- [会社代表権と取締役の要件](https://support.stripe.com/questions/company-beneficial-ownership-and-director-requirement)

#### Item 7

#### デフォルト

#### Item 1

#### Item 2

#### Item 3

#### Item 4

#### Item 5

#### Item 6

#### Item 7

#### オーストラリア

#### Item 1

**国別:**

- [本人確認および住所確認用の書類](https://support.stripe.com/questions/documents-for-identity-and-home-address-verification)

#### Item 2

**国別:**

- [Connect の住所の確認](https://support.stripe.com/questions/connect-address-validation)

#### Item 3

#### Item 4

#### Item 5

#### Item 6

#### Item 7

#### オーストリア

#### Item 1

#### Item 2

#### Item 3

**国別:**

- [非法人組織、共同事業、非営利団体のビジネス確認用の書類](https://support.stripe.com/questions/documents-for-business-verification-of-unincorporated-entities-partnerships-or-non-profits)

#### Item 4

#### Item 5

#### Item 6

#### Item 7

#### ベルギー

#### Item 1

#### Item 2

#### Item 3

**国別:**

- [非法人組織、共同事業、非営利団体のビジネス確認用の書類](https://support.stripe.com/questions/documents-for-business-verification-of-unincorporated-entities-partnerships-or-non-profits)

#### Item 4

#### Item 5

#### Item 6

#### Item 7

#### ブラジル

#### Item 1

#### Item 2

#### Item 3

**国別:**

- [ブラジルで確認用に受理される書類](https://support.stripe.com/questions/accepted-documents-for-verification-in-brazil)
- [ブラジルで Stripe アカウントを開設するために必要な情報](https://support.stripe.com/questions/information-needed-to-open-a-stripe-account-in-brazil)
- [ブラジルの Stripe アカウントでの税に関する情報の更新](https://support.stripe.com/questions/updating-tax-information-for-stripe-accounts-in-brazil)

#### Item 4

**国別:**

- [ブラジルでサポートされる銀行口座](https://support.stripe.com/questions/supported-bank-accounts-in-brazil)

#### Item 5

#### Item 6

#### Item 7

#### カナダ

#### Item 1

#### Item 2

**国別:**

- [Connect の住所の確認](https://support.stripe.com/questions/connect-address-validation)
- [アカウント登録要件に関する最新情報](https://support.stripe.com/user/questions/onboarding-requirements-updates)

#### Item 3

**国別:**

- [非法人組織、共同事業、非営利団体のビジネス確認用の書類](https://support.stripe.com/questions/documents-for-business-verification-of-unincorporated-entities-partnerships-or-non-profits)
- [アカウント登録要件に関する最新情報](https://support.stripe.com/user/questions/onboarding-requirements-updates)
- [カナダにおけるビジネスのタイプと構造のガイドライン](https://support.stripe.com/questions/types-of-business-and-structure-guidelines-in-canada)
- [カナダで登録された慈善機関の確認](https://support.stripe.com/questions/verifying-registered-charity-status-in-canada)

#### Item 4

**国別:**

- [カナダの銀行口座の確認](https://support.stripe.com/questions/canada-bank-verification)
- [アカウント登録要件に関する最新情報](https://support.stripe.com/user/questions/onboarding-requirements-updates)

#### Item 5

**国別:**

- [カナダで登録された慈善機関の確認](https://support.stripe.com/questions/verifying-registered-charity-status-in-canada)

#### Item 6

**国別:**

- [会社代表権に関する要件: カナダ](https://support.stripe.com/questions/beneficial-ownership-requirements-canada)
- [アカウント登録要件に関する最新情報](https://support.stripe.com/user/questions/onboarding-requirements-updates)

#### Item 7

#### チェコ共和国

#### Item 1

#### Item 2

#### Item 3

#### Item 4

#### Item 5

#### Item 6

**国別:**

- [会社代表権に関する要件: チェコ共和国、エストニア、ラトビア](https://support.stripe.com/questions/beneficial-ownership-requirements-czech-republic-estonia-and-latvia)

#### Item 7

#### エストニア

#### Item 1

#### Item 2

**国別:**

- [エストニアで e-Residency を通じて登録された企業への対応状況](https://support.stripe.com/questions/supporting-companies-that-registered-in-estonia-through-e-residency)

#### Item 3

#### Item 4

#### Item 5

#### Item 6

**国別:**

- [会社代表権に関する要件: チェコ共和国、エストニア、ラトビア](https://support.stripe.com/questions/beneficial-ownership-requirements-czech-republic-estonia-and-latvia)

#### Item 7

#### フランス

#### Item 1

#### Item 2

#### Item 3

**国別:**

- [非法人組織、共同事業、非営利団体のビジネス確認用の書類](https://support.stripe.com/questions/documents-for-business-verification-of-unincorporated-entities-partnerships-or-non-profits)
- [サポート対象国周辺領域での Stripe の対応](https://support.stripe.com/questions/stripe-availability-for-outlying-territories-of-supported-countries)

#### Item 4

#### Item 5

#### Item 6

#### Item 7

#### ドイツ

#### Item 1

#### Item 2

#### Item 3

**国別:**

- [非法人組織、共同事業、非営利団体のビジネス確認用の書類](https://support.stripe.com/questions/documents-for-business-verification-of-unincorporated-entities-partnerships-or-non-profits)

#### Item 4

#### Item 5

#### Item 6

#### Item 7

#### 香港

#### Item 1

#### Item 2

#### Item 3

**国別:**

- [香港所在のビジネスに対する要件](https://support.stripe.com/questions/requirements-for-hong-kong-based-businesses)

#### Item 4

#### Item 5

#### Item 6

#### Item 7

#### インド

#### Item 1

Stripe アカウントに関連付けられている人物 (事業の担当者やオーナーなど) が、Stripe アカウントの国とは別の国に居住している場合、本人確認として受け付けるのは有効なパスポートのみです。この場合、他の本人確認書類は受け付けられません。

本人確認として受け付け可能な書類:

- パスポート (インド国籍以外の方のみ)
- 個人 PAN カードまたは Form 60
- インド選挙管理委員会が発行した有権者身分証明書

必要な情報:

- 設定と一致する正式な氏名
- 設定と一致する生年月日
- 本人の写真 (免除が適用される場合を除く)

#### Item 2

住所確認として受け付け可能な書類:

- シェアコード付きのパスワードで保護された Aadhaar の ZIP ファイル (Aadhaar 番号の先頭 8 桁と VID を非表示にしたもの)
- インド選挙管理委員会が発行した有権者身分証明書

本人確認書類に最新の居住地住所が記載されていない場合は、以下のいずれか 1 つの書類を受け付けています。

- 過去 2 ヵ月以内の公共料金の請求書
- 固定資産税または市税の領収書
- 政府機関または公企業が退職者に発行した年金または遺族年金の支給命令書 (PPO)
- 関連する認可当局が発行した住居の割り当て通知書

必要な情報:

- 設定と一致する正式な氏名
- 設定と一致する個人の住所
- 許容範囲内の日付の書類 (上記の国セクションで指定されている場合)

#### Item 3

会社の法人確認書類として受理可能な書式:

- 法人 PAN カード

有限責任パートナーシップの法人確認書類として受理可能な書式:

- 法人 PAN カード

個人事業主および個人の事業主体の確認として認められる書類: 注: 個人事業主は以下の書類を 2 つ提出する必要がありますが、個人は 1 つのみ提出する必要があります。

- 政府が発行した Udyam 登記証明 (URC) を含む登記簿謄本
- 店舗および事業所法に基づき地方自治体が発行した証明書またはライセンス
- 法に基づいて法人化された専門機関によって、単独事業主の名前で発行された免許証または実務証明書
- GST 証明書
- 所得税当局により正式に認証または受領確認された、事業の所得が反映された個人名義の完全な所得税申告書 (受領書のみは不可)
- Udyog Aadhaar
- 中央売上税 (CST) 証明書
- 州付加価値税 (VAT) 証明書

年間売上高の確認書類として受理可能な書式:

- 年次 ITR (所得税申告書)
  - 個人事業主または個人: ITR 3 または ITR 4
  - LLP: ITR 4 または ITR 5
  - 会社: ITR 6
- 年次 GST 申告書
  - フォーム GSTR-9 またはフォーム GSTR-4
- 監査済み財務諸表

必要な情報:

- 設定と一致する会社の正式な法人名
- 設定の内容と一致する、現地の税務当局が発行した納税者番号
- 特に指定がない限り、設定に登録されている会社住所と一致します。

**国別:**

- [インドでの Stripe Connect のアカウント登録要件](https://support.stripe.com/questions/onboarding-requirements-for-stripe-connect-in-india)

#### Item 4

銀行口座の名義確認として認められる書類:

- 銀行口座明細
- 無効化された小切手

必要な情報:

- 口座名義人
- 銀行口座番号

#### Item 5

#### Item 6

所有権確認として認められる書類:

- Stripe から送付される形式の会社代表者証明書

上級管理職 / パートナーの確認として認められる書類:

- 組織で上級管理職に就いている該当者の氏名と役職が記載され、会社のレターヘッド上で署名および押印された書類 (会社のみ)
- 事業体のレターヘッド上で、すべてのパートナーの氏名が記載され、署名および押印された書類 (パートナーシップのみ)

代表者権限の確認として認められる書類:

- 事業代表者に Stripe India アカウントの運用を承認する[取締役会決議](https://b.stripecdn.com/verifications/assets/Stripe_India_Board_Resolution.pdf)
- 担当者が Stripe インドアカウントを運用するために付与された委任状
- [企業向け委任状](https://b.stripecdn.com/verifications/assets/Stripe_India_Letter_of_Authorization_Companies.pdf) (企業のみ)
- [登録済みパートナーシップ向け委任状](https://b.stripecdn.com/verifications/assets/Stripe_India_Letter_of_Authorization_Registered_Partnerships.pdf) (登録済みパートナーシップのみ)
- [未登録パートナーシップ向け委任状](https://b.stripecdn.com/verifications/assets/Stripe_India_Letter_of_Authorization_Unregistered_Partnerships.pdf) (未登録パートナーシップのみ)

必要な情報:

- 法人名
- UBO の確認: すべての会社代表者の氏名、持分
- 代表者権限の確認: 代表者名と役職。取締役会決議を使用する場合は、会社の取締役による署名が必要です。委任状を使用する場合は、追加で承認権限者名と役職が必要です。

#### Item 7

#### インドネシア

#### Item 1

#### Item 2

#### Item 3

**国別:**

- [インドネシアでの Stripe アカウントの開設に関する要件](https://support.stripe.com/questions/requirements-to-open-a-stripe-account-in-indonesia)

#### Item 4

#### Item 5

#### Item 6

#### Item 7

#### アイルランド

#### Item 1

#### Item 2

#### Item 3

#### Item 4

#### Item 5

#### Item 6

**国別:**

- [会社代表権に関する要件: アイルランド](https://support.stripe.com/questions/beneficial-ownership-requirements-ireland)
- [アイルランドで登録されたビジネス: Register of Beneficial Ownership (RBO) から会社代表権情報を取得する方法](https://support.stripe.com/questions/irish-registered-businesses-how-to-collect-beneficial-ownership-information-from-the-register-of-beneficial-ownership-%28rbo%29)

#### Item 7

#### イタリア

#### Item 1

#### Item 2

#### Item 3

**国別:**

- [非法人組織、共同事業、非営利団体のビジネス確認用の書類](https://support.stripe.com/questions/documents-for-business-verification-of-unincorporated-entities-partnerships-or-non-profits)

#### Item 4

#### Item 5

#### Item 6

#### Item 7

#### ラトビア

#### Item 1

#### Item 2

#### Item 3

#### Item 4

#### Item 5

#### Item 6

**国別:**

- [会社代表権に関する要件: チェコ共和国、エストニア、ラトビア](https://support.stripe.com/questions/beneficial-ownership-requirements-czech-republic-estonia-and-latvia)

#### Item 7

#### メキシコ

#### Item 1

#### Item 2

#### Item 3

**国別:**

- [メキシコのアカウント: 納税情報を更新する](https://support.stripe.com/questions/accounts-from-mexico-update-your-tax-information)

#### Item 4

#### Item 5

#### Item 6

#### Item 7

#### オランダ

#### Item 1

**国別:**

- [本人確認および住所確認用の書類](https://support.stripe.com/questions/documents-for-identity-and-home-address-verification)

#### Item 2

#### Item 3

#### Item 4

#### Item 5

#### Item 6

#### Item 7

#### ポルトガル

#### Item 1

#### Item 2

#### Item 3

**国別:**

- [非法人組織、共同事業、非営利団体のビジネス確認用の書類](https://support.stripe.com/questions/documents-for-business-verification-of-unincorporated-entities-partnerships-or-non-profits)

#### Item 4

#### Item 5

#### Item 6

#### Item 7

#### シンガポール

#### Item 1

**国別:**

- [シンガポールの確認要件の更新 (2025 年)](https://support.stripe.com/questions/2025-updates-to-singapore-verification-requirements)
- [シンガポールの Custom 連結アカウントの本人確認に関する要件](https://support.stripe.com/questions/singapore-verification-requirements-for-custom-connected-accounts-faq)
- [シンガポールの Standard および Express プラットフォームでの本人確認に関する要件](https://support.stripe.com/questions/singapore-verification-requirements-for-platforms-updates-and-faq)
- [シンガポールに所在するアカウントの本人確認強化](https://support.stripe.com/questions/enhanced-identity-verification-for-singapore-based-accounts)

#### Item 2

#### Item 3

**国別:**

- [シンガポールの確認要件の更新 (2025 年)](https://support.stripe.com/questions/2025-updates-to-singapore-verification-requirements)
- [シンガポールの Custom 連結アカウントの本人確認に関する要件](https://support.stripe.com/questions/singapore-verification-requirements-for-custom-connected-accounts-faq)

#### Item 4

#### Item 5

#### Item 6

**国別:**

- [シンガポールの確認要件の更新 (2025 年)](https://support.stripe.com/questions/2025-updates-to-singapore-verification-requirements)
- [実質的支配者に関する要件: シンガポール](https://support.stripe.com/questions/singapore-ultimate-beneficial-ownership-and-director-requirements)
- [代表者の地位の確認](https://support.stripe.com/questions/representative-authority-verification)

#### Item 7

#### タイ

#### Item 1

**国別:**

- [タイのアカウントの確認にはどのような書類が必要ですか？](https://support.stripe.com/questions/what-documents-are-accepted-to-verify-my-account-in-thailand)

#### Item 2

#### Item 3

**国別:**

- [タイのアカウントの確認にはどのような書類が必要ですか？](https://support.stripe.com/questions/what-documents-are-accepted-to-verify-my-account-in-thailand)
- [タイでのビジネスについて、Stripe からライセンスの証拠情報が求められるのはなぜですか？](https://support.stripe.com/questions/why-is-stripe-requesting-evidence-of-licensing-for-my-business-in-thailand)

#### Item 4

#### Item 5

#### Item 6

#### Item 7

#### アラブ首長国連邦

#### Item 1

**国別:**

- [アラブ首長国連邦における継続的な確認](https://support.stripe.com/questions/continuous-verification-in-the-uae)
- [アラブ首長国連邦における所有者の確認](https://support.stripe.com/questions/owner-verification-in-the-uae)
- [アラブ首長国連邦における確認に関する問題のトラブルシューティング](https://support.stripe.com/questions/troubleshooting-uae-verification-issues)
- [API を使用して UAE の確認書類をアップロードする](https://support.stripe.com/questions/using-the-api-to-upload-uae-verification-documents)

#### Item 2

#### Item 3

**国別:**

- [アラブ首長国連邦における継続的な確認](https://support.stripe.com/questions/continuous-verification-in-the-uae)
- [アラブ首長国連邦における確認に関する問題のトラブルシューティング](https://support.stripe.com/questions/troubleshooting-uae-verification-issues)
- [API を使用して UAE の確認書類をアップロードする](https://support.stripe.com/questions/using-the-api-to-upload-uae-verification-documents)
- [アラブ首長国連邦におけるビジネスの確認](https://support.stripe.com/questions/verification-of-businesses-in-the-uae)

#### Item 4

**国別:**

- [アラブ首長国連邦でサポートされている銀行](https://support.stripe.com/questions/supported-banks-in-the-uae)

#### Item 5

#### Item 6

**国別:**

- [持株会社の会社代表権の確認](https://support.stripe.com/questions/beneficial-ownership-verification-for-holding-companies)

#### Item 7

#### イギリス

#### Item 1

#### Item 2

#### Item 3

#### Item 4

#### Item 5

#### Item 6

**所有権の確認:**

実質的支配者 (PSC) 登録簿 (会社代表者登録簿) — UBO (究極の受益者) は自然人である必要があります。法人が 25% 以上を保有している場合は、所有権を個人レベルまでたどれるように、その持株会社の所有権確認書類も提出する必要があります。

**取締役の確認:**

実質的支配者 (PSC) 登録簿 (会社代表者登録簿) — 役員は自然人として特定されている必要があります。法人が取締役として記載されている場合は、その法人の背後にいる自然人を特定する追加書類が必要です。

**国別:**

- [会社代表権に関する要件](https://support.stripe.com/questions/beneficial-ownership-requirements-united-kingdom)

#### Item 7

#### アメリカ

#### Item 1

**国別:**

- [名前の変更後の確認](https://support.stripe.com/questions/verification-after-name-has-changed)
- [「税に関する情報を更新してください」というエラーメッセージ](https://support.stripe.com/questions/verify-your-tax-information-error-messages)

#### Item 2

**国別:**

- [Connect の住所の確認](https://support.stripe.com/questions/connect-address-validation)

#### Item 3

**国別:**

- [アメリカのビジネスタイプ別納税者番号確認ガイドライン](https://support.stripe.com/questions/tax-id-verification-guidelines-by-business-type-in-the-us)
- [アメリカ企業のビジネス要件](https://support.stripe.com/questions/business-rep-owner-tax-id-requirements-for-us-companies)
- [個人事業主のビジネス要件](https://support.stripe.com/questions/business-rep-owner-tax-id-requirements-for-us-companies-sole-proprietorship-accounts)
- [アメリカの Standard および Express プラットフォームでの本人確認に関する要件の更新 (2023 年～ 2024 年): よくあるご質問](https://support.stripe.com/questions/2023-2024-us-verification-requirements-updates-for-standard-and-express-platforms-faqs)
- [アメリカの確認要件の更新 (2024 年) に関するよくあるご質問](https://support.stripe.com/questions/2024-updates-to-us-verification-requirements-faq)
- [IRS での EIN ステータスの確認方法](https://support.stripe.com/questions/how-to-check-your-ein-status-with-the-irs)
- [新たに発行されたアメリカの納税者番号 (TIN) が確認されない](https://support.stripe.com/questions/newly-issued-us-tax-id-number-%28tin%29-not-verifying)
- [納税者番号あるいは雇用主番号なしでアメリカの Stripe アカウントに登録](https://support.stripe.com/questions/signing-up-for-a-us-stripe-account-without-a-tax-id-or-employer-id-number)
- [納税者番号 (TIN) の形式がダッシュボードで Stripe が推奨する TIN 形式と異なる場合](https://support.stripe.com/questions/tax-id-number-\(tin\)-format-is-different-than-stripe-s-suggested-tin-format-in-the-dashboard)
- [アメリカ所在の非営利もしくは非課税組織として Stripe に登録するときに提出する税務情報](https://support.stripe.com/questions/tax-information-to-submit-when-signing-up-for-stripe-as-a-us-based-nonprofit-or-tax-exempt-organization)
- [納税者番号の確認入力時に「この納税者番号と法人名の組み合わせは IRS で認識されませんでした」というエラーが表示される](https://support.stripe.com/questions/this-combination-of-tax-id-and-legal-name-was-not-recognized-by-the-irs-error-when-entering-tax-id-for-verification)
- [アメリカに所在するビジネスのビジネス名と納税者番号 (TIN) を入力する際に IRS の書類を参照する](https://support.stripe.com/questions/using-irs-documentation-as-reference-when-entering-business-name-and-tax-id-number-%28tin%29-for-us-based-businesses)
- [「税に関する情報を更新してください」というエラーメッセージ](https://support.stripe.com/questions/verify-your-tax-information-error-messages)

#### Item 4

#### Item 5

#### Item 6

**国別:**

- [会社代表権に関する要件: アメリカ](https://support.stripe.com/questions/beneficial-ownership-requirements-united-states)

#### Item 7

## 書類が却下された理由

Stripe が書類を拒否した場合、通常は次のいずれかの理由が考えられます。

- **書類の有効期限が切れています**: 本人確認書類と法人書類は、有効期限が切れていない最新のものでなければなりません。
- **オリジナルではなくスクリーンショット**: スクリーンショットではなく、オリジナルのスキャン (PDF) または写真 (JPEG/PNG) が必要です。
- **名前の不一致**: 書類上の名前が Stripe アカウント設定の名前と正確に一致している必要があります。
- **書類が切り取られているか、不完全です**: すべての枠線が表示され、ページが欠けていない必要があります。
- **画質が悪い**: 書類は鮮明で判読可能で、ピントが合っている必要があります。
- **ファイル形式が正しくありません**: 書類のコピーは PDF である必要があります。写真は JPEG または PNG である必要があります。
- **裏面が欠けている**: 書類が両面 (一部の身分証明書など) の場合、両面を含める必要があります。
- **白黒の写真付き身分証明書**: 写真付き身分証明書はカラーで提出してください。

書類が却下された場合:

1. Dashboard で拒否理由を確認します。
2. 書類が上記のすべての要件を満たしていることを確認してください。
3. Dashboard から修正バージョンを再アップロードします。

それでも問題が解決しない場合は、[Stripe サポート](https://support.stripe.com/contact)に連絡して書類の確認についてサポートを依頼してください。

## 必要な書類を特定します

確認のリクエストと、アカウントで引き続き提出が必要な情報を確認するには、ダッシュボードの[アカウントステータス](https://dashboard.stripe.com/account/status)に移動します。

法人タイプがリストにない場合、書類が却下された場合、またはアップロードすべき書類が不明な場合は、[Stripe サポート](https://support.stripe.com/contact)に連絡して、組織タイプと利用可能な書類を説明してください。

## 確認書類のアップロード

認証書類は機密性が高いため、Stripe ではダッシュボードからアップロードされた書類のみ受け付けます。書類はメールで送信しないでください。

書類をアップロードするには:

1. [Stripe ダッシュボード](https://dashboard.stripe.com) にアクセスします。
2. **設定** > **ビジネス** > [アカウントステータス](https://dashboard.stripe.com/account/status) に移動します。
3. 確認リクエストバナーまたは提出が必要なドキュメントタイプを探します。
4. 必要な形式の書類をアップロードする (スキャンの場合は PDF、写真の場合は JPEG または PNG)
