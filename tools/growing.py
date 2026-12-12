"""トップページのフッターに、スポーツくじ理念広報サイト「GROWING」へのリンクを差し込む。
img/growing_banner.(png|jpg|gif) があれば公式リンクバナー画像で、無ければ文字のボタンで表示する。
使い方: python3 tools/growing.py   （index.html の <!-- GROWING -->〜<!-- /GROWING --> を置き換える）
"""
import os, re, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = "https://www.toto-growing.com/"
p = os.path.join(ROOT, "index.html")
h = open(p, encoding="utf8").read()
files = sorted(glob.glob(os.path.join(ROOT, "img", "growing_banner.*")))
if files:
    bn = os.path.basename(files[0])
    inner = ('<a href="' + URL + '" target="_blank" rel="noopener" class="inline-block mt-4">'
             '<img src="img/' + bn + '" alt="スポーツくじ理念広報サイト GROWING" class="max-w-full h-auto mx-auto"></a>')
else:
    inner = ('<a href="' + URL + '" target="_blank" rel="noopener" class="mt-4 inline-flex items-center gap-1.5 rounded-full bg-white text-kon font-bold text-xs px-4 py-2 hover:bg-vita-orange hover:text-white transition-colors">'
             'スポーツくじ理念広報サイト「GROWING」'
             '<svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M13 7l5 5-5 5M6 7l5 5-5 5"/></svg></a>')
block = "<!-- GROWING -->" + inner + "<!-- /GROWING -->"
assert "<!-- GROWING -->" in h, "index.html に <!-- GROWING --> の目印がありません"
h = re.sub(r"<!-- GROWING -->.*?<!-- /GROWING -->", lambda m: block, h, flags=re.S)
open(p, "w", encoding="utf8").write(h)
print("growing link:", "banner image " + os.path.basename(files[0]) if files else "text button")
