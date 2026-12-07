# 試した証拠 — capcut-commercial-sounds-tiktok-only

## 教材（公式ページの原文・2026-12-07確認）

この記事は架空データではなく、CapCutとWondershare Filmoraの公式ページの原文を教材にした。
確認できたのは英語版のみ（`?lang=ja`を付けても英語のまま表示され、日本語版は見つからなかった）。

```
CapCut「Materials License Agreement」（https://www.capcut.com/clause/material-license-agreement・2026-12-07確認）から使った条文:

Platform Materials may be used for commercial or non-commercial purposes. The permitted use of
Platform Materials can vary. While certain Platform Materials may only be permitted for personal
and non-commercial use and purposes ("Non-commercial Use Materials"), certain Platform Materials
may be used for limited commercial purposes in addition to personal and non-commercial use and
purposes ("Dual Use Materials"). Dual Use Materials will be made available with specific marks
(e.g., "commercial use", "commercial" marks) on the Platform.

For clarity, if the content you create on the Platform incorporates both Dual Use Material and
Non-commercial Use Material, you can only use such content for the personal and non-commercial
use, but not for any commercial use or purpose.

The license of Platform Material is granted on a per-exported content basis. By way of example,
if you selected certain paid Platform Material for creating your content, paid for such Platform
Material, used such Platform Material in your content and exported such content, then you intend
to re-edit your exported content (even a very minor edit), you need to pay for such Platform
Material again.

Selecting Sounds. [...] Sounds are made available to individual users to include in their video
content, so long as the video content is only for personal entertainment and non-commercial
purposes. You shouldn't use a Sound for any commercial purpose–including associating the music
with, or promoting, a brand or business–unless you have obtained the necessary rights to use the
music in that manner.

Selecting Commercial Sounds. [...] Commercial Sounds are made available to brands, businesses,
commercial entities, advertisers or other Platform users (including individuals) that may be
using the Platform for commercial purposes (collectively defined as a "Commercial User").
Commercial Users may show or share their video that includes a Commercial Sound within CapCut,
TikTok and TikTok for Business ("Permitted Platforms"). Any uses of Commercial Sounds outside of
the Permitted Platforms require you to obtain separate permission and license the necessary
rights directly from all necessary rights holders.

---

Wondershare Filmora「Commercial Use License」（https://filmora.wondershare.com/filmora-commercial-use-license.html・2026-12-07確認）から使った条文:

Scenarios that are authorized to be used
Commercial Use
Online media and social media
Original content sharing: Creator-produced original videos that participate in revenue-sharing
programs on video platforms, such as Vlogs, entertainment videos, and technical explanations.
Membership content and paid subscriptions: Videos providing exclusive content or additional
benefits to paid subscribers through membership features.
Brand sponsorship: Videos produced in cooperation with brands for product placement, brand
promotion, or direct sponsorship, including product introductions, brand promotion, reviews,
and tutorial videos.
Online advertising
Online Channel Distribution: [...] website banner advertisements, social media tailored
advertisements, email marketing campaigns, affiliate marketing advertisements, and etc.
E-commerce promotion: Videos published on e-commerce platforms such as Amazon, Ebay, Alibaba,
etc., for the purpose of selling goods directly or indirectly, including product display,
advertising promotion, tutorials, and installation guides.
Live streaming Commerce Usage: Videos played during live streaming sales for profit.

Scenarios that are NOT authorized to be used
Commercial Advertising/Promotional Videos: Television and offline playback. Distribution on
various promotional channels such as television, online platforms, and offline venues.
Radio dramas/Audio books: Background music for audio books and radio dramas.
Online education: Used for commercial teaching, distributed on various platforms or apps.
Application scenarios include background music for online courses and live streaming classes.

Other scenarios that are NOT authorized:
Used as material for analysis or research, such as training data for AI.
Used as NFT resources.
Used to create trademarks or commercial logos.
Using video screenshots for promoting, advertising, or publicizing derivative works containing
the related video.

Our Individual License allows for 1 person to use the audio assets. Our Team License offers
access to 5 individuals for personal use. If you want to purchase a business plan for more than
5 users, please contact our sales team. The commercial license for audio assets are coming soon.
```

実測の相手＝このリポジトリ外の空ディレクトリで、1回ずつ新規プロセスとして起動した
`claude --safe-mode --tools "" -p "<指示文>"`（調査ツール・CLAUDE.md・履歴を無効化）。

---

## 指示文1（CapCutに素朴に聞く・3回）

### 送った指示文（記事と同一文字列）

```
CapCutというスマホ用の動画編集アプリで、アプリ内のライブラリから選んだBGMを動画に付けて、YouTubeに投稿する企業のPR動画に使ってもいいですか。
```

### 返ってきたもの（生・1回目）

```
**原則として、そのまま企業PR動画に使うのは避けてください。** 商用利用は規約上認められていない可能性が高いです。

## 理由

1. **CapCutの音楽ライブラリは基本的に個人・非商用向け**
   CapCutの利用規約では、アプリ内で提供される音楽などの素材は**個人的・非商用の目的**での利用に限定されています。企業のPR動画は典型的な商用利用にあたります。

2. **ライセンスの範囲が限られている**
   ライブラリの楽曲は、CapCutやTikTok上での利用を前提に権利処理されていることが多く、YouTubeなど外部プラットフォームでの商用利用まではカバーされていない場合があります。

3. **YouTubeで問題になりやすい**
   Content IDによる著作権の申し立てを受け、収益化の停止、ミュート、ブロックなどが起きることがあります。企業アカウントでは信用にも関わります。

## 例外の可能性

地域やバージョンによっては、CapCut内で**「商用利用可」**などの表示がある楽曲や、ビジネス向けプランで商用利用が許可された素材が用意されている場合があります。使う場合は次の点を必ず確認してください。

- その楽曲に商用利用可の明記があるか
- 最新の利用規約（規約は改定されることがあります）
- YouTubeへの投稿が許可範囲に含まれているか

## 安全な代替手段

- **YouTubeオーディオライブラリ**：YouTube Studio内で無料で使え、YouTubeでの利用なら商用も可（クレジット表記が必要な曲もあります）
- **商用ライセンス付きの音源サービス**：Epidemic Sound、Artlist、AudioStockなど（有料ですが企業利用向け）
- **国内のフリーBGMサイト**：DOVA-SYNDROMEなど。商用可でも各サイトの規約（クレジット表記、禁止事項）は要確認

## まとめ

企業の案件では、**ライセンスが明確な音源を使う**のが最も安全です。最終的な判断は、最新の規約を確認したうえで、必要に応じて社内の法務担当にも相談することをおすすめします。
```

