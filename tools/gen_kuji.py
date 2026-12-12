"""スポーツくじ助成事業の紹介ページ（kuji/index.html）を生成する。
使い方: python3 tools/gen_kuji.py → python3 tools/nav.py → python3 tools/build_css.py
GROWINGの公式リンクバナー画像（img/growing_banner.*）があれば、文字のボタンの代わりにそれを表示する。
"""
import os, re, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GROWING = "https://www.toto-growing.com/"

idx = open(os.path.join(ROOT, "index.html"), encoding="utf8").read()
# トップページのフッターに表示中のスポーツくじロゴ（公式ロゴ画像）を再利用
m = re.search(r'<!-- ▼▼ スポーツ振興くじ助成 表示 ▼▼.*?<img src="(data:image/png;base64,[^"]+)"', idx, flags=re.S)
LOGO = m.group(1)

ky = open(os.path.join(ROOT, "kiyaku.html"), encoding="utf8").read()
head = ky[:ky.index("<main")]
head = head.replace("<title>利用会員規約｜ウマクスクール</title>", "<title>スポーツくじ助成事業のご紹介｜ウマクスクール</title>")
head = head.replace(
    '<meta name="description" content="ウマクスクール設立準備委員会 利用会員規約">',
    '<meta name="description" content="ウマクスクール設立準備委員会は、スポーツ振興くじ助成金（総合型地域スポーツクラブ創設支援事業）を受けて、堺区で総合型地域スポーツクラブの設立準備を進めています。助成事業の内容をご紹介します。">')
head = head.replace('<meta name="robots" content="noindex">\n', '')
head = head.replace('href="favicon.png"', 'href="../favicon.png"').replace('href="apple-touch-icon.png"', 'href="../apple-touch-icon.png"')
head = re.sub(r'href="kiyaku\.tw\.css(\?v=[0-9a-f]+)?"', 'href="index.tw.css"', head)
head = re.sub(r'<!-- GNAV -->.*?<!-- /GNAV -->', '<!-- GNAV --><!-- /GNAV -->', head, flags=re.S)
assert 'text/tailwind-config' in head and 'noindex' not in head

H2 = 'mt-10 font-display font-bold text-kon text-xl border-l-4 border-vita-orange pl-3'
LINK = 'text-vita-orange font-bold underline underline-offset-2'


def row(k, v):
    return ('<tr class="border-b border-kon/10"><th class="py-3 pr-4 text-left align-top font-bold text-kon whitespace-nowrap w-28">'
            + k + '</th><td class="py-3 leading-relaxed">' + v + '</td></tr>')


def item(n, t, paras):
    body = "".join("<p>" + p + "</p>" for p in paras)
    return ('<div class="mt-5 rounded-2xl border-2 border-kon/10 px-5 py-5">'
            '<p class="font-display font-bold text-kon"><span class="inline-grid place-items-center w-7 h-7 rounded-full bg-vita-orange text-white text-sm mr-2">'
            + str(n) + '</span>' + t + '</p><div class="mt-2 text-sm leading-relaxed space-y-1.5">' + body + '</div></div>')


rows = "".join([
    row("助成の種類", "スポーツ振興くじ助成金　総合型地域スポーツクラブ活動助成（総合型地域スポーツクラブ創設支援事業）"),
    row("事業名", "堺市総合型地域スポーツクラブ設立補助事業"),
    row("実施団体", "ウマクスクール設立準備委員会（堺市からの補助を受けて実施）"),
    row("実施年度", "令和8年度（2026年4月1日〜2027年3月31日）"),
    row("目的", "スポーツを通じた「人づくり、健康づくり、街づくり」を基本理念に、子どもから高齢者までが身近な場所でスポーツに親しめる環境を整えます。中学生にとっては、部活動に代わる新しいスポーツの場となるクラブをめざします。"),
])
items = "".join([
    item(1, "設立準備委員会の開催", [
        "クラブのかたちを話し合う設立準備委員会（定例会議）を、2026年4月から継続して開いています。",
        "活動場所（堺市立市小学校、関西大学 堺キャンパス）と指導者の確保、医療機関（阪堺病院 メディカルフィットネス「SCA」）との連携、事業計画づくりを進めています。",
    ]),
    item(2, "会員を募るための体験会", [
        "小学生を中心に、走り方・きそ体操・バレーボールなどの体験会を準備しています。",
        '次回：バレーボール教室　2027年1月9日（土）午前の予定です。詳しくは<a href="../volleyball/" class="' + LINK + '">バレーボール教室のページ</a>をご覧ください。',
    ]),
    item(3, "ホームページの制作と広報", [
        "このホームページは、スポーツ振興くじ助成金を受けて制作しました。体験会の案内や設立準備の進み具合を、ホームページ・LINE公式アカウント・Instagramでお知らせしています。",
    ]),
])

