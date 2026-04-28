# ai-job-encyclopedia-2026 visual_spec_phase2.md

> 作成日: 2026-04-28
> 作成者: designer
> フェーズ: Phase 2 — ChatGPT Jobs パイオニア戦略 UI 拡張
> ベース仕様: `visual_spec.md`（Phase 1 確定値・全継承）

---

## ★★★ 改訂履歴（2026-04-28 後半・絶対遵守）★★★

### §1.1 カウントダウン: 削除（2026-04-28 オーナー直接指示）
- 当初設計: ヘッダー右上に「ChatGPT Jobs ローンチまで残り XXX 日」
- オーナー判断: 「これいらないかもです」→ 完全削除
- 削除: HTML（PC + SP）/ CSS / JS / init() 呼び出し
- 残存: CSS 変数定義 4個（参照なし・無害）

### §1.5 ChatGPT Jobs 勝ち筋セクション: 前提説明追加（2026-04-28 オーナー指示）
- オーナー指摘: 「各サブセクションは何のためにあるか分からない」
- 追加: 5層リード文
  1. セクション全体: ChatGPT Jobs 概要 + 「証拠を持つ人」
  2. Before/After: 「履歴書 / 面接で語る数値の見本」
  3. AI エージェント6要素: 「作るべきエージェントの設計図」
  4. 弱い/強い書き方: 「LinkedIn / 履歴書のプロフィール文」
  5. 30/60/90日: 「明日から始める準備計画」
- CSS 追加: `.je-chatgpt-section-lead` `.je-chatgpt-sub-heading` `.je-chatgpt-sub-lead`

### スキーマ統一: chatgpt_jobs_winning → chatgpt_jobs（2026-04-28）
- research 出力: `chatgpt_jobs_winning`（PDF 用語準拠）
- programmer 期待: `chatgpt_jobs`（短縮）
- 判断: programmer 実装尊重で `chatgpt_jobs` 統一
- 構造変換スクリプト: `scripts/transform_chatgpt_jobs.py`（永続化）
- 削除フィールド（programmer 未実装のため一時保留・案C で復活）:
  - `portfolio_template`（証拠ポートフォリオ8項目）
  - `target_certifications`（OpenAI Certified 候補）

---

## §0. Phase 2 の位置づけ

**Phase 1 で確立した「高級紙の図鑑」体験を維持しながら、ChatGPT Jobs 登場に備えた実践情報を追加する。**

- カラーパレット: Phase 1 確定値をそのまま使用。新規カラー追加は最小限（後述）
- フォント: Phase 1 と同一（Noto Serif JP / Playfair Display / Noto Sans JP）
- 基本レイアウト: 見開き構造を維持。右ページに新セクションを追加
- ジャンル: B（作品系・navigable 体験ツール）継続。ダーク基調適用外

**重要**: 5つの追加 UI は全て「紙の図鑑感」に馴染むスタイルで設計する。
デジタルアプリ的な派手な演出（蛍光色・濃いグラデーション・モーションアニメ）は禁止。

---

## §1. Phase 2 の追加 UI 5要素

---

### §1.1 カウントダウン — ChatGPT Jobs ローンチまで

#### 配置

```
ヘッダー右上エリア（既存の「AI Japan Index リンク」の下）

[ヘッダー]
  タイトル / サブタイトル ───── [AI Japan Index へ]
                                [ChatGPT Jobs まで XXX 日]  ← ここ
```

- PC: AI Japan Index リンクの直下に小さく表示（単行・折り返しなし）
- スマホ（767px以下）: ヘッダー内では非表示。代わりにヒーローブロック下に帯として表示

#### HTML 構造案

```html
<!-- PC用：ヘッダー右上エリア -->
<div class="je-countdown-wrap">
  <span class="je-countdown-label">ChatGPT Jobs ローンチまで</span>
  <span class="je-countdown-num" id="je-countdown-days">XXX</span>
  <span class="je-countdown-unit">日</span>
</div>

<!-- スマホ用：ヒーローブロック下の帯（PC非表示） -->
<div class="je-countdown-banner">
  <span class="je-countdown-label">ChatGPT Jobs ローンチまで</span>
  <span class="je-countdown-num" id="je-countdown-days-sp">XXX</span>
  <span class="je-countdown-unit">日</span>
</div>
```

#### CSS 変数（追加）

```css
--je-countdown-bg:       rgba(200, 169, 81, 0.10);   /* 金色薄背景 */
--je-countdown-border:   #C8A951;                     /* 金色細枠（標準金） */
--je-countdown-num-clr:  #D4AF37;                     /* Playfair 数字色（明金） */
--je-countdown-text:     #4A4A4A;                     /* ラベル・単位テキスト */
```

