# LINE公式アカウント リッチメニュー画像生成（2500x1686）
# 出力: /mnt/user-data/outputs/LINE_richmenu_*.jpg
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys

OUT = '/mnt/user-data/outputs/'
BANNER = '/mnt/user-data/uploads/cb829c9e-image.png'
LOGO = '/mnt/user-data/uploads/HONBAKO用ロゴ.png'
SUZUKI = '/tmp/rm/suzuki.png'
FB = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
FK = '/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
JP = 0  # ttc index (JP)
W, H = 2500, 1686
CW, CH = W // 3, H // 2  # 833 x 843

ORANGE1, ORANGE2 = (248, 160, 60), (232, 110, 40)
NAVY, NAVY2 = (43, 66, 133), (35, 52, 108)
GREEN = (63, 155, 80)
INK = (34, 34, 34)


def font(sz, black=False):
    return ImageFont.truetype(FK if black else FB, sz, index=JP)


def ctext(d, cx, y, s, f, fill):
    w = d.textlength(s, font=f)
    d.text((cx - w / 2, y), s, font=f, fill=fill)


def vgrad(w, h, c1, c2):
    g = Image.new('RGB', (w, h), c1)
    d = ImageDraw.Draw(g)
    for y in range(h):
        t = y / max(h - 1, 1)
        d.line([(0, y), (w, y)], fill=tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3)))
    return g


def logo_img(width):
    l = Image.open(LOGO).convert('RGBA')
    l = l.crop(l.getbbox())
    return l.resize((width, int(l.height * width / l.width)), Image.LANCZOS)


# ---------- アイコン ----------
def icon_grid(d, cx, cy, s, col):
    g = s * 0.12
    k = (s - g) / 2
    for ix in range(2):
        for iy in range(2):
            x0 = cx - s / 2 + ix * (k + g); y0 = cy - s / 2 + iy * (k + g)
            d.rounded_rectangle([x0, y0, x0 + k, y0 + k], radius=k * 0.25, outline=col, width=int(s * 0.07))


def icon_pencil(d, cx, cy, s, col):
    w = int(s * 0.07)
    p = [(cx + s * .32, cy - s * .45), (cx + s * .47, cy - s * .30), (cx - s * .22, cy + s * .39),
         (cx - s * .45, cy + s * .45), (cx - s * .39, cy + s * .22)]
    d.line(p + [p[0]], fill=col, width=w, joint='curve')
    d.line([(cx + s * .17, cy - s * .30), (cx + s * .32, cy - s * .15)], fill=col, width=w)


def icon_doc(d, cx, cy, s, col):
    w = int(s * 0.07)
    x0, y0, x1, y1 = cx - s * .36, cy - s * .47, cx + s * .36, cy + s * .47
    d.rounded_rectangle([x0, y0, x1, y1], radius=s * .1, outline=col, width=w)
    for i, t in enumerate([.02, .2, .38]):
        d.line([(x0 + s * .16, cy + s * (t - .1)), (x1 - s * .16, cy + s * (t - .1))], fill=col, width=w)


def icon_insta(d, cx, cy, s, col):
    w = int(s * 0.07)
    d.rounded_rectangle([cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2], radius=s * .28, outline=col, width=w)
    r = s * .22
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=w)
    r2 = s * .05
    d.ellipse([cx + s * .26 - r2, cy - s * .26 - r2, cx + s * .26 + r2, cy - s * .26 + r2], fill=col)


def icon_book(d, cx, cy, s, col):  # のびしろノート（グラフ）
    w = int(s * 0.07)
    d.rounded_rectangle([cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2], radius=s * .12, outline=col, width=w)
    pts = [(cx - s * .32, cy + s * .22), (cx - s * .08, cy + s * .02), (cx + s * .08, cy + s * .12), (cx + s * .32, cy - s * .22)]
    d.line(pts, fill=col, width=w, joint='curve')
    d.polygon([(cx + s * .34, cy - s * .32), (cx + s * .36, cy - s * .12), (cx + s * .18, cy - s * .22)], fill=col)


