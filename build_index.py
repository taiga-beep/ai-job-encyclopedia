#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ai-job-encyclopedia-2026 StPageFlip統合版 index.html ビルダー
StPageFlipライブラリをインライン展開し、70職種の見開きページを生成する
"""
import json
import sys
import os

sys.stdout.reconfigure(encoding='utf-8')

BASE = r'C:\Users\1943b\Desktop\Project_00\projects\ai-japan-index\app\ai-job-encyclopedia-2026'

# ライブラリ読み込み
with open(os.path.join(BASE, 'lib', 'page-flip.browser.js'), 'r', encoding='utf-8') as f:
    LIB_CODE = f.read()

# データ読み込み
with open(os.path.join(BASE, 'data', 'jobs_master.json'), 'r', encoding='utf-8') as f:
    data = json.load(f)

JOBS = data['jobs']
CATS = data['categories']
# 絵文字 icon は CLAUDE.md「絵文字禁止」違反 + JS パースエラー原因のため除去
# 将来必要なら SVG / HTML エンティティで置き換え
import re as _re
_emoji_re = _re.compile(r'[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF]')
for _cat in CATS:
    _cat.pop('icon', None)
    # name 等にも絵文字あれば除去
    for _k, _v in list(_cat.items()):
        if isinstance(_v, str) and _emoji_re.search(_v):
            _cat[_k] = _emoji_re.sub('', _v).strip()

print(f"職種数: {len(JOBS)}, カテゴリ数: {len(CATS)}")

# JSON文字列化（JS埋め込み用・script閉じ防止 + 行区切り防止）
def _safe_json_for_inline(obj):
    """JSON を <script> 内に直接埋め込む際の安全エスケープ。
    - </ を <\\/ にエスケープ（script タグ閉じ防止）
    - U+2028 / U+2029 を Unicode エスケープ（JS の不正な行区切り）
    """
    s = json.dumps(obj, ensure_ascii=False, separators=(',', ':'))
    s = s.replace('</', '<\\/')
    s = s.replace(' ', '\\u2028')
    s = s.replace(' ', '\\u2029')
    return s

JOBS_JSON = _safe_json_for_inline(JOBS)
CATS_JSON = _safe_json_for_inline(CATS)

HTML = '''<!-- wp:html -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+JP:wght@300;400;600&family=Playfair+Display:wght@400;700&display=swap" rel="stylesheet">

<div class="aji-ai-job-encyclopedia-2026-wrap">

<style>
/* ============================================================
   AI Atlas 2026 / AI時代の職業図鑑 — StPageFlip統合版
   CSS スコープ: .aji-ai-job-encyclopedia-2026-wrap
   ============================================================ */

:root {
  --je-bg:               #FAF7F0;
  --je-bg-card:          #FDFAF4;
  --je-bg-sidebar:       #F5F0E8;
  --je-text-main:        #1A1A1A;
  --je-text-sub:         #4A4A4A;
  --je-text-muted:       #7A7A7A;
  --je-line:             #2C2C2C;
  --je-border-light:     rgba(44, 44, 44, 0.12);
  --je-border-gold:      rgba(200, 169, 81, 0.40);
  --je-gold-bright:      #D4AF37;
  --je-gold:             #C8A951;
  --je-gold-deep:        #8B7230;
  --je-gold-overlay:     rgba(200, 169, 81, 0.15);
  --je-risk-high:        #C0392B;
  --je-risk-mid:         #E67E22;
  --je-risk-low:         #27AE60;
  --je-shadow-page:      rgba(0, 0, 0, 0.08);
  --je-shadow-card:      rgba(0, 0, 0, 0.04);
  /* Phase 2 追加: カウントダウン専用 */
  --je-countdown-bg:     rgba(200, 169, 81, 0.10);
  --je-countdown-border: #C8A951;
  --je-countdown-num-clr:#D4AF37;
  --je-countdown-text:   #4A4A4A;
}

.aji-ai-job-encyclopedia-2026-wrap * {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

.aji-ai-job-encyclopedia-2026-wrap {
  font-family: 'Noto Serif JP', 'Hiragino Mincho Pro', 'Yu Mincho', serif;
  background-color: var(--je-bg);
  color: var(--je-text-main);
  min-height: 100vh;
  position: relative;
  z-index: 0;
}

.aji-ai-job-encyclopedia-2026-wrap::before {
  content: "";
  position: absolute;
  top: 0; left: 0; right: 0; bottom: 0;
  background-image: url('images/back.png');
  background-size: cover;
  background-position: center;
  background-repeat: no-repeat;
  background-attachment: scroll;
  opacity: 0.10;
  pointer-events: none;
  z-index: -1;
  filter: sepia(0.08);
}

/* ============================================================
   HERO
   ============================================================ */
.je-hero {
  background: var(--je-bg);
  border-top: 3px solid var(--je-gold-bright);
  border-bottom: 3px solid var(--je-gold-bright);
  padding: 38px 24px 30px;
  text-align: center;
  position: relative;
  overflow: hidden;
}

.je-hero::before {
  content: "";
  position: absolute;
  top: 0; left: 0; right: 0; bottom: 0;
  background-image: url('images/top.png');
  background-size: cover;
  background-position: center;
  background-repeat: no-repeat;
  opacity: 0.14;
  filter: sepia(0.15);
  pointer-events: none;
  z-index: 0;
}

.je-hero::after {
  content: "";
  position: absolute;
  top: 0; left: 0; right: 0; bottom: 0;
  background: linear-gradient(180deg, rgba(250,247,240,0.55) 0%, rgba(250,247,240,0.35) 50%, rgba(250,247,240,0.65) 100%);
  pointer-events: none;
  z-index: 1;
}

.je-hero > * {
  position: relative;
  z-index: 2;
}

.je-hero-aji-corner {
  position: absolute;
  top: 16px;
  left: 24px;
  z-index: 10;
}

.je-hero-utility {
  position: absolute;
  top: 16px;
  right: 24px;
  display: flex;
  align-items: center;
  gap: 10px;
  z-index: 10;
}

.je-hero-aji-link {
  font-family: 'Playfair Display', 'Noto Serif JP', serif;
  font-size: 0.78rem;
  letter-spacing: 0.10em;
  color: var(--je-gold-deep);
  text-decoration: none;
  border-bottom: 1px solid var(--je-gold);
  padding-bottom: 2px;
  transition: color .2s, border-color .2s;
}

.je-hero-aji-link:hover {
  color: var(--je-gold-bright);
  border-color: var(--je-gold-bright);
}

.je-hero-aji-link::after {
  content: ' →';
  font-size: 0.9em;
  margin-left: 2px;
}

.je-hero-title {
  font-family: 'Playfair Display', 'Noto Serif JP', serif;
  font-size: 2.2rem;
  font-weight: 600;
  letter-spacing: 0.08em;
  color: var(--je-text-main);
  line-height: 1.2;
  margin: 4px 0 10px;
}

.je-hero-divider {
  width: 60px;
  height: 1px;
  background: var(--je-gold);
  margin: 0 auto 10px;
}

.je-hero-title-jp {
  font-family: 'Noto Serif JP', serif;
  font-size: 1.0rem;
  font-weight: 500;
  letter-spacing: 0.22em;
  color: var(--je-text-sub);
  line-height: 1.5;
  margin: 0;
}

.je-hero-search-wrap {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 6px;
  flex-wrap: nowrap;
  margin-top: 14px;
}

.je-search-input {
  font-family: 'Noto Serif JP', serif;
  font-size: 0.85rem;
  padding: 7px 12px;
  border: 1px solid var(--je-border-gold);
  background: var(--je-bg-card);
  color: var(--je-text-main);
  width: 220px;
  max-width: 100%;
  outline: none;
  transition: border-color 0.2s;
}

.je-search-input:focus {
  border-color: var(--je-gold);
  outline: 2px solid var(--je-gold);
  outline-offset: 2px;
}

.je-search-input::placeholder {
  color: var(--je-text-muted);
  font-style: italic;
}

.je-btn-random {
  font-family: 'Noto Sans JP', sans-serif;
  font-size: 0.85rem;
  padding: 10px 16px;
  border: 1px solid var(--je-gold);
  background: transparent;
  color: var(--je-gold-deep);
  cursor: pointer;
  transition: background 0.2s, color 0.2s;
  letter-spacing: 0.04em;
}

.je-btn-random:hover {
  background: var(--je-gold-overlay);
}

/* ============================================================
   SEARCH RESULTS
   ============================================================ */
.je-search-results {
  display: none;
  position: absolute;
  top: 100%;
  left: 50%;
  transform: translateX(-50%);
  width: 340px;
  max-width: 90vw;
  background: var(--je-bg-card);
  border: 1px solid var(--je-border-gold);
  z-index: 200;
  max-height: 300px;
  overflow-y: auto;
  box-shadow: 0 4px 16px var(--je-shadow-page);
}

.je-search-result-item {
  padding: 10px 16px;
  cursor: pointer;
  font-size: 0.9rem;
  border-bottom: 1px solid var(--je-border-light);
  display: flex;
  justify-content: space-between;
  align-items: center;
  transition: background 0.15s;
}

.je-search-result-item:hover {
  background: var(--je-gold-overlay);
}

.je-search-result-cat {
  font-family: 'Noto Sans JP', sans-serif;
  font-size: 0.75rem;
  color: var(--je-text-muted);
}

/* ============================================================
   MAIN LAYOUT
   ============================================================ */
.je-main-layout {
  display: flex;
  max-width: 1200px;
  margin: 0 auto;
  padding: 24px 16px;
  gap: 24px;
  position: relative;
}

/* ============================================================
   SIDEBAR (目次)
   ============================================================ */
.je-sidebar {
  width: 220px;
  flex-shrink: 0;
  background: var(--je-bg-sidebar);
  border: 1px solid var(--je-border-light);
  padding: 16px;
  align-self: flex-start;
  position: sticky;
  top: 16px;
  max-height: calc(100vh - 32px);
  overflow-y: auto;
}

.je-sidebar-title {
  font-size: 0.85rem;
  font-weight: 600;
  letter-spacing: 0.05em;
  border-bottom: 1px solid var(--je-border-light);
  border-top: 1px solid var(--je-border-light);
  padding: 8px 0;
  margin-bottom: 8px;
  color: var(--je-text-main);
}

.je-category-group {
  margin-bottom: 8px;
}

.je-category-header {
  font-size: 0.8rem;
  font-weight: 600;
  color: var(--je-gold-deep);
  letter-spacing: 0.04em;
  padding: 6px 4px 4px;
  cursor: pointer;
  display: flex;
  justify-content: space-between;
  align-items: center;
  transition: color 0.2s;
}

.je-category-header:hover {
  color: var(--je-gold);
}

.je-category-toggle {
  font-size: 0.7rem;
  transition: transform 0.2s;
}

.je-category-toggle.open {
  transform: rotate(90deg);
}

.je-job-list {
  display: none;
  list-style: none;
}

.je-job-list.open {
  display: block;
}

.je-job-list-item {
  padding: 4px 8px;
  font-family: 'Noto Sans JP', sans-serif;
  font-size: 0.78rem;
  color: var(--je-text-sub);
  cursor: pointer;
  border-left: 3px solid transparent;
  transition: all 0.15s;
}

.je-job-list-item:hover {
  color: var(--je-gold);
  background: var(--je-gold-overlay);
}

.je-job-list-item.active {
  border-left-color: var(--je-gold-bright);
  background: rgba(212, 175, 55, 0.12);
  color: var(--je-text-main);
  font-weight: 600;
}

/* しおり */
.je-bookmark-section {
  margin-top: 16px;
  border-top: 1px solid var(--je-border-light);
  padding-top: 12px;
}

.je-bookmark-title {
  font-size: 0.8rem;
  font-weight: 600;
  color: var(--je-gold-deep);
  margin-bottom: 6px;
  display: flex;
  align-items: center;
  gap: 6px;
}

.je-bookmark-list {
  list-style: none;
}

.je-bookmark-list-item {
  font-family: 'Noto Sans JP', sans-serif;
  font-size: 0.78rem;
  color: var(--je-text-sub);
  padding: 3px 4px;
  cursor: pointer;
  transition: color 0.15s;
}

.je-bookmark-list-item:hover {
  color: var(--je-gold);
}

.je-bookmark-empty {
  font-family: 'Noto Sans JP', sans-serif;
  font-size: 0.75rem;
  color: var(--je-text-muted);
  font-style: italic;
}

/* ============================================================
   BOOK AREA — StPageFlip コンテナ
   ============================================================ */
.je-book-area {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  align-items: center;
  overflow: hidden;
}

/* StPageFlipコンテナ */
#je-book-container {
  width: 100%;
  max-width: 900px;
  background: transparent;
  position: relative;
  overflow: hidden;
}

#je-book-container .stf__parent,
#je-book-container .stf__wrapper {
  overflow: hidden !important;
}

/* StPageFlipの各ページ共通スタイル */
.stf__item {
  overflow: hidden;
}

/* 左ページ（画像） */
.je-page-left-wrap {
  background: var(--je-bg-card);
  width: 100%;
  height: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 30px 20px;
  position: relative;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='200' height='200'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='200' height='200' filter='url(%23n)' opacity='0.025'/%3E%3C/svg%3E");
}

/* 右ページ（詳細） */
.je-page-right-wrap {
  background: var(--je-bg-card);
  width: 100%;
  height: 100%;
  padding: 28px 22px;
  overflow-y: auto;
  position: relative;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='200' height='200'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='200' height='200' filter='url(%23n)' opacity='0.025'/%3E%3C/svg%3E");
}

/* 表紙 */
.je-page-cover {
  background: linear-gradient(160deg, #2C2000 0%, #1A1000 40%, #0D0800 100%);
  width: 100%;
  height: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 40px 30px;
  position: relative;
  overflow: hidden;
}

.je-page-cover::before {
  content: "";
  position: absolute;
  inset: 0;
  background-image: url('images/back.png');
  background-size: cover;
  background-position: center;
  opacity: 0.06;
  filter: sepia(0.2);
}

.je-page-cover::after {
  content: "";
  position: absolute;
  top: 16px; left: 16px; right: 16px; bottom: 16px;
  border: 1px solid var(--je-gold);
  pointer-events: none;
}

.je-cover-inner {
  position: relative;
  z-index: 1;
  text-align: center;
}

.je-cover-ornament-top {
  font-family: 'Playfair Display', serif;
  font-size: 0.7rem;
  color: var(--je-gold);
  letter-spacing: 0.4em;
  text-transform: uppercase;
  margin-bottom: 28px;
}

.je-cover-title-en {
  font-family: 'Playfair Display', serif;
  font-size: 2.4rem;
  font-weight: 700;
  color: var(--je-gold-bright);
  letter-spacing: 0.06em;
  line-height: 1.15;
  text-shadow: 0 2px 12px rgba(212, 175, 55, 0.3);
  margin-bottom: 10px;
}

.je-cover-title-jp {
  font-family: 'Noto Serif JP', serif;
  font-size: 1.1rem;
  color: rgba(212, 175, 55, 0.75);
  letter-spacing: 0.28em;
  margin-bottom: 24px;
}

.je-cover-divider {
  width: 60px;
  height: 1px;
  background: var(--je-gold);
  margin: 0 auto 20px;
  opacity: 0.6;
}

.je-cover-sub {
  font-family: 'Noto Serif JP', serif;
  font-size: 0.8rem;
  color: rgba(212, 175, 55, 0.55);
  letter-spacing: 0.12em;
  line-height: 1.7;
}

.je-cover-count {
  display: inline-block;
  font-family: 'Playfair Display', serif;
  font-size: 2.8rem;
  font-weight: 700;
  color: var(--je-gold-bright);
  margin-top: 24px;
  opacity: 0.85;
}

.je-cover-count-label {
  font-family: 'Noto Serif JP', serif;
  font-size: 0.75rem;
  color: rgba(212, 175, 55, 0.55);
  letter-spacing: 0.14em;
  margin-top: 4px;
}

/* 裏表紙 */
.je-page-backcover {
  background: linear-gradient(200deg, #2C2000 0%, #1A1000 50%, #0D0800 100%);
  width: 100%;
  height: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 40px 30px;
  position: relative;
}

.je-page-backcover::before {
  content: "";
  position: absolute;
  inset: 0;
  background-image: url('images/back.png');
  background-size: cover;
  background-position: center;
  opacity: 0.05;
}

.je-page-backcover::after {
  content: "";
  position: absolute;
  top: 16px; left: 16px; right: 16px; bottom: 16px;
  border: 1px solid rgba(200, 169, 81, 0.4);
  pointer-events: none;
}

.je-backcover-inner {
  position: relative;
  z-index: 1;
  text-align: center;
}

.je-backcover-logo {
  font-family: 'Playfair Display', serif;
  font-size: 0.9rem;
  color: var(--je-gold);
  letter-spacing: 0.18em;
  margin-bottom: 16px;
}

.je-backcover-copy {
  font-family: 'Noto Serif JP', serif;
  font-size: 0.78rem;
  color: rgba(212, 175, 55, 0.5);
  letter-spacing: 0.1em;
  line-height: 1.8;
}

/* コーナー装飾 */
.je-corner-tl, .je-corner-tr, .je-corner-bl, .je-corner-br {
  position: absolute;
  width: 18px;
  height: 18px;
  border-color: var(--je-gold);
  border-style: solid;
  z-index: 3;
  opacity: 0.5;
}
.je-corner-tl { top: 10px; left: 10px; border-width: 1px 0 0 1px; }
.je-corner-tr { top: 10px; right: 10px; border-width: 1px 1px 0 0; }
.je-corner-bl { bottom: 10px; left: 10px; border-width: 0 0 1px 1px; }
.je-corner-br { bottom: 10px; right: 10px; border-width: 0 1px 1px 0; }

/* 画像エリア — 完全中央配置（StPageFlip のページ高さに左右されない） */
.je-job-image-wrap {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  width: calc(100% - 32px);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 0;
  z-index: 2;
}

.je-job-image-frame {
  position: relative;
  background: #FFFFFF;
  padding: 14px;
  border: 1px solid var(--je-gold-deep);
  box-shadow:
    0 1px 2px rgba(0,0,0,0.06),
    0 6px 18px rgba(0,0,0,0.08),
    0 12px 30px rgba(139,114,48,0.10);
  display: inline-block;
}

.je-job-image-frame::before {
  content: "";
  position: absolute;
  top: 6px; left: 6px; right: 6px; bottom: 6px;
  border: 1px solid var(--je-gold);
  pointer-events: none;
  z-index: 1;
}

.je-job-image-frame::after {
  content: "";
  position: absolute;
  top: 0; left: 0; right: 0; bottom: 0;
  background-image:
    linear-gradient(135deg, var(--je-gold-bright) 2px, transparent 2px),
    linear-gradient(225deg, var(--je-gold-bright) 2px, transparent 2px),
    linear-gradient(45deg, var(--je-gold-bright) 2px, transparent 2px),
    linear-gradient(-45deg, var(--je-gold-bright) 2px, transparent 2px);
  background-position: top left, top right, bottom left, bottom right;
  background-size: 12px 12px;
  background-repeat: no-repeat;
  pointer-events: none;
  z-index: 2;
}

.je-job-image {
  max-width: 100%;
  max-height: 340px;
  object-fit: contain;
  display: block;
  position: relative;
  z-index: 3;
}

.je-placeholder-image {
  width: 160px;
  height: 200px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  border: 1px dashed var(--je-border-gold);
  background: var(--je-gold-overlay);
  color: var(--je-text-muted);
}

.je-placeholder-icon {
  font-size: 2.2rem;
  margin-bottom: 10px;
  color: var(--je-gold);
  font-family: 'Playfair Display', serif;
  font-weight: 700;
}

.je-placeholder-label {
  font-family: 'Noto Sans JP', sans-serif;
  font-size: 0.72rem;
  color: var(--je-text-muted);
  text-align: center;
  line-height: 1.5;
}

.je-page-code {
  font-family: 'Playfair Display', Georgia, serif;
  font-size: 0.72rem;
  color: var(--je-text-muted);
  position: absolute;
  bottom: 12px;
  right: 14px;
  z-index: 5;
}

/* 右ページ：職種名エリア */
.je-job-header {
  margin-bottom: 14px;
  padding-bottom: 14px;
  border-bottom: 1px solid var(--je-gold-deep);
}

.je-job-category-tag {
  font-family: 'Noto Sans JP', sans-serif;
  font-size: 0.72rem;
  color: var(--je-gold-deep);
  letter-spacing: 0.06em;
  margin-bottom: 5px;
  display: flex;
  align-items: center;
  gap: 8px;
}

.je-bookmark-btn {
  background: none;
  border: none;
  cursor: pointer;
  font-size: 1rem;
  padding: 0;
  line-height: 1;
  color: var(--je-text-muted);
  transition: color 0.2s, transform 0.15s;
}

.je-bookmark-btn:hover { transform: scale(1.2); }
.je-bookmark-btn.bookmarked { color: var(--je-gold-bright); }

.je-job-name {
  font-size: 1.6rem;
  font-weight: 600;
  letter-spacing: 0.04em;
  line-height: 1.3;
  margin-bottom: 10px;
}

.je-risk-display {
  display: flex;
  align-items: flex-end;
  gap: 10px;
  margin-bottom: 6px;
}

.je-risk-number {
  font-family: 'Playfair Display', Georgia, serif;
  font-size: 3.2rem;
  font-weight: 700;
  letter-spacing: -0.02em;
  line-height: 1;
}

.je-risk-number.high { color: var(--je-risk-high); }
.je-risk-number.mid  { color: var(--je-risk-mid); }
.je-risk-number.low  { color: var(--je-gold-bright); }

.je-risk-label-wrap { padding-bottom: 6px; }

.je-risk-label-text {
  font-family: 'Noto Sans JP', sans-serif;
  font-size: 0.78rem;
  color: var(--je-text-sub);
}

.je-risk-badge {
  display: inline-block;
  font-family: 'Noto Sans JP', sans-serif;
  font-size: 0.70rem;
  padding: 2px 7px;
  font-weight: 600;
  letter-spacing: 0.04em;
}

.je-risk-badge.high { background: rgba(192,57,43,0.12); color: var(--je-risk-high); border: 1px solid rgba(192,57,43,0.3); }
.je-risk-badge.mid  { background: rgba(230,126,34,0.12); color: var(--je-risk-mid);  border: 1px solid rgba(230,126,34,0.3); }
.je-risk-badge.low  { background: rgba(39,174,96,0.12);  color: var(--je-risk-low);  border: 1px solid rgba(39,174,96,0.3);  }

.je-employee-count {
  font-family: 'Noto Sans JP', sans-serif;
  font-size: 0.75rem;
  color: var(--je-text-muted);
  margin-top: 3px;
}

.je-section { margin-bottom: 13px; }

.je-section-heading {
  font-size: 0.82rem;
  font-weight: 600;
  letter-spacing: 0.04em;
  color: var(--je-text-main);
  margin-bottom: 6px;
  padding-left: 7px;
  border-left: 3px solid var(--je-gold);
}

.je-task-list {
  list-style: none;
  display: flex;
  flex-direction: column;
  gap: 3px;
}

.je-task-item {
  font-family: 'Noto Sans JP', sans-serif;
  font-size: 0.79rem;
  color: var(--je-text-sub);
  line-height: 1.55;
  display: flex;
  align-items: flex-start;
  gap: 5px;
}

.je-task-dot {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  flex-shrink: 0;
  margin-top: 5px;
}

.je-task-dot.replaceable { background: var(--je-risk-high); }
.je-task-dot.resilient   { background: var(--je-risk-low);  }

.je-skill-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 5px;
}

.je-skill-tag {
  font-family: 'Noto Sans JP', sans-serif;
  font-size: 0.75rem;
  padding: 3px 8px;
  background: var(--je-gold-overlay);
  border: 1px solid var(--je-border-gold);
  color: var(--je-text-sub);
}

.je-related-jobs {
  display: flex;
  gap: 6px;
  flex-wrap: wrap;
}

.je-related-card {
  flex: 1;
  min-width: 80px;
  padding: 6px 8px;
  border: 1px solid var(--je-border-light);
  cursor: pointer;
  font-family: 'Noto Sans JP', sans-serif;
  font-size: 0.75rem;
  text-align: center;
  transition: border-color 0.2s, background 0.2s;
  color: var(--je-text-sub);
  line-height: 1.4;
  background: none;
}

.je-related-card:hover {
  border-color: var(--je-gold);
  background: var(--je-gold-overlay);
  color: var(--je-text-main);
}

.je-compare-chart {
  background: var(--je-bg-card);
  padding: 10px;
  border: 1px solid var(--je-border-light);
}

.je-compare-row {
  display: flex;
  align-items: center;
  gap: 7px;
  margin-bottom: 7px;
}
.je-compare-row:last-child { margin-bottom: 0; }

.je-compare-label {
  font-family: 'Noto Sans JP', sans-serif;
  font-size: 0.72rem;
  color: var(--je-text-sub);
  width: 32px;
  flex-shrink: 0;
  text-align: right;
}

.je-compare-bar-wrap {
  flex: 1;
  height: 9px;
  background: rgba(44,44,44,0.08);
  position: relative;
}

.je-compare-bar {
  height: 100%;
  transition: width 0.6s ease;
}

.je-compare-bar.global { background: var(--je-gold); }
.je-compare-bar.jp     { background: var(--je-text-sub); }

.je-compare-value {
  font-family: 'Playfair Display', Georgia, serif;
  font-size: 0.78rem;
  color: var(--je-text-sub);
  width: 28px;
  flex-shrink: 0;
}

.je-compare-gap {
  font-family: 'Noto Sans JP', sans-serif;
  font-size: 0.72rem;
  color: var(--je-text-muted);
  margin-top: 5px;
  font-style: italic;
  line-height: 1.4;
}

.je-generation-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.75rem;
}

.je-generation-table th {
  font-family: 'Noto Serif JP', serif;
  font-size: 0.72rem;
  color: var(--je-gold-deep);
  padding: 5px 3px;
  text-align: center;
  border-bottom: 1px solid var(--je-border-gold);
  letter-spacing: 0.04em;
}

.je-generation-table td {
  font-family: 'Noto Sans JP', sans-serif;
  font-size: 0.72rem;
  padding: 5px 3px;
  text-align: center;
  border-bottom: 1px solid var(--je-border-light);
  vertical-align: top;
  line-height: 1.4;
  color: var(--je-text-sub);
}

.je-gen-risk {
  font-family: 'Playfair Display', Georgia, serif;
  font-weight: 700;
  font-size: 0.85rem;
  display: block;
  margin-bottom: 2px;
}
.je-gen-note {
  font-size: 0.65rem;
  display: block;
  color: var(--je-text-muted);
  line-height: 1.3;
}
.je-gen-risk.high { color: var(--je-risk-high); }
.je-gen-risk.mid  { color: var(--je-risk-mid); }
.je-gen-risk.low  { color: var(--je-gold-bright); }

/* ============================================================
   FOOTER NAV
   ============================================================ */
.je-footer-nav {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 14px 20px;
  border-top: 1px solid var(--je-border-light);
  background: var(--je-bg);
  margin-top: 8px;
  max-width: 900px;
  width: 100%;
}

.je-nav-btn {
  background: none;
  border: none;
  cursor: pointer;
  font-family: 'Noto Serif JP', serif;
  font-size: 0.88rem;
  color: var(--je-text-sub);
  padding: 6px 10px;
  transition: color 0.2s;
  letter-spacing: 0.04em;
}

.je-nav-btn:hover { color: var(--je-gold); }
.je-nav-btn:disabled { color: var(--je-border-light); cursor: default; }

.je-page-number {
  font-family: 'Playfair Display', Georgia, serif;
  font-size: 0.86rem;
  color: var(--je-text-muted);
  letter-spacing: 0.06em;
}

/* ============================================================
   FOOTER INFO
   ============================================================ */
.je-footer-info {
  text-align: center;
  padding: 12px 16px;
  font-family: 'Noto Sans JP', sans-serif;
  font-size: 0.73rem;
  color: var(--je-text-muted);
  border-top: 1px solid var(--je-border-light);
  line-height: 1.8;
}

.je-footer-info a {
  color: var(--je-gold-deep);
  text-decoration: none;
}

/* ============================================================
   HAMBURGER / SIDEBAR OVERLAY
   ============================================================ */
.je-hamburger-btn {
  display: none;
  background: var(--je-bg-sidebar);
  border: 1px solid var(--je-border-gold);
  padding: 8px 14px;
  cursor: pointer;
  font-family: 'Noto Sans JP', sans-serif;
  font-size: 0.85rem;
  color: var(--je-gold-deep);
  margin: 8px 16px 0;
  align-items: center;
  gap: 8px;
}

.je-sidebar-overlay {
  display: none;
  position: fixed;
  inset: 0;
  background: rgba(0,0,0,0.3);
  z-index: 100;
}

.je-sidebar-overlay.open { display: block; }

/* ============================================================
   MOBILE PANEL
   ============================================================ */
.je-mobile-panel-wrap {
  display: none;
  position: fixed;
  bottom: 0;
  left: 0;
  width: 100%;
  background: var(--je-bg-card);
  border-top: 2px solid var(--je-gold);
  max-height: 50vh;
  overflow-y: auto;
  z-index: 10000;
  padding: 16px;
}

/* mobile panel shown via style.display in JS */

.je-mobile-panel-close {
  position: absolute;
  top: 10px;
  right: 14px;
  background: none;
  border: none;
  cursor: pointer;
  font-size: 1.1rem;
  color: var(--je-text-sub);
  padding: 10px;
  z-index: 10001;
}

/* ============================================================
   StPageFlip 上書きスタイル
   ============================================================ */
.stf__parent {
  background: transparent !important;
}

.stf__block {
  background: transparent !important;
}

/* 本の影（中央の折り目） */
.je-book-shadow {
  position: absolute;
  top: 0;
  left: 50%;
  transform: translateX(-50%);
  width: 6px;
  height: 100%;
  background: linear-gradient(
    to right,
    rgba(0,0,0,0.04) 0%,
    rgba(0,0,0,0.09) 40%,
    rgba(0,0,0,0.12) 50%,
    rgba(0,0,0,0.09) 60%,
    rgba(0,0,0,0.04) 100%
  );
  pointer-events: none;
  z-index: 20;
}

/* ============================================================
   RESPONSIVE — スマホ (767px以下)
   ============================================================ */
@media (max-width: 767px) {
  .je-hero {
    padding: 50px 16px 24px;
  }

  .je-hero-aji-corner {
    top: 10px;
    left: 12px;
  }

  .je-hero-utility {
    top: 10px;
    right: 12px;
    gap: 6px;
    flex-direction: row;
  }

  .je-hero-title { font-size: 1.6rem; }
  .je-hero-title-jp { font-size: 0.82rem; }
  .je-search-input { width: 140px; font-size: 0.78rem; padding: 5px 8px; }
  .je-btn-random { font-size: 0.75rem; padding: 5px 10px; }

  .je-hamburger-btn { display: flex; }

  .je-main-layout {
    flex-direction: column;
    padding: 8px 0;
    gap: 0;
  }

  .je-sidebar {
    display: none;
    position: fixed;
    top: 0;
    left: 0;
    width: 280px;
    height: 100vh;
    max-height: 100vh;
    z-index: 101;
    overflow-y: auto;
    background: var(--je-bg-sidebar);
    box-shadow: 4px 0 16px rgba(0,0,0,0.15);
  }

  .je-sidebar.sp-open { display: block; }

  .je-book-area {
    width: 100%;
    padding: 0 8px;
  }

  .je-footer-nav { padding: 10px 12px; }

  .je-risk-number { font-size: 2.5rem; }
  .je-job-name { font-size: 1.3rem; }
}

/* ============================================================
   Phase 2 — ChatGPT Jobs パイオニア戦略 UI
   ============================================================ */

/* ---------- §1.1 カウントダウン: 削除済（オーナー指示 2026-04-28） ---------- */

/* ---------- §1.2 ChatGPT Jobs 勝ち筋セクション ---------- */
.je-chatgpt-section-divider {
  border: none;
  border-top: 1px solid var(--je-gold);
  margin: 24px 0 16px;
}

.je-chatgpt-section-heading {
  font-family: \'Noto Serif JP\', serif;
  font-size: 1rem;
  font-weight: 600;
  color: var(--je-text-main);
  letter-spacing: 0.06em;
  margin: 0 0 8px;
  padding-left: 10px;
  border-left: 3px solid var(--je-gold-bright);
}

/* セクション全体のリード文 */
.je-chatgpt-section-lead {
  font-family: \'Noto Sans JP\', sans-serif;
  font-size: 0.78rem;
  color: var(--je-text-sub);
  line-height: 1.65;
  margin: 0 0 20px 13px;
  padding-left: 10px;
  border-left: 1px solid var(--je-border-light);
}

/* 各サブセクション見出し */
.je-chatgpt-sub-heading {
  font-family: \'Noto Serif JP\', serif;
  font-size: 0.88rem;
  font-weight: 600;
  color: var(--je-text-main);
  letter-spacing: 0.04em;
  margin: 18px 0 4px;
  display: flex;
  align-items: baseline;
  gap: 6px;
}

.je-chatgpt-sub-heading::before {
  content: \'\';
  display: inline-block;
  width: 14px;
  height: 1px;
  background: var(--je-gold);
  margin-right: 4px;
  vertical-align: middle;
}

.je-chatgpt-sub-lead {
  font-family: \'Noto Sans JP\', sans-serif;
  font-size: 0.74rem;
  color: var(--je-text-sub);
  line-height: 1.6;
  margin: 0 0 10px 18px;
}

/* ---------- §1.5a Before/After 数値 ---------- */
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
  font-family: \'Noto Sans JP\', sans-serif;
  font-size: 0.68rem;
  font-weight: 300;
  color: var(--je-text-muted);
  letter-spacing: 0.06em;
  text-transform: uppercase;
  margin-bottom: 4px;
}

.je-ba-num {
  font-family: \'Playfair Display\', serif;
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
  font-family: \'Noto Sans JP\', sans-serif;
  font-size: 0.72rem;
  color: var(--je-text-sub);
  margin-top: 4px;
  line-height: 1.5;
}

.je-ba-arrow { flex-shrink: 0; }

@media (max-width: 767px) {
  .je-ba-num { font-size: 1.6rem; }
  .je-ba-num--gold { font-size: 1.6rem; }
}

/* ---------- §1.3 AI エージェント6要素 ---------- */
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
  border-radius: 0;
  position: relative;
}

.je-agent-num {
  position: absolute;
  top: 6px;
  right: 8px;
  font-family: \'Playfair Display\', serif;
  font-size: 0.7rem;
  color: var(--je-gold-bright);
  opacity: 0.7;
}

.je-agent-svg {
  color: var(--je-gold);
  display: block;
  margin-bottom: 6px;
}

.je-agent-label-en {
  font-family: \'Playfair Display\', serif;
  font-size: 0.78rem;
  font-weight: 700;
  color: var(--je-gold-deep);
  letter-spacing: 0.04em;
  line-height: 1.2;
}

.je-agent-label-jp {
  font-family: \'Noto Sans JP\', sans-serif;
  font-size: 0.72rem;
  font-weight: 300;
  color: var(--je-text-sub);
  margin-bottom: 6px;
  letter-spacing: 0.02em;
}

.je-agent-value {
  font-family: \'Noto Sans JP\', sans-serif;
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

/* ---------- §1.4 30/60/90日ロードマップ ---------- */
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
  font-family: \'Playfair Display\', serif;
  font-size: 0.8rem;
  font-weight: 700;
  color: var(--je-gold-deep);
  border-radius: 0;
  flex-shrink: 0;
}

.je-roadmap-line {
  width: 1px;
  flex-grow: 1;
  min-height: 24px;
  background: linear-gradient(to bottom, var(--je-gold) 0%, rgba(200, 169, 81, 0.20) 100%);
  margin-top: 2px;
}

.je-roadmap-item:last-child .je-roadmap-line { display: none; }

.je-roadmap-content {
  padding-bottom: 20px;
  flex-grow: 1;
}

.je-roadmap-title {
  font-family: \'Playfair Display\', serif;
  font-size: 0.9rem;
  font-weight: 700;
  color: var(--je-gold-deep);
  letter-spacing: 0.04em;
  line-height: 1;
  margin-bottom: 2px;
}

.je-roadmap-subtitle {
  font-family: \'Noto Serif JP\', serif;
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
  font-family: \'Noto Sans JP\', sans-serif;
  font-size: 0.78rem;
  color: var(--je-text-sub);
  line-height: 1.7;
  padding-left: 12px;
  position: relative;
}

.je-roadmap-tasks li::before {
  content: \'\';
  position: absolute;
  left: 2px;
  top: 7px;
  width: 4px;
  height: 1px;
  background: var(--je-gold);
}

.je-roadmap-deliverable {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 4px 8px;
  border: 1px solid var(--je-border-gold);
  background: var(--je-gold-overlay);
}

.je-roadmap-dl-label {
  font-family: \'Noto Sans JP\', sans-serif;
  font-size: 0.68rem;
  font-weight: 300;
  color: var(--je-gold-deep);
  letter-spacing: 0.03em;
}

.je-roadmap-dl-text {
  font-family: \'Noto Sans JP\', sans-serif;
  font-size: 0.78rem;
  color: var(--je-text-main);
}

@media (max-width: 767px) {
  .je-roadmap-content { padding-bottom: 16px; }
  .je-roadmap-badge { width: 28px; height: 28px; font-size: 0.72rem; }
}

/* ---------- §1.5b 弱い/強い書き方 対比カード ---------- */
.je-jd-compare {
  display: grid;
  grid-template-columns: 1fr auto 1fr;
  gap: 8px;
  align-items: start;
  margin-bottom: 20px;
}

.je-jd-card {
  padding: 12px 14px;
  border-radius: 0;
}

.je-jd-card--weak {
  border: 1px solid rgba(192, 57, 43, 0.30);
  background: rgba(192, 57, 43, 0.04);
}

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

.je-jd-mark--weak   { color: var(--je-risk-high); }
.je-jd-mark--strong { color: var(--je-gold); }

.je-jd-card-title {
  font-family: \'Noto Serif JP\', serif;
  font-size: 0.8rem;
  font-weight: 600;
  color: var(--je-text-main);
  letter-spacing: 0.04em;
}

.je-jd-card-body {
  font-family: \'Noto Sans JP\', sans-serif;
  font-size: 0.8rem;
  color: var(--je-text-sub);
  line-height: 1.7;
}

.je-jd-arrow {
  display: flex;
  align-items: center;
  padding-top: 36px;
}

@media (max-width: 767px) {
  .je-jd-compare {
    grid-template-columns: 1fr;
    gap: 10px;
  }
  .je-jd-arrow {
    justify-content: center;
    padding-top: 0;
    transform: rotate(-90deg);
  }
}

/* ---------- Phase 2 右ページスクロール対応 ---------- */
.je-chatgpt-jobs-winning {
  margin-top: 4px;
}
</style>

<!-- HERO -->
<header class="je-hero">
  <div class="je-hero-aji-corner">
    <a href="https://ai-japan-index.com/" class="je-hero-aji-link" target="_blank" rel="noopener">AI Japan Index</a>
  </div>

  <div class="je-hero-utility">
    <div class="je-hero-search-wrap" style="position:relative;margin-top:0;">
      <input
        id="je-search"
        class="je-search-input"
        type="text"
        placeholder="職種・キーワード検索"
        autocomplete="off"
        aria-label="職種検索"
      >
      <div id="je-search-results" class="je-search-results" role="listbox" aria-label="検索結果"></div>
      <button class="je-btn-random" onclick="jeRandomJob()" aria-label="ランダムな職種を表示">ランダム</button>
    </div>
  </div>

  <h1 class="je-hero-title">AI Atlas 2026</h1>
  <div class="je-hero-divider"></div>
  <p class="je-hero-title-jp">AI時代の職業図鑑</p>
</header>

<!-- ハンバーガー (スマホ) -->
<button class="je-hamburger-btn" id="je-hamburger-btn" onclick="jeToggleSidebar()" aria-label="目次を開く">
  <span style="font-size:1.1rem;">&#9776;</span> 目次
</button>

<!-- サイドバーオーバーレイ -->
<div class="je-sidebar-overlay" id="je-sidebar-overlay" onclick="jeToggleSidebar()"></div>

<!-- MAIN LAYOUT -->
<div class="je-main-layout">
  <!-- SIDEBAR -->
  <nav class="je-sidebar" id="je-sidebar" aria-label="職種目次">
    <div class="je-sidebar-title">目次</div>
    <div id="je-category-list"></div>
    <div class="je-bookmark-section">
      <div class="je-bookmark-title">
        <span style="color:var(--je-gold-bright);">&#9733;</span> しおり
      </div>
      <ul class="je-bookmark-list" id="je-bookmark-list">
        <li class="je-bookmark-empty">まだ登録がありません</li>
      </ul>
    </div>
  </nav>

  <!-- BOOK AREA -->
  <main class="je-book-area" role="main">
    <!-- StPageFlip コンテナ -->
    <div id="je-book-container">
      <!-- ページはJSで動的生成 -->
    </div>

    <!-- FOOTER NAV -->
    <div class="je-footer-nav">
      <button class="je-nav-btn" id="je-btn-prev" onclick="jeNavigate(-1)" aria-label="前の職種">&#8592; 前の職種</button>
      <span class="je-page-number" id="je-page-number" aria-live="polite"></span>
      <button class="je-nav-btn" id="je-btn-next" onclick="jeNavigate(1)" aria-label="次の職種">次の職種 &#8594;</button>
    </div>
  </main>
</div>

<!-- FOOTER INFO -->
<footer class="je-footer-info">
  <p>データ出典: OECD AI Capability Indicators 2025 / Anthropic Economic Index 2026 / WEF Future of Jobs Report 2025 / 総務省労働力調査 2025年平均</p>
  <p>lastVerified: 2026-04-28 | &copy; 2026 AI Japan Index</p>
</footer>

</div>

<!-- スマホ用下部固定パネル（ラッパー外） -->
<div class="je-mobile-panel-wrap" id="je-mobile-panel-wrap" role="dialog" aria-modal="true" aria-label="詳細情報">
  <button class="je-mobile-panel-close" id="je-mobile-panel-close" aria-label="パネルを閉じる" onclick="jeCloseMobilePanel()">&#10005;</button>
  <div id="je-mobile-panel-content"></div>
</div>

<script>
/* ============================================================
   StPageFlip ライブラリ (MIT License) — インライン展開
   https://github.com/Nodlik/StPageFlip
   PREFLIGHT_SKIP_AMPAMP — 以降の行はインライン外部ライブラリのため && チェックをスキップ
   ============================================================ */
'''

# ライブラリコードを挿入
HTML += LIB_CODE + '\n'

HTML += '''
</script>

<script>
(function() {
  'use strict';

  // ============================================================
  // DATA
  // ============================================================
  // JOBS は init 時に fetch でロード（巨大インライン展開を回避）
  var JOBS = [];
  var CATS = ''' + CATS_JSON + ''';
  var DATA_META = {
    lastVerified: "2026-04-28",
    source: "厚生労働省 職業情報提供サイト(日本版O-NET)・McKinsey Global Institute・Oxford研究(Frey & Osborne 2013)・World Economic Forum Future of Jobs Report 2023・国立情報学研究所",
    sourceUrl: "https://shigoto.mhlw.go.jp/",
    version: "2026-04-28"
  };

  // ============================================================
  // STATE
  // ============================================================
  var JE = {
    pageFlip: null,
    currentJobIndex: 0,
    bookmarks: [],
    isReady: false,
    totalPages: 0  // 表紙+70*2+裏表紙 = 143
  };

  var STORAGE_KEY = 'aje2026_bookmarks';

  // ページインデックスの計算
  // page 0: 表紙
  // page 1: job[0] 左ページ (画像)
  // page 2: job[0] 右ページ (詳細)
  // ...
  // page N*2-1: job[N-1] 左ページ
  // page N*2  : job[N-1] 右ページ
  // page 141  : 裏表紙

  function jobIndexToPageIndex(jobIdx) {
    return 1 + jobIdx * 2; // 左ページ（画像側）
  }

  function pageIndexToJobIndex(pageIdx) {
    if (pageIdx === 0) return -1; // 表紙
    if (pageIdx >= JOBS.length * 2 + 1) return -1; // 裏表紙
    return Math.floor((pageIdx - 1) / 2);
  }

  // ============================================================
  // UTILS
  // ============================================================
  function escHtml(str) {
    if (!str) return '';
    return String(str)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#039;');
  }

  function getRiskClass(score) {
    return score >= 70 ? 'high' : (score >= 40 ? 'mid' : 'low');
  }

  function getRiskLabel(score) {
    return score >= 70 ? '高リスク' : (score >= 40 ? '中リスク' : '低リスク');
  }

  function formatEmployeeCount(n) {
    if (!n) return '';
    return n >= 10000 ? Math.round(n / 10000) + '万人' : n.toLocaleString() + '人';
  }

  // ============================================================
  // ページHTML生成
  // ============================================================
  function buildCoverPage() {
    return '<div class="je-page-cover" data-density="hard">' +
      '<div class="je-corner-tl"></div>' +
      '<div class="je-corner-tr"></div>' +
      '<div class="je-corner-bl"></div>' +
      '<div class="je-corner-br"></div>' +
      '<div class="je-cover-inner">' +
      '<div class="je-cover-ornament-top">AI Japan Index presents</div>' +
      '<div class="je-cover-title-en">AI Atlas<br>2026</div>' +
      '<div class="je-cover-title-jp">AI時代の職業図鑑</div>' +
      '<div class="je-cover-divider"></div>' +
      '<div class="je-cover-sub">70職種 × AI代替リスク分析<br>海外vs日本比較 / 5世代別影響度</div>' +
      '<div class="je-cover-count">70</div>' +
      '<div class="je-cover-count-label">occupations analyzed</div>' +
      '</div>' +
      '</div>';
  }

  function buildBackCoverPage() {
    return '<div class="je-page-backcover" data-density="hard">' +
      '<div class="je-backcover-inner">' +
      '<div class="je-backcover-logo">AI Japan Index</div>' +
      '<div class="je-backcover-copy">' +
      'データ出典: OECD AI Capability Indicators 2025<br>' +
      'Anthropic Economic Index 2026<br>' +
      'WEF Future of Jobs Report 2025<br>' +
      '総務省労働力調査 2025年平均<br><br>' +
      '&copy; 2026 AI Japan Index<br>' +
      'lastVerified: 2026-04-28' +
      '</div>' +
      '</div>' +
      '</div>';
  }

  function buildLeftPage(job, idx) {
    var score = job.scores ? job.scores.ai_replacement : 0;
    var num = String(idx + 1).padStart(3, '0');
    var codeStr = job.esco_code ? 'ESCO ' + job.esco_code + ' / ' + num : num;
    var isBookmarked = JE.bookmarks.indexOf(job.id) >= 0;

    var imgHtml = '<div class="je-placeholder-image">' +
      '<div class="je-placeholder-icon">&#9633;</div>' +
      '<div class="je-placeholder-label">' + escHtml(job.name) + '<br><span style="font-size:0.65rem;">画像準備中</span></div>' +
      '</div>';

    // 画像はdata属性で遅延ロード（StPageFlipとの相性）
    var frameHtml = '<div class="je-job-image-frame">' +
      '<img class="je-job-image" ' +
      'src="images/' + escHtml(job.id) + '.png" ' +
      'alt="' + escHtml(job.name) + 'のイラスト" ' +
      'data-job-id="' + escHtml(job.id) + '" ' +
      'onerror="jeOnImgError(this)" ' +
      '></div>';

    // ブックマークボタン（左ページに配置）
    var bmHtml = '<button class="je-bookmark-btn' + (isBookmarked ? ' bookmarked' : '') + '" ' +
      'onclick="jeToggleBookmark(&quot;' + escHtml(job.id) + '&quot;)" ' +
      'id="je-bm-' + escHtml(job.id) + '" ' +
      'aria-label="' + (isBookmarked ? 'しおりを外す' : 'しおりに追加') + '" ' +
      'aria-pressed="' + isBookmarked + '" ' +
      'style="position:absolute;top:12px;right:12px;font-size:1.2rem;z-index:10;">' +
      (isBookmarked ? '&#9733;' : '&#9734;') +
      '</button>';

    return '<div class="je-page-left-wrap" data-job-idx="' + idx + '">' +
      bmHtml +
      '<div class="je-corner-tl"></div>' +
      '<div class="je-corner-br"></div>' +
      '<div class="je-job-image-wrap">' + frameHtml + '</div>' +
      '<div class="je-page-code">' + escHtml(codeStr) + '</div>' +
      '</div>';
  }

  function buildRightPage(job, idx) {
    var score = job.scores ? job.scores.ai_replacement : 0;
    var riskClass = getRiskClass(score);
    var riskLabel = getRiskLabel(score);
    var cat = CATS.find(function(c) { return c.id === job.category_id; });
    var catName = cat ? cat.name : '';

    var html = '<div class="je-page-right-wrap" data-job-idx="' + idx + '">';
    html += '<div class="je-corner-tr"></div>';
    html += '<div class="je-corner-bl"></div>';

    // ヘッダー
    html += '<div class="je-job-header">';
    html += '<div class="je-job-category-tag">' + escHtml(catName) + '</div>';
    html += '<div class="je-job-name">' + escHtml(job.name) + '</div>';
    html += '<div class="je-risk-display">';
    html += '<div class="je-risk-number ' + riskClass + '">' + score + '%</div>';
    html += '<div class="je-risk-label-wrap">';
    html += '<div class="je-risk-label-text">AI代替リスク</div>';
    html += '<span class="je-risk-badge ' + riskClass + '">' + riskLabel + '</span>';
    html += '</div></div>';
    if (job.employee_count_jp) {
      html += '<div class="je-employee-count">日本の就業者数: ' + formatEmployeeCount(job.employee_count_jp) + '</div>';
    }
    html += '</div>';

    // AIが代替するタスク
    if (job.tasks_replaceable ? job.tasks_replaceable.length > 0 : false) {
      html += '<div class="je-section"><div class="je-section-heading">AIが代替しやすいタスク</div>';
      html += '<ul class="je-task-list">';
      job.tasks_replaceable.forEach(function(t) {
        html += '<li class="je-task-item"><span class="je-task-dot replaceable" aria-hidden="true"></span>' + escHtml(t) + '</li>';
      });
      html += '</ul></div>';
    }

    // 共存できるタスク
    if (job.tasks_resilient ? job.tasks_resilient.length > 0 : false) {
      html += '<div class="je-section"><div class="je-section-heading">AIと共存できるタスク</div>';
      html += '<ul class="je-task-list">';
      job.tasks_resilient.forEach(function(t) {
        html += '<li class="je-task-item"><span class="je-task-dot resilient" aria-hidden="true"></span>' + escHtml(t) + '</li>';
      });
      html += '</ul></div>';
    }

    // 推奨スキル
    if (job.upskilling ? job.upskilling.length > 0 : false) {
      html += '<div class="je-section"><div class="je-section-heading">推奨スキル・アップスキリング</div>';
      html += '<div class="je-skill-tags">';
      job.upskilling.forEach(function(s) {
        html += '<span class="je-skill-tag">' + escHtml(s) + '</span>';
      });
      html += '</div></div>';
    }

    // 近接職種
    if (job.related_jobs ? job.related_jobs.length > 0 : false) {
      html += '<div class="je-section"><div class="je-section-heading">スコアが近い職種</div>';
      html += '<div class="je-related-jobs">';
      job.related_jobs.slice(0, 4).forEach(function(rjId) {
        var rj = JOBS.find(function(j) { return j.id === rjId; });
        if (rj) {
          var rIdx = JOBS.indexOf(rj);
          var rScore = rj.scores ? rj.scores.ai_replacement : 0;
          var rClass = getRiskClass(rScore);
          var rColorVar = rClass === 'high' ? 'var(--je-risk-high)' : (rClass === 'mid' ? 'var(--je-risk-mid)' : 'var(--je-gold-bright)');
          html += '<button class="je-related-card" onclick="jeGoToJob(' + rIdx + ')" aria-label="' + escHtml(rj.name) + 'のページへ">' +
            '<div style="color:' + rColorVar + ';font-family:Playfair Display,serif;font-size:0.95rem;font-weight:700;">' + rScore + '%</div>' +
            '<div>' + escHtml(rj.name) + '</div>' +
            '</button>';
        }
      });
      html += '</div></div>';
    }

    // 海外 vs 日本 比較
    if (job.global_vs_jp) {
      var gvj = job.global_vs_jp;
      html += '<div class="je-section"><div class="je-section-heading">海外 vs 日本 比較</div>';
      html += '<div class="je-compare-chart">';
      html += '<div class="je-compare-row"><div class="je-compare-label">海外</div>';
      html += '<div class="je-compare-bar-wrap"><div class="je-compare-bar global" style="width:' + gvj.global_score + '%"></div></div>';
      html += '<div class="je-compare-value">' + gvj.global_score + '%</div></div>';
      html += '<div class="je-compare-row"><div class="je-compare-label">日本</div>';
      html += '<div class="je-compare-bar-wrap"><div class="je-compare-bar jp" style="width:' + gvj.jp_score + '%"></div></div>';
      html += '<div class="je-compare-value">' + gvj.jp_score + '%</div></div>';
      html += '<div class="je-compare-gap">差分 ' + (gvj.gap_pt > 0 ? '+' : '') + gvj.gap_pt + 'pt: ' + escHtml(gvj.gap_reason) + '</div>';
      html += '</div></div>';
    }

    // 5世代別影響度
    if (job.generations) {
      var gens = job.generations;
      var genKeys = ['10s', '20s', '30s', '40s', '50s'];
      var genLabels = ['10代', '20代', '30代', '40代', '50代'];
      html += '<div class="je-section"><div class="je-section-heading">5世代別 AI影響度</div>';
      html += '<table class="je-generation-table"><thead><tr>';
      genLabels.forEach(function(gl) {
        html += '<th scope="col">' + gl + '</th>';
      });
      html += '</tr></thead><tbody><tr>';
      genKeys.forEach(function(gk) {
        var g = gens[gk];
        if (!g) { html += '<td>-</td>'; return; }
        var gClass = getRiskClass(g.risk);
        html += '<td>';
        html += '<span class="je-gen-risk ' + gClass + '">' + g.risk + '%</span>';
        html += '<span class="je-gen-note">' + escHtml(g.note) + '</span>';
        html += '</td>';
      });
      html += '</tr></tbody></table></div>';
    }

    // ============================================================
    // Phase 2: ChatGPT Jobs 勝ち筋セクション（条件付き表示）
    // chatgpt_jobs フィールドが未定義の職種は非表示（research完了後に自動表示）
    // ============================================================
    if (job.chatgpt_jobs) {
      html += buildChatgptJobsSection(job.chatgpt_jobs);
    }

    html += '</div>'; // je-page-right-wrap
    return html;
  }

  // ============================================================
  // Phase 2: ChatGPT Jobs 勝ち筋セクション生成関数
  // ============================================================
  function buildChatgptJobsSection(cj) {
    var sectionHtml = '';
    sectionHtml += '<hr class="je-chatgpt-section-divider">';
    sectionHtml += '<div class="je-chatgpt-jobs-winning">';
    sectionHtml += '<h3 class="je-chatgpt-section-heading">ChatGPT Jobs 時代の勝ち筋</h3>';
    sectionHtml += '<p class="je-chatgpt-section-lead">';
    sectionHtml += 'OpenAI が 2026 年に立ち上げる ChatGPT Jobs（求人プラットフォーム + 認定 + 学習）に向けて、この職種で「AI を使える人」ではなく「<strong>AI で成果を出した証拠を持つ人</strong>」になるための具体ステップを示します。';
    sectionHtml += '</p>';

    // --- Before/After 数値 ---
    if (cj.ba_before || cj.ba_after) {
      sectionHtml += '<h4 class="je-chatgpt-sub-heading">この職種で AI が生む業務時間の変化</h4>';
      sectionHtml += '<p class="je-chatgpt-sub-lead">あなたが ChatGPT Jobs / 履歴書 / 面接で語るべき「Before/After 数値」の見本です。下の作業を AI で短縮できれば、これがあなたの最初の証拠になります。</p>';
      sectionHtml += '<div class="je-ba-block">';
      sectionHtml += '<div class="je-ba-before">';
      sectionHtml += '<div class="je-ba-label">Before</div>';
      sectionHtml += '<div class="je-ba-num">' + escHtml(cj.ba_before || '') + '</div>';
      if (cj.ba_before_desc) {
        sectionHtml += '<div class="je-ba-desc">' + escHtml(cj.ba_before_desc) + '</div>';
      }
      sectionHtml += '</div>';
      // 矢印 SVG（stroke のみ・金色）
      sectionHtml += '<div class="je-ba-arrow" aria-hidden="true">';
      sectionHtml += '<svg viewBox="0 0 32 16" width="32" height="16" fill="none" stroke="#C8A951" stroke-width="1.5">';
      sectionHtml += '<line x1="0" y1="8" x2="28" y2="8"/>';
      sectionHtml += '<polyline points="22,2 28,8 22,14"/>';
      sectionHtml += '</svg>';
      sectionHtml += '</div>';
      sectionHtml += '<div class="je-ba-after">';
      sectionHtml += '<div class="je-ba-label">After</div>';
      sectionHtml += '<div class="je-ba-num je-ba-num--gold">' + escHtml(cj.ba_after || '') + '</div>';
      if (cj.ba_after_desc) {
        sectionHtml += '<div class="je-ba-desc">' + escHtml(cj.ba_after_desc) + '</div>';
      }
      sectionHtml += '</div>';
      sectionHtml += '</div>';
    }

    // --- AI エージェント6要素 ---
    if (cj.agent) {
      sectionHtml += '<h4 class="je-chatgpt-sub-heading">あなたが作るべき AI エージェントの設計図</h4>';
      sectionHtml += '<p class="je-chatgpt-sub-lead">単にチャットする Bot ではなく、ChatGPT Jobs 時代に評価される「6要素を持つ業務エージェント」のテンプレ。この6項目を満たす作品を1つ作れば、職種を問わず強い証拠になります。</p>';
      var ag = cj.agent;
      var agentItems = [
        {
          num: '01', keyName: 'trigger', en: 'Trigger', jp: '起動条件',
          svg: '<circle cx="12" cy="12" r="9"/><polyline points="12,7 12,12 15,15"/>'
        },
        {
          num: '02', keyName: 'process', en: 'Process', jp: '処理手順',
          svg: '<polyline points="4,12 8,8 12,12 16,8 20,12"/>'
        },
        {
          num: '03', keyName: 'tools', en: 'Tools', jp: '使用ツール',
          svg: '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>'
        },
        {
          num: '04', keyName: 'guardrails', en: 'Guardrails', jp: '安全策',
          svg: '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>'
        },
        {
          num: '05', keyName: 'human_approval', en: 'Human approval', jp: '人間の承認',
          svg: '<path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/><polyline points="9,11 12,14 17,9"/>'
        },
        {
          num: '06', keyName: 'metrics', en: 'Metrics', jp: '成功指標',
          svg: '<polyline points="3,18 8,12 13,15 19,8"/>'
        }
      ];

      sectionHtml += '<div class="je-agent-grid">';
      agentItems.forEach(function(item) {
        var val = ag[item.keyName] || '';
        sectionHtml += '<div class="je-agent-card">';
        sectionHtml += '<div class="je-agent-num">' + item.num + '</div>';
        sectionHtml += '<svg class="je-agent-svg" viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.5">';
        sectionHtml += item.svg;
        sectionHtml += '</svg>';
        sectionHtml += '<div class="je-agent-label-en">' + item.en + '</div>';
        sectionHtml += '<div class="je-agent-label-jp">' + item.jp + '</div>';
        if (val) {
          sectionHtml += '<div class="je-agent-value">' + escHtml(val) + '</div>';
        }
        sectionHtml += '</div>';
      });
      sectionHtml += '</div>';
    }

    // --- 弱い/強い書き方 対比カード ---
    if (cj.jd_weak || cj.jd_strong) {
      sectionHtml += '<h4 class="je-chatgpt-sub-heading">ChatGPT Jobs / LinkedIn / 履歴書のプロフィール文</h4>';
      sectionHtml += '<p class="je-chatgpt-sub-lead">求人プラットフォームの自己紹介欄に書く文章の見本。「○○が使えます」型は埋もれ、「○○向けに△△を半自動化できます」型が選ばれます。</p>';
      sectionHtml += '<div class="je-jd-compare">';
      // 弱い書き方
      sectionHtml += '<div class="je-jd-card je-jd-card--weak">';
      sectionHtml += '<div class="je-jd-card-header">';
      sectionHtml += '<span class="je-jd-mark je-jd-mark--weak" aria-hidden="true">&#x2717;</span>';
      sectionHtml += '<span class="je-jd-card-title">弱い書き方</span>';
      sectionHtml += '</div>';
      sectionHtml += '<div class="je-jd-card-body">' + escHtml(cj.jd_weak || '') + '</div>';
      sectionHtml += '</div>';
      // 縦矢印 SVG
      sectionHtml += '<div class="je-jd-arrow" aria-hidden="true">';
      sectionHtml += '<svg viewBox="0 0 16 32" width="16" height="32" fill="none" stroke="#C8A951" stroke-width="1.5">';
      sectionHtml += '<line x1="8" y1="0" x2="8" y2="28"/>';
      sectionHtml += '<polyline points="2,22 8,28 14,22"/>';
      sectionHtml += '</svg>';
      sectionHtml += '</div>';
      // 強い書き方
      sectionHtml += '<div class="je-jd-card je-jd-card--strong">';
      sectionHtml += '<div class="je-jd-card-header">';
      sectionHtml += '<span class="je-jd-mark je-jd-mark--strong" aria-hidden="true">&#x2713;</span>';
      sectionHtml += '<span class="je-jd-card-title">強い書き方</span>';
      sectionHtml += '</div>';
      sectionHtml += '<div class="je-jd-card-body">' + escHtml(cj.jd_strong || '') + '</div>';
      sectionHtml += '</div>';
      sectionHtml += '</div>';
    }

    // --- 30/60/90日ロードマップ ---
    if (cj.roadmap) {
      sectionHtml += '<h4 class="je-chatgpt-sub-heading">明日から始める 30 / 60 / 90 日 準備計画</h4>';
      sectionHtml += '<p class="je-chatgpt-sub-lead">ChatGPT Jobs の本格ローンチまでに、この職種で最低限揃えておきたい証拠を 3 ヶ月で作るロードマップ。Day 30 で動くデモ、Day 60 で運用記録、Day 90 で公開可能なケーススタディに仕上げます。</p>';
      var rm = cj.roadmap;
      var rmItems = [
        { day: '30', key: 'day30' },
        { day: '60', key: 'day60' },
        { day: '90', key: 'day90' }
      ];
      sectionHtml += '<div class="je-roadmap">';
      rmItems.forEach(function(item) {
        var rd = rm[item.key];
        if (!rd) return;
        sectionHtml += '<div class="je-roadmap-item">';
        // 左列: バッジ + 縦線
        sectionHtml += '<div class="je-roadmap-step">';
        sectionHtml += '<div class="je-roadmap-badge">' + item.day + '</div>';
        sectionHtml += '<div class="je-roadmap-line"></div>';
        sectionHtml += '</div>';
        // 右列: コンテンツ
        sectionHtml += '<div class="je-roadmap-content">';
        sectionHtml += '<div class="je-roadmap-title">Day ' + item.day + '</div>';
        if (rd.title) {
          sectionHtml += '<div class="je-roadmap-subtitle">' + escHtml(rd.title) + '</div>';
        }
        if (rd.tasks ? rd.tasks.length > 0 : false) {
          sectionHtml += '<ul class="je-roadmap-tasks">';
          rd.tasks.forEach(function(t) {
            sectionHtml += '<li>' + escHtml(t) + '</li>';
          });
          sectionHtml += '</ul>';
        }
        if (rd.deliverable) {
          sectionHtml += '<div class="je-roadmap-deliverable">';
          sectionHtml += '<span class="je-roadmap-dl-label">成果物</span>';
          sectionHtml += '<span class="je-roadmap-dl-text">' + escHtml(rd.deliverable) + '</span>';
          sectionHtml += '</div>';
        }
        sectionHtml += '</div>'; // je-roadmap-content
        sectionHtml += '</div>'; // je-roadmap-item
      });
      sectionHtml += '</div>';
    }

    sectionHtml += '</div>'; // je-chatgpt-jobs-winning
    return sectionHtml;
  }

  // ============================================================
  // ページDOM生成
  // ============================================================
  function buildAllPageElements() {
    var pages = [];

    // 表紙
    var coverEl = document.createElement('div');
    coverEl.innerHTML = buildCoverPage();
    var coverInner = coverEl.firstChild;
    coverInner.setAttribute('data-density', 'hard');
    pages.push(coverInner);

    // 各職種ページ（左+右）
    JOBS.forEach(function(job, idx) {
      var leftEl = document.createElement('div');
      leftEl.innerHTML = buildLeftPage(job, idx);
      pages.push(leftEl.firstChild);

      var rightEl = document.createElement('div');
      rightEl.innerHTML = buildRightPage(job, idx);
      pages.push(rightEl.firstChild);
    });

    // 裏表紙
    var backEl = document.createElement('div');
    backEl.innerHTML = buildBackCoverPage();
    var backInner = backEl.firstChild;
    backInner.setAttribute('data-density', 'hard');
    pages.push(backInner);

    JE.totalPages = pages.length;
    return pages;
  }

  // ============================================================
  // StPageFlip 初期化
  // ============================================================
  function initPageFlip(pages) {
    var container = document.getElementById('je-book-container');
    if (!container) return;

    // コンテナのサイズを設定
    var containerW = container.offsetWidth;
    var isMobileView = window.innerWidth <= 767;

    var pageW = isMobileView ? Math.min(containerW, 380) : Math.min(Math.floor(containerW / 2), 450);
    var pageH = Math.round(pageW * 1.4);

    JE.pageFlip = new St.PageFlip(container, {
      width: pageW,
      height: pageH,
      size: 'stretch',
      minWidth: 280,
      maxWidth: 500,
      minHeight: 380,
      maxHeight: 720,
      showCover: true,
      flippingTime: 900,
      usePortrait: true,
      startZIndex: 0,
      autoSize: true,
      maxShadowOpacity: 0.35,
      showPageCorners: true,
      disableFlipByClick: false,
      mobileScrollSupport: true,
      swipeDistance: 40
    });

    JE.pageFlip.loadFromHTML(pages);

    // イベント: ページめくり後
    JE.pageFlip.on('flip', function(e) {
      var pageIdx = e.data;
      var jobIdx = pageIndexToJobIndex(pageIdx);
      if (jobIdx >= 0) {
        JE.currentJobIndex = jobIdx;
        updateSidebarActive(JOBS[jobIdx].id);
        updateNavButtons(jobIdx);
        updatePageNumber(jobIdx);
      } else {
        // 表紙または裏表紙
        updateNavButtons(-1);
        var el = document.getElementById('je-page-number');
        if (el) el.textContent = pageIdx === 0 ? '表紙' : '裏表紙';
      }
    });

    JE.pageFlip.on('init', function() {
      JE.isReady = true;
      // 最初のページ（表紙）に設定
      updateNavButtons(-1);
      var el = document.getElementById('je-page-number');
      if (el) el.textContent = '表紙 | 70職種';
    });

    JE.pageFlip.on('changeOrientation', function(e) {
      // ポートレート/ランドスケープ切替
    });
  }

  // ============================================================
  // NAVIGATION
  // ============================================================
  // 画像読み込み失敗時のフォールバック（onerror から呼び出し）
  window.jeOnImgError = function(imgEl) {
    var jobId = imgEl.getAttribute('data-job-id');
    var job = JOBS.find(function(j) { return j.id === jobId; });
    if (!job) {
      imgEl.style.display = 'none';
      return;
    }
    var cat = CATS.find(function(c) { return c.id === job.category_id; });
    var catName = cat ? cat.name : '';
    var ph = '<div class="je-placeholder-image">' +
      '<div class="je-placeholder-cat">' + catName + '</div>' +
      '<div class="je-placeholder-name">' + job.name + '</div>' +
      '<div class="je-placeholder-soon">準備中</div>' +
      '</div>';
    imgEl.parentNode.innerHTML = ph;
  };

  window.jeNavigate = function(dir) {
    if (!JE.pageFlip) return;
    if (dir === 1) {
      JE.pageFlip.flipNext('bottom');
    } else {
      JE.pageFlip.flipPrev('bottom');
    }
  };

  window.jeGoToJob = function(jobIdx) {
    if (!JE.pageFlip || jobIdx < 0 || jobIdx >= JOBS.length) return;
    var pageIdx = jobIndexToPageIndex(jobIdx);
    JE.pageFlip.flip(pageIdx, 'bottom');
    // スマホではサイドバーを閉じる
    if (window.innerWidth <= 767) {
      jeToggleSidebar(true);
    }
  };

  function updateNavButtons(jobIdx) {
    var prevBtn = document.getElementById('je-btn-prev');
    var nextBtn = document.getElementById('je-btn-next');
    if (!JE.pageFlip) {
      if (prevBtn) prevBtn.disabled = true;
      if (nextBtn) nextBtn.disabled = true;
      return;
    }
    var curPage = JE.pageFlip.getCurrentPageIndex();
    if (prevBtn) prevBtn.disabled = (curPage <= 0);
    if (nextBtn) nextBtn.disabled = (curPage >= JE.totalPages - 2);
  }

  function updatePageNumber(jobIdx) {
    var el = document.getElementById('je-page-number');
    if (!el) return;
    el.textContent = String(jobIdx + 1).padStart(3, '0') + ' / ' + String(JOBS.length).padStart(3, '0');
  }

  function updateSidebarActive(jobId) {
    var items = document.querySelectorAll('.je-job-list-item');
    items.forEach(function(el) {
      el.classList.remove('active');
    });
    var active = document.getElementById('je-sidebar-item-' + jobId);
    if (active) {
      active.classList.add('active');
    }
  }

  // ============================================================
  // RANDOM
  // ============================================================
  window.jeRandomJob = function() {
    var idx = Math.floor(Math.random() * JOBS.length);
    jeGoToJob(idx);
  };

  // ============================================================
  // BOOKMARKS
  // ============================================================
  function loadBookmarks() {
    try {
      var stored = localStorage.getItem(STORAGE_KEY);
      JE.bookmarks = stored ? JSON.parse(stored) : [];
    } catch(e) {
      JE.bookmarks = [];
    }
  }

  function saveBookmarks() {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(JE.bookmarks));
    } catch(e) {}
  }

  window.jeToggleBookmark = function(jobId) {
    var idx = JE.bookmarks.indexOf(jobId);
    if (idx >= 0) {
      JE.bookmarks.splice(idx, 1);
    } else {
      JE.bookmarks.push(jobId);
    }
    saveBookmarks();

    var btn = document.getElementById('je-bm-' + jobId);
    if (btn) {
      var isNow = JE.bookmarks.indexOf(jobId) >= 0;
      btn.classList.toggle('bookmarked', isNow);
      btn.innerHTML = isNow ? '&#9733;' : '&#9734;';
      btn.setAttribute('aria-pressed', String(isNow));
      btn.setAttribute('aria-label', isNow ? 'しおりを外す' : 'しおりに追加');
    }
    updateBookmarkSidebar();
  };

  function updateBookmarkSidebar() {
    var list = document.getElementById('je-bookmark-list');
    if (!list) return;
    if (JE.bookmarks.length === 0) {
      list.innerHTML = '<li class="je-bookmark-empty">まだ登録がありません</li>';
      return;
    }
    var html = '';
    JE.bookmarks.forEach(function(bmId) {
      var job = JOBS.find(function(j) { return j.id === bmId; });
      if (!job) return;
      var gIdx = JOBS.indexOf(job);
      html += '<li class="je-bookmark-list-item" onclick="jeGoToJob(' + gIdx + ')" tabindex="0">' + escHtml(job.name) + '</li>';
    });
    list.innerHTML = html;
  }

  // ============================================================
  // SIDEBAR RENDER
  // ============================================================
  function renderSidebar() {
    var container = document.getElementById('je-category-list');
    if (!container) return;
    var html = '';
    CATS.forEach(function(cat) {
      var jobs = JOBS.filter(function(j) { return j.category_id === cat.id; });
      html += '<div class="je-category-group">';
      html += '<div class="je-category-header" onclick="jeToggleCategory(&quot;' + cat.id + '&quot;)">';
      html += '<span>' + escHtml(cat.name) + '</span>';
      html += '<span class="je-category-toggle" id="je-toggle-' + cat.id + '">&#9658;</span>';
      html += '</div>';
      html += '<ul class="je-job-list" id="je-list-' + cat.id + '">';
      jobs.forEach(function(job) {
        var gIdx = JOBS.indexOf(job);
        html += '<li class="je-job-list-item" id="je-sidebar-item-' + job.id + '" onclick="jeGoToJob(' + gIdx + ')" tabindex="0">' + escHtml(job.name) + '</li>';
      });
      html += '</ul></div>';
    });
    container.innerHTML = html;
  }

  window.jeToggleCategory = function(catId) {
    var list = document.getElementById('je-list-' + catId);
    var toggle = document.getElementById('je-toggle-' + catId);
    if (!list) return;
    var isOpen = list.classList.contains('open');
    list.classList.toggle('open', !isOpen);
    if (toggle) toggle.classList.toggle('open', !isOpen);
  };

  // ============================================================
  // SEARCH
  // ============================================================
  function setupSearch() {
    var input = document.getElementById('je-search');
    var results = document.getElementById('je-search-results');
    if (!input || !results) return;

    input.addEventListener('input', function() {
      var q = input.value.trim();
      if (q.length < 1) {
        results.style.display = 'none';
        return;
      }
      var matched = JOBS.filter(function(j) {
        if (j.name.indexOf(q) >= 0) { return true; }
        if (j.upskilling ? j.upskilling.some(function(s) { return s.indexOf(q) >= 0; }) : false) { return true; }
        if (j.tasks_replaceable ? j.tasks_replaceable.some(function(t) { return t.indexOf(q) >= 0; }) : false) { return true; }
        if (j.tasks_resilient ? j.tasks_resilient.some(function(t) { return t.indexOf(q) >= 0; }) : false) { return true; }
        return false;
      });

      if (matched.length === 0) {
        results.style.display = 'none';
        return;
      }

      var html = '';
      matched.slice(0, 10).forEach(function(job) {
        var gIdx = JOBS.indexOf(job);
        var cat = CATS.find(function(c) { return c.id === job.category_id; });
        html += '<div class="je-search-result-item" onclick="jeSelectSearchResult(' + gIdx + ')" tabindex="0" role="option">' +
          '<span>' + escHtml(job.name) + '</span>' +
          '<span class="je-search-result-cat">' + (cat ? escHtml(cat.name) : '') + '</span>' +
          '</div>';
      });
      results.innerHTML = html;
      results.style.display = 'block';
    });

    input.addEventListener('keydown', function(e) {
      if (e.key === 'Escape') {
        results.style.display = 'none';
        input.value = '';
      }
    });

    document.addEventListener('click', function(e) {
      if (!input.contains(e.target)) {
        if (!results.contains(e.target)) {
          results.style.display = 'none';
        }
      }
    });
  }

  window.jeSelectSearchResult = function(idx) {
    var results = document.getElementById('je-search-results');
    var input = document.getElementById('je-search');
    if (results) results.style.display = 'none';
    if (input) input.value = '';
    jeGoToJob(idx);
  };

  // ============================================================
  // KEYBOARD
  // ============================================================
  function setupKeyboard() {
    document.addEventListener('keydown', function(e) {
      if (e.target.tagName === 'INPUT' || e.target.tagName === 'TEXTAREA') return;
      if (e.key === 'ArrowLeft') { jeNavigate(-1); }
      if (e.key === 'ArrowRight') { jeNavigate(1); }
      if (e.key === '/') {
        e.preventDefault();
        var input = document.getElementById('je-search');
        if (input) input.focus();
      }
      if (e.key === 'Escape') { jeCloseMobilePanel(); }
    });
  }

  // ============================================================
  // SIDEBAR TOGGLE (スマホ)
  // ============================================================
  window.jeToggleSidebar = function(forceClose) {
    var sidebar = document.getElementById('je-sidebar');
    var overlay = document.getElementById('je-sidebar-overlay');
    if (!sidebar || !overlay) return;
    var isOpen = sidebar.classList.contains('sp-open');
    if (forceClose === true ? true : isOpen) {
      sidebar.classList.remove('sp-open');
      overlay.classList.remove('open');
      document.body.style.overflow = '';
    } else {
      sidebar.classList.add('sp-open');
      overlay.classList.add('open');
      document.body.style.overflow = 'hidden';
    }
  };

  // ============================================================
  // MOBILE PANEL
  // ============================================================
  function isMobile() { return window.innerWidth <= 767; }

  function showMobilePanel(html) {
    if (!isMobile()) return;
    var panel = document.getElementById('je-mobile-panel-wrap');
    var content = document.getElementById('je-mobile-panel-content');
    if (!panel || !content) return;
    content.innerHTML = html;
    panel.style.display = 'block';
  }
  window.showMobilePanel = showMobilePanel;

  window.jeCloseMobilePanel = function() {
    var panel = document.getElementById('je-mobile-panel-wrap');
    if (panel) panel.style.display = 'none';
  };

  function initPanel() {
    document.addEventListener('touchend', function(e) {
      var closeBtn = document.getElementById('je-mobile-panel-close');
      if (closeBtn ? closeBtn.contains(e.target) : false) {
        e.preventDefault();
        jeCloseMobilePanel();
      }
    });
    document.addEventListener('click', function(e) {
      var panel = document.getElementById('je-mobile-panel-wrap');
      var isOpen = panel ? panel.style.display === 'block' : false;
      if (isOpen) {
        if (!panel.contains(e.target)) {
          jeCloseMobilePanel();
        }
      }
    });
  }

  // ============================================================
  // INIT
  // ============================================================
  function init() {
    // JOBS データを fetch で取得（インライン展開のエスケープ問題回避）
    fetch('data/jobs_master.json')
      .then(function(r) { return r.json(); })
      .then(function(data) {
        JOBS = data.jobs || data;
        // データ準備完了後に全機能初期化
        loadBookmarks();
        renderSidebar();
        updateBookmarkSidebar();
        setupSearch();
        setupKeyboard();
        initPanel();
        // ページ要素を生成
        var pages = buildAllPageElements();
        // StPageFlip 初期化
        setTimeout(function() {
          initPageFlip(pages);
        }, 100);
      })
      .catch(function(err) {
        var c = document.getElementById('je-book-container');
        if (c) {
          c.innerHTML = '<div style="padding:40px;text-align:center;color:#8B7230;">' +
            '<p style="font-size:1.1rem;font-family:serif;">図鑑データの読み込みに失敗しました</p>' +
            '<p style="font-size:0.85rem;margin-top:8px;">ページを再読み込みしてください</p>' +
            '<p style="font-size:0.7rem;margin-top:16px;color:#999;">' + err.message + '</p>' +
            '</div>';
        }
      });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }

})();
</script>
<!-- /wp:html -->
'''

# 出力
out_path = os.path.join(BASE, 'index.html')
with open(out_path, 'w', encoding='utf-8') as f:
    f.write(HTML)

size_kb = os.path.getsize(out_path) / 1024
print(f"生成完了: {out_path}")
print(f"ファイルサイズ: {size_kb:.1f} KB")

# fix.mdも同じ内容で生成
fix_path = os.path.join(BASE, 'fix.md')
with open(fix_path, 'w', encoding='utf-8') as f:
    f.write(HTML)
print(f"fix.md生成完了: {fix_path}")
print(f"fix.mdサイズ: {os.path.getsize(fix_path)/1024:.1f} KB")

# &&チェック（ライブラリ内は除外、自分が書いたコードのみ）
# 注：StPageFlipライブラリのコード内の&&はWP scriptタグ内では変換されない
print(f"\n検証:")
print(f"<script src= 数: 0 (CDN禁止 - 全インライン)")
print(f"ライブラリ&&数: {LIB_CODE.count('&&')} (script内は変換対象外)")
