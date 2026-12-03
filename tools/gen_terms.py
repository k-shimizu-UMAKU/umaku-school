"""SENYO F.C. / Sakai Dance Zone の「規約・お支払い」ページを生成する。
内容は Googleサイト（umakuschool）と Googleドライブの規約PDF を転記したもの。
使い方: python3 tools/gen_terms.py → python3 tools/nav.py → python3 tools/build_css.py
"""
import os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

BANK_KIYO = [
    ('銀行名', '紀陽銀行（金融機関コード：0163）'),
    ('支店名', '堺支店（支店コード：851）'),
    ('口座種別', '普通'),
    ('口座番号', '822222'),
    ('口座名義', 'ウマクスクールセツリツジユンビイインカイ'),
]

BANK = [
    ('銀行名', '住信SBIネット銀行（金融機関コード：0038）'),
    ('支店名', '法人第一支店（支店コード：106）'),
    ('口座種別', '普通'),
    ('口座番号', '1809948'),
    ('口座名義', 'ウマク（カ）'),
]

PAGES = {
    'senyo-fc-terms.html': dict(
        name='SENYO F.C.', full='SENYO F.C.（泉陽フットボールクリニック）', accent='#D7262C', soft='#FDECEC',
        back='senyo-fc.html', bank=BANK_KIYO, fees=[('年会費', '2,500'), ('月謝（1ヶ月）', '2,000'), ('3ヶ月', '6,000'), ('6ヶ月', '12,000')],
        fee_note='月謝は「1ヶ月・3ヶ月・6ヶ月」の更新プランからお選びいただけます。遠征費など別途必要な場合があります。',
        after='ご入金の確認が取れ次第、SENYO F.C.の会員用LINE公式アカウントへご招待します。次の練習スケジュールは、そちらでご確認ください。',
        title='SENYO FOOTBALL CLINIC 規約',
        intro='',
        articles=[
            ('第1条（名称および所在地）', ['本フットボールクリニックは、ウマクスクールの事業として泉陽高校サッカー部OB会が運営する。SENYO FOOTBALL CLINICと称し、堺市堺区車之町東３−２−１ 大阪府立泉陽高等学校（内）に事務所を置く。']),
            ('第2条（目的）', ['1. 本フットボールクリニックは、泉陽高校サッカー部のアカデミー組織とし、高校年代で必要とされる技術を中学年代より長期的展望に基づく一貫した指導にて技術向上を図るとともに泉陽高校サッカー部で活躍できる選手を育成する。', '2. 所属する団体での活動だけでは専門的な指導が十分でない選手に対して、技術の向上および普及に努めるとともに、スポーツへの正しい理解を深め健全な心身の育成を図り地域のスポーツ振興に寄与する。']),
            ('第3条（構成）', ['中学生ならびに泉陽高校サッカー部員で構成する。']),
            ('第4条（入会資格及び手続き）', ['本フットボールクリニックに入会できる者は、本規約に賛同した者とし、スポーツを行うに適した健康状態であり、本フットボールクリニックが入会に適すると認めた者（以下会員という）とする。また、所定の入会申込書兼同意書に必要事項を記入し、提出することとします。']),
            ('第5条（入会金、月会費、自己負担金等）', ['会員は、別に定める入会金、月会費を所定の期日までに納入すること。一旦納入した各費用は、不可抗力による場合を除いては返金しないものとする。入会金、月会費は別に定める。練習着・スパイク等の用具ならびに、会場までの交通費・食費等については自己負担とする。']),
            ('第6条（遵守事項）', ['会員は本規約を遵守すると共に、クリニック開催会場での諸規則に従う。']),
            ('第7条（活動期間・活動日）', ['本フットボールクリニックの活動期間は、原則として毎年4月から翌年3月末までの1年間とする。また雨天代替は設定しない。その決定及び日程調整は本フットボールクリニックに一任するものとする。本フットボールクリニックの活動日は、泉陽高校サッカー部の活動日と同日とするが、すべての練習に参加できるものではない。練習参加可能日程については前月までに告知する。また火曜日の18時〜19時については、中学生のみでの活動とする。']),
            ('第8条（活動内容）', ['平日（火曜日・水曜日・金曜日）ならびに休日（土曜日または日曜日）にクリニックもしくは泉陽高校サッカー部との合同練習を開催する。ただし毎週の開催を保証するものではない。また休日にはSENYO F.C.として試合を行うこともある。']),
            ('第9条（届出事項の変更）', ['会員は、本フットボールクリニックに届出た氏名、電話番号等について変更があった場合はスタッフまで連絡するものとする。']),
            ('第10条（入会・継続）', ['入会日は練習参加開始日とする。年度途中の入会の場合も年会費がかかる。毎年4月に継続の意思があり週2回以上本フットボールクリニックに参加できる会員が月会費を納入した時点で継続できるものとする。']),
            ('第11条（退会）', ['1. 会員が都合により退会する場合は、スタッフまで申し出る。', '2. 一旦退会した会員が再入会する場合、入会金、月会費を再度支払うものとする。']),
            ('第12条（休会）', ['会員が都合により休会する場合は、スタッフまで申し出る。']),
            ('第13条（復帰）', ['休会した会員が復帰する場合は、復帰希望月を申し出、本フットボールクリニックの承認を得る。']),
            ('第14条（写真・映像の使用）', ['本フットボールクリニックの活動中にスタッフが撮影した写真・映像は、本フットボールクリニックのSNSならびにウマクスクールのSNS・ホームページ、泉陽高校サッカー部ブログに広報活動として掲載する場合がある。本規約に同意した段階で撮影した写真・映像の肖像権は本フットボールクリニックに帰属するものとするが、プライバシー保護の観点から、掲載について配慮を申し出ることはできる。またクリニック開催中に保護者が本人を撮影することは妨げないが、SNS等ネットへの投稿には、他選手の肖像権ならびにプライバシーを侵害していないか十分に配慮すること。']),
            ('第15条（保険）', ['会員は、入会と共にスポーツ安全協会の保険に入る。加入手続きはすべて本フットボールクリニックにて行う。活動中に発生した事故については、保険の範囲内において補償されるものとし、保険の範囲外について、本フットボールクリニックは一切損害賠償の責を負わないものとする。']),
            ('第16条（負傷時の処置）', ['会員が練習時に負傷した場合には本フットボールクリニックスタッフが応急処置を施す。ただしその後の治療、入院、通院等については各家庭で責任を持って行うものとし、本フットボールクリニックは一切責任を負わない。']),
            ('第17条（除名）', ['会員（親権者含む）が次の事項等に該当するとき、その他本フットボールクリニックが会員として不適格と判断した者に対し、本フットボールクリニック会員より除名することができる。', '1. 本規約に違反したとき、または違反したと判断したとき', '2. 本フットボールクリニックの名誉と品格を著しく毀損したとき']),
            ('第18条（組織）', ['本フットボールクリニックの運営組織は、ウマクスクールの規約に準ずる。']),
            ('第19条（改定）', ['本フットボールクリニックは必要に応じ、随時本規約を改定できる。また本規約にない事項について細則を定めることができる。']),
        ],
        fusoku='本規約は、令和７年（2025年）４月１日より施行する。',
    ),
    'dance-terms.html': dict(
        name='SAKAI DANCE ZONE', full='SAKAI DANCE ZONE（サカイダンスゾーン）', accent='#8B2FC9', soft='#F4ECFB',
        back='dance.html', fees=[('月会費', '3,000')], fee_note='',
        after='ご入金の確認が取れ次第、Sakai Dance Zoneの会員用LINE公式アカウントへご招待します。次の練習スケジュールは、そちらでご確認ください。',
        title='Sakai Dance Zone 規約',
        intro='本規約は、「Sakai Dance Zone」（以下「当スクール」といいます）の運営および利用に関する事項を定めたものです。入会された時点で、本規約に同意されたものとみなします。',
        articles=[
            ('第1条（目的）', ['当スクールは、ヒップホップダンスを通じて、地域の子どもたちの健全な育成と身体活動の機会を提供することを目的とします。']),
            ('第2条（クラス構成）', ['当スクールは、以下のクラスを設けています。指導内容はそれぞれのレベルに応じて構成されます。', '① 入門クラス：ダンス未経験者向け', '② 初級クラス：ダンス経験が浅い方、または少し経験がある方向け', '③ 中級クラス：一定の経験があり、さらにレベルアップを目指す方向け', '※ジャンルはHIPHOPを中心に、ストレッチ・アイソレーション・リズム取り・振付など、基礎を大切にした構成です。']),
            ('第3条（活動場所）', ['活動は以下のいずれかの施設で行われます。会場は都度ご案内いたします。', '堺市立市小学校', '関西大学 堺キャンパス']),
            ('第4条（活動日・時間）', ['以下の時間帯にて活動します。', '金曜日：17:50〜18:40']),
            ('第5条（会費）', ['月会費：3,000円', '会費には、会場費・指導員報酬・雑費が含まれます。', 'お支払いは月初に指定の方法でお願いします（現金／振込など）。']),
            ('第6条（入退会・休会）', ['入会時には、申込フォームからの提出および月会費の納入が必要です。', '退会・休会を希望される場合は、前月末までにご連絡ください。', '月途中の退会でも、月会費の返金はできかねます。']),
            ('第7条（保険）', ['参加者の万一の怪我などに備え、スポーツ保険に加入することを推奨しています。詳細は別途ご案内いたします。']),
            ('第8条（遵守事項）', ['参加者および保護者は、以下の事項を遵守してください。', '時間厳守・欠席時の連絡', '他の参加者への迷惑行為の禁止', '安全面を考慮した服装・水分持参の徹底']),
            ('第9条（撮影・広報）', ['活動中に撮影した写真や映像は、当スクールの広報（チラシ・SNS等）に使用することがあります。掲載を希望されない場合は事前にお知らせください。']),
            ('第10条（変更・中止）', ['活動内容やスケジュールは、講師や会場の都合等により変更または中止となる場合があります。その際は速やかにご連絡いたします。']),
        ],
        fusoku='本規約は、令和７年（２０２５年）６月１日より施行する。',
    ),
}