# ---------- セル ----------
def cell_logo(img, x, y, w=CW, h=CH):
    d = ImageDraw.Draw(img)
    d.rectangle([x, y, x + w, y + h], fill='white')
    lg = logo_img(int(w * 0.84))
    img.paste(lg, (x + (w - lg.width) // 2, y + int(h * 0.20)), lg)
    f = font(46)
    ctext(d, x + w / 2, y + h * 0.20 + lg.height + 60, '公式サイト ▶', f, NAVY)


def cell_basic(img, x, y, bg, icon, title, sub, w=CW, h=CH, tsize=74):
    if isinstance(bg, tuple) and len(bg) == 2 and isinstance(bg[0], tuple):
        img.paste(vgrad(w, h, *bg), (x, y))
    else:
        ImageDraw.Draw(img).rectangle([x, y, x + w, y + h], fill=bg)
    d = ImageDraw.Draw(img)
    icon(d, x + w / 2, y + h * 0.33, 150, 'white')
    ctext(d, x + w / 2, y + h * 0.50, title, font(tsize, True), 'white')
    ctext(d, x + w / 2, y + h * 0.50 + tsize + 40, sub, font(38), (235, 240, 255))


def cell_event_small(img, x, y, w=CW, h=CH):
    img.paste(vgrad(w, h, ORANGE1, ORANGE2), (x, y))
    d = ImageDraw.Draw(img)
    f = font(44, True)
    t = '12.13 SUN'
    tw = d.textlength(t, font=f)
    d.rounded_rectangle([x + w / 2 - tw / 2 - 34, y + 140, x + w / 2 + tw / 2 + 34, y + 222], radius=41, fill='white')
    ctext(d, x + w / 2, y + 147, t, f, ORANGE2)
    ctext(d, x + w / 2, y + 270, 'いい調子', font(96, True), 'white')
    ctext(d, x + w / 2, y + 395, 'ACADEMY', font(96, True), 'white')
    ctext(d, x + w / 2, y + 560, 'イベント詳細・申込', font(40), 'white')


def grid_lines(img, cols=(1, 2), rows=(1,), skip=()):
    d = ImageDraw.Draw(img)
    for c in cols:
        d.line([(c * CW, 0), (c * CW, H)], fill=(255, 255, 255), width=4)
    for r in rows:
        d.line([(0, r * CH), (W, r * CH)], fill=(255, 255, 255), width=4)


def six(variant):
    img = Image.new('RGB', (W, H), 'white')
    cell_logo(img, 0, 0)
    if variant == 'event':
        cell_event_small(img, CW, 0)
    else:
        cell_basic(img, CW, 0, (ORANGE1, ORANGE2), icon_book, 'のびしろノート', '成長記録アプリ', tsize=70)
    cell_basic(img, 2 * CW, 0, NAVY, icon_grid, '教室一覧', 'サッカー・ダンス ほか')
    cell_basic(img, 0, CH, GREEN, icon_pencil, '体験申込', 'お問い合わせ')
    cell_basic(img, CW, CH, NAVY2, icon_doc, '規約・お支払い', 'お申込前にご確認ください', tsize=66)
    cell_basic(img, 2 * CW, CH, NAVY, icon_insta, 'Instagram', '@umaku.school')
    d = ImageDraw.Draw(img)
    d.line([(CW, 0), (CW, H)], fill=(225, 225, 225), width=3)
    d.line([(0, CH), (CW, CH)], fill=(225, 225, 225), width=3)
    for c in (1, 2):
        d.line([(c * CW, CH), (c * CW, H)], fill=(255, 255, 255, 80), width=3)
    d.line([(2 * CW, 0), (2 * CW, CH)], fill=(255, 255, 255), width=3)
    d.line([(CW, CH), (W, CH)], fill=(255, 255, 255), width=3)
    return img


# ---------- 4マス イベント版 ----------
def event_block(w, h):
    ban = Image.open(BANNER).convert('RGBA')
    blk = Image.new('RGBA', (w, h))
    # 背景：バナーと同じオレンジ→水色の斜めグラデーション
    bg = Image.new('RGB', (w, h))
    px = bg.load()
    c1, c2 = (244, 176, 128), (190, 228, 240)
    for yy in range(h):
        for xx in range(0, w):
            t = min(1, max(0, (xx * 0.8 + (h - yy) * 0.35) / (w * 0.8 + h * 0.35)))
            t = t ** 1.3
            px[xx, yy] = tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3))
    blk.paste(bg, (0, 0))
    d = ImageDraw.Draw(blk)
    # 白カード
    d.rounded_rectangle([50, 50, w - 50, 1080], radius=56, fill='white')
    # ロゴ列（aub × ウマクスクール）
    lg = ban.crop((190, 140, 575, 215)); lg = lg.resize((int(lg.width * 1.3), int(lg.height * 1.3)), Image.LANCZOS)
    blk.paste(lg, (110, 105))
    # タイトル
    tt = ban.crop((160, 225, 995, 545))
    ImageDraw.Draw(tt).rectangle([670, 0, 835, 120], fill='white')
    s = 1.12
    tt = tt.resize((int(tt.width * s), int(tt.height * s)), Image.LANCZOS)
    blk.paste(tt, (95, 220))
    # 日時・会場
    d.text((112, 640), '2026.12.13', font=font(118, True), fill=INK)
    x = 112 + d.textlength('2026.12.13', font=font(118, True)) + 18
    d.ellipse([x, 668, x + 92, 760], fill=(232, 96, 50))
    ctext(d, x + 46, 672, '日', font(60, True), 'white')
    d.text((112, 800), '9:00 - 13:00', font=font(84, True), fill=INK)
    d.text((112, 930), '会場', font=font(52, True), fill=INK)
    d.text((112 + 130, 912), 'J-GREEN堺', font=font(74, True), fill=INK)
    # アイコン（バナーの丸アイコンを流用）
    def circ(box, size):
        c = ban.crop(box).resize((size, size), Image.LANCZOS)
        m = Image.new('L', (size * 4, size * 4), 0)
        ImageDraw.Draw(m).ellipse([6, 6, size * 4 - 6, size * 4 - 6], fill=255)
        c.putalpha(m.resize((size, size), Image.LANCZOS))
        return c
    icons = [circ((850, 172, 1005, 327), 150), circ((1070, 52, 1225, 207), 150), circ((1101, 292, 1256, 447), 150)]
    # 鈴木啓太さん（切り抜き）
    sz = Image.open(SUZUKI).convert('RGBA').crop((0, 0, 660, 750))
    ab = sz.split()[3]; a = ab.load()
    for yy in range(750):
        for xx in range(660):
            v = a[xx, yy]
            a[xx, yy] = 0 if (v < 110 or (xx < 85 and yy < 720)) else min(255, int((v - 110) * 255 / 90))
    sz.putalpha(ab)
    sc = 1.36
    sz = sz.resize((int(sz.width * sc), int(sz.height * sc)), Image.LANCZOS)
    # 下端を少しフェード
    al = sz.split()[3]
    fade = Image.new('L', sz.size, 255); fd = ImageDraw.Draw(fade)
    for i in range(40):
        fd.line([(0, sz.height - 40 + i), (sz.width, sz.height - 40 + i)], fill=int(255 * (1 - i / 40)))
    from PIL import ImageChops
    sz.putalpha(ImageChops.multiply(al, fade))
    sy = 1450 - sz.height
    blk.alpha_composite(sz, (w - sz.width + 10, sy))
    # カード下：アイコン列＋合言葉
    for i, ic in enumerate(icons):
        blk.alpha_composite(ic, (100 + i * 175, 1125))
    d = ImageDraw.Draw(blk)
    d.text((105, 1305), '「かぞく、まるごと、いい調子。」', font=font(50, True), fill=INK)
    d.text((105, 1375), 'aub × ウマクスクール 共同開催', font=font(38), fill=(70, 70, 70))
    # CTA
    cta = vgrad(w - 100, 170, (246, 120, 60), (226, 80, 40))
    m = Image.new('L', cta.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, cta.width, cta.height], radius=85, fill=255)
    sh = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([50, 1478, w - 50, 1648], radius=85, fill=(120, 50, 20, 90))
    blk.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    blk.paste(cta, (50, 1468), m)
    d = ImageDraw.Draw(blk)
    ctext(d, w / 2, 1490, '詳細・お申込みはこちら ▶', font(80, True), 'white')
    return blk.convert('RGB')


def event4():
    img = Image.new('RGB', (W, H), 'white')
    EW = 2 * CW
    LW = W - EW  # 左列 834px
    img.paste(event_block(EW, H), (LW, 0))
    cell_logo(img, 0, 0, w=LW)
    cell_basic(img, 0, CH, GREEN, icon_pencil, '体験申込', 'お問い合わせ', w=LW, h=H - CH)
    d = ImageDraw.Draw(img)
    d.line([(LW, 0), (LW, H)], fill='white', width=4)
    d.line([(0, CH), (LW, CH)], fill='white', width=4)
    d.line([(LW - 2, 0), (LW - 2, CH)], fill=(225, 225, 225), width=3)
    return img


if __name__ == '__main__':
    six('event').save(OUT + 'LINE_richmenu_event.jpg', quality=88)
    six('normal').save(OUT + 'LINE_richmenu_normal.jpg', quality=88)
    event4().save(OUT + 'LINE_richmenu_event_large.jpg', quality=88)
    print('ok')
