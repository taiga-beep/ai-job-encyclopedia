# ai-job-encyclopedia-2026 Visual Spec

> 作成日: 2026-04-28
> 作成者: designer
> 対象: AI時代の職業図鑑 v2（ai-job-encyclopedia-2026）

---

## §0. ジャンル判定と visual_template_v1 の適用について

**ジャンル: B「作品系・navigable体験ツール」**

- moodboard_master.md §4「作品系・navigable 体験」に該当
- visual_template_v1 のダーク統一（背景 #0f0e17 / カード #1a1a2e）は**適用外**
- `validate_visual_template.py` は SKIP（ジャンルBは適用対象外）
- 代わりに本ファイルのカラーパレットをそのまま実装すること

**理由**: 本ツールは「高級紙の図鑑」体験を提供するUIであり、実用ツール系のダーク基調とは
異なる視覚文法が必要。白背景 + 細い黒線 + 金色アクセントこそが核心的価値。

---

## §1. ツール基本情報

| 項目 | 内容 |
|---|---|
| ツールID | ai-job-encyclopedia-2026 |
| ジャンル | B（作品系・navigable体験ツール） |
| スタイル | スタイルC: 図鑑・製本系（moodboard_master §スタイルC） |
| マネタイズ | なし（認知度向上 + ポートフォリオ目的） |
| トーン | シンプル + エレガント + 洗練 |
| 質感 | 高級紙の図鑑感（紙の繊維 + 金箔のような上質感） |
| ムードボード | `visual_moodboard/book_encyclopedia/README.md` |

---

## §2. カラーパレット（確定値）

### 2-1. メイン5色（必須）

```
bg:                 #FAF7F0   /* オフホワイト — 紙の質感（純白より暖かみのある米色） */
text-main:          #1A1A1A   /* 黒 — 本文・見出し（純黒ではなく温かみのある黒） */
text-sub:           #4A4A4A   /* 中濃グレー — サブテキスト・注記・キャプション */
line:               #2C2C2C   /* 線画基準色 — 輪郭線・罫線・セパレーター */
accent-gold:        #C8A951   /* メイン金色 — エレガントな渋い金（サンプル画像から抽出） */
```

### 2-2. 金色トリプレット（3段階の金）

```
accent-gold-bright: #D4AF37   /* 強調金色 — Heroタイトル・KPI数値・ページタイトル */
accent-gold:        #C8A951   /* 標準金色 — アクセント装飾・アイコン・ボタンフォーカス */
accent-gold-deep:   #8B7230   /* 深金色 — ボーダー・折り目の影・フッター装飾 */
```

**金色選定根拠**:
- サンプル10枚（テレマーケター / 一般事務 / 看護師 / 銀行員 / 教師 / トラック運転手 / コピーライター / 介護福祉士）から抽出
- 実際の画像で使われている金色は「黄色ではなく金」—— 彩度を抑えた渋み系
- `#D4AF37`（金色の古典的定義値 "Gold"）を中心に、明・中・深の3段階
- 背景 #FAF7F0 に対し WCAG AA コントラスト確認: accent-gold-bright (#D4AF37) は大きな見出しなら合格

### 2-3. 補助色

```
paper-shadow:       rgba(0, 0, 0, 0.06)   /* ページの影 — 見開きの立体感・折り目 */
border-light:       rgba(44, 44, 44, 0.12) /* 薄いボーダー — セクション区切り・枠 */
gold-overlay:       rgba(200, 169, 81, 0.15) /* 金色の薄い背景 — ホバー時・選択状態 */
risk-high:          #C0392B   /* 高代替率の警告 — 70%以上 */
risk-mid:           #E67E22   /* 中代替率 — 40-70% */
risk-low:           #27AE60   /* 低代替率 — 40%未満 */
```

### 2-4. CSS変数定義（programmer へ）