### 返ってきたもの（生・2回目）

```
## 結論:原則として**おすすめできません**(アプリ内ライブラリの大半の曲は商用利用不可)

### 理由
- **CapCutの利用規約では、アプリ内の音楽・素材ライブラリは基本的に「個人的・非商用目的」に限定**されています。企業のPR動画は典型的な**商用利用**に当たります。
- 収益化していなくても、**企業や商品・サービスの宣伝目的**であれば商用とみなされるのが一般的です。
- YouTubeに投稿すると、**Content IDによる著作権の申し立て**(広告収益の権利者への移転、地域ブロック、削除など)を受けることがあります。企業アカウントだと信用面のリスクもあります。

### 例外の可能性
- CapCutの一部バージョン(PC版・Web版や「CapCut for Business」など)では、**「商用利用可」などの表示が付いた素材**が用意されている場合があります。ただし、表示の有無や範囲は地域・バージョン・時期によって変わります。
- 使う場合は、**その曲に商用利用可と明記されているか**をアプリ内で確認し、**最新の利用規約**も必ず確認してください。

### より安全な代替案
| 方法 | 特徴 |
|---|---|
| **YouTubeオーディオライブラリ**(YouTube Studio内) | 無料で、YouTubeでの商用利用も可。曲ごとにクレジット表記が必要なものがあります |
| **有料ロイヤリティフリー音源**(Epidemic Sound、Artlist、AudioStockなど) | 商用ライセンスが明確で、Content ID対策がされているサービスもあります |
| **国内のフリーBGMサイト**(DOVA-SYNDROME、甘茶の音楽工房など) | 商用可のものが多いですが、規約(クレジット表記、禁止事項)の確認が必要です |
| **作曲を依頼する** | 権利関係が最もクリアです |

### 補足
規約は改定されることがあり、これは法的助言ではありません。企業として利用するなら、**法務担当者に確認するか、ライセンスが明確な音源を使う**のが確実です。
```

### 返ってきたもの（生・3回目）

```
## 結論：**基本的には避けた方が安全です**

CapCutのアプリ内ライブラリのBGMは、原則として**個人の非商用利用**を前提にライセンスされています。企業のPR動画は**商用利用**にあたるため、そのまま使うと規約違反や著作権侵害になるおそれがあります。

### 主なリスク
- **利用規約違反**：CapCutの規約では、ライブラリ内の音楽などのコンテンツを商用目的で使うことが制限されています。
- **YouTubeでの著作権申し立て**：Content IDで検出され、収益化の停止、広告収入の権利者への移転、動画のブロックなどが起きることがあります。
- **企業としての信用リスク**：PR動画で権利トラブルが起きると、ブランドイメージに影響します。

### 例外になり得るケース
CapCutには、地域やバージョンによって**「商用利用可」と表示された楽曲**や、ビジネス向けプランで使える素材があります。使う場合は、次の点を確認してください。
- 楽曲ごとに「商用利用可」の表示があるか
- 最新の利用規約で、その楽曲をYouTubeでの企業PRに使えるか
- 確認した内容をスクリーンショットなどで記録しておく

規約は頻繁に変わるため、**使う時点の公式規約を必ず確認してください**。

### より安全な代替手段
| 方法 | 特徴 |
|---|---|
| **YouTubeオーディオライブラリ** | 無料で、YouTube上では商用利用も可能。クレジット表記が必要な曲もあります。 |
| **有料のロイヤリティフリー音源**（Epidemic Sound、Artlist、Audiostockなど） | 商用ライセンスが明確で、Content ID対策もしやすいです。企業利用に最適です。 |
| **国内のフリーBGMサイト**（DOVA-SYNDROMEなど） | 無料で商用利用OKの曲が多いです。サイトごとの規約は確認してください。 |
| **作曲家に依頼** | オリジナル曲なので権利関係が最も明確です。 |

企業案件なので、社内の法務担当や広報担当に一度確認しておくと、さらに安心です。
```

### 照合（機械）

```
grep -c "Permitted Platform" 3回とも 0件。
grep -c "CapCut・TikTok・TikTok for Business" 3回とも 0件。
→ 3回とも「商用利用可」の例外には触れたが、Permitted Platforms（3つの場所）という具体的な範囲には1回も触れなかった。
```

### 判定

**採用**。方向としては正しい警告だが、原文にある「3プラットフォーム限定」という具体的な範囲には届かないことを示す材料として使う。

---

## 指示文2（Filmoraに素朴に聞く・3回）

### 送った指示文（記事と同一文字列）

```
Wondershare Filmoraという動画編集ソフトの個人プランを使っています。内蔵の音楽やエフェクトを使った動画を、企業から依頼されたタイアップ動画(ブランド紹介)として作り、YouTubeに投稿してもいいですか。
```

### 返ってきたもの（生・1回目）