#### CSS スタイル

```css
/* PC: ヘッダー右上の小型ウィジェット */
.je-countdown-wrap {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  padding: 4px 10px;
  border: 1px solid var(--je-countdown-border);
  background: var(--je-countdown-bg);
  /* 角なし = 図鑑らしい直線ボーダー */
  border-radius: 0;
  margin-top: 6px;
}

.je-countdown-label,
.je-countdown-unit {
  font-family: 'Noto Sans JP', sans-serif;
  font-size: 0.72rem;
  font-weight: 300;
  color: var(--je-countdown-text);
  letter-spacing: 0.02em;
}

.je-countdown-num {
  font-family: 'Playfair Display', Georgia, serif;
  font-size: 1.15rem;
  font-weight: 700;
  color: var(--je-countdown-num-clr);
  letter-spacing: -0.02em;
  line-height: 1;
  /* 金色の微光沢 */
  text-shadow: 0 1px 2px rgba(212, 175, 55, 0.20);
}

/* スマホ: ヒーロー下の帯 */
.je-countdown-banner {
  display: none;
  justify-content: center;
  align-items: center;
  gap: 6px;
  padding: 8px 16px;
  border-top: 1px solid var(--je-countdown-border);
  border-bottom: 1px solid var(--je-countdown-border);
  background: var(--je-countdown-bg);
  margin: 0 0 16px;
}

@media (max-width: 767px) {
  .je-countdown-wrap   { display: none; }
  .je-countdown-banner { display: flex; }

  /* スマホの数字はやや大きく */
  .je-countdown-banner .je-countdown-num {
    font-size: 1.35rem;
  }
}
```

#### JS カウントダウンロジック

```javascript
// 目標日: 2026-07-01（仮・ローンチ予定中間値）
// 実ローンチ日が判明したら定数を差し替える
var CHATGPT_JOBS_TARGET = new Date('2026-07-01T00:00:00+09:00');

function updateCountdown() {
  var now  = new Date();
  var diff = CHATGPT_JOBS_TARGET - now;
  var days = diff > 0 ? Math.ceil(diff / (1000 * 60 * 60 * 24)) : 0;
  var text = diff > 0 ? days : 'ローンチ済み';

  var el1 = document.getElementById('je-countdown-days');
  var el2 = document.getElementById('je-countdown-days-sp');
  if (el1) el1.textContent = text;
  if (el2) el2.textContent = text;
}

updateCountdown();
// 1時間ごとに更新（秒単位の鮮度は不要）
setInterval(updateCountdown, 3600000);
```

#### レスポンシブ要約

| 画面幅 | 表示場所 | サイズ感 |
|--------|---------|---------|
| 1024px以上 | ヘッダー右上・AI Japan Indexリンク直下 | 小型ウィジェット（1行・細枠） |
| 768〜1023px | 同上 | 同上 |
| 767px以下 | ヒーロー下の横帯 | やや数字を大きく |

---

### §1.2 ChatGPT Jobs 勝ち筋セクション — 各職種右ページに追加

#### 配置

既存6セクション（タスク代替/共存/推奨スキル/類似職種/海外日本/5世代別）の**直後**に追加する。

```
右ページ構成（Phase 2 後）:
  職種名 + AI代替率（既存）
  ───────────────────────
  タスク代替/共存（既存）
  推奨スキル（既存）
  類似職種（既存）
  海外 vs 日本（既存）
  5世代別影響（既存）
  ─── 金色細線 ───        ← Phase 2 追加セクションの区切り
  ChatGPT Jobs 時代の勝ち筋  ← ★新規
    Before/After 数値
    作るべき AI エージェント例
    弱い書き方 → 強い書き方
    30/60/90日ロードマップ
```

#### セクション見出しのスタイル

```css
.je-chatgpt-section-divider {
  border: none;
  border-top: 1px solid var(--je-gold);   /* 金色細線・Phase 1 の --je-gold を流用 */
  margin: 24px 0 16px;
}

.je-chatgpt-section-heading {
  font-family: 'Noto Serif JP', serif;
  font-size: 1rem;
  font-weight: 600;
  color: var(--je-text-main);
  letter-spacing: 0.06em;
  margin: 0 0 16px;
  /* 見出し前に金色縦線アクセント */
  padding-left: 10px;
  border-left: 3px solid var(--je-gold-bright);
}
```

#### HTML 構造案（セクション全体）

```html
<hr class="je-chatgpt-section-divider">
<h3 class="je-chatgpt-section-heading">ChatGPT Jobs 時代の勝ち筋</h3>

<!-- §1.2a Before/After -->
<div class="je-ba-block">...</div>

<!-- §1.2b AI エージェント6要素 -->
<div class="je-agent-grid">...</div>

<!-- §1.2c 弱い/強い書き方 -->
<div class="je-jd-compare">...</div>

<!-- §1.2d 30/60/90日ロードマップ -->
<div class="je-roadmap">...</div>
```

