# ai-job-encyclopedia-2026 — WP / GitHub Pages サブドメイン化計画

> 作成日: 2026-04-28
> マスター: 本ドキュメント（次セッションへの引継ぎ・絶対遵守）

---

## 1. 結論先出し

**WordPress 単独デプロイは不可能。GitHub Pages サブドメイン化 + WP iframe 埋込が現実解。**

理由（事故 #8「Three.js stanford-siepr WP 動作不能事件」と同パターン）:
- `fetch('data/jobs_master.json')` が WP では 404
- `images/{job_id}.png` が WP では 404（70枚配置不能）
- StPageFlip ライブラリ（44KB）は動作するが、データ・画像が読めず空白表示

---

## 2. 推奨方式: GitHub Pages 新規リポ（独立 URL）

### 選択肢比較

| 方式 | URL | 設定 | 採用 |
|---|---|---|---|
| 1. 既存 aji-data リポに追加 | `taiga-beep.github.io/aji-data-/ai-job-encyclopedia-2026/` | 簡単 | △（aji-data はデータ専用） |
| **2. 新規リポ作成** | `taiga-beep.github.io/ai-job-encyclopedia/` | 簡単 | **★推奨** |
| 3. 真のサブドメイン | `encyclopedia.ai-japan-index.com` | DNS 設定必要 | △（複雑）|

★Director 推奨: **方式2 新規リポ**
- 独立運用 + 後の機能拡張容易
- GitHub Pages 自動有効化（5分）
- 既存事故 #8 解決パターンと同じ

---

## 3. 実装手順（次セッション着手用・所要 20-30分）

### Step 1: GitHub 新規リポ作成
- リポ名: `ai-job-encyclopedia`（オーナー作業）
- 公開設定: Public（GitHub Pages 無料利用のため）
- ブランチ: main

### Step 2: ローカルクローン + ファイル配置
```bash
cd C:/Users/1943b/Desktop
git clone https://github.com/taiga-beep/ai-job-encyclopedia.git
cd ai-job-encyclopedia

# 必要ファイルをコピー
cp -r ../Project_00/projects/ai-japan-index/app/ai-job-encyclopedia-2026/* .
# data/ images/ lib/ index.html fix.md visual_spec*.md build_index.py が含まれる

# README + LICENSE 追加
echo '# AI Atlas 2026 / AI時代の職業図鑑' > README.md
echo 'See: https://taiga-beep.github.io/ai-job-encyclopedia/' >> README.md
```

### Step 3: 初回 push
```bash
git add -A
git commit -m "Initial commit: AI Atlas 2026 (StPageFlip + 70 jobs + ChatGPT Jobs winning)"
git push origin main
```

### Step 4: GitHub Pages 有効化（オーナー作業）
- リポ Settings → Pages
- Source: `Deploy from a branch`
- Branch: `main` / `(root)`
- Save

→ URL: `https://taiga-beep.github.io/ai-job-encyclopedia/` で公開（数分後）

### Step 5: 動作確認
- ブラウザで上記 URL にアクセス
- 70職種すべて表示・StPageFlip 動作・画像読込・ChatGPT Jobs 勝ち筋表示
- Console エラー 0 件

### Step 6: WordPress に iframe 埋込
WordPress 投稿（draft）に以下のみ配置:
```html
<!-- wp:html -->
<iframe
  src="https://taiga-beep.github.io/ai-job-encyclopedia/"
  width="100%"
  height="900"
  frameborder="0"
  style="border:0;"
  title="AI Atlas 2026 / AI時代の職業図鑑"
  loading="lazy"
></iframe>
<!-- /wp:html -->
```

レスポンシブ調整:
```html
<style>
  .aji-iframe-wrap { position: relative; padding-top: 75%; }
  .aji-iframe-wrap iframe { position: absolute; top:0; left:0; width:100%; height:100%; }
</style>
<div class="aji-iframe-wrap">
  <iframe src="..." ...></iframe>
</div>
```

### Step 7: WP 投稿 publish 判断
- 動作確認 OK → publish
- iframe URL を AI Japan Index トップページにも追加（リンク）

---

## 4. 5W1H 明確化

| W | 内容 |
|---|---|
| Who | Director（実装統括）+ オーナー（GitHub リポ作成・GitHub Pages 有効化）|
| When | 次セッション着手・所要 20-30分 |
| Where | ローカル: `C:/Users/1943b/Desktop/ai-job-encyclopedia/`（新規クローン）/ リモート: `github.com/taiga-beep/ai-job-encyclopedia` |
| What | Phase 1+2 完成版 をサブドメイン化 → WP iframe 埋込 |
| Why | WP 単独では fetch+画像が動かない（事故 #8 同パターン回避）|
| How | git clone → cp → push → GitHub Pages 有効化 → WP iframe |

---

## 5. シャットダウン耐性

| 要素 | 永続化方法 |
|---|---|
| 本計画書 | `WP_DEPLOYMENT_PLAN.md`（git管理）|
| 実装手順 | 本ファイル §3 に明記 |
| 完成版コード | `projects/ai-japan-index/app/ai-job-encyclopedia-2026/`（git管理）|
| ビルドスクリプト | `build_index.py`（同上）|
| 構造変換スクリプト | `scripts/transform_chatgpt_jobs.py`（git管理・永続化）|
| 70職種マスター | `data/jobs_master.json`（git管理）|

★次セッションで Director が本計画書を Read すれば、手順通り実装可能。

---

## 6. オーナー作業リスト（次セッション開始時）

事前準備（オーナーが事前に実施できると Director の作業が早くなる）:
- [ ] GitHub で新規リポ `ai-job-encyclopedia` を作成（Public）
- [ ] リポ作成完了したら Director に URL を伝える

Director 作業（オーナー指示後）:
- [ ] ローカルクローン
- [ ] ファイルコピー + commit
- [ ] push
- [ ] GitHub Pages 設定確認をオーナーに依頼

オーナー作業（Director の push 後）:
- [ ] GitHub Pages 有効化（Settings → Pages → main / root）
- [ ] 公開 URL 確認

Director 作業（公開後）:
- [ ] WP 投稿（draft）に iframe 埋込
- [ ] 動作確認
- [ ] オーナーに publish 判断依頼

---

## 7. 撤退基準（家族として明文化）

サブドメイン化方式で運用継続できなくなる条件:
- GitHub Pages がサービス終了
- アクセス数が 3ヶ月連続前月比-30%超
- ChatGPT Jobs 公式日本語化で完全コモディティ化
- 月次更新工数が 20時間/月超

→ 撤退時の対応: ポートフォリオとして README に「2026 年実装の図鑑」と記録して保存（削除しない）

---

## 8. 関連ドキュメント

- 戦略元資料: `C:/Users/1943b/Desktop/ChatGPT_Jobs_徹底資料_2026.pdf`
- Phase 1 仕様: `projects/ai-japan-index/research/ai-job-encyclopedia-2026/07_phase1_spec_proposal.md`
- visual_spec_phase1: `projects/ai-japan-index/app/ai-job-encyclopedia-2026/visual_spec.md`
- visual_spec_phase2: `projects/ai-japan-index/app/ai-job-encyclopedia-2026/visual_spec_phase2.md`
- 70職種マスター: `projects/ai-japan-index/research/ai-job-encyclopedia-2026/03_70_jobs_master.json`
- 失敗カタログ事故 #8: `projects/ai-japan-index/docs/design_failure_catalog.md`（Three.js WP 動作不能・同パターン）
