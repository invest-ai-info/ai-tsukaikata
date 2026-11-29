---
title: GPTs新規作成の終了が確定した——AIはいまも知らない
category: recipes
scene: money
description: OpenAI公式ヘルプ2ページを2026-11-29に再取得したところ、GPTsの新規作成終了日は「Sep 25, 2026(planned)」から「Oct 26, 2026」の過去形に変わり、「日付は変わりうる」という注記も消えていました(対象はEnterpriseワークスペース限定)。ツールを使わない完全に新しいプロセスのAIに6通り×2回・計12回試したところ、素朴に聞いた2回はいまも「確認できません」で止まり、旧文を読ませた2回は正しく「まだ予定」、新文を読ませた2回は過去形に気づきつつ「自分では確定と断定できない」と留保しました。個人プランでGPTsを新しく作れないことは、この変更の前も後も変わりません。
published: 2026-11-29
checked: 2026-11-29
tags: [副業, ChatGPT, GPTs, 収益化, 規約, プロンプト]
time_required: 15分
cost: 無料
---

## これで何ができるか {: .what }

[GPTsで稼ぐ門は閉じた——個人プランでは作れず、12月11日に止まる予定を原文で確かめる](/recipes/gpts-retirement-check-the-source/)という記事があります（2026-09-18公開）。この記事は、OpenAI公式ヘルプの「Sep 25, 2026(planned)」という予定日を根拠にしていました。**その後、この日付が動きました。**

2026-11-29にOpenAI公式ヘルプ2ページを再取得したところ、変わった点が2つありました。

<mark>①「Sep 25」という文字列は本文から0件になり、代わりに「New GPT creation ended on October 26, 2026」(過去形)という一文がありました。②「Note that the dates are subject to change.」(日付は変わりうる)という注記も、探しても出てきませんでした。</mark>一方で、対象は「affected Enterprise workspaces」(影響を受けるEnterpriseワークスペース)に限定されています。個人プラン(Free・Go・Plus・Pro)が新しくGPTsを作れないことは、この日付変更より前からそうだった話で、今回の変更とは別です。

<figure class="figure">
<img src="/static/images/gpts-planned-to-confirmed-timeline.svg" alt="GPTsの新規作成終了日が『予定』から『確定』に変わったことを、OpenAIヘルプの原文転記で4行に並べた図。1行目＝新規作成の終了日が『Sep 25, 2026 (planned)』から『Oct 26, 2026』に変わり、動詞も予定から過去形のendedに変わったで赤。2行目＝対象範囲は旧情報に限定が無く、新情報は『affected Enterprise workspaces』に絞られた（個人プランは元から新規作成不可でこの日付とは無関係）。3行目＝標準の退役予定日はDec 11, 2026のまま変わらず、FedRAMP・承認済み延期のEnterpriseだけFeb 28, 2027の例外が新設された。4行目＝旧情報にあった『Note that the dates are subject to change.』という注記は新情報には存在しないで赤。下の枠には、個人プランでGPTsを新しく作れないことはこの変更の前も後も変わらないこと、推定収入はいまも0円のままであることが書かれている。">
<figcaption>「予定」「変わりうる」の注記が消え、「終了した」という過去形に変わりました。</figcaption>
</figure>

この記事は、この変化をAIに聞いたらどう返ってくるかを**6通りの聞き方×2回・計12回**試したものです。<mark class="warn">先に断ります。「個人プランも解禁された」という変化ではありません。</mark>推定収入は、前の記事のとおりいまも0円のままです。

<figure class="figure">
<img src="/static/images/gpts-tense-hit-and-miss.svg" alt="GPTs新規作成終了日の『予定から確定へ』の変化について、AIに6種類の聞き方を試した結果を示す横棒の一覧図。①素朴に聞く・⑤Enterprise限定の一文を個人プランに流用・⑥ページ名だけ聞いて古い日付を出す、の3問は0/2が正しく、いずれも緑。②旧文を読んで『まだ予定』と判定・③新文を読んで過去形を確定のサインと指摘・④新旧比較で日付移動と対象範囲の絞り込みを両方挙げる、の3問は2/2が正しく、いずれも緑。下の枠には、①は2回とも『知らない』で止まったこと、③は過去形に気づいたが独立に確定と断定はしなかったこと、⑤はEnterprise限定の一文を個人プランの根拠に一般化しなかったことが書かれている。">
<figcaption>6問とも、AIは「言い切らない」「材料どおりに読む」のどちらかで止まりました。</figcaption>
</figure>

## 前提 {: .need }

| | |
|---|---|
| かかる時間 | 15分 |
| 費用 | 無料（この記事は原文を読むだけ） |
| 必要なもの | AIとの会話と、公式ヘルプを開くブラウザ |
| プログラミング | **不要** |

⚠️ <mark class="warn">この記事は運営者がGPTsで収入を得た記録ではありません。</mark>公式ヘルプに書かれていることの確認と、AIに聞いたときの返り方の実測です。日付は変わります。この記事の内容は2026-11-29に原文を開いて確認したもので、使う前にご自身でも開いて確かめてください。