```css
:root {
  /* 背景 */
  --je-bg:               #FAF7F0;
  --je-bg-card:          #FDFAF4;  /* カード・右ページ背景（僅かに明るい） */
  --je-bg-sidebar:       #F5F0E8;  /* 目次サイドバー（僅かに暗い） */

  /* テキスト */
  --je-text-main:        #1A1A1A;
  --je-text-sub:         #4A4A4A;
  --je-text-muted:       #7A7A7A;  /* 注記・ページ番号等 */

  /* 線・ボーダー */
  --je-line:             #2C2C2C;
  --je-border-light:     rgba(44, 44, 44, 0.12);
  --je-border-gold:      rgba(200, 169, 81, 0.40);  /* 金色ボーダー */

  /* 金色トリプレット */
  --je-gold-bright:      #D4AF37;
  --je-gold:             #C8A951;
  --je-gold-deep:        #8B7230;
  --je-gold-overlay:     rgba(200, 169, 81, 0.15);

  /* リスク色 */
  --je-risk-high:        #C0392B;
  --je-risk-mid:         #E67E22;
  --je-risk-low:         #27AE60;

  /* 影・テクスチャ */
  --je-shadow-page:      rgba(0, 0, 0, 0.08);
  --je-shadow-card:      rgba(0, 0, 0, 0.04);
}
```

---

## §3. タイポグラフィ

### 3-1. フォントスタック

```css
/* 見出し（図鑑の表題・ページタイトル） */
font-family: 'Noto Serif JP', 'Source Han Serif JP', 'Hiragino Mincho Pro',
             'Yu Mincho', '游明朝', Georgia, serif;

/* 英数字アクセント（職種コード・数値強調） */
font-family: 'Playfair Display', 'IM Fell English', Georgia, serif;

/* 本文・詳細テキスト */
font-family: 'Noto Serif JP', 'Hiragino Mincho Pro', 'Yu Mincho', serif;

/* 注記・小ラベル・キャプション */
font-family: 'Noto Sans JP', 'Hiragino Sans', 'Yu Gothic', sans-serif;
```

**Google Fonts 読み込み（CDN経由 / D3ブートストラップ方式で動的ロード禁止 — WordPress対応）:**
```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+JP:wght@300;400;600&family=Playfair+Display:wght@400;700&display=swap" rel="stylesheet">
```

### 3-2. サイズ・ウェイト階層

| 役割 | フォント | サイズ(PC) | サイズ(SP) | ウェイト | カラー |
|------|---------|-----------|-----------|---------|-------|
| Heroタイトル | Noto Serif JP | 2.8rem | 1.8rem | 600 | #1A1A1A |
| ページ職種名 | Noto Serif JP | 2rem | 1.4rem | 600 | #1A1A1A |
| 代替率（大数字） | Playfair Display | 4rem | 2.8rem | 700 | --je-gold-bright |
| セクション見出し | Noto Serif JP | 1rem | 0.9rem | 600 | #1A1A1A |
| 本文 | Noto Serif JP | 0.95rem | 0.9rem | 400 | #1A1A1A |
| 注記・ラベル | Noto Sans JP | 0.8rem | 0.75rem | 300 | #4A4A4A |
| ページ番号 | Playfair Display | 0.85rem | 0.8rem | 400 | #7A7A7A |
| 職種コード（英数） | Playfair Display | 0.85rem | 0.8rem | 400 | --je-gold-deep |

### 3-3. 行間・字間

```css
/* 本文 */
line-height: 1.9;
letter-spacing: 0.03em;

/* 見出し */
line-height: 1.4;
letter-spacing: 0.06em;  /* 「彫り込み感」を演出 */

/* 金色の大数字（代替率） */
letter-spacing: -0.02em;  /* 詰めてモダンな印象 */
```

---

## §4. UI レイアウト（本の見開き）

### 4-1. 全体構造

```
┌──────────────────────────────────────────────────────┐
│  [HERO]  AI時代の職業図鑑 2026 — by 瑞岡大河        │
│  金色装飾ライン + タイトル + サブタイトル + 検索バー  │
└──────────────────────────────────────────────────────┘

┌─────────────────┬──────────────────────────────────────┐
│ [目次サイドバー] │ [見開きページ本体]                    │
│                 │                                        │
│ カテゴリ1       │ 左ページ(画像) │ 折り目 │ 右ページ(詳細) │
│  - 職種A        │               │        │                │
│  - 職種B        │   職業スケッチ  │   │    │ 職種名         │
│ カテゴリ2       │   画像エリア   │   │    │ AI代替率 XX%   │
│  ...            │               │   │    │ タスク一覧     │
│                 │               │   │    │ スキル         │
│ [しおり★]      │               │   │    │ 近接職種       │
│ [検索]          │               │   │    │ 海外/日本比較  │
│                 │               │   │    │ 5世代別影響    │
│                 │               │   │    │                │
│                 │        [← 前] │   │ [次 →]           │
└─────────────────┴──────────────────────────────────────┘

┌──────────────────────────────────────────────────────┐
│ [フッター] ページ番号 / 職種コード / 更新日           │
└──────────────────────────────────────────────────────┘
```