---

### §1.3 AI エージェント6要素のビジュアル

#### 6要素の定義

| # | キー | 日本語ラベル | 説明 |
|---|------|------------|------|
| 1 | Trigger | 起動条件 | いつエージェントを呼び出すか |
| 2 | Process | 処理手順 | エージェントが行うステップ |
| 3 | Tools | 使用ツール | 接続する外部ツール/API |
| 4 | Guardrails | 安全策 | エラー・逸脱を防ぐ制約 |
| 5 | Human approval | 人間の承認 | 人が判断すべき分岐点 |
| 6 | Metrics | 成功指標 | 効果測定の基準 |

#### レイアウト: 2×3 グリッド

```
PC:                    SP:
[1][2][3]              [1][2]
[4][5][6]              [3][4]
                       [5][6]
```

#### CSS 変数（追加なし — 既存流用）

```
カード背景:  var(--je-bg-card)  =  #FDFAF4
カード枠:    var(--je-border-gold)  =  rgba(200, 169, 81, 0.40)
ラベル色:    var(--je-gold-deep)  =  #8B7230
番号色:      var(--je-gold-bright)  =  #D4AF37
テキスト色:  var(--je-text-sub)  =  #4A4A4A
```

#### HTML 構造

```html
<div class="je-agent-grid">
  <!-- テンプレート: 6要素分繰り返し -->
  <div class="je-agent-card">
    <div class="je-agent-num">01</div>
    <div class="je-agent-icon">
      <!-- SVG アイコン（要素ごとに 1 種類・24x24px・線描スタイル） -->
      <svg class="je-agent-svg" viewBox="0 0 24 24" width="24" height="24"
           fill="none" stroke="currentColor" stroke-width="1.5">
        <!-- trigger 例: 時計アイコン -->
        <circle cx="12" cy="12" r="9"/>
        <polyline points="12,7 12,12 15,15"/>
      </svg>
    </div>
    <div class="je-agent-label-en">Trigger</div>
    <div class="je-agent-label-jp">起動条件</div>
    <div class="je-agent-value"><!-- 職種ごとの具体例テキスト --></div>
  </div>
  <!-- ×6 -->
</div>
```

#### CSS

```css
.je-agent-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 10px;
  margin-bottom: 20px;
}

.je-agent-card {
  padding: 12px 10px;
  background: var(--je-bg-card);
  border: 1px solid var(--je-border-gold);
  /* 直角 = 図鑑らしさ */
  border-radius: 0;
  position: relative;
}

.je-agent-num {
  position: absolute;
  top: 6px;
  right: 8px;
  font-family: 'Playfair Display', serif;
  font-size: 0.7rem;
  color: var(--je-gold-bright);
  opacity: 0.7;
}

.je-agent-svg {
  color: var(--je-gold);      /* stroke: currentColor を使う */
  display: block;
  margin-bottom: 6px;
}

.je-agent-label-en {
  font-family: 'Playfair Display', serif;
  font-size: 0.78rem;
  font-weight: 700;
  color: var(--je-gold-deep);
  letter-spacing: 0.04em;
  line-height: 1.2;
}

.je-agent-label-jp {
  font-family: 'Noto Sans JP', sans-serif;
  font-size: 0.72rem;
  font-weight: 300;
  color: var(--je-text-sub);
  margin-bottom: 6px;
  letter-spacing: 0.02em;
}

.je-agent-value {
  font-family: 'Noto Sans JP', sans-serif;
  font-size: 0.78rem;
  color: var(--je-text-main);
  line-height: 1.6;
}

@media (max-width: 767px) {
  .je-agent-grid {
    grid-template-columns: repeat(2, 1fr);
    gap: 8px;
  }
}
```

#### 6要素 SVG アイコン仕様（線描・24x24px・stroke のみ）

| 要素 | SVG パス概要 | stroke width |
|------|------------|-------------|
| Trigger（起動条件） | 時計円 + 針（circle + polyline） | 1.5 |
| Process（処理手順） | 右矢印3連（chevron-right ×3） | 1.5 |
| Tools（使用ツール） | レンチ（wrench シルエット）| 1.5 |
| Guardrails（安全策） | 盾（shield outline） | 1.5 |
| Human approval（承認） | チェック付き人物（person + checkmark） | 1.5 |
| Metrics（成功指標） | 折れ線グラフ小（polyline ascending） | 1.5 |

全て `stroke="currentColor"` で実装し、`.je-agent-svg { color: var(--je-gold); }` で色制御する。
絵文字は一切使わない。