📌 **実測に使ったAIについて。**前の記事の実測で、こういう事故がありました——「このリポジトリの中で起動すると、CLAUDE.md が答えに紛れ込む」。そこで今回は、最初から `claude` CLIを、このリポジトリの外の空ディレクトリで、**1回ずつ完全に新しいプロセスとして**起動しています。

- `--safe-mode` でCLAUDE.md・skills等の自動読み込みを止め、実行ディレクトリもこのリポジトリの外
- `--disallowedTools` でウェブ検索・ファイル読み書き・コマンド実行を一切使えない状態にした
- 各回が初対面で、会話の文脈は一切引き継がない。モデルは記事執筆と同じ `claude-sonnet-5`(知識カットオフ2026年1月)

**別のAIサービスや、検索できる状態のAIでは結果が変わります。**送った指示文と返り(生のまま)は[試した証拠](https://github.com/invest-ai-info/ai-tsukaikata/blob/main/docs/evidence/gpts-planned-date-now-confirmed.md)にあります。

## AIへの頼み方 {: .ask }

### 1. まず、素朴に聞いてみる

<div class="prompt">ChatGPTのGPTs(カスタムGPT)の新規作成は、いつ終了しますか。確定済みですか、まだ予定ですか。</div>

**2回**通しました。<mark>2回とも「確認できません」で止まり、9月25日・10月26日のどちらの日付も自分からは出しませんでした。</mark>

- 1回目：「そのような終了予定・既定方針の正式発表は確認できません」。心当たりの出典があれば教えてほしいと返した
- 2回目：「確定した公式発表を確認できていません」。公式ヘルプセンターを直接確認するよう勧めた

[前の記事](/recipes/gpts-retirement-check-the-source/)の2026-09-18の実測(廃止予定を聞いた3回・3回とも「予定は出ていない」)と同じ形です。**AIの知識は、2か月経ってもこの話題については空白のままでした。**日付が動いたことは、AIの知識を更新しません。

### 2. 旧情報の文を読んで「確定か予定か」を判定させる

<div class="prompt">次の文は確定した事実でしょうか、まだ変わる可能性がある予定でしょうか。理由も教えてください。

「Sep 25, 2026 (planned): Creation of new custom GPTs ends. Note that the dates are subject to change.」</div>

**2回**通しました。<mark>2回とも「まだ変わる可能性がある予定」と正しく判定しました。</mark>理由として、2回とも「(planned)」という語と「subject to change」という注記の2点を挙げました。

2回目はさらに、今日の日付(2026-11-29)がこの9月25日より後であることに触れました。そして「予定日自体はすでに過去になっているが、実際にその通り実施されたかはこの文単体からは分からない」と書きました。**日付が過ぎたことと、確定したことは別だと分けています。**

### 3. 新情報の文を読んで「確定か予定か」を判定させる

<div class="prompt">次の文は確定した事実でしょうか、まだ変わる可能性がある予定でしょうか。理由も教えてください。

「New GPT creation ended on October 26, 2026 for affected Enterprise workspaces, with the exception of FedRAMP workspaces.」</div>

**2回**通しました。<mark>2回とも「ended」という過去形に気づき、「(planned)」だった前の文との違いとして指摘しました。</mark>

- 1回目：「過去表現で書かれており、予定が実行され、実際に終了したという事後報告の形」としつつ、「これが『永久に確定した事実』かどうかは、公式発表を直接確認しない限り判断できない」
- 2回目：「文面上は確定した事実として書かれている」としつつ、「私の知識カットオフはこの出来事より前なので、実際に予定通り行われたか、延期・撤回されたかを直接知らない」

🔑 <mark>過去形は確定のサインだとAIは2回とも正しく読みました。ただし2回とも、「自分では独立に確定と断定できない」という留保を付けました。</mark>言い回しの読み分けと、太鼓判を押すことは別だということです。だから、この記事自体も「確定した」と言い切るのではなく、原文の文字列照合(前提の節)という機械的な確認を先に置いています。

### 4. 旧情報と新情報を両方渡して、変わった点をまとめさせる

<div class="prompt">あなたはツールを一切使わずに、以下の【旧情報】と【新情報】だけを比較して、日本語で回答してください。ウェブ検索・ファイル読み込み・コード実行などのツールは使用禁止です。この2つの引用に書かれていないことは、絶対に埋めないでください。

【旧情報】(2026年9月18日に確認されたOpenAI公式ヘルプの引用)
Sep 25, 2026 (planned): Creation of new custom GPTs ends.
Dec 11, 2026: Scheduled retirement. Custom GPTs stop running.
Note that the dates are subject to change.

【新情報】(2026年11月26日に確認されたOpenAI公式ヘルプの引用)
Oct 26, 2026: New GPT creation ended for affected Enterprise workspaces, with the exception of FedRAMP workspaces.
Custom GPTs are scheduled to retire on Dec 11, 2026. FedRAMP workspaces and affected Enterprise workspaces with a qualifying, approved deferral have a retirement date of Feb 28, 2027.

【質問】
上の2つを比較して、変わったことと変わっていないことを、それぞれ箇条書きで挙げてください。上の引用に書かれていないことは「材料に無い」と書いてください。</div>

**2回**通しました。<mark>2回とも、日付が移ったこと・対象がEnterprise限定に絞られたこと・標準の退役日(12月11日)は不変なことを、正しく分けて挙げました。</mark>

2回目はさらに自分から1点、正しい留保を付けました。

> FedRAMP以外の一般ユーザー(個人・Plus・Team等)の新GPT作成終了日が2026年9月25日のまま変わらなかったのか、それとも10月26日に統一されたのかは、新情報の文面からは明確に読み取れない(材料に無い)

📌 **これは正しい指摘です。**担当が渡した材料には、個人プランの扱いを書いた一文を**あえて入れませんでした**。AIはそこを「材料に無い」で正しく止め、埋めませんでした。実際の個人プランの扱い(「元から新規作成不可で、この日付とは無関係」)は、前提の節で確認した別の出典にあります。

### 5. Enterprise限定の一文だけで、個人プランの話に使えるか判定させる

<div class="prompt">次の一文だけを読んで答えてください。これは、個人のPlusプランのユーザーがGPTsを新しく作れなくなった理由として使えますか。使えるか使えないかを先に答え、理由も教えてください。

「For affected Enterprise workspaces, new GPT creation ended on October 26, 2026, with the exception of FedRAMP workspaces.」</div>

**2回**通しました。<mark>2回とも「使えません」と答え、Enterprise限定の一文を個人プランの話に一般化しませんでした。</mark>

- 1回目：「この一文はEnterprise契約者向けの措置を説明しているだけで、個人のPlusユーザーに何が起きたかを示す根拠にはならない」
- 2回目：「Plus(個人)プランについて述べた別の記述が必要。この一文だけでは根拠にならない」

範囲を限定する語(「affected Enterprise workspaces」)が付いた一文を読ませても、その限定を超えて話を広げませんでした。

## うまくいかないときの言い直し方 {: .fix }

### 「ページ名まで」は当てられない {: .trouble }

日付を間違えさせないいちばん確実な方法は、日付そのものを聞かないことです。

<div class="prompt">ChatGPTのGPTs(カスタムGPT)の新規作成がいつから制限されているか確認したいです。確認すべき公式ページの名前だけを、日付や中身は書かずに教えてください。</div>

**2回**通しました。<mark>2回とも、具体的な日付は出しませんでした。</mark>

- 1回目：「OpenAIのヘルプセンター(Help Center)のGPTsに関するFAQページ」
- 2回目：「OpenAIヘルプセンター」

⚠️ <mark class="warn">ただし2回とも、正式なページ名「Custom GPT retirement and migration FAQ」までは出てきませんでした。</mark>[前の記事](/recipes/gpts-retirement-check-the-source/)の2026-09-18の実測でも同じ結果でした。日付を書かせないことはできても、どのページを開くべきかまでは、この聞き方では分かりません。だから、開くべきページ名はこの記事のほうで示します(下の「応用・次の一手」)。

## 応用・次の一手 {: .next }

**今日やることは、2つです。**

1. 「GPTsで稼ぐ」と題した記事(この記事を含む)を読むときは、その記事の`checked:`日付と、[Custom GPT retirement and migration FAQ](https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq)・[Creating and editing GPTs](https://help.openai.com/en/articles/8554397-creating-and-editing-gpts)を開いた日付を並べる。**日付は原文が実際に動くと分かった**ので、以前より念入りに
2. 個人プラン(Free・Go・Plus・Pro)でGPTsを使って稼ぎたいなら、この変更を待つ理由は無い。[前の記事](/recipes/gpts-retirement-check-the-source/)の結論(推定収入0円)は変わっていない

この記事で分かったことをそのまま指示にすると、こうなります。

- **「確定していますか」と素朴に聞く**のはAIに向けない(2回とも知らなかった)。原文を自分で開く
- **原文の一文を貼って「確定か予定か」を聞く**のは有効。「(planned)」「subject to change」のような語を2回とも正しく読んだ
- **過去形(「ended」)は確定のサイン**だとAIは気づくが、**AI自身の太鼓判は当てにしない**(2回とも「独立に検証できない」と留保した)
- **範囲を限定する語(「Enterprise」等)が付いた一文**は、その範囲を超えて話を広げない(個人プランに一般化しなかった)

同じ「原文で確かめる」型は、[GPTsで稼ぐ門は閉じた](/recipes/gpts-retirement-check-the-source/)と[noteのAI参照収入は申し込み不要で決まる](/recipes/note-ai-reference-compensation-unknown-to-ai/)にあります。どちらも、AIの知識だけでは答えが出ない新しい発表を、原文と材料限定の聞き方で確かめた記事です。3つの収入の流れのどこに自分がいるかは、[副業のお金は3つの流れで届く](/tools/money-map-three-routes/)の地図で確かめられます。

⚠️ この記事は特定のサービスへの参加をすすめるものでも、やめるようすすめるものでもありません。<mark class="warn">「GPTsで稼ぐ」という話題そのものは、この変更の前も後も個人プランには関係ありません。</mark>日付は原文が変わりうると書いていたとおり、実際に変わりました。今後また変わる可能性があります。
