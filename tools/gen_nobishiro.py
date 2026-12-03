"""成長記録アプリ「のびしろノート」紹介ページ（/nobishiro/）を生成する。
gen_lp.py のテンプレート関数（page / h2 / steps / faq）を流用。
使い方: python3 tools/gen_nobishiro.py → python3 tools/nav.py → python3 tools/build_css.py
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_src = open(os.path.join(ROOT, 'tools', 'gen_lp.py'), encoding='utf-8').read().split('\n# ---------------- 走り方教室')[0]
ns = {'__file__': os.path.join(ROOT, 'tools', 'gen_lp.py')}
exec(_src, ns)
page, h2, steps, faq, ARROW = ns['page'], ns['h2'], ns['steps'], ns['faq'], ns['ARROW']

# ---- サンプルのデータ（架空） ----
SAMPLE_CARD = '''
<div class="relative bg-white rounded-[1.75rem] shadow-card p-5 sm:p-6 border-4 border-white ring-1 ring-kon/10 max-w-sm mx-auto rotate-[-1.5deg]">
  <span class="absolute -top-3 right-5 bg-vita-yellow text-kon text-[11px] font-black px-3 py-1 rounded-full shadow">サンプル</span>
  <div class="flex items-center justify-between">
    <p class="font-display font-black text-kon text-lg">のびしろカード</p>
    <p class="text-xs text-slate-500">2026.12</p>
  </div>
  <p class="mt-1 text-sm text-slate-600">〇〇 さん（小学4年）</p>
  <div class="mt-4 grid grid-cols-3 gap-2 text-center">
    <div class="bg-ac-soft rounded-2xl py-3"><p class="text-[11px] font-bold text-slate-500">50m走</p><p class="font-display font-black text-kon text-xl">9.3<span class="text-xs">秒</span></p><p class="text-[11px] font-bold text-vita-green">▲0.5秒</p></div>
    <div class="bg-orange-50 rounded-2xl py-3"><p class="text-[11px] font-bold text-slate-500">立ち幅跳び</p><p class="font-display font-black text-kon text-xl">158<span class="text-xs">cm</span></p><p class="text-[11px] font-bold text-vita-green">▲13cm</p></div>
    <div class="bg-vita-greenlight rounded-2xl py-3"><p class="text-[11px] font-bold text-slate-500">開脚</p><p class="font-display font-black text-kon text-xl">○</p><p class="text-[11px] font-bold text-vita-green">できた！</p></div>
  </div>
  <div class="mt-4 rounded-2xl bg-slate-50 p-3">
    <p class="text-[11px] font-bold text-slate-500">50m走のきろく<span class="font-normal">（上にいくほど速い）</span></p>
    <svg viewBox="0 0 260 90" class="mt-1 w-full" role="img" aria-label="50m走のタイムが4か月で9.8秒から9.3秒に伸びたサンプルのグラフ">
      <line x1="20" y1="75" x2="250" y2="75" stroke="#CBD5E1" stroke-width="1"/>
      <polyline points="30,62 100,46 170,34 240,16" fill="none" stroke="#F5821F" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
      <g fill="#fff" stroke="#F5821F" stroke-width="3"><circle cx="30" cy="62" r="4"/><circle cx="100" cy="46" r="4"/><circle cx="170" cy="34" r="4"/><circle cx="240" cy="16" r="5" fill="#F5821F"/></g>
      <g font-size="10" fill="#64748B" text-anchor="middle"><text x="30" y="88">9月</text><text x="100" y="88">10月</text><text x="170" y="88">11月</text><text x="240" y="88">12月</text></g>
      <g font-size="10" fill="#22346B" font-weight="700" text-anchor="middle"><text x="30" y="54">9.8</text><text x="240" y="9">9.3</text></g>
    </svg>
  </div>
  <p class="mt-3 text-sm leading-relaxed bg-kon-light rounded-2xl p-3"><span class="font-bold text-kon">指導員より：</span>スタートの1歩目がとても速くなりました！次は腕ふりを大きくしてみよう。</p>
</div>'''

body = f'''
<section class="relative bg-gradient-to-br from-kon to-kon-deep text-white pt-24 pb-14 md:pt-32 md:pb-20 overflow-hidden">
  <div class="absolute -right-24 -top-24 w-96 h-96 rounded-full bg-vita-orange/20" aria-hidden="true"></div>
  <div class="relative max-w-5xl mx-auto px-4 grid md:grid-cols-[1.15fr_1fr] gap-10 items-center">
    <div class="min-w-0">
      <p class="inline-block bg-vita-yellow text-kon text-xs font-bold px-3 py-1 rounded-full">ウマクスクールの全教室で活用</p>
      <h1 class="mt-4 font-display font-black text-[2.4rem] md:text-6xl leading-tight">のびしろノート</h1>
      <p class="mt-3 font-display font-bold text-lg md:text-2xl text-vita-yellow">がんばりが、記録と数字で「見える」。</p>
      <p class="mt-4 leading-relaxed text-white/90">ウマクスクールの成長記録アプリです。どの教室に通っても、測定や練習の記録をひとつのノートに残し、子どもの「のびしろ」を見える化。成長の記録は「のびしろカード」にして、ご家庭にお届けします。</p>
      <div class="mt-6 flex flex-col sm:flex-row gap-3">
        <a href="#sample" class="inline-flex items-center justify-center gap-2 bg-vita-orange hover:bg-vita-dark text-white font-bold px-6 py-3.5 rounded-full shadow-card transition-colors">サンプルを見る {ARROW}</a>
        <a href="../#programs" class="inline-flex items-center justify-center gap-2 bg-white/10 hover:bg-white/20 border border-white/30 font-bold px-6 py-3.5 rounded-full transition-colors">教室を見る</a>
      </div>
    </div>
    <div class="text-slate-700">{SAMPLE_CARD}</div>
  </div>
</section>

<section class="py-12 md:py-20 dots">
  <div class="max-w-5xl mx-auto px-4">
    {h2('FEATURE','のびしろノートでできること','text-vita-dark')}
    <div class="mt-6 grid sm:grid-cols-2 lg:grid-cols-4 gap-4">
      <div class="bg-white rounded-2xl shadow-card p-6"><p class="font-display font-black text-vita-orange text-3xl">01</p><p class="mt-2 font-bold text-kon">記録をひとつに</p><p class="mt-2 text-sm leading-relaxed">体力測定や教室ごとの記録を、ひとりに1冊のノートにまとめます。教室が変わっても、記録はつながります。</p></div>
      <div class="bg-white rounded-2xl shadow-card p-6"><p class="font-display font-black text-vita-orange text-3xl">02</p><p class="mt-2 font-bold text-kon">伸びがグラフで見える</p><p class="mt-2 text-sm leading-relaxed">前回からどれだけ伸びたかを、グラフでひと目で。小さな成長も見逃しません。</p></div>
      <div class="bg-white rounded-2xl shadow-card p-6"><p class="font-display font-black text-vita-orange text-3xl">03</p><p class="mt-2 font-bold text-kon">のびしろカードが届く</p><p class="mt-2 text-sm leading-relaxed">記録をまとめた「のびしろカード」を、ご家庭にお届けします。家族で成長を一緒に喜べます。</p></div>
      <div class="bg-white rounded-2xl shadow-card p-6"><p class="font-display font-black text-vita-orange text-3xl">04</p><p class="mt-2 font-bold text-kon">次の目標がわかる</p><p class="mt-2 text-sm leading-relaxed">指導員からのひとことで、次に何をがんばればいいかがわかります。</p></div>
    </div>
  </div>
</section>

<section id="sample" class="py-12 md:py-20 bg-white">
  <div class="max-w-5xl mx-auto px-4">
    {h2('SAMPLE','のびしろカードのサンプル','text-vita-dark')}
    <p class="mt-3 text-sm text-slate-500">※名前・記録はすべて架空のサンプルです。実際の項目やデザインは変わることがあります。</p>
    <div class="mt-8 grid md:grid-cols-[1fr_1fr] gap-8 items-center">
      <div class="text-slate-700">{SAMPLE_CARD}</div>
      <ul class="grid gap-3 text-sm">
        <li class="bg-kon-light rounded-2xl p-4"><span class="font-bold text-kon">いまの記録</span>　測定した項目と、前回からの伸びを表示します。</li>
        <li class="bg-kon-light rounded-2xl p-4"><span class="font-bold text-kon">きろくのグラフ</span>　月ごとの記録を並べて、伸びの流れが見えます。</li>
        <li class="bg-kon-light rounded-2xl p-4"><span class="font-bold text-kon">指導員より</span>　がんばったところと、次のチャレンジをひとことで。</li>
      </ul>
    </div>
  </div>
</section>

<section class="py-12 md:py-20 bg-kon-light">
  <div class="max-w-5xl mx-auto px-4">
    {h2('RECORD','どんなことを記録するの？','text-vita-dark')}
    <div class="mt-6 grid md:grid-cols-2 gap-4">
      <div class="bg-white rounded-2xl shadow-card p-6">
        <p class="font-bold text-kon text-lg">共通の体力測定</p>
        <p class="mt-1 text-xs text-slate-500">阪堺病院SCAと一緒に行う測定（例）</p>
        <ul class="mt-3 grid grid-cols-2 gap-2 text-sm">
          <li class="bg-ac-soft rounded-xl px-3 py-2"><span class="font-bold">走る</span>　50m走・20m走・プロアジリティ</li>
          <li class="bg-orange-50 rounded-xl px-3 py-2"><span class="font-bold">跳ぶ</span>　立ち幅跳び・立ち三段跳び</li>
          <li class="bg-vita-greenlight rounded-xl px-3 py-2"><span class="font-bold">やわらかさ</span>　開脚・伸脚・ブリッジ</li>
          <li class="bg-yellow-50 rounded-xl px-3 py-2"><span class="font-bold">投げる・蹴る</span>　ソフトボール投げ・リフティング</li>
        </ul>
      </div>
      <div class="bg-white rounded-2xl shadow-card p-6">
        <p class="font-bold text-kon text-lg">教室ごとの記録</p>
        <p class="mt-1 text-xs text-slate-500">それぞれの競技に合った項目を記録します</p>
        <ul class="mt-3 grid gap-2 text-sm">
          <li class="flex gap-3 items-center"><span class="shrink-0 w-24 font-bold text-kon">サッカー</span><span>リフティングの回数 など</span></li>
          <li class="flex gap-3 items-center"><span class="shrink-0 w-24 font-bold text-kon">走り方教室</span><span>50m走・スタートのタイム など</span></li>
          <li class="flex gap-3 items-center"><span class="shrink-0 w-24 font-bold text-kon">きそ体操</span><span>体力測定・柔軟性 など</span></li>
          <li class="flex gap-3 items-center"><span class="shrink-0 w-24 font-bold text-kon">ダンス<br>バレー</span><span>できるようになった技・ステップ など</span></li>
        </ul>
        <p class="mt-3 text-xs text-slate-500">※記録する項目は、教室ごとに指導員と決めていきます。</p>
      </div>
    </div>
  </div>
</section>

<section class="py-12 md:py-20 bg-white">
  <div class="max-w-3xl mx-auto px-4">
    {h2('FLOW','のびしろノートの流れ','text-vita-dark')}
    {steps([
      ('測る・記録する', '教室や測定会で、指導員が記録をのびしろノートに入力します。'),
      ('伸びを見る', '前回からの伸びや、これまでの記録をグラフで確認します。'),
      ('のびしろカードが届く', '記録をまとめたカードを、公式LINEなどでご家庭にお届けします。'),
      ('次の目標へ', '指導員からのひとことを手がかりに、次のチャレンジへ。'),
    ])}
  </div>
</section>

<section class="py-12 md:py-20 dots">
  <div class="max-w-3xl mx-auto px-4">
    {h2('FAQ','よくある質問','text-vita-dark')}
    <div class="mt-6 grid gap-3">{faq([
      ('のびしろノートは、どの教室で使えますか？', 'ウマクスクールのすべての教室で使っていく予定です。いくつかの教室に通う場合も、記録は1冊のノートにまとまります。'),
      ('保護者はどうやって記録を見られますか？', '記録をまとめた「のびしろカード」を、公式LINEなどでご家庭にお届けします。'),
      ('子どもの記録はほかの人に見られませんか？', '記録はクラブで管理し、カードはご家庭ごとにお届けします。ほかのご家庭に記録が届くことはありません。'),
    ])}</div>
  </div>
</section>
'''

html = page('nobishiro', 'のびしろノート', 'ウマクスクールの成長記録アプリ「のびしろノート」。すべての教室で記録を残し、伸びをグラフと「のびしろカード」で見える化します。',
            '#F5821F', '#D96D08', '#EEF3FB', 'のびしろノート', body,
            cta='../#programs', cta_label='教室を見る',
            cta_section='''<section class="py-12 md:py-20 bg-ac-soft"><div class="max-w-3xl mx-auto px-4 text-center">
    <h2 class="font-display font-black text-kon text-2xl md:text-3xl">のびしろノートは、すべての教室で</h2>
    <p class="mt-3 text-sm md:text-base">気になる教室の体験から、のびしろノートを始めてみませんか。</p>
    <div class="mt-6 flex flex-col sm:flex-row gap-3 justify-center">
      <a href="../#programs" class="inline-flex items-center justify-center gap-2 bg-kon hover:bg-kon-deep text-white font-display font-bold text-lg px-8 py-4 rounded-full shadow-card">教室を見る ''' + ARROW + '''</a>
      <a href="../#entry" class="inline-flex items-center justify-center gap-2 bg-vita-orange hover:bg-vita-dark text-white font-display font-bold text-lg px-8 py-4 rounded-full shadow-card">体験に申し込む ''' + ARROW + '''</a>
    </div></div></section>''')
os.makedirs(os.path.join(ROOT, 'nobishiro'), exist_ok=True)
open(os.path.join(ROOT, 'nobishiro', 'index.html'), 'w', encoding='utf-8').write(html)
print('wrote nobishiro/index.html')