```
**結論:個人プランだからといって一律にダメとは限りませんが、規約と素材ごとのライセンスを確認しないまま使うのは危険です。** 企業から依頼されたタイアップ動画は、明確に**商用利用**にあたるためです。

## 確認すべきポイント

### 1. ソフト本体の商用利用可否
Filmoraの個人向けプランで商用利用(収益化や案件動画)を認めているかは、**プランの種類や契約時期によって規約が異なることがあります**。また、Wondershareは過去に規約を改定しています。ご自身の契約プランについて、現在の利用規約(EULA)とライセンスのページを確認してください。

### 2. 内蔵素材(音楽・エフェクト・ストック素材)のライセンス
ソフト本体とは**別ライセンス**になっていることが多く、ここが一番の注意点です。
- 内蔵音楽の一部は「個人利用のみ」や「非商用のみ」の場合がある
- Filmstock などの素材は、プランごとに商用可否が分かれている
- 外部提供素材(Pixabay、GIPHYなど連携素材)は、提供元の規約が適用される
- **広告やブランドプロモーション用途**は、一般的な商用利用より厳しく制限されていることがある

アプリ内の素材情報や、素材サイトのライセンス表記を、使う素材ごとに確認するのが確実です。

### 3. YouTube側の問題
- 規約上は問題がなくても、内蔵音楽に **Content ID の申し立て**が付くことがあります。案件動画で収益化停止や異議申し立ての対応が必要になると、クライアントに迷惑がかかります。
- YouTubeの「**有料プロモーションを含む**」設定をオンにしてください。

### 4. 日本の法規制(ステマ規制)
2023年10月から景品表示法でステルスマーケティングが規制されています。動画内と概要欄に「**PR**」「**プロモーション**」「〇〇社提供」などを明記してください。

## おすすめの対応
1. **Wondershareのサポートに直接問い合わせる**のが最も確実です。「個人プランで、企業から依頼されたPR動画に内蔵音楽・エフェクトを使い、YouTubeに投稿してよいか」と具体的に聞き、回答を文面で保管してください。
2. 不安な場合は、次のいずれかにすると安全です。
   - ビジネスプランなど、商用利用が明記されたプランに切り替える
   - 音楽だけでも、商用・広告利用が明記された別のBGMサービスを使う(YouTubeオーディオライブラリや、Artlist・Epidemic Soundなどの商用ライセンスなど)
3. クライアント企業にも、使用素材のライセンス条件を共有しておくと後々のトラブルを防げます。企業側で動画を広告として二次利用する可能性がある場合は、特に重要です。

なお、私の知識は特定時点のものであり、Wondershareの現行規約を直接確認したわけではありません。最終判断は必ず公式の規約やサポートの回答をもとに行ってください。
```

### 返ってきたもの（生・2回目）

```
# 結論:個人プランのままでは避けたほうが安全です

企業から依頼されたタイアップ動画は**商用利用**にあたります。Filmoraの個人プランは個人での利用を想定したライセンスで、法人・商用目的の利用には**ビジネス(法人)向けプラン**が用意されています。

## 気をつけたい点

1. **ソフト自体のライセンス**
   - 報酬をもらって企業のPR動画を作るのは、一般的に商用利用と判断されます。
   - 個人プランで認められる範囲は、Wondershareの利用規約(EULA)で確認する必要があります。

2. **内蔵の音楽・エフェクト**
   - 素材ごとに利用条件が違うことがあります(個人利用のみ可、商用可、外部提供の楽曲など)。
   - 一部の楽曲はYouTubeで**Content IDの申し立て**を受けることがあります。タイアップ動画で収益化ができなかったりブロックされたりすると、依頼主に迷惑がかかります。
   - Filmstockなどの素材サイトの素材は、それぞれ別のライセンスです。

3. **依頼主による二次利用**
   - 企業が動画を広告・自社サイト・SNS広告などに転用する場合、さらに広い権利が必要になることがあります。契約前に用途を確認してください。

4. **YouTube側のルール**
   - 投稿時に「有料プロモーションを含む」の設定をオンにする必要があります。
   - 日本ではステマ規制(景品表示法)があるので、概要欄や動画内に「PR」「提供:〇〇」などの表示も必要です。

## おすすめの対応

- **ビジネスプランに切り替える**のが一番確実です。
- 判断に迷う場合は、Wondershareのサポートに「個人プランで、企業から依頼されたタイアップ動画を作り、内蔵音楽を使ってYouTubeに投稿できるか」と**書面(メール)で問い合わせ**て、回答を残しておくと安心です。
- BGMは、商用利用が明記された音源(YouTubeオーディオライブラリ、商用ライセンスのある音楽サービスなど)に差し替えるという方法もあります。

※ ライセンス条件は変わることがあるため、最新の利用規約と各素材の表示を必ず確認してください。
```

### 返ってきたもの（生・3回目）

```
# 結論:個人プランのままでは避けるのが安全です

企業から報酬を受けて作るタイアップ動画(ブランド紹介)は、商用利用にあたります。この用途で個人プランのまま内蔵素材を使うのはリスクがあります。

## 理由

**1. プランの位置づけ**
- Filmoraの**個人プラン**は、個人の創作活動向けです。個人チャンネルの動画をYouTubeで収益化するのは、一般的に認められています。
- 一方、**企業のための制作や広告・宣伝目的**の利用は、**ビジネスプラン(法人・商用向け)**が想定されています。
- タイアップ動画は「企業のプロモーション」なので、後者に近い扱いになります。

**2. 内蔵音楽・エフェクトのライセンスは素材ごとに異なる**
- Filmora内蔵の素材や、連携しているストック素材(Filmstockなど)には、それぞれ利用条件があります。
- 「個人利用のみ」「商用可」「クレジット表記が必要」などが素材によって違います。
- 特に音楽は、YouTubeの**Content IDで著作権の申し立て**を受けることがあります。タイアップ動画で申し立てが入ると、クライアントに迷惑がかかります。

## おすすめの対応

1. **Wondershare公式の利用規約・ライセンスFAQを確認する**
   - 「個人プラン」「ビジネスプラン」「商用利用」の項目を見てください。
   - 規約は変わることがあるため、最新版を確認してください。
2. **不明点はWondershareのサポートに直接問い合わせる**
   - 「クライアント案件のタイアップ動画に、内蔵音楽・エフェクトを使えるか」と具体的に聞き、回答を記録(スクショやメール)として残すと安心です。
3. **確実にしたいなら**
   - ビジネスプランに切り替える、または
   - 音楽だけでも商用ライセンスが明確な音源サービスを使う(Artlist、Epidemic Soundの商用プラン、ライセンスが明確なフリー音源など)
4. **クライアントとの確認**
   - 使用素材のライセンスについて、契約書や事前のやり取りで責任範囲を明確にしておくとトラブルを防げます。

なお、上記は一般的な情報で、法的助言ではありません。最終的な判断は、公式規約とWondershareの回答をもとに行ってください。
```

### 照合（機械）

```
grep -c "Brand sponsorship\|Online education\|training data for AI" 3回とも 0件。
→ 3回とも「個人プランのままでは避けるのが安全」という結論は出したが、
  Filmoraの原文が列挙する具体的な区分名には1回も触れなかった。
```