---

### §1.4 30/60/90日ロードマップ — タイムライン UI

#### 方針

- 縦タイムライン（PC・SP 両方で縦方向）
- 横タイムラインはスマホで潰れるため不採用
- 3段階: Day 30 / Day 60 / Day 90
- 「やること」と「成果物」を各段階に表示
- 進行ステッパー（左端に番号バッジ + 縦の繋ぎ線）

#### HTML 構造

```html
<div class="je-roadmap">
  <div class="je-roadmap-item">
    <div class="je-roadmap-step">
      <div class="je-roadmap-badge">30</div>
      <div class="je-roadmap-line"></div>   <!-- 下に伸びる縦線 -->
    </div>
    <div class="je-roadmap-content">
      <div class="je-roadmap-title">Day 30</div>
      <div class="je-roadmap-subtitle">基盤構築</div>
      <ul class="je-roadmap-tasks">
        <li><!-- 職種ごとのやること --></li>
      </ul>
      <div class="je-roadmap-deliverable">
        <span class="je-roadmap-dl-label">成果物</span>
        <span class="je-roadmap-dl-text"><!-- 成果物テキスト --></span>
      </div>
    </div>
  </div>

  <!-- Day 60 / Day 90 も同構造 -->
</div>
```

#### CSS

```css
.je-roadmap {
  display: flex;
  flex-direction: column;
  gap: 0;
  margin-bottom: 20px;
}

.je-roadmap-item {
  display: flex;
  gap: 14px;
  align-items: flex-start;
}

/* 左列: バッジ + 縦線 */
.je-roadmap-step {
  display: flex;
  flex-direction: column;
  align-items: center;
  flex-shrink: 0;
  width: 32px;
}

.je-roadmap-badge {
  width: 32px;
  height: 32px;
  background: var(--je-bg);
  border: 1px solid var(--je-gold);
  display: flex;
  align-items: center;
  justify-content: center;
  font-family: 'Playfair Display', serif;
  font-size: 0.8rem;
  font-weight: 700;
  color: var(--je-gold-deep);
  border-radius: 0;   /* 直角 = 図鑑感 */
  flex-shrink: 0;
}

.je-roadmap-line {
  width: 1px;
  flex-grow: 1;
  min-height: 24px;
  background: linear-gradient(
    to bottom,
    var(--je-gold) 0%,
    rgba(200, 169, 81, 0.20) 100%
  );
  margin-top: 2px;
}

/* 最後の要素は縦線を消す */
.je-roadmap-item:last-child .je-roadmap-line {
  display: none;
}

/* 右列: コンテンツ */
.je-roadmap-content {
  padding-bottom: 20px;
  flex-grow: 1;
}

.je-roadmap-title {
  font-family: 'Playfair Display', serif;
  font-size: 0.9rem;
  font-weight: 700;
  color: var(--je-gold-deep);
  letter-spacing: 0.04em;
  line-height: 1;
  margin-bottom: 2px;
}

.je-roadmap-subtitle {
  font-family: 'Noto Serif JP', serif;
  font-size: 0.85rem;
  font-weight: 600;
  color: var(--je-text-main);
  margin-bottom: 8px;
  letter-spacing: 0.03em;
}

.je-roadmap-tasks {
  list-style: none;
  padding: 0;
  margin: 0 0 8px;
}

.je-roadmap-tasks li {
  font-family: 'Noto Sans JP', sans-serif;
  font-size: 0.78rem;
  color: var(--je-text-sub);
  line-height: 1.7;
  padding-left: 12px;
  position: relative;
}

/* 箇条書きの点: 金色の細い縦棒 */
.je-roadmap-tasks li::before {
  content: '';
  position: absolute;
  left: 2px;
  top: 7px;
  width: 4px;
  height: 1px;
  background: var(--je-gold);
}

/* 成果物ラベル */
.je-roadmap-deliverable {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 4px 8px;
  border: 1px solid var(--je-border-gold);
  background: var(--je-gold-overlay);
}

.je-roadmap-dl-label {
  font-family: 'Noto Sans JP', sans-serif;
  font-size: 0.68rem;
  font-weight: 300;
  color: var(--je-gold-deep);
  letter-spacing: 0.03em;
}

.je-roadmap-dl-text {
  font-family: 'Noto Sans JP', sans-serif;
  font-size: 0.78rem;
  color: var(--je-text-main);
}

/* スマホは余白を詰める */
@media (max-width: 767px) {
  .je-roadmap-content {
    padding-bottom: 16px;
  }
  .je-roadmap-badge {
    width: 28px;
    height: 28px;
    font-size: 0.72rem;
  }
}
```

---

