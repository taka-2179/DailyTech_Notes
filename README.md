# Daily Tech Notes

毎日1回、技術・マネジメント系の記事を自動公開する個人学習用Webアプリです。

## 特徴

- 📅 毎日朝6時に自動で記事が公開される
- 📱 スマホで読みやすいシンプルなUI
- 📝 Markdown形式で記事を管理
- 🎧 NotebookLMで音声化しやすい構成

## 使い方

### 1. 記事を書く

`drafts/` フォルダに、公開予定日をファイル名にした記事を作成します。

```markdown
---
title: 記事のタイトル
theme: 今日のテーマ（1文）
date: 2026-02-01
---

## 要点まとめ
- ポイント1
- ポイント2

## 実務への活かし方
実務での活用方法...

## 参考情報
- [参考リンク](URL)
```

### 2. 自動公開

毎日朝6時（JST）にGitHub Actionsが自動で実行され、その日の記事が公開されます。

### 3. 手動公開

```bash
python scripts/publish_article.py
```

## ディレクトリ構成

```
my_app/
├── .github/workflows/   # GitHub Actions
├── docs/                # 公開サイト
│   ├── index.html       # トップページ
│   ├── archive.html     # 過去記事一覧
│   └── articles/        # 公開済み記事
├── drafts/              # 下書き（公開待ち）
└── scripts/             # ユーティリティ
```

## GitHub Pagesの設定

1. リポジトリの Settings を開く
2. Pages セクションで Source を `Deploy from a branch` に設定
3. Branch を `main` の `/docs` に設定
4. Save をクリック

## ライセンス

個人利用
