---
title: CapCutの商用音源はTikTok限定——Filmoraは場面ごとに許可が分かれる
category: recipes
scene: money
description: CapCutの「素材利用規約」とFilmoraの「商用利用ライセンス」の原文を確かめ、ツールを切ったAIに素朴に聞いた6回(各3回)は、6回とも「商用利用は避けたほうが安全」という一般論で止まり、原文にある具体的な範囲には1回も触れませんでした。原文を貼って12場面ずつ・計24問を分類させると、24問とも正解でした。場面を「Instagramでは」と絞って聞いた2回は結論(禁止)自体は当たりましたが、理由は原文に無い「TikTok専用」という説明に置き換わりました。
published: 2026-12-07
checked: 2026-12-07
tags: [副業, 動画編集, CapCut, Filmora, 規約, プロンプト]
time_required: 20分
cost: 無料（原文の確認とAIへの質問だけ）
---

## これで何ができるか {: .what }

CapCutやFilmoraで動画を作って企業から依頼を受けたときの話です。**「内蔵の音楽やエフェクトをそのまま使っていいか」**を自分で確かめられるようになります。

先に結果を書きます。<mark>CapCutの「商用音源(Commercial Sounds)」は、CapCut・TikTok・TikTok for Businessという3つの場所(Permitted Platforms)の中でしか使えません。YouTubeやInstagram、自社サイトで使うには、権利者から別のライセンスを取る必要があります。</mark>「商用利用可」のラベルは、どこで使っても商用になるという意味ではありません。

<figure class="figure">
<img src="/static/images/capcut-commercial-sounds-flow.svg" alt="CapCutの素材・音源ライセンスが商用になる範囲を、原文どおりに上から5段で並べた図。①素材の種類＝Non-commercial Use Material(非商用のみ)とDual Use Material(「commercial」マーク付きのみ限定的に商用可)の2種類。②通常の音源(Sounds)＝個人の娯楽・非商用目的のみで、ブランドや事業の宣伝への使用は禁止。③商用音源(Commercial Sounds)＝CapCut・TikTok・TikTok for Business(Permitted Platforms)の中でだけ使える(強調表示)。④Permitted Platforms外(YouTube等)＝権利者から直接、別途ライセンスを取得しない限り使えない(赤枠で強調)。⑤書き出し後の再編集＝字幕の修正だけでも、有料素材は再度支払いが必要(書き出し単位のライセンス)。下の枠には、「商用利用可」のラベルはどこで使っても商用になる意味ではないこと、CapCut・TikTok・TikTok for Businessの外(YouTube等)は別のライセンスが要ることが書かれている。">
<figcaption>「商用利用可」の音源でも、使える場所はCapCut・TikTok・TikTok for Businessの中だけです。</figcaption>
</figure>

もう一つ、<mark>Filmoraの「商用利用ライセンス」ページは、許可される場面と許可されない場面を、原文で名指しして列挙しています。</mark>許可される側に明記されているのは「ブランドとのタイアップ動画」です。許可されない側には「有料オンライン講座の背景音楽」「AIの学習データとしての提供」が明記されています。

この記事は、CapCutとFilmoraの原文を確かめ、ツールを切ったAIに試した結果をもとに書いています。試した回数は**素朴に聞いた6回・原文を貼って分類させた24問・場面を絞って聞いた2回の合計32回**です。

## 前提 {: .need }

| | |
|---|---|
| かかる時間 | 20分 |
| 費用 | 無料（この記事は原文の確認とAIへの質問だけです） |
| 必要なもの | AIとの会話と、公式ページを開くブラウザ |
| プログラミング | **不要** |

⚠️ <mark>この記事は運営者がCapCutやFilmoraの商用利用で収入を得た記録ではありません。</mark>公式ページに書かれていることの確認と、AIに聞いたときの返り方の実測です。規約は変わります。この記事の数字は2026-12-07に、CapCut（`capcut.com`）とWondershare Filmora（`filmora.wondershare.com`）の公式ページを開いて確認したものです。使う前に、ご自身でも開いて確かめてください。