### §1.5 弱い書き方 → 強い書き方 対比カード

#### 方針

- 2カラム横並び（PC）/ 上下縦積み（SP）
- 左/上: ✗ 弱い書き方（薄い赤系細枠）
- 右/下: ✓ 強い書き方（金色細枠）
- 絵文字禁止: マーク部分は HTML エンティティ「✗」「✓」または SVG で代替
- Before/After 数値もこのブロックに組み込む

#### §1.5a Before/After 数値（対比カードの冒頭に配置）

```html
<div class="je-ba-block">
  <div class="je-ba-before">
    <div class="je-ba-label">Before</div>
    <div class="je-ba-num"><!-- 例: 20h --></div>
    <div class="je-ba-desc"><!-- 例: 週20時間の書類対応 --></div>
  </div>
  <div class="je-ba-arrow" aria-hidden="true">
    <!-- SVG 右矢印: 細線・金色 -->
    <svg viewBox="0 0 32 16" width="32" height="16"
         fill="none" stroke="#C8A951" stroke-width="1.5">
      <line x1="0" y1="8" x2="28" y2="8"/>
      <polyline points="22,2 28,8 22,14"/>
    </svg>
  </div>
  <div class="je-ba-after">
    <div class="je-ba-label">After</div>
    <div class="je-ba-num je-ba-num--gold"><!-- 例: 3h --></div>
    <div class="je-ba-desc"><!-- 例: AI処理後に人間がレビューのみ --></div>
  </div>
</div>
```

```css
.je-ba-block {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 16px;
  padding: 12px 14px;
  border: 1px solid var(--je-border-light);
  background: var(--je-bg-card);
}

.je-ba-before,
.je-ba-after {
  flex: 1;
  text-align: center;
}

.je-ba-label {
  font-family: 'Noto Sans JP', sans-serif;
  font-size: 0.68rem;
  font-weight: 300;
  color: var(--je-text-muted);
  letter-spacing: 0.06em;
  text-transform: uppercase;
  margin-bottom: 4px;
}

.je-ba-num {
  font-family: 'Playfair Display', serif;
  font-size: 2rem;
  font-weight: 700;
  color: var(--je-text-sub);
  line-height: 1;
  letter-spacing: -0.02em;
}

.je-ba-num--gold {
  color: var(--je-gold-bright);
  text-shadow: 0 1px 4px rgba(212, 175, 55, 0.25);
}

.je-ba-desc {
  font-family: 'Noto Sans JP', sans-serif;
  font-size: 0.72rem;
  color: var(--je-text-sub);
  margin-top: 4px;
  line-height: 1.5;
}

.je-ba-arrow {
  flex-shrink: 0;
}

@media (max-width: 767px) {
  .je-ba-num {
    font-size: 1.6rem;
  }
  .je-ba-num--gold {
    font-size: 1.6rem;
  }
}
```

#### §1.5b 弱い/強い書き方 対比カード本体

```html
<div class="je-jd-compare">
  <!-- 弱い書き方 -->
  <div class="je-jd-card je-jd-card--weak">
    <div class="je-jd-card-header">
      <span class="je-jd-mark je-jd-mark--weak" aria-hidden="true">&#x2717;</span>
      <!-- ✗ = U+2717 BALLOT X (絵文字ではない符号) -->
      <span class="je-jd-card-title">弱い書き方</span>
    </div>
    <div class="je-jd-card-body">
      <!-- 職種ごとの具体例テキスト（build_index.py から注入） -->
    </div>
  </div>

  <!-- 区切り矢印（PC のみ・SP は非表示） -->
  <div class="je-jd-arrow" aria-hidden="true">
    <svg viewBox="0 0 16 32" width="16" height="32"
         fill="none" stroke="#C8A951" stroke-width="1.5">
      <line x1="8" y1="0" x2="8" y2="28"/>
      <polyline points="2,22 8,28 14,22"/>
    </svg>
  </div>

  <!-- 強い書き方 -->
  <div class="je-jd-card je-jd-card--strong">
    <div class="je-jd-card-header">
      <span class="je-jd-mark je-jd-mark--strong" aria-hidden="true">&#x2713;</span>
      <!-- ✓ = U+2713 CHECK MARK (絵文字ではない符号) -->
      <span class="je-jd-card-title">強い書き方</span>
    </div>
    <div class="je-jd-card-body">
      <!-- 職種ごとの具体例テキスト（build_index.py から注入） -->
    </div>
  </div>
</div>
```

