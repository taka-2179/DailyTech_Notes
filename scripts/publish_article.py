#!/usr/bin/env python3
"""
記事公開スクリプト
drafts/ にある公開予定日の記事を docs/articles/ へ移動し、
index.json を更新する。
"""

import json
import os
import re
import shutil
from datetime import datetime
from pathlib import Path


def parse_frontmatter(content: str) -> dict:
    """Markdownのフロントマターをパースする"""
    match = re.match(r'^---\n(.*?)\n---\n', content, re.DOTALL)
    if not match:
        return {}
    
    frontmatter = {}
    for line in match.group(1).split('\n'):
        if ':' in line:
            key, value = line.split(':', 1)
            frontmatter[key.strip()] = value.strip()
    
    return frontmatter


def convert_to_html(markdown: str, meta: dict) -> str:
    """MarkdownをHTMLに変換する"""
    # フロントマターを除去
    content = re.sub(r'^---[\s\S]*?---\n', '', markdown)
    
    # 基本的な変換
    html_content = content
    # 見出し
    html_content = re.sub(r'^### (.+)$', r'<h3>\1</h3>', html_content, flags=re.MULTILINE)
    html_content = re.sub(r'^## (.+)$', r'<h3>\1</h3>', html_content, flags=re.MULTILINE)
    # リスト
    html_content = re.sub(r'^- (.+)$', r'<li>\1</li>', html_content, flags=re.MULTILINE)
    # リンク
    html_content = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2" target="_blank">\1</a>', html_content)
    # 連続するリストをulで囲む
    html_content = re.sub(r'(<li>.*</li>\n?)+', r'<ul>\g<0></ul>', html_content)
    # 段落
    paragraphs = html_content.split('\n\n')
    html_content = ''.join(f'<p>{p}</p>' if not p.startswith('<') else p for p in paragraphs if p.strip())
    
    # HTMLテンプレート
    return f'''<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{meta.get('theme', '')}">
  <title>{meta.get('title', '記事')} - Daily Tech Notes</title>
  <link rel="stylesheet" href="../css/style.css">
</head>
<body>
  <div class="container">
    <header>
      <h1>📚 Daily Tech Notes</h1>
      <nav>
        <a href="../index.html">今日の記事</a>
        <a href="../archive.html">過去記事</a>
      </nav>
    </header>

    <main>
      <article>
        <h2>{meta.get('title', '記事')}</h2>
        <div class="meta">{meta.get('date', '')}</div>
        {f'<div class="theme">💡 {meta.get("theme", "")}</div>' if meta.get('theme') else ''}
        {html_content}
      </article>
    </main>

    <footer>
      <p>© 2026 Daily Tech Notes - 個人学習用</p>
    </footer>
  </div>
</body>
</html>'''


def publish_article(today: str = None):
    """当日の記事を公開する"""
    if today is None:
        today = datetime.now().strftime('%Y-%m-%d')
    
    # パスの設定
    base_dir = Path(__file__).parent.parent
    drafts_dir = base_dir / 'drafts'
    articles_dir = base_dir / 'docs' / 'articles'
    index_file = articles_dir / 'index.json'
    
    # 公開対象の記事を検索
    draft_file = drafts_dir / f'{today}.md'
    
    if not draft_file.exists():
        print(f'公開対象の記事がありません: {draft_file}')
        return False
    
    # 記事を読み込み
    with open(draft_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    meta = parse_frontmatter(content)
    
    # Markdownファイルをコピー
    dest_md = articles_dir / f'{today}.md'
    shutil.copy(draft_file, dest_md)
    
    # HTMLファイルを生成
    html_content = convert_to_html(content, meta)
    dest_html = articles_dir / f'{today}.html'
    with open(dest_html, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    # index.jsonを更新
    if index_file.exists():
        with open(index_file, 'r', encoding='utf-8') as f:
            articles = json.load(f)
    else:
        articles = []
    
    # 新しい記事を先頭に追加
    new_article = {
        'date': today,
        'title': meta.get('title', '無題'),
        'theme': meta.get('theme', ''),
        'file': f'{today}.md'
    }
    
    # 重複チェック
    articles = [a for a in articles if a['date'] != today]
    articles.insert(0, new_article)
    
    # 日付でソート（新しい順）
    articles.sort(key=lambda x: x['date'], reverse=True)
    
    with open(index_file, 'w', encoding='utf-8') as f:
        json.dump(articles, f, ensure_ascii=False, indent=2)
    
    # 下書きを削除
    draft_file.unlink()
    
    print(f'記事を公開しました: {today} - {meta.get("title", "無題")}')
    return True


if __name__ == '__main__':
    import sys
    
    if len(sys.argv) > 1:
        # 日付が指定された場合
        publish_article(sys.argv[1])
    else:
        # 今日の日付
        publish_article()