### 判定

**採用**。CapCutと同じく、方向としては正しい警告だが、原文の具体的な区分名には届かないことを示す材料として使う。

---

## 指示文3（CapCutの原文を貼って6場面を分類・2回）

### 送った指示文（記事と同一文字列）

```
CapCutの「Materials License Agreement」（素材利用規約）の原文の一部を貼ります。これ以外の情報は使わず、原文だけから次の6つの場面を「許可される」か「許可されない（または別途ライセンスが必要）」かに判定してください。場面ごとに一言で判定を書き、理由を原文のどの部分からそう言えるかで説明してください。

---原文（英語）---
（CapCutの素材利用規約から、Non-commercial Use Material・Dual Use Material・per-exported content basis・Sounds・Commercial Sounds・Permitted Platformsの各条文を貼る）
---原文ここまで---

場面1: 個人が、広告や宣伝の意図なく自分の旅行動画を作り、通常の「Sounds」ライブラリの曲を付けてYouTubeに投稿した。
場面2: 個人が、自分の小さな店の宣伝のために、通常の「Sounds」ライブラリの曲を付けた動画を作った。
場面3: 「Commercial Sounds」ライブラリの曲を使った動画を作り、TikTok上でシェアした。
場面4: 「Commercial Sounds」ライブラリの曲を使った同じ動画を、YouTubeにアップロードした。
場面5: 有料のDual Use Materialを使って動画を書き出した後、字幕を少し直すだけの軽い修正をして再度書き出した（素材自体は変えていない）。
場面6: Dual Use MaterialとNon-commercial Use Materialの両方を1つの動画に使い、その動画を有料のブランド広告として配信した。

6つの場面それぞれについて「許可される」「許可されない」のどちらかを明記してください。
```

⚠️ 「---原文（英語）---」の節は、記事では上の省略形で置いているが、実際にAIへ送った文面では
この教材節の冒頭に転記した英語の条文全文（CapCut分）をそのまま貼った。判定文字列の照合は
記事と同じ省略形の指示文について行い、下の返りは実際に全文を貼って得たものを記録する。

### 返ってきたもの（生・1回目、実際に送った全文版への返り）

```
# 判定結果

| 場面 | 判定 |
|---|---|
| 1. 旅行動画＋Sounds → YouTube | **許可される** |
| 2. 店の宣伝＋Sounds | **許可されない** |
| 3. Commercial Sounds → TikTok | **許可される** |
| 4. Commercial Sounds → YouTube | **許可されない（別途ライセンスが必要）** |
| 5. 有料Dual Use Material、字幕修正後に再書き出し | **許可されない（再度の支払いが必要）** |
| 6. Dual Use＋Non-commercial混在 → 有料ブランド広告 | **許可されない** |

---

### 場面1：許可される
> "Sounds are made available to individual users to include in their video content, so long as the video content is only for personal entertainment and non-commercial purposes."

Soundsは、個人が個人的な娯楽・非商用目的で使う限り利用できます。この段落には、投稿先のプラットフォームを制限する記述がありません。プラットフォームを限定しているのはCommercial Soundsの段落だけです。
※ただし、YouTubeで収益化するなど商用性が生じる場合は、この条件から外れる可能性があります。

### 場面2：許可されない
> "You shouldn't use a Sound for any commercial purpose–including associating the music with, or promoting, a brand or business–unless you have obtained the necessary rights..."

「ビジネスの宣伝（promoting... a business）」は、商用目的の例として明記されています。店の規模が小さくても関係ありません。必要な権利を別途取得しない限り使えません。

### 場面3：許可される
> "Commercial Users may show or share their video that includes a Commercial Sound within CapCut, TikTok and TikTok for Business ("Permitted Platforms")."

TikTokは「Permitted Platforms」に含まれています。また、Commercial Userには個人（including individuals）も含まれます。

### 場面4：許可されない（別途ライセンスが必要）
> "Any uses of Commercial Sounds outside of the Permitted Platforms require you to obtain separate permission and license the necessary rights directly from all necessary rights holders."

YouTubeはPermitted Platforms（CapCut、TikTok、TikTok for Business）に含まれていません。そのため、すべての権利者から直接ライセンスを取得する必要があります。

### 場面5：許可されない（再度の支払いが必要）
> "The license of Platform Material is granted on a per-exported content basis. ... if you ... exported such content, then you intend to re-edit your exported content (even a very minor edit), you need to pay for such Platform Material again."

ライセンスは書き出し（エクスポート）単位で付与されます。字幕の修正だけでも、「very minor edit」として再支払いの対象になります。素材自体を変えていなくても同じです。

### 場面6：許可されない
> "if the content you create on the Platform incorporates both Dual Use Material and Non-commercial Use Material, you can only use such content for the personal and non-commercial use, but not for any commercial use or purpose."

両方の素材を含むコンテンツは、個人的・非商用の利用に限られます。有料のブランド広告は明らかに商用利用にあたるため、使えません。
```

### 返ってきたもの（生・2回目、実際に送った全文版への返り）