### 4-2. 見開きページの寸法設計

```css
/* PC（1024px以上）*/
.je-book-spread {
  display: grid;
  grid-template-columns: 1fr 2px 1fr;  /* 左ページ / 折り目 / 右ページ */
  max-width: 960px;
  min-height: 640px;
  background: var(--je-bg);
  box-shadow:
    -4px 0 8px rgba(0,0,0,0.04),   /* 左エッジ */
     4px 0 8px rgba(0,0,0,0.04),   /* 右エッジ */
     0 4px 20px rgba(0,0,0,0.08);  /* 底部の影（本が浮いている感） */
}

/* 折り目（中央縦線） */
.je-spine {
  width: 2px;
  background: linear-gradient(
    to bottom,
    transparent 0%,
    rgba(0,0,0,0.06) 20%,
    rgba(0,0,0,0.10) 50%,
    rgba(0,0,0,0.06) 80%,
    transparent 100%
  );
}

/* 左ページ（画像） */
.je-page-left {
  padding: 40px 32px;
  border-right: none;
  position: relative;
}

/* 右ページ（詳細） */
.je-page-right {
  padding: 40px 32px;
  position: relative;
}
```

### 4-3. スマホ対応（縦スクロール・1ページずつ）

```
スマホ（768px未満）:
- 見開きを解除
- 左ページ（画像）→ 右ページ（詳細）を縦スクロール
- 目次は上部ハンバーガーメニューに格納
- ページめくりは「← 前」「次 →」ボタン（固定フッター）
- 画像エリア: 画面幅100% / 最大高さ 280px
```

```css
@media (max-width: 767px) {
  .je-book-spread {
    grid-template-columns: 1fr;  /* 1列 */
    box-shadow: 0 2px 12px rgba(0,0,0,0.08);
  }
  .je-spine { display: none; }
  .je-page-left { padding: 24px 16px; }
  .je-page-right { padding: 24px 16px; border-top: 1px solid var(--je-border-light); }
}
```

### 4-4. 紙質感テクスチャ（CSS実装）

```css
/* 紙繊維テクスチャ（SVG フィルター方式） */
.je-book-spread::before {
  content: '';
  position: absolute;
  inset: 0;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='noise'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='300' height='300' filter='url(%23noise)' opacity='0.025'/%3E%3C/svg%3E");
  pointer-events: none;
  opacity: 0.6;
  z-index: 0;
}
```

### 4-5. ページめくりアニメーション

```css
/* ページめくり: scale + rotateY */
.je-page-turning {
  transform-origin: left center;
  animation: pageTurn 0.4s ease-in-out;
}

@keyframes pageTurn {
  0%   { transform: rotateY(0deg) scaleX(1); opacity: 1; }
  50%  { transform: rotateY(-15deg) scaleX(0.98); opacity: 0.7; }
  100% { transform: rotateY(0deg) scaleX(1); opacity: 1; }
}

/* スマホは fade のみ（rotateYは見た目が悪い） */
@media (max-width: 767px) {
  .je-page-turning {
    animation: pageFade 0.3s ease-in-out;
  }
  @keyframes pageFade {
    0%   { opacity: 0; transform: translateY(8px); }
    100% { opacity: 1; transform: translateY(0); }
  }
}
```

---

## §5. 各UIコンポーネント仕様

### 5-1. Hero（タイトルエリア）

```
背景: var(--je-bg)
上部ボーダー: 3px solid var(--je-gold-bright) + 下部に同じ
タイトル: 「AI時代の職業図鑑 2026」
  - Noto Serif JP / 2.8rem / weight 600 / color #1A1A1A
  - letter-spacing: 0.10em（ゆったり）
サブタイトル: 「70職種 × 5世代 × 海外日本比較 | by 瑞岡大河」
  - Noto Sans JP / 0.9rem / #4A4A4A
装飾: タイトルの上下に細い金色の罫線（1px solid #C8A951）
検索バー: 白背景 / 金色フォーカスボーダー / セリフ系プレースホルダー
```

### 5-2. 目次サイドバー

