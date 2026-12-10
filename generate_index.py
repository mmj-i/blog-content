import os
import glob
from bs4 import BeautifulSoup

# 記事HTMLが入っているフォルダ（例: 'posts'。ルート直下なら '.'）
POSTS_DIR = 'posts'
OUTPUT_FILE = 'index.html'

articles = []

# 指定フォルダ内のすべての.htmlファイルを検索
for filepath in sorted(glob.glob(f"{POSTS_DIR}/*.html"), reverse=True):
    # index.html自体は除外
    if os.path.basename(filepath) == OUTPUT_FILE:
        continue
        
    with open(filepath, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')
        # <title>タグを取得（なければファイル名を使用）
        title = soup.title.string.strip() if soup.title and soup.title.string else os.path.basename(filepath)
        
        # パスをURL用に調整（Windows対策）
        url = filepath.replace('\\', '/')
        articles.append({'title': title, 'url': url})

# index.htmlのHTMLテンプレート
html_content = f"""<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>ブログ一覧</title>
  <style>
    body {{ font-family: sans-serif; max-width: 800px; margin: 40px auto; padding: 0 20px; line-height: 1.6; }}
    ul {{ list-style: none; padding: 0; }}
    li {{ margin-bottom: 12px; padding-bottom: 12px; border-bottom: 1px solid #eee; }}
    a {{ text-decoration: none; color: white; font-size: 1.1em; font-weight: bold; background: linear-gradient(skyblue, blue); border-radius: 5px; padding: 5px; }}
    a:hover {{ text-decoration: none; box-shadow: 5px 5px 15px lightgray; }}
  </style>
</head>
<body>
  <h1>ブログ記事一覧</h1>
  <ul>
"""

for article in articles:
    html_content += f'    <li><a href="{article["url"]}">{article["title"]}</a></li>\n'

html_content += """  </ul>
</body>
</html>
"""

with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
    f.write(html_content)