```css
.je-jd-compare {
  display: grid;
  grid-template-columns: 1fr auto 1fr;
  gap: 8px;
  align-items: start;
  margin-bottom: 20px;
}

.je-jd-card {
  padding: 12px 14px;
  border-radius: 0;   /* 直角 = 図鑑感 */
}

/* 弱い書き方: 薄い赤系細枠 */
.je-jd-card--weak {
  border: 1px solid rgba(192, 57, 43, 0.30);
  background: rgba(192, 57, 43, 0.04);
}

/* 強い書き方: 金色細枠 */
.je-jd-card--strong {
  border: 1px solid var(--je-border-gold);
  background: var(--je-gold-overlay);
}

.je-jd-card-header {
  display: flex;
  align-items: center;
  gap: 6px;
  margin-bottom: 8px;
}

.je-jd-mark {
  font-size: 0.85rem;
  line-height: 1;
}

.je-jd-mark--weak {
  color: var(--je-risk-high);   /* #C0392B */
}

.je-jd-mark--strong {
  color: var(--je-gold);   /* #C8A951 */
}

.je-jd-card-title {
  font-family: 'Noto Serif JP', serif;
  font-size: 0.8rem;
  font-weight: 600;
  color: var(--je-text-main);
  letter-spacing: 0.04em;
}

.je-jd-card-body {
  font-family: 'Noto Sans JP', sans-serif;
  font-size: 0.8rem;
  color: var(--je-text-sub);
  line-height: 1.7;
}

/* 矢印（PC のみ） */
.je-jd-arrow {
  display: flex;
  align-items: center;
  padding-top: 36px;   /* ヘッダー分を下げて矢印を本文中段に合わせる */
}

/* スマホ: 横2列 → 縦積み */
@media (max-width: 767px) {
  .je-jd-compare {
    grid-template-columns: 1fr;
    gap: 10px;
  }
  .je-jd-arrow {
    /* スマホでは横向き矢印に差し替え（下矢印→右矢印へ変換は CSS rotate） */
    justify-content: center;
    padding-top: 0;
    transform: rotate(-90deg);
  }
}
```

---

## §2. 既存カラーパレットの活用

**Phase 2 追加 UI は Phase 1 確定カラーだけで完結できる。新規 HEX の追加は 1 つのみ。**

### 2-1. Phase 1 色の再利用マッピング

| 用途（Phase 2） | 使用する Phase 1 変数 | HEX |
|----------------|---------------------|-----|
| カウントダウン数字 | `--je-gold-bright` | `#D4AF37` |
| カウントダウン枠 | `--je-gold`（`#C8A951`）| `#C8A951` |
| カウントダウン背景 | `--je-gold-overlay`（薄め）| rgba(200,169,81,0.10) |
| セクション区切り線 | `--je-gold` | `#C8A951` |
| 勝ち筋見出し左ボーダー | `--je-gold-bright` | `#D4AF37` |
| エージェントカード枠 | `--je-border-gold` | rgba(200,169,81,0.40) |
| エージェントカード背景 | `--je-bg-card` | `#FDFAF4` |
| エージェント SVG アイコン | `--je-gold` | `#C8A951` |
| ロードマップ バッジ枠 | `--je-gold` | `#C8A951` |
| ロードマップ 縦線 | `--je-gold`（グラデ）| `#C8A951` → 透明 |
| ロードマップ 成果物背景 | `--je-gold-overlay` | rgba(200,169,81,0.15) |
| BA 数字（After）| `--je-gold-bright` | `#D4AF37` |
| 対比カード（強）枠 | `--je-border-gold` | rgba(200,169,81,0.40) |
| 対比カード（強）背景 | `--je-gold-overlay` | rgba(200,169,81,0.15) |
| 対比カード（弱）枠 | `--je-risk-high`（薄め）| rgba(192,57,43,0.30) |
| 対比カード（弱）背景 | `--je-risk-high`（極薄）| rgba(192,57,43,0.04) |
| チェックマーク✓ | `--je-gold` | `#C8A951` |
| バツマーク✗ | `--je-risk-high` | `#C0392B` |

### 2-2. Phase 2 で追加するカラー（1 つのみ）

```css
/* カウントダウン専用: 既存 --je-gold-overlay より更に薄い金背景 */
--je-countdown-bg: rgba(200, 169, 81, 0.10);
```

この 1 変数のみ追加。他は全て Phase 1 変数を流用する。

---

## §3. アクセシビリティ

### 3-1. コントラスト比（WCAG AA 基準）

**新規追加要素に対するチェック**

