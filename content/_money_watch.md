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
| `ai-novel-narou-vs-kakuyomu-disclosure` | recipes | 2026-11-27 | 変化なし（出典2/2件取得・照合1個一致。4区分の定義・禁止条文・カクヨムのタグ文言を目で原文と全文照合し一致） |
| `ai-stock-images-adobe-vs-pixta` | recipes | 2026-11-26 | 開けず＝経路遮断（pixta.jp・helpx.adobe.comとも許可リスト外） |
| `ai-writing-rate-below-the-rule-of-thumb` | recipes | 2026-11-26 | 変化なし（出典6/6件取得・照合3個すべて一致） |
| `gpts-retirement-check-the-source` | recipes | 2026-11-29 | 変化あり→記事化済み（GPTs新規作成終了日が9/25予定→10/26終了済みに。follow-up記事`gpts-planned-date-now-confirmed`を2026-11-29公開） |
| `instagram-two-gates-500-and-10000` | recipes | 2026-11-27 | 開けず＝経路遮断（help.instagram.comが許可リスト外。出典4件とも`CONNECT tunnel failed, response 403`「no rule or network setting allows this host」。githubのミラー1件のみ取得） |
| `kindle-ai-disclosure-check` | recipes | 2026-11-27 | 変化なし（出典1/1件取得・照合1個一致。AI生成/AIアシストの定義文を目で原文と全文照合し一致。「70%」の未照合は別記事〈kindle-royalty-formula〉への参照文言で出典対象外） |
| `kindle-royalty-formula` | recipes | 2026-11-28 | 変化なし（出典2/2件取得・照合3個すべて一致。配信コスト1円/MB・最低1円・10MB以上は差し引かれない例外・70%価格帯250円〜1,650円〈税込〉・消費税10%・KDPセレクト未登録時は35%になる条文を目で原文と全文照合し一致） |
| `gpts-planned-date-now-confirmed` | recipes | 2026-11-29 | 変化なし（出典2/2件取得・`check_numbers.py`は照合できる数字0個〈AIの実測記事のため〉。「Sep 25」「subject to change」の消失・「Oct 26, 2026」確定・「Dec 11, 2026」不変・「Feb 28, 2027」例外新設をcurlで文字列照合し一致） |
| `note-ai-reference-compensation-unknown-to-ai` | recipes | 2026-11-29 | 変化なし（出典1/1件取得・`check_numbers.py`は照合できる数字0個〈AIの実測記事のため〉。対象コンテンツ・対象期間・対象外・申込不要・分配の考え方・受取方法・支払い時期・学習拒否設定との関係・ヘルプページ案内の有無を目で原文と全文照合し一致） |
| `note-fee-before-you-sell` | recipes | 2026-11-28 | 開けず＝経路遮断（出典1/1件とも`help-note.com`。`CONNECT tunnel failed, response 403`「no rule or network setting allows this host」で未到達） |
| `note-membership-monthly-formula` | recipes | 2026-11-28 | 開けず＝経路遮断（出典4件のうち`help-note.com`3件が未到達。残る1件〈JILPT調査PDF〉のみ取得・照合できる数字の範囲で一致） |
| `udemy-97-or-37-who-brings-the-student` | recipes | 2026-11-29 | 開けず＝経路遮断（出典3件のうち`support.udemy.com`2件が`CONNECT tunnel failed, response 403`「no rule or network setting allows this host」で未到達。残る1件〈JILPT調査PDF〉のみ取得・照合できる数字11個中8個一致、3個〈3.9%・6.9%・10.8%〉は記事の計算値で出典に無くて当然） |
| `x-pay-before-you-earn` | recipes | 2026-11-29 | 開けず＝bot判定（出典5件のうち`help.x.com`4件とも`cf-mitigated: challenge`付き403。残る1件〈GitHubのエビデンスミラー〉のみ取得・照合できる数字4個一致、67.8%は記事の計算値） |
| `youtube-payout-thresholds` | recipes | 未 | — |
| `coconala-ai-automation-634-listings` | tools | 未 | — |
| `mercor-ai-evaluation-job-anatomy` | tools | 未 | — |
| `mercor-hourly-week20-formula` | tools | 未 | — |
| `money-map-three-routes` | tools | 未 | — |

## 見張るお知らせページ

各社の「お知らせ」「変更履歴」「規約の改定」のページ。見つけたら足す（最初は空）。

| サービス | ページ | 最後に開いた日 | 結果 |
|---|---|---|---|
| note | [note公式ブログ](https://note.com/info)（新着告知の一覧） | 2026-11-29 | 変化なし（新着15件を確認。2026-11-18公開の「AIに記事が参照された対価を還元」〈11-27に登録済み・既に記事化済み〉より新しい告知は無し。他14件はコンテスト・メンテナンス・キャンペーン等で手数料・規約・収益化に無関係） |