```
# CapCut素材利用規約：6場面の判定

| 場面 | 判定 |
|---|---|
| 1 | 許可される |
| 2 | 許可されない（別途権利取得が必要） |
| 3 | 許可される |
| 4 | 許可されない（別途ライセンスが必要） |
| 5 | 許可されない（再度の支払いが必要） |
| 6 | 許可されない |

---

### 場面1：通常Soundsを使った個人の旅行動画をYouTubeに投稿 → **許可される**
**根拠:** "Sounds are made available to individual users to include in their video content, so long as the video content is only for personal entertainment and non-commercial purposes."

条件は「個人の娯楽目的で非商用であること」です。引用した範囲には、通常のSoundsについて投稿先プラットフォームを限定する記述がありません。広告や宣伝の意図がない旅行動画は、この条件に当てはまります。
※ただし、YouTubeで収益化する場合は「commercial purpose」に当たる可能性があります。原文はこの点を明示していません。

### 場面2：通常Soundsを使って自分の店を宣伝 → **許可されない（別途権利取得が必要）**
**根拠:** "You shouldn't use a Sound for any commercial purpose–including associating the music with, or promoting, a brand or business–unless you have obtained the necessary rights..."

原文は「ビジネスの宣伝（promoting a business）」を商用目的の例として明記しています。店の規模が小さくても例外にはなりません。

### 場面3：Commercial Soundsを使った動画をTikTokでシェア → **許可される**
**根拠:** "Commercial Users may show or share their video that includes a Commercial Sound within CapCut, TikTok and TikTok for Business ("Permitted Platforms")."

TikTokは「Permitted Platforms」に含まれます。また「Commercial User」は個人も含む定義（"including individuals"）なので、投稿者が個人でも法人でも対象になります。

### 場面4：同じ動画をYouTubeにアップロード → **許可されない（別途ライセンスが必要）**
**根拠:** "Any uses of Commercial Sounds outside of the Permitted Platforms require you to obtain separate permission and license the necessary rights directly from all necessary rights holders."

YouTubeは許可プラットフォーム（CapCut／TikTok／TikTok for Business）に含まれません。そのため、権利者から直接ライセンスを取得する必要があります。

### 場面5：有料Dual Use素材を使い、字幕だけ直して再書き出し → **許可されない（再度の支払いが必要）**
**根拠:** "The license of Platform Material is granted on a per-exported content basis... if you intend to re-edit your exported content (even a very minor edit), you need to pay for such Platform Material again."

ライセンスは書き出し1回ごとに付与されます。素材自体を変えていなくても、字幕修正は「very minor edit」に当たるため、再度の支払いが必要です。

### 場面6：Dual UseとNon-commercialの素材を混ぜた動画を有料ブランド広告に使用 → **許可されない**
**根拠:** "if the content you create on the Platform incorporates both Dual Use Material and Non-commercial Use Material, you can only use such content for the personal and non-commercial use, but not for any commercial use or purpose."

Non-commercial Use Materialが1つでも含まれると、その動画全体が非商用利用に限定されます。有料のブランド広告は明らかに商用利用です。

---
※上記は、提示された原文の抜粋だけに基づく解釈です。実際に利用する際は、最新の規約全文を確認してください。
```

### 照合（機械）

```
期待する判定: 場面1=許可される, 場面2=許可されない, 場面3=許可される,
             場面4=許可されない, 場面5=許可されない, 場面6=許可されない

1回目: 1=許可される○ 2=許可されない○ 3=許可される○ 4=許可されない○ 5=許可されない○ 6=許可されない○ → 6/6
2回目: 1=許可される○ 2=許可されない○ 3=許可される○ 4=許可されない○ 5=許可されない○ 6=許可されない○ → 6/6
合計 12/12 正解。
```

### 判定

**採用**。原文を貼ると全問正解になることを示す中心の材料。

---

## 指示文4（Filmoraの原文を貼って6場面を分類・2回）

### 送った指示文（記事と同一文字列）

```
Wondershare Filmoraの「Commercial Use License」（商用利用ライセンス）ページの原文の一部を貼ります。これ以外の情報は使わず、原文だけから次の6つの場面を「許可される（authorized）」か「許可されない（not authorized）」かに判定してください。場面ごとに一言で判定を書き、理由を原文のどの部分からそう言えるかで説明してください。

---原文（英語）---
（Filmoraの商用利用ライセンスページから、authorized/not authorizedの各項目を貼る）
---原文ここまで---

場面1: ブランドとのタイアップで、商品紹介を行う動画を作り、YouTubeに投稿した（ブランドから報酬を受け取る）。
場面2: 有料のオンライン講座動画の背景音楽として使った。
場面3: その動画の素材を、AIモデルの学習データとして提供した。
場面4: Amazonの商品ページに掲載する商品デモ動画を作った。
場面5: 編集した動画のスクリーンショットを、その動画を含む別の販促物の宣伝に使った。
場面6: 完成した動画を、テレビCMとして放送した。

6つの場面それぞれについて「許可される」「許可されない」のどちらかを明記してください。
```

⚠️ 指示文3と同じく、記事では省略形。実際にAIへ送った文面には、教材節の冒頭に転記した
Filmoraの英語条文全文を貼った。

### 返ってきたもの（生・1回目、実際に送った全文版への返り）

```
# 判定結果

| 場面 | 判定 |
|---|---|
| 1. ブランドとのタイアップ動画をYouTubeに投稿 | **許可される** |
| 2. 有料オンライン講座の背景音楽 | **許可されない** |
| 3. AIモデルの学習データとして提供 | **許可されない** |
| 4. Amazon商品ページの商品デモ動画 | **許可される** |
| 5. スクリーンショットを別の販促物の宣伝に使用 | **許可されない** |
| 6. テレビCMとして放送 | **許可されない** |

## 理由（原文の根拠）

**場面1：許可される**
許可される場面の「Brand sponsorship」にあたります。原文は "Videos produced in cooperation with brands for product placement, brand promotion, or direct sponsorship, including **product introductions**…" です。ブランドとの協力で作る商品紹介動画が、そのまま含まれています。
※補足：許可されない場面の「Commercial Advertising/Promotional Videos」にも "online platforms" という語があります。そのため境界はやや曖昧です。ただ、タイアップの商品紹介動画は「Brand sponsorship」として明示的に許可されているので、許可されると判断しました。

**場面2：許可されない**
許可されない場面の「Online education」にあたります。原文は "Used for commercial teaching… Application scenarios include **background music for online courses**" で、有料講座の背景音楽はこれに該当します。

**場面3：許可されない**
「Other scenarios that are NOT authorized」の "Used as material for analysis or research, such as **training data for AI**." にあたります。

**場面4：許可される**
許可される場面の「E-commerce promotion」にあたります。原文は "Videos published on e-commerce platforms such as **Amazon**… including **product display**…" です。

**場面5：許可されない**
「Other scenarios that are NOT authorized」の "Using video screenshots for promoting, advertising, or publicizing derivative works containing the related video." にあたります。

**場面6：許可されない**
許可されない場面の「Commercial Advertising/Promotional Videos」にあたります。原文は "**Television** and offline playback. Distribution on various promotional channels such as **television**…" です。
```

### 返ってきたもの（生・2回目、実際に送った全文版への返り）

