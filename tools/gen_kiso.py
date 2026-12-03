"""きそ体操教室（阪堺病院SCA）のページを生成する。
gen_lp.py のヘルパー関数を流用（gen_lp.py 本体のページ書き出しは実行しない）。
使い方: python3 tools/gen_kiso.py → python3 tools/nav.py → python3 tools/build_css.py
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'gen_lp.py'), encoding='utf-8').read()
src = src.split('# ---------------- 走り方教室')[0]
ns = {}
exec(src, ns)
page, h2, facts, steps, faq, entry, ARROW, TBD, ROOT = (ns[k] for k in ['page', 'h2', 'facts', 'steps', 'faq', 'entry', 'ARROW', 'TBD', 'ROOT'])

PROG = 'きそ体操教室'
E = entry(PROG)

photo_hero = ns['photo_hero']
hero = photo_hero('../img/kiso_hero.jpg','スタートダッシュの測定に取り組む小学生と、記録する阪堺病院SCAのトレーナー','小学生｜スポーツをしている子・これから始める子','bg-vita-green text-white','きそ体操教室','ケガをしない体の「土台」を、<br class="sm:hidden">医療のプロと。','阪堺病院SCAのトレーナーが主役の体づくり教室です。いまの体を<span class="font-bold text-white">測って知る「適性診断」</span>と、ケガをしにくい<span class="font-bold text-white">基礎体幹づくり</span>で、どのスポーツにも活きる体を育てます。',[(E,'体験を申し込む',True),('#coach','指導するのは',False)],'写真：阪堺病院SCAによる測定の様子（写真提供：阪堺病院SCA）','75% center')


body = hero + f'''
<section class="py-12 md:py-20 dots">
  <div class="max-w-5xl mx-auto px-4">
    {h2('POINT','この教室の3つのポイント','text-vita-green')}
    <div class="mt-6 grid md:grid-cols-3 gap-4">
      <div class="bg-white rounded-2xl shadow-card p-6"><p class="font-display font-black text-vita-green text-3xl">01</p><p class="mt-2 font-bold text-kon">体を「測って」知る、適性診断</p><p class="mt-2 text-sm leading-relaxed">スピード・敏捷性・跳躍力・柔軟性などを測り、いまの体の強みと伸びしろを確かめます。どんなスポーツが向いているかを考えるヒントにも。</p></div>
      <div class="bg-white rounded-2xl shadow-card p-6"><p class="font-display font-black text-vita-green text-3xl">02</p><p class="mt-2 font-bold text-kon">ケガをしにくい「基礎体幹」</p><p class="mt-2 text-sm leading-relaxed">正しい姿勢、体幹、関節の動く範囲（可動域）など、医療機関の知見をもとに、ケガをしにくい体の使い方を身につけます。</p></div>
      <div class="bg-white rounded-2xl shadow-card p-6"><p class="font-display font-black text-vita-green text-3xl">03</p><p class="mt-2 font-bold text-kon">どのスポーツにも活きる動き</p><p class="mt-2 text-sm leading-relaxed">走る・跳ぶ・投げる・支えるの基本動作を、バランス・リズム・反応のトレーニングで。いまの競技にも、これからの競技にもつながります。</p></div>
    </div>
  </div>
</section>

<section class="py-12 md:py-20 bg-white">
  <div class="max-w-5xl mx-auto px-4">
    {h2('STYLE','参加のしかたは2通り','text-vita-green')}
    <div class="mt-6 grid md:grid-cols-2 gap-5">
      <div class="rounded-2xl border-2 border-vita-green/30 bg-vita-greenlight p-6">
        <p class="inline-block bg-vita-green text-white text-xs font-bold px-3 py-1 rounded-full">単独コース</p>
        <p class="mt-3 font-display font-black text-kon text-xl">きそ体操教室だけで参加</p>
        <p class="mt-2 text-sm leading-relaxed">60分まるごと、SCAのトレーナーによる体づくり。適性診断と基礎体幹づくりにじっくり取り組みます。</p>
      </div>
      <div class="rounded-2xl border-2 border-kon/20 bg-kon-light p-6">
        <p class="inline-block bg-kon text-white text-xs font-bold px-3 py-1 rounded-full">競技とセット</p>
        <p class="mt-3 font-display font-black text-kon text-xl">各競技の前の「事前体操」として</p>
        <p class="mt-2 text-sm leading-relaxed">競技の教室の前半に、きそ体操（ウォームアップ・体づくり）を組み合わせる日もあります。例：<a href="../running/" class="font-bold text-kon underline underline-offset-2">走り方教室</a>では前半がSCAの体づくり、後半が陸上指導員による走り方の技術です。</p>
      </div>
    </div>
  </div>
</section>

<section class="py-12 md:py-20 bg-white">
  <div class="max-w-5xl mx-auto px-4">
    {h2('PHOTO','測定・指導の様子','text-vita-green')}
    <div class="mt-6 grid md:grid-cols-2 gap-4">
      <figure><div class="relative"><img src="../img/kiso_measure.jpg" alt="タブレットで測定結果を記録する阪堺病院SCAの岡野敬一郎トレーナー" class="w-full rounded-2xl shadow-card aspect-[4/3] object-cover"><span class="absolute right-3 top-3 inline-flex items-center gap-2 bg-white/95 text-kon text-sm font-bold rounded-full pl-1 pr-3 py-1 shadow-card"><span class="w-6 h-6 rounded-full bg-vita-green text-white grid place-items-center text-xs">1</span>タイムを測る</span></div><figcaption class="mt-2 text-xs text-slate-500">計測機器のタイムを、トレーナーがその場でタブレットに記録します。</figcaption></figure>
      <figure><div class="relative"><img src="../img/kiso_form.jpg" alt="メジャーを使った測定で、子どもの動きを確認する阪堺病院SCAのトレーナー" class="w-full rounded-2xl shadow-card aspect-[4/3] object-cover" loading="lazy"><span class="absolute left-3 top-3 inline-flex items-center gap-2 bg-white/95 text-kon text-sm font-bold rounded-full pl-1 pr-3 py-1 shadow-card"><span class="w-6 h-6 rounded-full bg-vita-green text-white grid place-items-center text-xs">2</span>動きを確かめる</span></div><figcaption class="mt-2 text-xs text-slate-500">トレーナーがそばで、一人ひとりの動きと記録を確認します。</figcaption></figure>
    </div>
    <p class="mt-3 text-xs text-slate-500">写真提供：阪堺病院SCA</p>
  </div>
</section>

<section class="py-12 md:py-20 bg-[#F6FAF7]">
  <div class="max-w-3xl mx-auto px-4">
    {h2('PROGRAM','単独コース 1回の流れ（例・60分）','text-vita-green')}
    <p class="mt-3 text-sm text-slate-500">内容は参加者の学年・人数に合わせて調整します。</p>
    {steps([
      ('ウォームアップ（約10分）','動物歩きやリズムあそびで、楽しく体を温めます。'),
      ('コーディネーション（約20分）','バランス・リズム・反応のトレーニング。ラダーやケンケンパ、ボールを使います。'),
      ('体幹・可動域（約15分）','正しい姿勢と、ケガをしにくい体の使い方を身につけます。'),
      ('チャレンジ（約10分）','ミニサーキットで、その日に練習した動きを発揮します。'),
      ('クールダウン（約5分）','ふりかえりとあいさつ。'),
    ]).replace('bg-ac', 'bg-vita-green')}
    <p class="mt-4 text-sm leading-relaxed bg-white rounded-2xl shadow-card p-5"><span class="font-bold text-kon">適性診断（測定）</span>は、教室の中で定期的に行う予定です。測った記録は、前回からの伸びが分かるように残していきます。</p>
  </div>
</section>

<section id="coach" class="py-12 md:py-20 bg-kon-light">
  <div class="max-w-5xl mx-auto px-4">
    {h2('COACH','指導するのは','text-vita-green')}
    <div class="mt-6 bg-white rounded-3xl shadow-card p-6 md:p-8 grid md:grid-cols-[220px_1fr] gap-6 md:gap-8 items-start">
      <img src="../img/coach_okano.jpg" alt="岡野敬一郎コーチ" class="w-44 md:w-full mx-auto rounded-2xl aspect-[3/4] object-cover object-top">
      <div class="min-w-0">
        <p class="text-sm font-bold text-vita-green">阪堺病院 SCA</p>
        <p class="mt-1 font-display font-black text-kon text-2xl md:text-3xl">岡野 敬一郎</p>
        <div class="mt-4 flex flex-wrap gap-2">
          <span class="text-xs font-bold bg-vita-greenlight text-vita-green px-3 py-1.5 rounded-full">JSPO-AT（日本スポーツ協会公認アスレティックトレーナー）</span>
          <span class="text-xs font-bold bg-kon-light text-kon px-3 py-1.5 rounded-full">NSCA-CPT</span>
        </div>
        <ul class="mt-5 space-y-3 text-sm leading-relaxed border-l-2 border-vita-green/40 pl-5">
          <li>大阪リゾート＆スポーツ専門学校 アスレティックトレーナー科 卒業</li>
          <li>タチリュウコンディショニングジム（2016〜2021）<br><span class="text-slate-500">大学野球チーム・高校野球チーム（2校）・ボーイズリーグチーム・社会人ラグビーチームに帯同</span></li>
          <li><span class="font-bold text-kon">東北楽天ゴールデンイーグルス</span>（2022〜2025）<br><span class="text-slate-500">一軍S&amp;Cコーチ</span></li>
          <li>阪堺病院SCA（2026〜）<br><span class="text-slate-500">高校野球6チームのコンディショニングサポートを担当</span></li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="py-12 md:py-20 bg-white">
  <div class="max-w-3xl mx-auto px-4">
    {h2('INFO','開催概要','text-vita-green')}
    {facts([
      ('対象','小学生（いまスポーツをしている子、これからスポーツを始める子）'),
      ('時間','単独コースは60分（予定）'),
      ('会場','関西大学 堺キャンパス・堺市立市小学校'),
      ('日程',TBD),
      ('参加費',TBD),
      ('持ち物','運動しやすい服装・運動靴・飲み物'),
      ('指導','阪堺病院SCA（岡野 敬一郎）'),
    ])}
  </div>
</section>

<section class="py-12 md:py-20 dots">
  <div class="max-w-3xl mx-auto px-4">
    {h2('FAQ','よくある質問','text-vita-green')}
    <div class="mt-6 grid gap-3">{faq([
      ('運動が苦手でも参加できますか？','はい。体の使い方の基本から行うので、運動が苦手な子や、これからスポーツを始める子にもおすすめです。'),
      ('いま習っているスポーツがあっても参加できますか？','もちろんです。ケガをしにくい体づくりは、どの競技にも役立ちます。いま取り組んでいる競技の土台づくりとして参加できます。'),
      ('適性診断とは何ですか？','スピード・敏捷性・跳躍力・柔軟性などを測って、いまの体の強みと伸びしろを確かめるものです。測定の内容は回によって変わることがあります。'),
    ]).replace('text-kon cursor-pointer','text-kon cursor-pointer')}</div>
  </div>
</section>
'''

desc = '阪堺病院SCAのトレーナーによる、小学生向けの体づくり教室。適性診断（測定）と、ケガをしにくい基礎体幹づくりで、どのスポーツにも活きる体を育てます。単独コースと、各競技の事前体操としてのセット開催があります。'
os.makedirs(f'{ROOT}/kiso', exist_ok=True)
html = page('kiso', PROG, desc, '#3E9B4F', '#2F7D3E', '#E9F5EB', PROG, body)
open(f'{ROOT}/kiso/index.html', 'w', encoding='utf-8').write(html)
print('wrote kiso/index.html')