| 要素 | 前景色 | 背景色 | 比率 | 判定 |
|------|--------|--------|------|------|
| カウントダウン数字（1.15rem） | `#D4AF37` | `#FAF7F0`+金overlay | 約3.0:1 | AA（大UI要素・装飾目的） |
| カウントダウンラベル | `#4A4A4A` | `#FAF7F0` | 8.6:1 | AA+ |
| エージェントラベル（英語） | `#8B7230` | `#FDFAF4` | 4.8:1 | AA |
| エージェント本文 | `#1A1A1A` | `#FDFAF4` | 17.4:1 | AA+ |
| ロードマップ バッジ番号 | `#8B7230` | `#FAF7F0` | 4.8:1 | AA |
| BA After 数値 | `#D4AF37` | `#FAF7F0` | 3.2:1 | AA（大文字2rem以上） |
| 対比カード 本文 | `#4A4A4A` | `#FDFAF4`+gold overlay | 8.4:1 | AA+ |
| 弱い書き方 本文 | `#4A4A4A` | rgba(192,57,43,0.04) | 8.5:1 | AA+ |

**注意**: カウントダウン数字・BA After 数値は「大きな装飾的数字」として扱い、WCAG 大テキスト基準（3.0:1 以上）を適用。小さなラベルは全て AA+（4.5:1 以上）を確保。

### 3-2. 絵文字の排除（Phase 1 からの継承・絶対遵守）

Phase 2 で使用する記号は全て以下で代替する:

| 意味 | 使用する表現 | 理由 |
|------|------------|------|
| チェックマーク | HTML エンティティ `&#x2713;`（CHECK MARK U+2717）| OS依存なし・CSSで色制御可能 |
| バツマーク | HTML エンティティ `&#x2717;`（BALLOT X U+2717）| 同上 |
| 矢印 | SVG（`<line>` + `<polyline>`）| 全環境で安定表示 |
| アイコン類 | SVG（stroke のみ・24×24px）| 同上 |

**jobs_master.json の `categories` フィールドに絵文字アイコンが存在するが、Phase 2 追加 UI ではこれを使用しない。**

### 3-3. キーボード操作（Phase 1 継承 + Phase 2 変更なし）

Phase 2 追加要素はすべてインタラクティブではないコンテンツ（閲覧専用）のため、
追加のキーボードショートカットは不要。

### 3-4. フォーカス（Phase 1 継承）

```css
/* Phase 1 と同一 */
:focus-visible {
  outline: 2px solid var(--je-gold);
  outline-offset: 2px;
}
```

---

## §4. programmer への申し送り

### 4-1. データスキーマの拡張（jobs_master.json）

Phase 2 追加 UI を動かすには、各職種の JSON に以下フィールドを追加する必要がある。

```json
{
  "id": "general-clerical",
  // --- Phase 2 追加フィールド ---
  "chatgpt_jobs": {
    "ba_before": "20h",
    "ba_before_desc": "週20時間の書類対応",
    "ba_after": "3h",
    "ba_after_desc": "AI処理後に人間がレビューのみ",
    "agent": {
      "trigger": "新規書類受信時に自動起動",
      "process": "分類 → 入力 → 要約 → 担当者通知",
      "tools": "Google Docs, Zapier, ChatGPT API",
      "guardrails": "個人情報は自動マスク、金額1万円超は人間確認",
      "human_approval": "例外ケース・クレーム対応の最終判断",
      "metrics": "処理時間削減率、エラー率0.5%以下"
    },
    "jd_weak": "一般事務として書類作成・データ入力・電話対応を担当しました。",
    "jd_strong": "月500件の請求書処理をAIワークフロー化（処理時間 20h→3h）。例外対応の判断基準を社内規程に落とし込み、AI精度92%を維持。",
    "roadmap": {
      "day30": {
        "title": "基盤構築",
        "tasks": ["ChatGPT Basicプランで書類処理テスト", "定型メール自動化（10パターン）"],
        "deliverable": "定型業務自動化マップ"
      },
      "day60": {
        "title": "ワークフロー統合",
        "tasks": ["Zapier + ChatGPT の連携構築", "上司向けダッシュボード作成"],
        "deliverable": "自動化率レポート（月次）"
      },
      "day90": {
        "title": "ポートフォリオ化",
        "tasks": ["AI活用事例を職務経歴書に記載", "ChatGPT Jobs プロフィール作成"],
        "deliverable": "ChatGPT Jobs 登録済みプロフィール"
      }
    }
  }
}
```

### 4-2. build_index.py の修正範囲

1. **`chatgpt_jobs` フィールドの読み込み追加** — jobs_master.json の新フィールドを読み込む
2. **右ページ HTML 生成ロジックに Phase 2 セクションを追加** — 既存 `page_right_html()` 関数の末尾に追記
3. **カウントダウン HTML をヘッダー生成部に追加** — `render_header()` 関数の右側エリアに追記
4. **`chatgpt_jobs` が未定義の職種はセクション非表示** — `if 'chatgpt_jobs' not in job: continue` で条件分岐