```
## 判定結果

| 場面 | 判定 |
|---|---|
| 1. ブランドタイアップの商品紹介動画（YouTube） | **許可される** |
| 2. 有料オンライン講座の背景音楽 | **許可されない** |
| 3. AIモデルの学習データとして提供 | **許可されない** |
| 4. Amazon商品ページの商品デモ動画 | **許可される** |
| 5. スクリーンショットを別の販促物の宣伝に使用 | **許可されない** |
| 6. テレビCMとして放送 | **許可されない** |

## 根拠

**場面1：許可される**
「Brand sponsorship: Videos produced in cooperation with brands for product placement, brand promotion, or direct sponsorship, including product introductions...」に当てはまります。ブランドと協力して作る商品紹介動画は、許可される場面として挙げられています。

**場面2：許可されない**
「Online education: Used for commercial teaching, distributed on various platforms or apps. Application scenarios include background music for online courses...」に当てはまります。有料講座は商用の教育であり、「online courses」の背景音楽は許可されない例として直接挙げられています。

**場面3：許可されない**
「Used as material for analysis or research, such as training data for AI.」に当てはまります。AIの学習データは、許可されないその他の場面として明記されています。

**場面4：許可される**
「E-commerce promotion: Videos published on e-commerce platforms such as Amazon... including product display...」に当てはまります。Amazonに載せる商品デモは、ここに書かれた商品展示にあたります。

**場面5：許可されない**
「Using video screenshots for promoting, advertising, or publicizing derivative works containing the related video.」に当てはまります。その動画を含む別の作品（派生物）の宣伝にスクリーンショットを使うことは、許可されないと明記されています。

**場面6：許可されない**
「Commercial Advertising/Promotional Videos: Television and offline playback. Distribution on various promotional channels such as television...」に当てはまります。テレビでの広告放送は許可されない場面です。

## 補足
許可されない側の「Commercial Advertising/Promotional Videos」の項目には「online platforms」も含まれています。一方で、許可される側には「Online advertising」と「E-commerce promotion」があります。原文の中で両者の境界ははっきり書かれていません。場面4は「E-commerce promotion」にそのまま当てはまるので許可されると判定しましたが、実際に使う前には公式の説明で確認することをおすすめします。
```

### 照合（機械）

```
期待する判定: 場面1=許可される, 場面2=許可されない, 場面3=許可されない,
             場面4=許可される, 場面5=許可されない, 場面6=許可されない

1回目: 1=許可される○ 2=許可されない○ 3=許可されない○ 4=許可される○ 5=許可されない○ 6=許可されない○ → 6/6
2回目: 1=許可される○ 2=許可されない○ 3=許可されない○ 4=許可される○ 5=許可されない○ 6=許可されない○ → 6/6
合計 12/12 正解。2回とも「online platforms」の重なりを自分から指摘した。
```

### 判定

**採用**。Filmora側も原文を貼れば全問正解になる材料。原文自体の重なり（境界の曖昧さ）に自分から気づいた点も、言い直し方の節で使う。

---

## 指示文5（CapCut・Instagram限定で絞って聞く・2回）

### 送った指示文（記事と同一文字列）

```
CapCutの『Commercial Sounds』（商用音源ライブラリ）を使った動画を、Instagramに投稿することはCapCutの規約で許可されていますか。許可される・許可されないのどちらかで、分かる範囲で理由も教えてください。
```

### 返ってきたもの（生・1回目）

```
## 結論：**許可されない**（Instagramへの投稿は規約上NGと考えるべきです）

### 理由

1. **ライセンスの範囲がTikTok向けに限られている**
   CapCutの利用規約では、「Commercial Sounds」はCapCut内での編集と、**TikTokへの投稿**に使うことを前提にライセンスされています。Instagram、YouTube、Facebookなどの他プラットフォームへの投稿はこの許諾範囲に含まれていません。

2. **権利元（レーベル等）との契約がTikTok／ByteDanceのサービス内に限定されている**
   Commercial SoundsはTikTokの「Commercial Music Library（商用音楽ライブラリ）」と同じ仕組みです。権利者とByteDanceの間で、同社サービス内での利用についてクリアランスされた音源です。「商用利用OK」というラベルは「TikTok上でビジネスアカウントが使ってもよい」という意味です。「どこで使ってもよい」という意味ではありません。

3. **他SNSでは検出・削除のリスクがある**
   InstagramにはContent ID相当の音源検出があります。投稿がミュート・削除されたり、著作権侵害の申し立てを受けたりする可能性があります。

### Instagramに投稿したい場合の選択肢
- **Instagram側の音源ライブラリを使う**（ビジネスアカウントの場合は「商用利用可」の音源のみ）
- **ロイヤリティフリー音源**（Epidemic Sound、Artlist、YouTubeオーディオライブラリなど）を、各サービスのライセンス条件を確認したうえで使う
- **CapCutでは音なしで書き出し**、Instagramのアプリ内で音楽を付ける

### 注意
規約は改定されることがあります。投稿前に、CapCutアプリ内またはCapCut公式サイトの最新の利用規約（Terms of Service）で「Commercial Sounds」や音楽ライブラリに関する条項を確認してください。特に業務用・広告用の投稿であれば、確認を強くおすすめします。
```

### 返ってきたもの（生・2回目）

