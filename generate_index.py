import os
import glob
from bs4 import BeautifulSoup

POSTS_DIR = 'posts'
OUTPUT_FILE = 'index.html'

articles = []

for filepath in sorted(glob.glob(f"{POSTS_DIR}/*.html"), reverse=True):
    filename = os.path.basename(filepath)
    if filename == OUTPUT_FILE:
        continue
        
    with open(filepath, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')
        title = soup.title.string.strip() if soup.title and soup.title.string else filename
        url = filepath.replace('\\', '/')
        
        # 拡張子(.html)を除いたファイル名をサブ情報として取得（日付などを表示したい場合に便利）
        meta = os.path.splitext(filename)[0]
        
        articles.append({'title': title, 'url': url, 'meta': meta})

html_content = """<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>ブログ一覧</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <h1>Articles</h1>
  <ul class="card-grid">
"""

for article in articles:
    html_content += f"""    <li class="card">
      <a href="{article["url"]}">
        <h2 class="card-title">{article["title"]}</h2>
        <span class="card-meta">{article["meta"]}</span>
      </a>
    </li>\n"""

html_content += """  </ul>
</body>
</html>
"""

with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
    f.write(html_content)
