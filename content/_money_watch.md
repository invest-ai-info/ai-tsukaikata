# 稼ぎ方の変化の見張り（稼ぎ方研究担当が毎日使う）

**編集者向けの内部メモ。サイトには出ない**（ファイル名が `_` で始まるのでビルド対象外）。

## 何のためか（2026-11-26 オーナー判断）

本数を決めず、**稼ぎ方に関わる公式の変化が出た日に書く**。
その変化（手数料・料率・入金の条件・規約・収益化の条件）を、出た日のうちに見つけて書き手へ渡すのがこのファイルの役目。
書く本数・書く型の決まりは `content/_recipe_queue.md` の冒頭🔢節（ここには書かない）。

## 毎日の手順（15:30・稼ぎ方研究担当）

0. **⏸ の測り直し（毎日・最初に）**。キューの「### 副業」節で、`- [ ]` の下に `⏸ **いま着手できない**` が付いた項目を全部見る。
   その行に書かれたドメイン（`suno.com` など）を、1つずつ `curl -sS -o /dev/null -w "%{http_code}" https://<ドメイン>/` で測る
   - その行の「**印を消す条件**」を満たした（200 か、301/302 の転送先が 200）＝印を外す。
     `⏸ **いま着手できない**` を `▶️ **着手できる**（YYYY-MM-DD クラウドで到達を確認・<ドメイン>=200）` に書き換える。
     ⚠️ **項目の中（字下げの行も含む）に `⏸` の文字が1つでも残ると、書き手も番人も「着手できない」とみなす**
   - `CONNECT tunnel failed, response 403` のまま＝**経路の遮断**。印は残し、行末に `（YYYY-MM-DD 再測定も経路遮断）` を足す。
     前の日の同じ書き足しは消して、日付は1つだけにする（行が毎日伸びないように）
   - 応答ヘッダに `cf-mitigated` が付く 403、または Akamai の「Access Denied」＝**先方の bot 判定**。
     印は残し、理由を「bot 判定（許可リストでは直らない）」に書き換える。以後その項目は測り直さない
   - 結果は作業ログの1行に入れる（例: `⏸ 7件を測り直し・2件外した（suno.com・skima.jp）`）
   - 🔑 **これは「実測の代行」ではない。**公式ページが開けるかを測るだけで、指示文を試すのは今までどおり書き手。
     この手順が無かったとき（〜2026-11-26）は、許可リストが直っても印を外す担当がおらず、書き手は毎晩0本のままだった
1. 下の「見張る記事」の表から、**最後に照合した日が古い順に3本**選ぶ（「未」が最優先）
2. 1本ずつ `python tools/check_numbers.py content/<種類>/<slug>.md` を回す。
   出典に無いと言われた数字は、出典ページを開いて**記事の数字と、公式の今の数字を1つずつ比べる**
3. 公式の数字・条文が記事と違っていたら＝**変化**。キューの「### 副業」節の最初の項目の前に、次の形で足す
   ```
   - [ ] 【変化】<サービス>の<何>が<前>→<後>に（<公式ページの名前>・<確かめた日>）
     - 出典: <URL>
     - 需要: 公式の変更（既存記事 `<slug>` の読者に影響）
     - 既存記事: `<slug>`（数字が古くなった。改稿は「🔧 改稿」節へ1行）
   ```
4. 表の「最後に照合した日」と「結果」を書き換える
   （`変化なし`／`変化あり→キューへ`／`開けず＝経路遮断` か `開けず＝bot判定`）
5. 時間が残れば「見張るお知らせページ」も開き、料率・規約・収益化の条件の変更の告知があれば3と同じ形で足す
6. 作業ログ（`content/_earn_research.md` の `### YYYY-MM-DD`）に、その日の結果を1行書く（心拍の番人が見る）

- ⚠️ **変化が無い日は、キューに何も足さない。**数を埋めるための補充はしない
- ⚠️ **UA偽装で迂回しない。**開けなかったら、どちらの遮断かを表に書いて次へ
- ⚠️ 数字の比べ方は機械（`check_numbers.py`）が先、目が後。機械が「出典に無い」と言わなかった数字も、
  料率・手数料・しきい値の数字は目でも確かめる（ページの別の場所に同じ数字があると、機械は「ある」と言う）