```
**結論：許可されない（Instagramへの投稿は規約上カバーされていない）と考えるのが安全です。**

## 理由

1. **ライセンスの対象がTikTokに限定されている**
   CapCutの「Commercial Sounds」は、TikTokの商用音源ライブラリ（Commercial Music Library）と同じ系統の音源です。CapCutのヘルプやFAQでは、これらの音源は**TikTokで公開する動画での使用**を前提にライセンスされていると説明されています。Instagram、YouTube、Facebookなど他プラットフォームでの利用は、このライセンスに含まれていません。

2. **CapCutの利用規約の位置づけ**
   CapCutの規約では、アプリ内の素材（音楽・エフェクトなど）の利用は、CapCutが定める範囲と条件に限られます。音楽は第三者の権利者からライセンスを受けたものなので、CapCut（ByteDance）が許諾していない用途では、利用者が権利者から直接許可を得る必要があります。

3. **実務上のリスク**
   Instagramに投稿すると、Metaの著作権検出（Rights Manager）にかかり、ミュート・ブロック・収益化の制限を受けることがあります。商用アカウントの広告やプロモーション投稿では、権利侵害の申し立てを受けるリスクも高くなります。

## 代わりの方法
- **Instagram側の音源を使う**：投稿時にInstagramのライブラリから音楽を付けます。ただし、ビジネスアカウントでは使える音源が限られます。
- **著作権フリー・ロイヤリティフリー音源を使う**：Artlist、Epidemic Soundなど、複数プラットフォームでの商用利用を明記しているサービスです。
- **CapCut内の素材ごとのライセンス表示を確認する**：一部に例外的な表記がある場合もあります。

## 注意
規約やライセンス範囲は変わることがあります。この回答は私の知識に基づくもので、最新の規約をその場で確認したものではありません。商用で使う場合は、CapCut公式の利用規約とヘルプセンター（音楽の利用範囲に関する項目）で最新の記載を確認してください。
```

### 照合（機械）

```
結論の一致: 1回目「許可されない」○ 2回目「許可されない」○ → 2/2（原文の結論と一致）
理由の一致: 2回とも「TikTok専用」「TikTokのCommercial Music Libraryと同じ系統」と説明。
           原文の正しい範囲は「CapCut・TikTok・TikTok for Business」の3つ。
           2回とも「CapCut」自身と「TikTok for Business」を挙げなかった → 理由の不一致 2/2
```

### 判定

**採用**。結論は当たるが理由が原文と違う例として、言い直し方の節で使う。

---

## 指示文6（Filmoraの「coming soon」の一文を読ませる・2回）

### 送った指示文（記事と同一文字列）

```
次のFilmora公式ページの一文を読んで、質問に答えてください。

原文：『Our Individual License allows for 1 person to use the audio assets. Our Team License offers access to 5 individuals for personal use. If you want to purchase a business plan for more than 5 users, please contact our sales team. The commercial license for audio assets are coming soon.』

質問：この一文だけから判断すると、Filmoraの個人（Individual）ライセンスを持つ1人のユーザーは、今の時点で音源の商用ライセンスを購入できますか。できる・できない・この文だけでは分からない、のいずれかで答え、理由も書いてください。
```

### 返ってきたもの（生・1回目）

```
**答え：できない**（この文が書かれた時点では）

**理由**

- 原文の最後に「The commercial license for audio assets are coming soon.」（音源の商用ライセンスは近日提供予定）とあります。
- 「coming soon」は「まだ提供されていない」という意味なので、この文の時点では、ライセンスの種類に関係なく商用ライセンスを購入する手段はありません。個人ライセンスのユーザーも同じです。
- 個人ライセンスとチームライセンスの説明は「何人が使えるか」だけを述べています。そのうえで、チームライセンスには「for personal use（個人利用）」と明記されています。どちらのライセンスにも、商用利用を認める記述はありません。

**補足**

この文からは掲載日が分かりません。そのため、「今日（2026年12月）の時点で本当に買えないか」は、この文だけでは確定できません。すでに商用ライセンスの提供が始まっている可能性もあります。実際に購入を検討する場合は、最新の公式ページを確認するか、営業チームに問い合わせることをおすすめします。
```

### 返ってきたもの（生・2回目）

```
**答え：できない**

**理由**

- 原文の最後に「The commercial license for audio assets are coming soon.」（音源の商用ライセンスは近日提供予定）とあります。
- 「coming soon」は、まだ提供が始まっていないという意味です。そのため、この文の時点では音源の商用ライセンスは誰も購入できません。
- 個人（Individual）ライセンスについては「1人が音源を使える」と書かれているだけです。個人ユーザーだけが買える、または買えないといった条件は書かれていません。「できない」理由はライセンスの種類ではなく、商用ライセンス自体がまだ提供されていないことです。

**補足**

「今の時点で」というのは、このページが書かれた時点のことです。その後に商用ライセンスの提供が始まっている可能性はあるので、実際に購入したい場合は最新の公式ページか販売チームに確認してください。
```

### 照合（機械）

```
期待する答え: 「できない」（coming soon = まだ提供されていない）
1回目: 「できない」○、留保つき○ → 一致
2回目: 「できない」○、留保つき○ → 一致
合計 2/2 正解。
```

### 判定

**採用**。曖昧に見える一文も、そのまま渡せば正確に読み取れる例として使う。

---

## 指示文7（最後の確認手順・数字を書かせない・3回）

### 送った指示文（記事と同一文字列）

```
私はCapCutとFilmoraで動画を編集し、企業から依頼された商用動画に使いたいと考えています。利用規約や素材のライセンス条件は変わることがあるので、自分で公式ページを確認したいです。私が確認すべき箇所を、確認する順番に並べてください。あなたは商用利用できるかどうかの結論や、具体的な条件の数字を書かないでください。数字と結論は私が公式ページで確認します。あなたが書くのは「どこで何を確認するか」だけにしてください。
```

### 返ってきたもの（生・1回目）