ARROW = '<svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M13 7l5 5-5 5M6 7l5 5-5 5"/></svg>'
banner_files = sorted(glob.glob(os.path.join(ROOT, "img", "growing_banner.*")))
if banner_files:   # 公式リンクバナーがある場合
    bn = os.path.basename(banner_files[0])
    growing = ('<p class="mt-5 text-center"><a href="' + GROWING + '" target="_blank" rel="noopener" class="inline-block">'
               '<img src="../img/' + bn + '" alt="スポーツくじ理念広報サイト GROWING" class="max-w-full h-auto mx-auto"></a></p>')
else:
    growing = ('<p class="mt-5 text-center"><a href="' + GROWING + '" target="_blank" rel="noopener" '
               'class="inline-flex items-center gap-2 rounded-full border-2 border-kon text-kon hover:bg-kon hover:text-white transition-colors font-bold px-6 py-3">'
               'スポーツくじ理念広報サイト「GROWING」を見る' + ARROW + '</a></p>')

main = '''<main class="pt-24 pb-16">
  <article class="max-w-3xl mx-auto px-5">
    <div class="bg-white rounded-3xl shadow-card px-6 py-10 md:px-12 md:py-14">
      <p class="text-center text-xs font-bold text-vita-orange tracking-widest">スポーツ振興くじ助成事業</p>
      <h1 class="mt-2 font-display font-black text-kon text-2xl md:text-3xl text-center leading-snug">スポーツくじ助成事業の<br class="sm:hidden">ご紹介</h1>

      <div class="mt-8 grid place-items-center">
        <img src="''' + LOGO + '''" alt="スポーツくじ（toto・BIG・WINNER）ロゴマーク" class="h-16 w-auto">
        <p class="mt-2 text-xs text-slate-500">スポーツ振興くじ助成事業</p>
      </div>

      <p class="mt-8 leading-relaxed">ウマクスクール設立準備委員会は、令和8年度（2026年度）、堺市を通じて<b class="text-kon">スポーツ振興くじ助成金（総合型地域スポーツクラブ創設支援事業）</b>を受け、堺区で総合型地域スポーツクラブ「ウマクスクール」をつくる準備を進めています。このページでは、助成金を受けて行っている事業の内容をお知らせします。</p>

      <h2 class="''' + H2 + '''">助成事業の概要</h2>
      <table class="mt-4 w-full text-sm"><tbody>''' + rows + '''</tbody></table>

      <h2 class="''' + H2 + '''">助成金を受けて行っていること</h2>
      ''' + items + '''

      <h2 class="''' + H2 + '''">実施状況と助成金の使いみちの公開</h2>
      <p class="mt-4 leading-relaxed">事業の実施状況と助成金の使いみちは、このページで公開します。令和8年度の実施結果は、年度の事業がまとまり次第、掲載します。</p>

      <h2 class="''' + H2 + '''">スポーツくじについて</h2>
      <p class="mt-4 leading-relaxed">スポーツくじ（toto・BIG・WINNER）の収益は、だれもが身近にスポーツに親しめる環境づくりなど、スポーツ振興のための助成に役立てられています。くわしくは、スポーツくじ理念広報サイト「GROWING」をご覧ください。</p>
      ''' + growing + '''
    </div>

    <p class="mt-8 text-center">
      <a href="../" class="inline-flex items-center gap-1.5 font-bold text-kon hover:text-vita-orange transition-colors">
        <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M15 19l-7-7 7-7"/></svg>
        トップページへ戻る
      </a>
    </p>
  </article>
</main>

<footer class="bg-kon-deep text-white/60 text-xs text-center py-6">
  &copy; 2026 ウマクスクール設立準備委員会 All Rights Reserved.
</footer>

</body>
</html>
'''
os.makedirs(os.path.join(ROOT, "kuji"), exist_ok=True)
open(os.path.join(ROOT, "kuji", "index.html"), "w", encoding="utf8").write(head + main)
print("written kuji/index.html", len(head + main), "| banner:", bool(banner_files))