## 見張る記事

`scene: money` の記事で、出典が公式ページのもの。**書き手は公開したら1行足す。**

| slug | 種類 | 最後に照合した日 | 結果 |
|---|---|---|---|
| `creema-minne-fee-rate-ai-gets-wrong` | recipes | 2026-12-30 | 一部開けず＝**理由が前回〈12/23〉から変わった**。`check_numbers.py`で`www.creema.jp/page/legal/trading`が`HTTPError`（`curl`でも503）だが、本文は前回の「緊急メンテナンス」告知ではなく**「年末年始におけるセキュリティ対策の一環」として日本国外のIPアドレスからのアクセスを制限中**（「2026年12月28日20:00〜2027年1月4日8:00（日本時間）」「上記期間中、日本国外のIPアドレスからは、ウェブサイト・アプリともにCreemaをご利用いただけません」と明記）＝**経路遮断でもbot判定でもない先方の意図的な制限**で、前回の障害とは別物・期間もより長い。`minne.com/trading`は200で取得でき、「10.659%」「220円」を原文と全文照合し一致（変化なし）。Creemaの「10.67%」「200円」は引き続き確認不能。**2027-01-04 8:00（日本時間）のアクセス制限解除後**に再照合すること |
| `ai-novel-narou-vs-kakuyomu-disclosure` | recipes | 2026-12-27 | 変化なし（`check_numbers.py`で出典2/2件取得・照合1個一致。なろう「AI直接使用・AI間接利用・AI補助的利用・AI不使用」4区分の定義文・「AI利用状況を設定しない新規作品の投稿は行えない」「虚偽の設定は禁止」の条文を`curl`で再取得し原文と全文照合し一致。カクヨムのタグ推奨文言（AI本文利用・AI本文一部利用・AI補助利用）・「不利になることはありません」も一致） |
| `ai-stock-images-adobe-vs-pixta` | recipes | 2027-01-02 | 開けず＝経路遮断（`check_numbers.py`で出典4件のうちpixta.jp・helpx.adobe.com（3件）が`URLError`。`curl`で再確認すると`CONNECT tunnel failed, response 403`＝許可リスト外のまま。前回〈2026-12-25〉と同じ状態。GitHubのエビデンスミラー1件のみ取得・照合できる数字13個は一致、未照合2個〈$119・$356〉は記事の計算値で出典に無くて当然） |
| `ai-writing-rate-below-the-rule-of-thumb` | recipes | 2026-12-26 | 変化なし（`check_numbers.py`で出典6/6件取得・照合3個すべて一致。crowdworks.jp/pages/guides/employee/feeのシステム利用料率表〈10万円以下の部分20%・10万円超20万円以下の部分10%・20万円超の部分5%・タスク形式での場合20%〉を`curl`で再取得し記事と一致、さらに出典に挙げた求人ページ4件（A〜D）も全て200で閲覧可能と確認（募集終了後も閲覧できる状態は不変）） |
| `gpts-creation-deadline-moved-to-october` | recipes | 2026-12-28 | 変化なし（`check_numbers.py`で出典3/3件取得・照合できる数字0個〈AIの実測記事のため〉。`curl`で`help.openai.com/en/articles/8554397`・`.../20001519`を再取得し「New GPT creation and publishing are not available on personal ChatGPT accounts, including Free, Go, Plus, and Pro.」「Oct 26, 2026」「Dec 11, 2026」「Feb 28, 2027」を原文と全文照合し一致。「subject to change」は引き続き見当たらない） |
| `gpts-retirement-check-the-source` | recipes | 2026-12-29 | 変化なし（`check_numbers.py`で出典5/5件取得・照合できる数字0個〈AIの実測記事のため〉。`curl`で`20001519`・`8554397`・`sharing-and-publishing-gpts`・`apps-sdk/build/monetization`を再取得し、「Oct 26, 2026」「Dec 11, 2026」「Feb 28, 2027」「Voice with custom GPTs ended on December 11, 2026」「Admin plugin until February 28, 2027」「New GPT creation and publishing are not available on personal ChatGPT accounts, including Free, Go, Plus, and Pro.」「While current approval is limited to plugins for physical goods purchases」を原文と全文照合し一致。revenue・monetiz・payoutは`sharing-and-publishing-gpts`で引き続き0件。`apps-sdk/build/monetization`は`/plugins/build/monetization`へ301転送のまま） |
| `instagram-two-gates-500-and-10000` | recipes | 2026-12-29 | 開けず＝経路遮断（help.instagram.comが許可リスト外。`check_numbers.py`で出典4件とも`URLError`、agent-proxyログも`connect_rejected, HTTP 403`で確認。githubのミラー1件のみ取得・照合できる数字9個は一致、未照合3個〈$300・$1,200・$6,000〉は記事の計算値で出典に無くて当然。前回〈2026-12-14〉と同じ状態） |
| `kindle-ai-disclosure-check` | recipes | 2026-12-30 | 変化なし（`check_numbers.py`で出典1/1件取得・照合1個一致。`curl`で原文を再取得し「AI ベースのツールを使用して実際のコンテンツ…作成した場合、後で大幅な編集を行ったとしても、そのコンテンツは『AI 生成』と見なされます」「AI アシスト コンテンツについては開示不要です」の2文を原文と照合し一致〈改定日の記載なし〉。「70%」の未照合は別記事〈kindle-royalty-formula〉への参照文言で出典対象外） |
| `kindle-royalty-formula` | recipes | 2026-12-30 | 変化なし（`check_numbers.py`で出典2/2件取得・照合3個すべて一致。`curl`で両ページを再取得し、70%価格帯250円〜1,650円〈税込〉・消費税10%・配信コスト1円/MB・最低1円・「日本での販売では、10 MB以上の書籍に関しては配信コストが差し引かれません」を目で原文と照合し一致。「電子書籍の希望小売価格」ページは「最終更新日: 2026年4月21日」のまま＝前回〈2026-12-15〉と不変） |
| `note-ai-reference-compensation-unknown-to-ai` | recipes | 2026-12-31 | 変化なし（出典1/1件取得・`check_numbers.py`は照合できる数字0個〈AIの実測記事のため〉。`curl`で`note.com/info/n/n19e062e42e9e`を再取得し、受取方法「銀行振込またはAmazonギフトカード」・支払い時期「2026年12月中旬を予定」・辞退可能の案内を原文と全文照合し一致。改定日の記載なし（前回と同じ）。⚠️ 年末（12/31）時点でも「予定」のままで、実際の支払い実施を告げる別ページは見当たらず＝次回以降も要再照合） |
| `note-fee-before-you-sell` | recipes | 2026-12-31 | 開けず＝経路遮断（`check_numbers.py`で出典1/1件が`URLError`。`curl`で`help-note.com`・`www.help-note.com`とも再確認し`CONNECT tunnel failed, response 403`、agent-proxyログも`connect_rejected, HTTP 403`＝許可リスト外。前回〈2026-12-23〉と同じ状態） |
| `note-membership-monthly-formula` | recipes | 2027-01-01 | 開けず＝経路遮断（`check_numbers.py`で出典4件のうち`help-note.com`3件が`URLError`〈前回と同じ〉。`curl`でも`www.help-note.com`が`CONNECT tunnel failed, response 403`、agent-proxyログも`connect_rejected, HTTP 403`を確認。残る1件〈JILPT調査PDF〉のみ取得・照合できる数字33個中32個一致、「37%」は記事の計算値で出典に無くて当然。前回〈2026-12-24〉と同じ状態） |
| `udemy-97-or-37-who-brings-the-student` | recipes | 2027-01-02 | 開けず＝経路遮断（`check_numbers.py`で出典3件のうち`support.udemy.com`2件が`URLError`。`curl`で再確認すると`CONNECT tunnel failed, response 403`「no rule or network setting allows this host」＝許可リスト外のまま。前回〈2026-12-24〉と同じ状態。残る1件〈JILPT調査PDF〉のみ取得・照合できる数字11個中8個一致、3個〈3.9%・6.9%・10.8%〉は記事の計算値で出典に無くて当然） |
| `x-pay-before-you-earn` | recipes | 2027-01-02 | 開けず＝bot判定（`check_numbers.py`で出典5件のうち`help.x.com`4件が`HTTPError`。`curl`で確認すると`cf-mitigated: challenge`付き403＝前回〈2026-12-25〉と同じ状態。残る1件〈GitHubのエビデンスミラー〉のみ取得・照合できる数字4個一致、67.8%は記事の計算値） |
| `youtube-payout-thresholds` | recipes | 2026-12-26 | 変化なし（`check_numbers.py`で出典4/4件取得・照合3個すべて一致。`curl`で3ページを再取得し、お支払い基準額の表〈日本円の行＝税務情報なし・認証$0/$10相当額・お支払い方法選択¥1,000・お支払い¥8,000・キャンセル¥1,000〉、収益分配率〈動画再生ページ広告55%・ショート動画45%・課金型製品70%〉、参加条件〈登録者1,000人以上＋直近12か月の総再生時間4,000時間以上〉を原文と目で照合し一致。⚠️ 参考＝`youtube/answer/72851`に「2027年2月1日よりYPPの更新を導入・2027年1月31日までに最新の利用規約に同意」の予告が前回〈2026-12-11〉同様に残るが、しきい値等の具体的な変更内容は今回も書かれていない。2027-02-01が近づいたら要再照合） |
| `coconala-ai-automation-634-listings` | tools | 2026-12-26 | 開けず＝bot判定（`check_numbers.py`で手数料ページ`help.coconala.com`が`HTTPError`。`curl`で確認すると`cf-mitigated: challenge`付き403で未到達。前回〈2026-12-18〉と同じ状態。コンプラ節の⏸項目〈2026-11-26確認・bot判定で以後測り直さない〉とも整合。一覧ページとJILPT PDFは取得できた・照合できる数字22個は一致。手数料率20%×1.1=22%の再照合は今回もできず） |
| `mercor-ai-evaluation-job-anatomy` | tools | 2026-12-27 | 開けず＝経路遮断（`check_numbers.py`で`work.mercor.com`・`talent.docs.mercor.com`とも`URLError`。`curl`で再確認すると両方とも`CONNECT tunnel failed, response 403`「no rule or network setting allows this host」で未到達。前回〈2026-12-19〉と同じ状態。mercor.comがこの環境の許可リストに無いまま。残る3件は取得できた・照合できる数字15個は一致、未照合14個〈$12.68等〉は記事の計算値で出典に無くて当然） |
| `a8net-minimum-payout-is-5000-not-1000` | recipes | 2026-12-29 | 変化なし（出典6/6件取得・`check_numbers.py`は照合できる数字0個〈AIの実測記事のため〉。`curl`で5ページ〈`as.html`・`as_3.html`・`post_78.html`・`post_168.html`・`post_1914.html`〉を再取得し、支払方式〈5,000円支払方式・1,000円支払方式〉、振込日「翌々月15日（金融機関休日は翌営業日）」、振込手数料〈ゆうちょ銀行一律66円・他行3万円未満495円/3万円以上660円〉、入会審査「A8.netによる入会時の審査はございません」を目で原文と照合し一致。12/13発見の図alt不整合は改稿キューへ既に追記済み・再発なし） |
| `capcut-commercial-sounds-tiktok-only` | recipes | 2026-12-31 | 変化なし（`check_numbers.py`で出典3/3件取得・照合できる数字0個〈AIの実測記事のため〉。`curl`で`www.capcut.com/clause/material-license-agreement`・`filmora.wondershare.com/filmora-commercial-use-license.html`を再取得し、「Commercial Users may show or share their video that includes a Commercial Sound within CapCut, TikTok and TikTok for Business ("Permitted Plaforms")」「Brand sponsorship: Videos produced in cooperation with brands for product placement, brand promotion, or direct sponsorship」の各文を目で原文と全文照合し一致。前回〈2026-12-23〉と同じ状態） |
| `tiktok-shop-affiliate-reality` | tools | 2026-12-27 | 開けず＝経路遮断（前回〈2026-12-19〉と同じ状態。`check_numbers.py`で出典12件中9件〈`www.tiktok.com`・`newsroom.tiktok.com`×3・`commercepick.com`×2・`tatap.jp`・`stock-sun.com`・`ppc.land`〉が`URLError`。`curl`でも`CONNECT tunnel failed, response 403`、agent-proxyログも`connect_rejected, HTTP 403`＝許可リスト外のまま。残る3件〈caa.go.jp×2・mhlw.go.jp〉は取得できた。照合できる数字6個〈7%・10%・12%・15%・70%・90%〉は出典が読めず今回も確認できず） |
| `ai-video-client-work-reality` | tools | 2026-12-28 | 開けず＝経路遮断＋bot判定（前回〈12-20〉と同じ状態・変化なし）。`check_numbers.py`で出典7/12件取得。到達不能の5件＝`higgsfield.ai`×2・`kling.ai`・`prtimes.jp`（`CONNECT tunnel failed, response 403`＝経路遮断）・`help.coconala.com`（`cf-mitigated: challenge`＝bot判定）。取得できた7件は照合できる数字19個すべて一致＝**内容の変化は無い**。到達性も前回と不変 |
| `threads-rakuten-affiliate-reality` | tools | 2026-12-28 | 開けず＝経路遮断（前回〈12-20〉と同じ状態・変化なし）。`check_numbers.py`で出典7件〈`affiliate.rakuten.co.jp`×4・`www.watch.impress.co.jp`・`developers.facebook.com`・`www.dreamnews.jp`〉が`CONNECT tunnel failed, response 403`で到達不能のまま。残る1件〈GitHubのエビデンスミラー〉のみ取得・照合できる数字0個（全部全角「％」で機械照合対象外）。楽天の料率表・Threads APIの条件が今も同じかは**今回も確認できず**（オーナーにしか直せない） |
| `skima-ai-illustration-not-allowed` | recipes | 2026-12-25 | 変化なし（`check_numbers.py`で出典4/4件取得・照合8/9個一致。未照合「12%」は全角「％」で書かれているため機械は拾えない＝`curl`で`guide/payment`を再取得し目で確認、基本の販売手数料「50,001円以上：12％」が原文に存在し記事と一致（注意書きに「2026年12月1日のメンテナンス終了後以降のお取引に適用」とあり、これが現行料率と確認。旧料率〈50,001円以上11%等〉がその下に別掲されているが、記事の確認日〈12/10〉は改定後なので対象外）。`landing/user/fee_change_notice`の受取額15,600円・16,800円・17,200円、`guide/payment`の振込手数料385円も原文と照合し一致。前回〈2026-12-17〉と同じ内容） |
| `mercor-hourly-week20-formula` | tools | 2027-01-01 | 開けず＝経路遮断（`check_numbers.py`で出典4件のうち`work.mercor.com`・`talent.docs.mercor.com`が`URLError`。`curl`で再確認すると両方とも`CONNECT tunnel failed, response 403`「no rule or network setting allows this host」＝許可リスト外。checked: 2026-09-18から変わらず未照合。残る2件〈JILPT調査PDF・GitHubの観測ミラー〉は取得できた・照合できる数字25個中1個一致、24個〈$33.58・3.9%等〉はmercor.com側の数字で出典に届かず確認不能） |
| `money-map-three-routes` | tools | 2027-01-01 | 開けず＝経路遮断＋bot判定（`check_numbers.py`で出典6件のうち`help.x.com`が`HTTPError`、`help-note.com`2件が`URLError`。`curl`で確認すると`help.x.com`は`cf-mitigated: challenge`付き403＝bot判定、`www.help-note.com`は`CONNECT tunnel failed, response 403`＝経路遮断。残る3件〈crowdworks.jp・kdp.amazon.co.jp等〉は取得できた・照合できる数字4個一致。未照合の「70%」は別記事`kindle-royalty-formula`への参照表現で出典対象外。checked: 2026-08-29から変わらず未照合） |

## 見張るお知らせページ

各社の「お知らせ」「変更履歴」「規約の改定」のページ。見つけたら足す（最初は空）。

| サービス | ページ | 最後に開いた日 | 結果 |
|---|---|---|---|
| note | [note公式ブログ](https://note.com/info)（新着告知の一覧） | 2027-01-02 | 変化なし（`curl`で再確認。「手数料」の言及は前回同様ポイントバックキャンペーンの告知文のみで「ポイントバックはnoteが負担するため、売上や手数料は通常と変わりません」＝**手数料不変を再確認**。「収益化」の言及も収益化ガイドへの案内のみ。料率・規約の改定を示す記載は見当たらず） |