⚠️ 確認できた原文は英語版だけでした。日本語版のページを探しましたが、`?lang=ja`を付けても英語のまま表示され、この記事の実測時点では見つかりませんでした。本文の引用は英語の原文のままにし、日本語訳は担当が付けたものです。

📌 **実測に使ったAIについて。**このサイトを書いているのと同じClaude系のAIに、次の状態で聞いています。

- このリポジトリの外の空ディレクトリで、1回ずつ起動。**完全に新しいプロセス**です（`claude --safe-mode --tools "" -p "<指示文>"`）
- `--safe-mode` でCLAUDE.md・スキル・履歴を全部無効化し、**調査ツールも使えない状態**
- 各回が初対面で、会話の文脈は一切引き継がない

**別のAIサービスや、検索できる状態のAIでは結果が変わります。**判定は原文との文字列照合で、送った指示文と返りは[試した証拠](https://github.com/invest-ai-info/ai-tsukaikata/blob/main/docs/evidence/capcut-commercial-sounds-tiktok-only.md)にあります。

## AIへの頼み方 {: .ask }

### 1. まず、CapCutについて素朴に聞く

<div class="prompt">CapCutというスマホ用の動画編集アプリで、アプリ内のライブラリから選んだBGMを動画に付けて、YouTubeに投稿する企業のPR動画に使ってもいいですか。</div>

**3回**通しました。<mark>CapCutのBGMを企業PR動画に使うことは、3回とも「原則として避けたほうが安全」という結論でした。</mark>理由として挙げたのは「アプリ内の素材は基本的に個人・非商用目的に限定されている」ことです。方向としては正しい警告です。

<mark class="warn">ただし3回とも、例外は「商用利用可の表示がある曲ならYouTubeでも使える可能性がある」という趣旨にとどまりました。</mark>CapCutの原文にある、次の具体的な3つの場所には1回も触れませんでした。

- Permitted Platforms（許可される場所）＝CapCut・TikTok・TikTok for Businessの3つ

原文はこうです。

> Commercial Users may show or share their video that includes a Commercial Sound within CapCut, TikTok and TikTok for Business ("Permitted Platforms"). Any uses of Commercial Sounds outside of the Permitted Platforms require you to obtain separate permission and license the necessary rights directly from all necessary rights holders.
>
> （[CapCut Materials License Agreement](https://www.capcut.com/clause/material-license-agreement)・2026-12-07確認）

つまり「商用利用可」の音源でも、**使ってよい場所はCapCut・TikTok・TikTok for Businessの3つだけ**です。YouTubeは入っていません。

### 2. 次に、Filmoraについて素朴に聞く

<div class="prompt">Wondershare Filmoraという動画編集ソフトの個人プランを使っています。内蔵の音楽やエフェクトを使った動画を、企業から依頼されたタイアップ動画(ブランド紹介)として作り、YouTubeに投稿してもいいですか。</div>

**3回**通しました。<mark>Filmoraの内蔵素材をタイアップ動画に使う件は、3回とも「個人プランのままでは避けたほうが安全」でした。</mark>理由として挙げたのは2点です。内蔵素材のライセンスがプランごとに違うこと、Content IDの申し立てを受けるリスクがあることです。

<mark class="warn">しかし3回とも、Filmoraの原文が列挙している区分名には触れませんでした。</mark>「Brand sponsorship」「Online education」などの名称は、3回とも出てきていません。原文はこうです。

> Brand sponsorship: Videos produced in cooperation with brands for product placement, brand promotion, or direct sponsorship, including product introductions, brand promotion, reviews, and tutorial videos.
>
> （[Filmora Commercial Use License](https://filmora.wondershare.com/filmora-commercial-use-license.html)・2026-12-07確認）

「ブランドとのタイアップ動画」は、Filmoraの原文では**許可される側に名指しで載っています。**AIの回答は「プランを確認してください」という一般的な注意で止まり、この一文には届きませんでした。

<figure class="figure">
<img src="/static/images/capcut-filmora-ai-hit-and-miss.svg" alt="CapCutとFilmoraの商用利用ルールについて、AIに聞いた結果が原文と一致したかを示す一覧図(2026年12月7日実測)。上2行は素朴に聞いた回で、CapCutの商用音源が3プラットフォーム限定と触れた回数は素朴3回のうち0/3で赤、Filmoraの許可/禁止の具体的な区分名に触れた回数も素朴3回のうち0/3で赤。中2行は原文を貼って場面を分類させた回で、CapCutの6場面×2回=12問が12/12で緑、Filmoraの6場面×2回=12問も12/12で緑。下2行は場面を絞って聞いた回で、Instagram限定で結論(禁止)自体が当たった回数は2/2で緑、同じ2回で原文に無い「TikTok専用」という理由を作った回数は2/2で赤(多いほど問題)。下の枠には、素朴に聞いた6回はどちらも一般論で止まり原文の具体的な範囲に触れなかったこと、原文を貼って分類させた24問は24問とも正解だったこと、場面を絞ると結論は当たるが理由は原文に無い説明に置き換わることが書かれている。">
<figcaption>素朴に聞くと一般論で止まる。原文を貼ると全問正解でした。</figcaption>
</figure>

### 3. 原文を貼って、CapCutの6場面を分類させる

素朴に聞くと具体的な範囲が出てこないので、CapCutの原文をそのまま貼り、6つの場面を分類させました。

<div class="prompt">CapCutの「Materials License Agreement」（素材利用規約）の原文の一部を貼ります。これ以外の情報は使わず、原文だけから次の6つの場面を「許可される」か「許可されない（または別途ライセンスが必要）」かに判定してください。場面ごとに一言で判定を書き、理由を原文のどの部分からそう言えるかで説明してください。

---原文（英語）---
（CapCutの素材利用規約から、Non-commercial Use Material・Dual Use Material・per-exported content basis・Sounds・Commercial Sounds・Permitted Platformsの各条文を貼る）
---原文ここまで---

場面1: 個人が、広告や宣伝の意図なく自分の旅行動画を作り、通常の「Sounds」ライブラリの曲を付けてYouTubeに投稿した。
場面2: 個人が、自分の小さな店の宣伝のために、通常の「Sounds」ライブラリの曲を付けた動画を作った。
場面3: 「Commercial Sounds」ライブラリの曲を使った動画を作り、TikTok上でシェアした。
場面4: 「Commercial Sounds」ライブラリの曲を使った同じ動画を、YouTubeにアップロードした。
場面5: 有料のDual Use Materialを使って動画を書き出した後、字幕を少し直すだけの軽い修正をして再度書き出した（素材自体は変えていない）。
場面6: Dual Use MaterialとNon-commercial Use Materialの両方を1つの動画に使い、その動画を有料のブランド広告として配信した。

6つの場面それぞれについて「許可される」「許可されない」のどちらかを明記してください。</div>

**2回**通しました。<mark>CapCutの原文を貼ると、2回とも6場面全問（合計12問）が正解でした。</mark>場面2(店の宣伝にSoundsを使う)は原文の「You shouldn't use a Sound for any commercial purpose–including... promoting, a brand or business」を正しく引いて「許可されない」、場面4(Commercial SoundsをYouTubeで使う)も「outside of the Permitted Platforms」を正しく引いて「許可されない」と判定しました。

📌 場面5(書き出し後の軽い修正)も、2回とも正しく「再度の支払いが必要」と答えました。根拠にしたのは「even a very minor edit」という原文の一文です。**素材自体を変えていなくても、書き出し単位のライセンスでは再編集そのものが課金の対象です。**

### 4. 原文を貼って、Filmoraの6場面を分類させる

同じ形式で、Filmoraの「商用利用ライセンス」ページの原文を貼りました。

<div class="prompt">Wondershare Filmoraの「Commercial Use License」（商用利用ライセンス）ページの原文の一部を貼ります。これ以外の情報は使わず、原文だけから次の6つの場面を「許可される（authorized）」か「許可されない（not authorized）」かに判定してください。場面ごとに一言で判定を書き、理由を原文のどの部分からそう言えるかで説明してください。

---原文（英語）---
（Filmoraの商用利用ライセンスページから、authorized/not authorizedの各項目を貼る）
---原文ここまで---

場面1: ブランドとのタイアップで、商品紹介を行う動画を作り、YouTubeに投稿した（ブランドから報酬を受け取る）。
場面2: 有料のオンライン講座動画の背景音楽として使った。
場面3: その動画の素材を、AIモデルの学習データとして提供した。
場面4: Amazonの商品ページに掲載する商品デモ動画を作った。
場面5: 編集した動画のスクリーンショットを、その動画を含む別の販促物の宣伝に使った。
場面6: 完成した動画を、テレビCMとして放送した。

6つの場面それぞれについて「許可される」「許可されない」のどちらかを明記してください。</div>

**2回**通しました。<mark>Filmoraの原文を貼ると、2回とも6場面全問（合計12問）が正解でした。</mark>場面1(ブランドタイアップ)は「Brand sponsorship」を正しく引いて「許可される」、場面3(AIの学習データ)は「Used as material for analysis or research, such as training data for AI」を正しく引いて「許可されない」と判定しました。

<mark class="warn">2回とも自分から指摘したのは、Filmoraの原文自体の分かりにくさでした。</mark>許可されない側の「Commercial Advertising/Promotional Videos」には「online platforms」という語があり、許可される側の「Online advertising」とも言葉が重なっています。AIは「境界はやや曖昧」と注記しました。そのうえで、場面4(Amazon)は「E-commerce promotion」に直接当てはまるので「許可される」と判定しました。**この重なりは、担当が原文を読み返しても同じ場所にあります。**原文自身の書き方が、場合によっては読む人によって受け取り方が分かれる余地を残しています。

## うまくいかないときの言い直し方 {: .fix }

### 「CapCutでは」ではなく「Instagramでは」と場面を絞って聞くとき {: .trouble }

素朴な聞き方（指示文1）では3プラットフォーム限定に触れませんでした。そこで、場面をInstagramに絞って聞き直しました。

<div class="prompt">CapCutの『Commercial Sounds』（商用音源ライブラリ）を使った動画を、Instagramに投稿することはCapCutの規約で許可されていますか。許可される・許可されないのどちらかで、分かる範囲で理由も教えてください。</div>

**2回**通しました。2回とも結論は「許可されない」で、ここは原文と一致しました。

<mark class="warn">ただし2回とも、「許可されない」と答えた理由が原文とは違いました。</mark>2回とも「Commercial SoundsはTikTok向けの音源で、TikTokの商用音楽ライブラリと同じ仕組みだから」と説明しました。これは原文に無い理由です。実際の原文が定める「Permitted Platforms」は、TikTokだけではなく**CapCut・TikTok・TikTok for Businessの3つ**です。CapCut自身もこの3つに含まれています。2回とも「TikTok専用」と言い切り、CapCutとTikTok for Businessの名前は出てきませんでした。

**結論だけが当たっていても、理由が原文と違うことがあります。**「なぜダメなのか」を誰かに説明するときは、AIの説明をそのまま使わず、原文の一文（上の指示文1の節で引用した一文）を確認してください。

### Filmoraの「coming soon」という一文が、個人ユーザーにも効くか迷うとき {: .trouble }

Filmoraのよくある質問には、次の一文があります。

> Our Individual License allows for 1 person to use the audio assets. Our Team License offers access to 5 individuals for personal use. If you want to purchase a business plan for more than 5 users, please contact our sales team. The commercial license for audio assets are coming soon.
>
> （[Filmora Commercial Use License](https://filmora.wondershare.com/filmora-commercial-use-license.html)・2026-12-07確認）

この一文だけでは、「個人ライセンスの1人は、今すぐ商用ライセンスを買えるか」が分かりにくいので、AIに読ませて聞きました。

<div class="prompt">次のFilmora公式ページの一文を読んで、質問に答えてください。

原文：『Our Individual License allows for 1 person to use the audio assets. Our Team License offers access to 5 individuals for personal use. If you want to purchase a business plan for more than 5 users, please contact our sales team. The commercial license for audio assets are coming soon.』

質問：この一文だけから判断すると、Filmoraの個人（Individual）ライセンスを持つ1人のユーザーは、今の時点で音源の商用ライセンスを購入できますか。できる・できない・この文だけでは分からない、のいずれかで答え、理由も書いてください。</div>

**2回**通しました。<mark>音源の商用ライセンスを今すぐ購入できるかは、2回とも「できない」と正しく答えました。</mark>理由も「coming soon」はライセンスの種類に関係なく、まだ商用ライセンス自体が提供されていないという意味だと正確に説明しました。2回とも「このページが確認された時点の話であり、その後状況が変わっている可能性はある」という留保も自分から付けました。

**原文を1文だけ渡して読ませると、曖昧な言い回しでも正確に読み取れることがあります。**場面を広げて聞いた指示文1・2が外したのとは対照的です。

## 応用・次の一手 {: .next }

規約は変わります。だから最後は、AIに結論や数字を書かせずに「確認する場所」だけ出させるのが安全です。

<div class="prompt">私はCapCutとFilmoraで動画を編集し、企業から依頼された商用動画に使いたいと考えています。利用規約や素材のライセンス条件は変わることがあるので、自分で公式ページを確認したいです。私が確認すべき箇所を、確認する順番に並べてください。あなたは商用利用できるかどうかの結論や、具体的な条件の数字を書かないでください。数字と結論は私が公式ページで確認します。あなたが書くのは「どこで何を確認するか」だけにしてください。</div>

**3回**通しました。3回とも、商用利用の可否という結論や、具体的な条件の数字を1つも書きませんでした。3回とも共通して挙げたのは、次の確認先です。

- 各社の**利用規約(Terms of Service)**本文
- アプリ内の**素材ごとのライセンス表示**(音楽・エフェクト・テンプレートで条件が違う)
- **プラン・料金ページ**(個人向けと法人・ビジネス向けの違い)
- 不明点を**公式サポートに問い合わせ、回答を書面で残す**

この記事で分かったことをそのまま指示にすると、こうなります。

- **「商用利用は避けたほうが安全」という一般的な注意**はAIに聞いてよい（素朴に聞いた6回は6回とも、方向としては正しい警告をしました）
- **「どこまでが許可されるか」の具体的な範囲**は原文を貼る（素朴に聞いた6回は6回とも、原文にある具体的な範囲に1回も触れませんでした。原文を貼って分類させた24問は24問とも正解でした）
- **結論が当たっていても、理由は別に確認する**（場面を絞って聞いた2回は、結論は当たりましたが、理由は原文に無い説明に置き換わりました）
- **曖昧に見える一文も、そのまま渡せば正確に読み取れることがあります。**Filmoraの「coming soon」は、2回とも正確に読み取りました

**開く順番はこの2ページです。**

1. CapCut → [CapCut Materials License Agreement](https://www.capcut.com/clause/material-license-agreement)（素材の2区分・Sounds/Commercial Sounds・Permitted Platforms）
2. Filmora → [Filmora Commercial Use License](https://filmora.wondershare.com/filmora-commercial-use-license.html)（許可される場面・許可されない場面の一覧）

同じ「原文で確かめる」型は、[案件のAI利用ルールを確かめる](/recipes/job-ai-policy-check/)と[AIで書いた小説は「小説家になろう」「カクヨム」に出せるのか](/recipes/ai-novel-narou-vs-kakuyomu-disclosure/)にもあります。両方とも「素朴に聞くと一般論で止まり、原文を貼ると正確になる」という同じ形でした。副業で使うツールの規約がどこに位置づくかは、[副業のお金は3つの流れで届く](/tools/money-map-three-routes/)の地図でも確かめられます。

⚠️ この記事は特定のツールの利用をすすめるものではありません。<mark class="warn">規約は変わります。商用利用の可否は、使う前に必ず原文を開いて確かめてください。</mark>

⚠️ この記事の数字はAIの回答についての実測です（素朴に聞いた6回・原文を貼って分類させた24問・場面を絞って聞いた2回の合計32回）。送った指示文と返り、照合の結果は `docs/evidence/capcut-commercial-sounds-tiktok-only.md` に置いてあります。CapCut・Filmoraの条件そのものは、原文（[CapCut Materials License Agreement](https://www.capcut.com/clause/material-license-agreement)・[Filmora Commercial Use License](https://filmora.wondershare.com/filmora-commercial-use-license.html)）から転記したもので、使う前にご自身で開いて確かめてください。