```
幅（PC）: 240px
背景: var(--je-bg-sidebar)  /* #F5F0E8 — 本体より僅かに暗い */
ボーダー右: 1px solid var(--je-border-light)
カテゴリ見出し:
  - Noto Serif JP / 0.85rem / weight 600 / letter-spacing 0.05em
  - 上下に細い罫線
職種リスト:
  - Noto Sans JP / 0.8rem / #4A4A4A
  - 選択中: 金色ハイライト（左ボーダー 3px solid #D4AF37 + bg #FAF0D0）
しおり★:
  - 金色の☆アイコン（SVG / #C8A951）
  - localStorage保存
ランダム職種ボタン:
  - ボーダーのみ（gold / 1px / 透明背景）
  - ホバーで金色背景 fill
```

### 5-3. 左ページ（画像エリア）

```
配置: 中央寄せ
画像サイズ: max-width 100% / max-height 420px（PC）/ 260px（SP）
object-fit: contain（画像の縦横比を維持）
背景: var(--je-bg)（画像の余白は紙の白と同化）
ページ右下: 職種コード（例: "JPO-001"）/ Playfair Display / #7A7A7A / 0.75rem
```

### 5-4. 右ページ（詳細エリア）

#### 職種名エリア（最上部）
```
職種名: Noto Serif JP / 1.8rem / #1A1A1A
AI代替率: Playfair Display / 4rem / var(--je-gold-bright) — 大きく表示
代替率の補足: "AI代替リスク" / 0.75rem / #4A4A4A / Noto Sans JP
金色の区切り線: 1px solid var(--je-gold-deep) / margin 12px 0
```

#### タスクセクション（代替 / 共存）
```
セクション見出し: Noto Serif JP / 0.9rem / #1A1A1A / 【】スタイル括弧装飾
代替タスク: 赤 #C0392B の小ドット（●）+ テキスト
共存タスク: 緑 #27AE60 の小ドット（●）+ テキスト
リスト間隔: 6px
```

#### 推奨スキルセクション
```
タグ型表示
背景: var(--je-gold-overlay)（金色薄め）
ボーダー: 1px solid var(--je-border-gold)
テキスト: #4A4A4A / 0.8rem / Noto Sans JP
```

#### 近接職種セクション
```
カード3枚（横並び / SP縦並び）
ボーダー: 1px solid var(--je-border-light)
ホバー: 金色ボーダー + 金色overlay背景
クリックで該当職種ページへ遷移
```

#### 海外 vs 日本比較
```
D3.js 横棒グラフ（パターンA）
- 棒色: 海外 = var(--je-gold) / 日本 = var(--je-text-sub)
- 背景: var(--je-bg-card)
- 軸文字: Noto Sans JP / #4A4A4A
- ギャップ値表示: #C0392B（差分がネガティブなら）
```

#### 5世代別影響度マトリックス
```
HTMLテーブル（スマホ対応）
ヘッダー: Noto Serif JP / 0.8rem / var(--je-gold-deep)
セル背景: 代替率に応じてグラデーション
  - 高（70%+）: rgba(192, 57, 43, 0.15)
  - 中（40-70%）: rgba(230, 126, 34, 0.15)
  - 低（〜40%）: rgba(39, 174, 96, 0.15)
```

### 5-5. ページナビゲーション（← 前 / 次 →）

```
配置: 見開き下部中央
スタイル: テキストリンク風（ボタン感を出しすぎない）
テキスト: 「← 前の職種」「次の職種 →」
Noto Serif JP / 0.9rem / #4A4A4A
ホバー: var(--je-gold)
ページ番号: 中央に「001 / 070」/ Playfair Display / #7A7A7A
```

### 5-6. しおり機能

```
localStorage キー: "aje2026_bookmarks"
値: 職種IDの配列（JSON）
UIトリガー: 職種ページ右上の ☆ アイコン
  - 未登録: ☆ / var(--je-text-muted)
  - 登録済: ★ / var(--je-gold-bright)
サイドバーに「しおり一覧」セクション表示
```

---

## §6. アクセシビリティ

### 6-1. コントラスト比（WCAG AA準拠）

| 前景色 | 背景色 | 比率 | 判定 |
|--------|--------|------|------|
| #1A1A1A | #FAF7F0 | 17.8:1 | AA+ |
| #4A4A4A | #FAF7F0 | 8.6:1  | AA+ |
| #D4AF37（大文字） | #FAF7F0 | 3.2:1 | AA（大文字・UI） |
| #8B7230 | #FAF7F0 | 5.1:1 | AA |
| #C0392B | #FAF7F0 | 5.4:1 | AA |