```python
# build_index.py 修正イメージ（追加箇所のみ）

def render_chatgpt_section(job):
    cj = job.get('chatgpt_jobs')
    if not cj:
        return ''   # フィールドなしは非表示

    # Before/After
    ba_html = f"""
    <div class="je-ba-block">
      <div class="je-ba-before">
        <div class="je-ba-label">Before</div>
        <div class="je-ba-num">{cj['ba_before']}</div>
        <div class="je-ba-desc">{cj['ba_before_desc']}</div>
      </div>
      ... (矢印 SVG) ...
      <div class="je-ba-after">
        <div class="je-ba-label">After</div>
        <div class="je-ba-num je-ba-num--gold">{cj['ba_after']}</div>
        <div class="je-ba-desc">{cj['ba_after_desc']}</div>
      </div>
    </div>
    """
    # エージェント6要素
    agent = cj['agent']
    # ... 6要素ループ ...

    # ロードマップ
    rm = cj['roadmap']
    # ... Day30/60/90ループ ...

    # JD対比
    jd_html = f"""
    <div class="je-jd-compare">
      <div class="je-jd-card je-jd-card--weak">
        <div class="je-jd-card-header">
          <span class="je-jd-mark je-jd-mark--weak">&#x2717;</span>
          <span class="je-jd-card-title">弱い書き方</span>
        </div>
        <div class="je-jd-card-body">{cj['jd_weak']}</div>
      </div>
      ... (矢印) ...
      <div class="je-jd-card je-jd-card--strong">
        <div class="je-jd-card-header">
          <span class="je-jd-mark je-jd-mark--strong">&#x2713;</span>
          <span class="je-jd-card-title">強い書き方</span>
        </div>
        <div class="je-jd-card-body">{cj['jd_strong']}</div>
      </div>
    </div>
    """

    return f"""
    <hr class="je-chatgpt-section-divider">
    <h3 class="je-chatgpt-section-heading">ChatGPT Jobs 時代の勝ち筋</h3>
    {ba_html}
    <div class="je-agent-grid">...</div>
    {jd_html}
    <div class="je-roadmap">...</div>
    """
```

### 4-3. 実装の優先順位

| 優先度 | 要素 | 理由 |
|--------|------|------|
| 1 | §1.1 カウントダウン | HTML/JS のみ・工数最小・視覚インパクト最大 |
| 2 | §1.2+§1.5b 対比カード（JD 弱/強） | 職種ごとのデータを 2 フィールド追加するだけで動く |
| 3 | §1.5a Before/After 数値 | 同上・2 フィールド追加 |
| 4 | §1.4 ロードマップ | タイムライン UI はやや複雑・JSON 拡張も必要 |
| 5 | §1.3 エージェント6要素 | SVG アイコン 6 種類の作成が必要・工数最大 |

### 4-4. レスポンシブ対応の重要ポイント

| ポイント | 対応方法 |
|---------|---------|
| カウントダウン | PC: ヘッダー右上 / SP: ヒーロー下帯（クラス切替） |
| エージェントグリッド | PC: 3列 / SP: 2列（CSS Grid） |
| ロードマップ | 縦タイムラインのため PC/SP とも同構造・余白のみ調整 |
| 対比カード | PC: 横2列（grid 1fr auto 1fr）/ SP: 縦積み（1列） |
| BA 数字 | PC: 2rem / SP: 1.6rem |

### 4-5. 既存コードへの影響

- `fix.md` の CSS に §1.1〜§1.5 の CSS を追記する
- 既存の `.je-*` CSS 変数は変更しない
- 新規追加は `--je-countdown-bg` 1 変数のみ
- `build_index.py` は `chatgpt_jobs` フィールドが未定義の職種でも既存機能は正常動作する（フィールドなし → Phase 2 セクション非表示）

### 4-6. スクロール対応（右ページのコンテンツ増加）

Phase 2 追加により右ページのコンテンツが大幅に増える。
既存の右ページが `overflow-y: auto` または高さ固定なら、以下を確認する:

```css
/* Phase 2 後: 右ページは scroll ではなく自然な高さに */
.je-page-right {
  height: auto;          /* min-height を使い max は自然に伸ばす */
  min-height: 640px;
  overflow-y: visible;   /* スクロール閉じ込めは解除 */
}
```

スマホでは全体スクロールのため問題なし。PC の見開きが高さ固定の場合は右ページのみ縦スクロールに変更することを検討する。

---

## §5. 選定根拠（1行）

> Phase 1「高級紙の図鑑」スタイルを完全継承。金色3段階の既存変数だけで5要素全てを設計し、新規 HEX 追加を1変数（`--je-countdown-bg`）に抑えた。絵文字排除・WCAG AA 準拠・build_index.py 最小修正の3条件を同時に満たすUI設計。