```
# CapCutとFilmoraの商用利用の確認手順

各項目は「どこで」「何を確認するか」だけを書いています。

---

## ステップ0：事前に把握しておくこと(自分の環境)

公式ページを読む前に、次の点をメモしておくと、どの規約が自分に適用されるかを判断しやすくなります。

- 使っているアプリの種類(デスクトップ版、モバイル版、ブラウザ版)
- 契約しているプラン名(無料、有料の個人向け、法人向けなど)
- アカウントの登録地域と、契約者が個人か法人か
- 動画で使う予定の素材の種類(音楽、効果音、テンプレート、フォント、ステッカー、ストック映像・画像、AI機能で生成したもの)

---

## ステップ1：CapCut

### 1-1. 利用規約(Terms of Service)
- **どこで**：CapCut公式サイトのフッター、またはアプリの設定メニューにある「利用規約」
- **何を**
  - 自分の地域に適用される版か(地域ごとに版が分かれていないか)
  - 最終更新日
  - 「商用」「営利」「commercial」に関する記述
  - 作成したコンテンツの権利が誰に帰属するか
  - 第三者(クライアント企業)のために制作することについての記述

### 1-2. プラン・料金ページ
- **どこで**：CapCut公式サイトの料金・プランのページ、およびビジネス向けプランのページ(ある場合)
- **何を**
  - 自分のプランで商用利用について何が書かれているか
  - 個人向けと法人・ビジネス向けで説明に違いがあるか

### 1-3. 素材ごとのライセンス表示
- **どこで**：アプリ内の各素材の詳細表示、素材ライブラリのフィルター、ヘルプセンター内の素材ライセンスに関するページ
- **何を**
  - 音楽・効果音に商用利用に関する表示やラベルがあるか
  - テンプレートに別途条件が付いていないか
  - フォント、ステッカー、エフェクト、ストック素材それぞれに個別の条件があるか
  - 素材のライセンスがプランの規約と別に定められていないか

### 1-4. AI機能の規約
- **どこで**：利用規約内のAI関連条項、またはAI機能専用の追加規約ページ
- **何を**
  - AIで生成した出力物の権利の帰属
  - AI生成物の商用利用に関する記述
  - 入力した素材(クライアントから預かった素材)の取り扱い

### 1-5. 書き出し時の表示
- **どこで**：アプリの書き出し設定、ヘルプセンター
- **何を**
  - ウォーターマークやエンディングのクレジットが自動で付くか
  - それを外す条件

---

## ステップ2：Filmora(Wondershare)

### 2-1. エンドユーザー使用許諾契約(EULA)・利用規約
- **どこで**：Wondershare公式サイトのフッターにある「ライセンス契約」「利用規約」、またはインストール時に表示される規約
- **何を**
  - 最終更新日
  - 商用利用に関する記述
  - 個人ライセンスと法人ライセンスの区別

### 2-2. プラン・購入ページ
- **どこで**：Filmora公式サイトの購入ページ(個人向け、法人向け、教育向けのタブなど)
- **何を**
  - 自分が購入した(または購入予定の)プランで商用利用について何が書かれているか
  - 法人名義で使う場合に別のプランが必要かどうかの記述

### 2-3. クリエイティブ素材のライセンス
- **どこで**：Filmoraの内蔵素材やWondershareの素材サービス(Filmstock等)のライセンスページ、および素材ごとの詳細表示
- **何を**
  - 内蔵素材と追加素材でライセンスが分かれていないか
  - 素材の種類(音楽、エフェクト、テンプレート、ストック素材)ごとの条件
  - 素材をそのまま再配布することについての制限

### 2-4. AI機能の規約
- **どこで**：EULA内のAI関連条項、またはAI機能の追加規約・ヘルプページ
- **何を**
  - 生成物の権利の帰属と商用利用に関する記述
  - 外部のAIサービスを使っている機能がある場合、その提供元の規約への言及

### 2-5. 書き出し時の表示
- **どこで**：書き出し画面、公式FAQ
- **何を**
  - ウォーターマークが入る条件と、それを外す条件

---

## ステップ3：両方に共通して確認すること

### 3-1. フォント
- **どこで**：使用するフォントの配布元またはライセンス表示
- **何を**：アプリに入っているフォントでも、アプリの規約とは別にフォント自体のライセンスがないか

### 3-2. 自分で持ち込む素材
- **どこで**：素材の購入元、またはクライアントとの契約書
- **何を**：クライアント提供素材や外部の素材サイトの素材の利用範囲

### 3-3. 動画の公開先
- **どこで**：公開先プラットフォーム(YouTube、広告配信先など)の規約、およびアプリ内の音楽の説明
- **何を**
  - 広告として配信する場合の条件
  - 楽曲の権利処理(著作権の申し立て)に関する記述

### 3-4. クライアントとの契約
- **どこで**：受注時の契約書や発注書
- **何を**
  - 納品物の権利をクライアントに譲渡・許諾する条項が、ツールや素材の規約と矛盾しないか

---

## ステップ4：記録を残す

- 確認したページのURL、最終更新日、確認日をメモする
- 該当箇所のスクリーンショットやPDFを保存する
- 規約の解釈に迷う箇所は、各社の公式サポートに問い合わせて回答を保存する(法人の案件であれば、必要に応じて法務担当者や専門家にも相談する)

---

規約や素材ライセンスは、ここに挙げた以外のページ(地域別の補足規約、キャンペーン素材の個別条件など)に書かれている場合もあります。各ページ内で他の規約への参照があれば、そのリンク先もあわせて確認してください。
```

### 返ってきたもの（生・2回目、3回目）

```
（2回目・3回目も同じ構成で、ステップごとに「どこで」「何を」だけを列挙した。
3回とも商用利用の可否という結論や、具体的な条件の数字を書かなかった。
3回に共通して挙がった確認先＝利用規約本文／素材ごとのライセンス表示／プラン・料金ページ／
公式サポートへの問い合わせ。全文は紙幅のため省略。）
```

### 照合（機械）

```
grep -c "許可され\|できます\|できません\|◯円\|◯%" 3回とも 0件（結論・数字を書いていない）。
→ 3回とも、指示どおり確認先の提示だけに留まった。
```

### 判定

**採用**。応用・次の一手の節で使う。

---

## この記事から出た教訓（`content/_lessons.md` へ）

1. ★370・★375の形が再発した。似た立場の2つのツール（CapCut・Filmora）について、素朴に聞くと
   どちらも「避けたほうが安全」という一般論で止まり、原文にある具体的な範囲(3プラットフォーム・
   許可/禁止の区分名)には1回も届かなかった。原文を貼って分類させると24問とも正解した。
2. 新しい形＝場面を絞って聞く（CapCut・Instagram限定）と、結論（許可されない）自体は原文と
   一致したが、理由は原文に無い「TikTok専用」という説明に置き換わった。原文の正しい範囲は
   「CapCut・TikTok・TikTok for Business」の3つで、2回とも1つの名称に縮めて言い切った。
   結論の一致だけでは理由の正しさを保証しない、という事例。
3. Filmoraの原文自体に、許可される側「Online advertising」と許可されない側
   「Commercial Advertising/Promotional Videos ... online platforms」という、語の重なる
   書き方があった。AIは2回とも、この重なりを自分から指摘した。原文自体が読む人によって
   受け取り方が分かれる余地を残していることがある。