ICON_COPY = '<svg width="14" height="14" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24" aria-hidden="true"><rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15V5a1 1 0 0 1 1-1h10"/></svg>'
BACK = '<svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M15 19l-7-7 7-7"/></svg>'


def page(fn, d):
    e = html.escape
    fees = ''.join(f'<div class="flex-1 min-w-[8rem] bg-ac-soft rounded-2xl px-5 py-4"><p class="text-sm font-bold text-ac">{k}</p><p class="mt-1 font-display font-black text-kon whitespace-nowrap"><span class="text-[1.65rem] sm:text-3xl">{v}</span> 円</p></div>' for k, v in d['fees'])
    note = f'<p class="mt-3 text-sm text-slate-500">※{d["fee_note"]}</p>' if d['fee_note'] else ''
    bank = ''.join(f'<div class="grid grid-cols-[6rem_1fr] gap-3 py-3 border-b border-kon/10 last:border-0"><dt class="text-sm font-bold text-kon">{k}</dt><dd class="min-w-0 flex items-center justify-between gap-2 flex-wrap"><span class="select-all font-medium">{v}</span>' + (f'<button type="button" class="copy shrink-0 inline-flex items-center gap-1 text-xs font-bold text-ac border border-ac/40 rounded-full px-3 py-1.5" data-copy="{v}">{ICON_COPY}コピー</button>' if k == '口座番号' else '') + '</dd></div>' for k, v in d.get('bank', BANK))
    arts = ''
    for i, (h, ps) in enumerate(d['articles']):
        body = ''.join(f'<p class="mt-1 leading-relaxed">{e(p)}</p>' for p in ps)
        arts += f'<h3 class="{"mt-6" if i == 0 else "mt-5"} font-bold text-kon">{e(h)}</h3>{body}\n'
    intro = f'<p class="mt-6 leading-relaxed">{e(d["intro"])}</p>' if d['intro'] else ''
    return f'''<!DOCTYPE html>
<html lang="ja" class="scroll-smooth">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{d["name"]} 規約・お支払い｜ウマクスクール</title>
<meta name="description" content="{d["full"]}の規約と、会費のお支払い方法（銀行振込）のご案内です。">
<meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700&family=Zen+Maru+Gothic:wght@500;700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{fn[:-5]}.tw.css">
<script type="text/tailwind-config">
tailwind.config = {{ theme: {{ extend: {{
  colors: {{ kon:{{ light:'#EEF3FB', DEFAULT:'#22346B', deep:'#161F45' }}, ac:{{ DEFAULT:'{d["accent"]}', soft:'{d["soft"]}' }}, 'vita-orange':'#F5821F' }},
  fontFamily: {{ display:["'Zen Maru Gothic'",'sans-serif'], sans:["'Noto Sans JP'",'sans-serif'] }},
  boxShadow: {{ card:'0 4px 20px rgba(34,52,107,.08)' }}
}} }} }}
</script>
<style>section,h2{{scroll-margin-top:5.5rem}}</style>
</head>
<body class="font-sans text-slate-700 bg-kon-light/60">

<header></header>

<main class="pt-24 pb-16">
  <div class="max-w-3xl mx-auto px-4">
    <a href="{d["back"]}" class="inline-flex items-center gap-1 text-sm font-bold text-kon hover:text-ac">{BACK}{d["name"]} のページへ戻る</a>
    <h1 class="mt-4 font-display font-black text-kon text-2xl md:text-3xl leading-snug">{d["name"]}<br class="sm:hidden"> 規約・お支払い</h1>
    <p class="mt-2 text-sm md:text-base">お申し込みの前に、会費のお支払い方法と規約を必ずご確認ください。</p>
    <nav class="mt-5 grid grid-cols-2 gap-3 text-sm font-bold" aria-label="このページの目次">
      <a href="#payment" class="bg-white rounded-2xl shadow-card px-4 py-3.5 text-kon hover:text-ac text-center">① お支払いについて</a>
      <a href="#terms" class="bg-white rounded-2xl shadow-card px-4 py-3.5 text-kon hover:text-ac text-center">② 規約</a>
    </nav>

    <section id="payment" class="mt-8 bg-white rounded-3xl shadow-card px-5 py-8 md:px-10 md:py-10">
      <h2 class="font-display font-bold text-kon text-xl border-l-4 border-ac pl-3">お支払いについて</h2>
      <h3 class="mt-6 font-bold text-kon">料金</h3>
      <div class="mt-3 flex flex-wrap gap-3">{fees}</div>
      {note}
      <h3 class="mt-8 font-bold text-kon">お支払い方法：銀行振込</h3>
      <dl class="mt-3 bg-slate-50 rounded-2xl px-5 py-1">{bank}</dl>
      <h3 class="mt-8 font-bold text-kon">ご入金のあと</h3>
      <ol class="mt-3 grid gap-2 text-sm">
        <li class="flex gap-3 items-start"><span class="shrink-0 w-7 h-7 rounded-full bg-ac text-white font-bold grid place-items-center">1</span><span class="pt-1">上記の口座へお振り込みください。</span></li>
        <li class="flex gap-3 items-start"><span class="shrink-0 w-7 h-7 rounded-full bg-ac text-white font-bold grid place-items-center">2</span><span class="pt-1">{d["after"]}</span></li>
      </ol>
    </section>

    <section id="terms" class="mt-8 bg-white rounded-3xl shadow-card px-5 py-8 md:px-10 md:py-10">
      <h2 class="font-display font-bold text-kon text-xl border-l-4 border-ac pl-3">{e(d["title"])}</h2>
      {intro}
      {arts}
      <h3 class="mt-6 font-bold text-kon">附則</h3>
      <p class="mt-1 leading-relaxed">{e(d["fusoku"])}</p>
    </section>

    <section class="mt-8 bg-white rounded-3xl shadow-card px-5 py-8 md:px-10 text-center">
      <p class="font-display font-bold text-kon text-lg">体験・お問い合わせ</p>
      <div class="mt-4 flex flex-col sm:flex-row gap-3 justify-center">
        <a href="{d["back"]}#line" class="inline-flex items-center justify-center gap-2 bg-vita-orange hover:opacity-90 text-white font-bold px-6 py-3.5 rounded-full">体験を申し込む</a>
        <a href="https://www.instagram.com/umaku.school/" target="_blank" rel="noopener" class="inline-flex items-center justify-center gap-2 border border-kon/20 text-kon font-bold px-6 py-3.5 rounded-full hover:bg-kon-light">公式Instagram</a>
      </div>
      <p class="mt-4 text-xs text-slate-500">LINE公式アカウント ID：<span class="select-all font-bold">@419ggvnf</span></p>
    </section>
  </div>
</main>

<footer class="bg-kon-deep text-white/60 text-xs text-center py-6">
  &copy; 2026 ウマクスクール設立準備委員会 All Rights Reserved.　<a href="kiyaku.html" class="underline underline-offset-2 hover:text-white">ウマクスクール利用会員規約</a>
</footer>
<script>
document.querySelectorAll('.copy').forEach(function(b){{b.addEventListener('click',function(){{var t=b.getAttribute('data-copy');var done=function(){{var o=b.innerHTML;b.textContent='コピーしました';setTimeout(function(){{b.innerHTML=o}},1500)}};if(navigator.clipboard){{navigator.clipboard.writeText(t).then(done).catch(function(){{}})}}}})}});
</script>
</body>
</html>
'''


for fn, d in PAGES.items():
    open(os.path.join(ROOT, fn), 'w', encoding='utf-8').write(page(fn, d))
    print('wrote', fn)