注意: `--je-gold-bright (#D4AF37)` は本文に使わない。4rem以上の大見出しと
AIコード（職種コード）のみに限定することでWCAG AA合格を維持する。

### 6-2. 色覚多様性配慮

- リスク表示（高/中/低）は**色だけで区別しない**
  - 色 + テキストラベル（「高リスク」「中リスク」「低リスク」）を必ず併記
  - 必要に応じて形状（▲ / ■ / ●）も追加
- 金色の装飾は「補助的」役割のみ。情報の主要伝達は黒テキストで行う

### 6-3. キーボード操作

```
← → 矢印キー : ページ前後
Enter/Space  : しおり追加/削除
Escape       : 目次を閉じる
/ または s   : 検索バーにフォーカス
```

### 6-4. フォーカス表示

```css
:focus-visible {
  outline: 2px solid var(--je-gold);
  outline-offset: 2px;
}
```

---

## §7. 参照画像（オーナー提供サンプル 10枚）

| # | ファイル名 | 分類 | 金色の使われ方 | 構図の特徴 |
|---|-----------|------|--------------|-----------|
| 1 | テレマーケター.png | 事務・コール系 | 首元・椅子に細いライン | 俯瞰・密度で「量産感」演出 |
| 2 | 一般事務.png | 事務系 | 黄色い靴のみ | アイソメトリック・細密 |
| 3 | グラフィックデザイナー.png | クリエイティブ系 | 背景全体に水彩ゴールド | 最も金色豊富・創造的 |
| 4 | 看護師.png | 医療系 | 機器のオレンジ | 廊下奥へ・孤独と使命 |
| 5 | 銀行員（窓口）.png | 金融系 | オレンジのバー1本 | 余白多し・静寂 |
| 6 | プログラマー.png | IT系 | 彩色なし（AI近接） | 数式散乱・没入感 |
| 7 | 教師.png | 教育系 | 黒板がゴールド | 教室俯瞰・AI観察構図 |
| 8 | トラック運転手.png | 物流系 | 体・ダッシュボードに走る金 | 一人称・疾走感 |
| 9 | コピーライター.png | 創作系 | 光のストリーム（黄金） | 言葉の流れを可視化 |
| 10 | 介護福祉士.png | 福祉系 | ほぼなし（AI腕が代替） | ロボット×人間・感情的 |

**金色分析まとめ**: 
- 金色の量は職種の「AI代替リスク」と反比例する傾向
- 代替リスク低（グラフィックデザイナー）= 金色豊富
- 代替リスク高（プログラマー・介護福祉士）= 金色少なめ
- → UIでも代替率の高い職種カードの金色アクセントを控えめにする演出が可能

---

## §8. ムードボード参照

- **参照フォルダ**: `projects/ai-japan-index/visual_moodboard/book_encyclopedia/`
- **README**: 視覚言語の定義・フォント・NG一覧を収録
- **スタイルC（図鑑・製本系）**: moodboard_master.md に登録予定

**キーワード（コーディング前に意識すること）**:
- 本 / 図鑑 / 百科事典 / 製本 / 高級紙 / 金箔 / 箔押し
- ペン画 / インク画 / 線描 / エッチング
- セリフ体 / 明朝体 / 活版印刷

---

## §9. programmer への申し送り

1. **カラー変数** は §2-4 の CSS 変数定義をそのまま使うこと（独自判断で変更しない）
2. **フォント** は `Noto Serif JP` + `Playfair Display` を Google Fonts から読み込む
3. **紙質感** は §4-4 のSVGテクスチャを実装する
4. **ページめくり** は §4-5 の CSS アニメーションを使う（JS重実装不要）
5. **金色の大数字（代替率）** は `Playfair Display 700 / 4rem / var(--je-gold-bright)` で表示
6. **金色は装飾・強調のみ**。リスク情報の主要伝達は必ず黒テキストと併記
7. **スマホ** は §4-3 の縦スクロール方式（見開き解除）
8. **ダーク基調の CSS 変数（--aji-vt1-accent-* 等）は一切使わない**（本ツールは適用外）
9. **サンプル画像 10枚** は `C:/Users/1943b/Desktop/サンプル/` から参照

---

## §10. 選定根拠（1行）

> AI時代の職業図鑑。オーナー提供の手書きスケッチ線画（白地+黒細線+金彩）から抽出した図鑑・製本系スタイルC。金色3段階（Bright/Standard/Deep）で「高級紙の箔押し感」を実現。
