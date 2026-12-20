import sys, os, json, math, random, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

S = "/tmp/claude-0/s/052824217048/scratchpad"
sys.argv = ['x', S + '/datadump']
exec(open(S + '/gen.py').read())
VIDS = {v['id']: v for v in V}
DUR = json.load(open(S + '/work/durations.json'))
W, H, FPS, K = 1080, 1920, 24, 2
SR = 44100
FONT = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
FONTB = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"

# ---------------------------------------------------------------- drawing helper (2x supersampled)
class D:
    def __init__(s, img):
        s.img = img; s.d = ImageDraw.Draw(img, 'RGBA')
    def _b(s, b): return [v * K for v in b]
    def e(s, x0, y0, x1, y1, f=None, o=None, w=0): s.d.ellipse(s._b([x0, y0, x1, y1]), fill=f, outline=o, width=w * K)
    def c(s, x, y, r, f=None, o=None, w=0): s.e(x - r, y - r, x + r, y + r, f, o, w)
    def oval(s, x, y, rx, ry, f=None, o=None, w=0): s.e(x - rx, y - ry, x + rx, y + ry, f, o, w)
    def r(s, x0, y0, x1, y1, rad, f=None, o=None, w=0): s.d.rounded_rectangle(s._b([x0, y0, x1, y1]), rad * K, fill=f, outline=o, width=w * K)
    def p(s, pts, f=None, o=None): s.d.polygon([(x * K, y * K) for x, y in pts], fill=f, outline=o)
    def l(s, pts, f, w): s.d.line([(x * K, y * K) for x, y in pts], fill=f, width=w * K, joint='curve')
    def a(s, x, y, r, st, en, f, w): s.d.arc(s._b([x - r, y - r, x + r, y + r]), st, en, fill=f, width=w * K)
    def pie(s, x, y, r, st, en, f): s.d.pieslice(s._b([x - r, y - r, x + r, y + r]), st, en, fill=f)
    def t(s, x, y, txt, size, f, font=FONT, anchor='mm', stroke=0, sf=None):
        s.d.text((x * K, y * K), txt, font=ImageFont.truetype(font, size * K), fill=f, anchor=anchor, stroke_width=stroke * K, stroke_fill=sf)

def canvas(w, h, bg=(0, 0, 0, 0)): return Image.new('RGBA', (w * K, h * K), bg)
def down(img): return img.resize((img.width // K, img.height // K), Image.LANCZOS)

def sprite(fn, w, h, *a, **kw):
    im = canvas(w, h); fn(D(im), *a, **kw); return down(im)

def grad(w, h, c1, c2):
    t = np.linspace(0, 1, h)[:, None, None]
    arr = (np.array(c1)[None, None, :] * (1 - t) + np.array(c2)[None, None, :] * t)
    arr = np.repeat(arr, w, axis=1).astype(np.uint8)
    return Image.fromarray(arr, 'RGB').convert('RGBA')

def hx(h, a=255):
    h = h.lstrip('#'); return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)

def PASTE(dst, src):
    if dst.mode == 'RGB': dst.paste(src.convert('RGB'))
    else: dst.alpha_composite(src)
# ---------------------------------------------------------------- characters
def draw_bobo(d, mouth=0, blink=False, hold=None, sleep=False):
    # canvas 520x700, feet at bottom center (260,690)
    br, dk, cr, red = hx('#9A6234'), hx('#6E4220'), hx('#F4DDB5'), hx('#E0393E')
    d.oval(150, 660, 70, 32, br); d.oval(370, 660, 70, 32, br)          # feet
    d.oval(260, 520, 190, 170, br)                                     # body
    d.oval(260, 545, 120, 115, cr)                                     # belly
    d.oval(85, 500, 48, 80, br); d.oval(435, 500, 48, 80, br)          # arms
    d.c(115, 160, 62, br); d.c(405, 160, 62, br)                       # ears
    d.c(115, 160, 34, hx('#E8A87C')); d.c(405, 160, 34, hx('#E8A87C'))
    d.oval(260, 255, 175, 155, br)                                     # head
    d.oval(260, 315, 82, 62, cr)                                       # muzzle
    # beanie
    d.pie(260, 215, 160, 180, 360, red)
    d.r(95, 195, 425, 240, 22, hx('#B8262B'))
    d.c(260, 48, 34, hx('#FFF2E6'))
    for i in range(6): d.l([(130 + i * 52, 120), (130 + i * 52, 195)], hx('#C72E33'), 5)
    # eyes
    if blink or sleep:
        d.a(195, 265, 24, 200, 340, hx('#2B1A10'), 7); d.a(325, 265, 24, 200, 340, hx('#2B1A10'), 7)
    else:
        d.c(195, 268, 25, hx('#2B1A10')); d.c(325, 268, 25, hx('#2B1A10'))
        d.c(203, 259, 9, hx('#FFFFFF')); d.c(333, 259, 9, hx('#FFFFFF'))
    d.c(160, 320, 20, hx('#F59A9A', 150)); d.c(360, 320, 20, hx('#F59A9A', 150))
    d.oval(260, 295, 26, 18, hx('#3A2416'))                            # nose
    if mouth == 0:
        d.a(260, 318, 34, 20, 160, hx('#3A2416'), 6)
    else:
        h = 14 + mouth * 12
        d.oval(260, 342 + h // 3, 30, h, hx('#5A1E1E')); d.oval(260, 350 + h // 2, 18, h // 2.2, hx('#F07C7C'))
    if hold: HOLD[hold](d)

def hold_basket(d):
    d.oval(260, 470, 120, 30, hx('#3B6FD6')); [d.c(200 + i * 30, 462 - (i % 2) * 10, 17, hx('#4A63C9')) for i in range(5)]
    d.r(140, 470, 380, 570, 30, hx('#C58A4A')); [d.l([(140, 495 + i * 25), (380, 495 + i * 25)], hx('#A06B32'), 4) for i in range(3)]
    d.a(260, 470, 110, 180, 360, hx('#A06B32'), 10)
    d.oval(110, 520, 42, 42, hx('#9A6234')); d.oval(410, 520, 42, 42, hx('#9A6234'))
def hold_ball(d):
    d.c(430, 400, 70, hx('#FF8A8A')); d.pie(430, 400, 70, 90, 270, hx('#B85A6A')); d.c(440, 380, 14, hx('#FFFFFF', 160))
def hold_honey(d):
    d.r(170, 430, 350, 580, 50, hx('#E9A23B')); d.r(185, 410, 335, 450, 16, hx('#C97B22'))
    d.t(260, 515, "♥", 60, hx('#FFF3C4'), font="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
    d.oval(170, 520, 42, 42, hx('#9A6234')); d.oval(350, 520, 42, 42, hx('#9A6234'))
def hold_brush(d):
    d.r(400, 260, 425, 520, 10, hx('#43B3E8')); d.r(392, 225, 433, 290, 10, hx('#FFFFFF')); d.oval(412, 220, 18, 12, hx('#7FE0C4'))
    d.oval(430, 500, 42, 42, hx('#9A6234'))
def hold_hose(d):
    d.l([(430, 520), (480, 440), (500, 380)], hx('#3FAE55'), 26); d.r(480, 340, 530, 400, 10, hx('#F2C230'))
    d.oval(440, 520, 42, 42, hx('#9A6234'))
def hold_plush(d):
    draw_plush(d, 260, 480, 0.8)
HOLD = dict(basket=hold_basket, ball=hold_ball, honey=hold_honey, brush=hold_brush, hose=hold_hose, plush=hold_plush)

def draw_lumi(d, mouth=0, blink=False, glow=1.0, sleep=False):
    # canvas 420x420, center (210,210)
    d.oval(150, 200, 70, 40, hx('#BFEFFF', 140), hx('#FFFFFF', 200), 3)    # wings
    d.oval(290, 190, 70, 40, hx('#BFEFFF', 140), hx('#FFFFFF', 200), 3)
    d.oval(260, 300, 58, 48, hx('#FFE45C')); d.oval(255, 295, 38, 30, hx('#FFF7B0'))  # glowing tail
    d.oval(210, 255, 46, 50, hx('#8E6CCF'))                                # body
    d.l([(180, 110), (150, 60)], hx('#5B3E96'), 5); d.c(148, 56, 11, hx('#FFE45C'))
    d.l([(240, 110), (270, 60)], hx('#5B3E96'), 5); d.c(272, 56, 11, hx('#FFE45C'))
    d.c(210, 160, 72, hx('#FFE3C2'))                                       # head
    d.r(150, 212, 270, 240, 14, hx('#7FE0C4')); d.p([(240, 230), (268, 230), (262, 280), (238, 275)], hx('#5FCFAF'))  # scarf
    if blink or sleep:
        d.a(182, 160, 18, 200, 340, hx('#1E3B3B'), 6); d.a(240, 160, 18, 200, 340, hx('#1E3B3B'), 6)
    else:
        for x in (182, 240):
            d.oval(x, 158, 22, 26, hx('#1FA3A3')); d.oval(x, 162, 13, 16, hx('#0D4D4D')); d.c(x + 7, 148, 7, hx('#FFFFFF'))
    d.c(160, 190, 11, hx('#FF9EB0', 150)); d.c(262, 190, 11, hx('#FF9EB0', 150))
    if mouth == 0: d.a(211, 188, 14, 20, 160, hx('#7A3B3B'), 4)
    else: d.oval(211, 196, 11, 6 + mouth * 4, hx('#7A2B3B'))

def draw_bella(d, wing=0):
    # canvas 300x260 center 150,140
    wa = 160 if wing else 120
    d.oval(115, 70 + wing * 10, 40, 55 - wing * 20, hx('#E6FAFF', wa), hx('#FFFFFF'), 2)
    d.oval(185, 70 + wing * 10, 40, 55 - wing * 20, hx('#E6FAFF', wa), hx('#FFFFFF'), 2)
    d.oval(150, 150, 85, 70, hx('#FFCF3A'))
    for x in (120, 165): d.r(x - 10, 85, x + 10, 215, 8, hx('#3A2C24'))
    d.c(95, 140, 46, hx('#FFCF3A')); d.c(80, 132, 9, hx('#2A1E18')); d.c(110, 132, 9, hx('#2A1E18'))
    d.c(83, 129, 3, hx('#FFFFFF')); d.c(113, 129, 3, hx('#FFFFFF'))
    d.c(72, 152, 8, hx('#FF8FA3', 180)); d.c(120, 152, 8, hx('#FF8FA3', 180)); d.a(95, 150, 12, 20, 160, hx('#5A2E1E'), 3)
    d.l([(85, 98), (70, 70)], hx('#3A2C24'), 3); d.l([(105, 98), (115, 70)], hx('#3A2C24'), 3)
    d.p([(232, 150), (258, 158), (232, 166)], hx('#3A2C24'))

def draw_hedgehog(d):
    for i in range(9): d.p([(40 + i * 22, 150), (60 + i * 22, 40 + (i % 3) * 10), (80 + i * 22, 150)], hx('#7A5232'))
    d.oval(140, 165, 110, 65, hx('#9C6E45')); d.oval(220, 175, 45, 38, hx('#F2D2A8'))
    d.c(225, 160, 7, hx('#2A1A10')); d.c(262, 178, 9, hx('#2A1A10')); d.a(235, 185, 10, 20, 160, hx('#2A1A10'), 3)
def draw_bunny(d):
    d.oval(110, 70, 22, 70, hx('#FFFFFF')); d.oval(170, 70, 22, 70, hx('#FFFFFF'))
    d.oval(110, 75, 11, 50, hx('#FFC4D0')); d.oval(170, 75, 11, 50, hx('#FFC4D0'))
    d.oval(140, 230, 80, 70, hx('#FFFFFF')); d.c(140, 160, 62, hx('#FFFFFF'))
    d.c(118, 155, 9, hx('#2A2A3A')); d.c(162, 155, 9, hx('#2A2A3A')); d.oval(140, 175, 9, 6, hx('#FF8FA3'))
    d.c(105, 180, 9, hx('#FFC4D0', 160)); d.c(175, 180, 9, hx('#FFC4D0', 160))
def draw_duck(d):
    d.oval(140, 220, 85, 65, hx('#FFE14D')); d.c(130, 140, 55, hx('#FFE14D'))
    d.p([(170, 140), (215, 150), (170, 162)], hx('#FF9A3C')); d.c(140, 128, 8, hx('#2A2A3A'))
    d.oval(85, 215, 40, 25, hx('#F5CF2E'))
def draw_plush(d, x=150, y=150, s=1.0):
    def S(v): return v * s
    d.oval(x - S(30), y - S(95), S(16), S(45), hx('#F6B6C8')); d.oval(x + S(30), y - S(95), S(16), S(45), hx('#F6B6C8'))
    d.oval(x, y + S(40), S(62), S(55), hx('#F6B6C8')); d.c(x, y - S(20), S(48), hx('#F9C9D6'))
    d.c(x - S(17), y - S(25), S(7), hx('#3A2A3A')); d.c(x + S(17), y - S(25), S(7), hx('#3A2A3A'))
    d.l([(x - S(10), y - S(5)), (x + S(10), y - S(5))], hx('#C2687E'), max(2, int(S(4))))

# sprite caches
_C = {}
def get(name, *k):
    key = (name,) + k
    if key not in _C:
        if name == 'bobo':
            m, b, hold, sl = k; _C[key] = sprite(draw_bobo, 560, 700, mouth=m, blink=b, hold=hold, sleep=sl)
        elif name == 'lumi':
            m, b, g, sl = k; base = sprite(draw_lumi, 420, 420, mouth=m, blink=b, glow=g, sleep=sl)
            big = Image.new('RGBA', (720, 720), (0, 0, 0, 0)); r = 115 * g
            ImageDraw.Draw(big).ellipse([400 - r, 450 - r, 400 + r, 450 + r], fill=(255, 228, 92, 130))
            big = big.filter(ImageFilter.GaussianBlur(40)); big.alpha_composite(base, (150, 150)); _C[key] = big
        elif name == 'bella': _C[key] = sprite(draw_bella, 300, 260, wing=k[0])
        elif name == 'hedgehog': _C[key] = sprite(draw_hedgehog, 300, 240)
        elif name == 'bunny': _C[key] = sprite(draw_bunny, 280, 300)
        elif name == 'duck': _C[key] = sprite(draw_duck, 240, 300)
    return _C[key]

def scaled(img, s, flip=False):
    key = (id(img), round(s, 3), flip)
    if key not in _C:
        im = img.resize((max(1, int(img.width * s)), max(1, int(img.height * s))), Image.LANCZOS) if s != 1 else img
        if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
        _C[key] = im
    return _C[key]

# ---------------------------------------------------------------- backgrounds
def mushroom(d, x, y, s, lit=False, night=False):
    stem = hx('#E9DCC6') if not night else hx('#8C8AA8')
    cap = hx('#E5484D') if not night else hx('#8E3350')
    d.r(x - 55 * s, y - 120 * s, x + 55 * s, y, 20 * s, stem)
    d.r(x - 20 * s, y - 70 * s, x + 20 * s, y, 18 * s, hx('#8A5A3A') if not night else hx('#4A3348'))
    if lit: d.c(x + 30 * s, y - 90 * s, 12 * s, hx('#FFE27A'))
    d.pie(x, y - 105 * s, 110 * s, 180, 360, cap)
    for dx, dy, r in ((-55, -150, 16), (10, -185, 20), (55, -140, 13)): d.c(x + dx * s, y + dy * s, r * s, hx('#FFFFFF', 230 if not night else 120))

def oak(d, x, y, night=False):
    tr, lf = (hx('#7A5232'), [hx('#5FB548'), hx('#6CC255'), hx('#4FA03C')]) if not night else (hx('#2E2633'), [hx('#23463F'), hx('#2A5148'), hx('#1E3E38')])
    d.r(x - 45, y - 420, x + 45, y, 30, tr)
    for dx, dy, r, i in ((-120, -470, 130, 0), (110, -480, 140, 1), (0, -580, 160, 2), (-60, -380, 110, 1), (90, -390, 115, 0)):
        d.c(x + dx, y + dy, r, lf[i])

def bg_meadow(d, mode='day'):
    night, rain = mode in ('night', 'nightlit'), mode == 'rain'
    if night: sky = grad(W, H, (22, 30, 75), (64, 78, 140))
    elif rain: sky = grad(W, H, (150, 165, 185), (215, 225, 235))
    else: sky = grad(W, H, (120, 200, 252), (226, 245, 255))
    PASTE(d.img, sky.resize((W * K, H * K)))
    if night:
        rnd = random.Random(3)
        for _ in range(90): d.c(rnd.randint(0, W), rnd.randint(0, 1100), rnd.choice([2, 3, 4]), hx('#FFFFFF', rnd.randint(120, 255)))
    elif not rain:
        for cx, cy, s in ((200, 330, 1.0), (820, 230, 0.8)): cloud(d, cx, cy, s, hx('#FFFFFF', 235))
    hc = [hx('#2D5A4A'), hx('#3B6E56'), hx('#32644F')] if night else [hx('#A6DB7E'), hx('#8ACB62'), hx('#76BE52')]
    if rain: hc = [hx('#8DB97A'), hx('#77AA64'), hx('#689D56')]
    d.oval(200, 1250, 520, 260, hc[0]); d.oval(900, 1230, 520, 240, hc[0])
    oak(d, 880, 1260, night)
    mushroom(d, 150, 1270, 0.9, lit=night, night=night); mushroom(d, 330, 1250, 0.6, lit=night, night=night)
    d.r(-50, 1250, W + 50, H + 50, 0, hc[1]); d.oval(540, 1330, 800, 140, hc[2])
    rnd = random.Random(7)
    for _ in range(30):
        x, y = rnd.randint(20, W - 20), rnd.randint(1330, 1520)
        col = rnd.choice(['#FF8FB1', '#FFE066', '#FFFFFF', '#B58CFF']) if not night else '#6E7FB8'
        d.l([(x, y), (x, y + 18)], hx('#4E9A3A') if not night else hx('#234A3A'), 3)
        for a in range(5): d.c(x + 9 * math.cos(a * 1.256), y + 9 * math.sin(a * 1.256), 6, hx(col))
        d.c(x, y, 4, hx('#FFB300'))
    d.r(-50, 1540, W + 50, H + 50, 0, hc[1] if not night else hx('#284E40'))

def bg_flowers(d):
    bg_meadow(d, 'day')
    rnd = random.Random(11)
    for _ in range(60):
        x, y = rnd.randint(0, W), rnd.randint(1290, 1560); s = rnd.uniform(0.7, 1.4)
        d.l([(x, y), (x, y + 40 * s)], hx('#4E9A3A'), 4)
        col = hx(rnd.choice(['#FF6F91', '#FFC75F', '#FF9671', '#D65DB1', '#FFFFFF', '#7FD8FF']))
        for a in range(6): d.c(x + 14 * s * math.cos(a * 1.047), y + 14 * s * math.sin(a * 1.047), 10 * s, col)
        d.c(x, y, 8 * s, hx('#FFB300'))

def bg_space(d):
    PASTE(d.img, grad(W, H, (18, 12, 46), (48, 30, 100)).resize((W * K, H * K)))
    rnd = random.Random(5)
    for _ in range(160): d.c(rnd.randint(0, W), rnd.randint(0, H), rnd.choice([2, 3, 4]), hx('#FFFFFF', rnd.randint(100, 255)))
    for _ in range(6): d.c(rnd.randint(0, W), rnd.randint(0, H), rnd.randint(60, 140), hx('#9B7BFF', 18))

def bg_room(d, lit=False):
    wall = grad(W, H, (255, 228, 190), (246, 205, 160)) if lit else grad(W, H, (60, 52, 100), (88, 72, 128))
    PASTE(d.img, wall.resize((W * K, H * K)))
    d.r(-20, 1420, W + 20, H + 20, 0, hx('#B98A62') if lit else hx('#4E3D52'))
    for i in range(8): d.l([(i * 150, 1420), (i * 150 - 80, H)], hx('#A07450') if lit else hx('#43344A'), 4)
    d.r(620, 220, 1000, 620, 30, hx('#1C2558'), hx('#FFFFFF') if lit else hx('#C9B8E8'), 16)
    d.c(900, 330, 45, hx('#FFF1A8')); d.c(925, 315, 40, hx('#1C2558'))
    for x, y in ((700, 300), (760, 480), (850, 540), (680, 560)): d.c(x, y, 4, hx('#FFFFFF'))
    d.l([(810, 220), (810, 620)], hx('#FFFFFF') if lit else hx('#C9B8E8'), 10); d.l([(620, 420), (1000, 420)], hx('#FFFFFF') if lit else hx('#C9B8E8'), 10)
    d.r(60, 1080, 360, 1110, 8, hx('#9C6E45') if lit else hx('#5A4560'))   # shelf

def bg_bath(d):
    PASTE(d.img, grad(W, H, (200, 240, 238), (170, 226, 224)).resize((W * K, H * K)))
    for i in range(0, W, 120): d.l([(i, 0), (i, 1420)], hx('#FFFFFF', 140), 3)
    for j in range(0, 1420, 120): d.l([(0, j), (W, j)], hx('#FFFFFF', 140), 3)
    d.r(-20, 1420, W + 20, H + 20, 0, hx('#8FB8D8'))
    d.r(640, 380, 1000, 860, 60, hx('#DDF6FF'), hx('#FFFFFF'), 18); d.l([(700, 450), (760, 400)], hx('#FFFFFF'), 10)
    d.r(620, 980, 1020, 1060, 30, hx('#FFFFFF')); d.r(780, 1060, 860, 1420, 20, hx('#F2F2F2'))
    d.r(805, 930, 830, 985, 8, hx('#B7C7D1'))

def bg_teeth(d):
    PASTE(d.img, grad(W, H, (200, 70, 95), (150, 40, 70)).resize((W * K, H * K)))
    d.oval(540, 260, 700, 260, hx('#F28AA0')); d.oval(540, 1660, 700, 260, hx('#F28AA0'))
    for i in range(6):
        d.r(60 + i * 165, 300, 200 + i * 165, 820, 60, hx('#FFFFFF')); d.r(60 + i * 165, 1100, 200 + i * 165, 1620, 60, hx('#FFFFFF'))
        d.oval(100 + i * 165, 400, 18, 50, hx('#FFFFFF', 0))
    d.oval(540, 960, 380, 130, hx('#C2405E'))

def bg_paper(d):
    PASTE(d.img, grad(W, H, (255, 248, 230), (255, 236, 214)).resize((W * K, H * K)))
    rnd = random.Random(2)
    for _ in range(40): d.c(rnd.randint(0, W), rnd.randint(0, H), rnd.randint(6, 16), hx(rnd.choice(['#FFD3E0', '#C9E7FF', '#D9F5C9', '#FFF0A8']), 160))

def bg_end(d, night=False):
    g = grad(W, H, (40, 40, 100), (90, 70, 150)) if night else grad(W, H, (255, 211, 224), (201, 231, 255))
    PASTE(d.img, g.resize((W * K, H * K)))
    rnd = random.Random(9)
    for _ in range(50): d.t(rnd.randint(0, W), rnd.randint(0, H), "★", rnd.randint(18, 40), hx('#FFFFFF', 150), font="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
    d.r(110, 330, 970, 700, 80, hx('#FFFFFF', 220))
    d.t(540, 440, "Little Wonder", 104, hx('#5B3E96')); d.t(540, 580, "World", 124, hx('#E0393E'))
    d.r(-20, 1440, W + 20, H + 20, 0, hx('#FFFFFF', 90))

BG = {'day': lambda d: bg_meadow(d, 'day'), 'night': lambda d: bg_meadow(d, 'night'), 'rain': lambda d: bg_meadow(d, 'rain'),
      'flowers': bg_flowers, 'space': bg_space, 'room': lambda d: bg_room(d, False), 'roomlit': lambda d: bg_room(d, True),
      'bath': bg_bath, 'teeth': bg_teeth, 'paper': bg_paper, 'end': bg_end, 'endnight': lambda d: bg_end(d, True)}

# ---------------------------------------------------------------- static props (drawn at 2x onto a full layer)
def cloud(d, x, y, s=1.0, col=None):
    col = col or hx('#FFFFFF')
    for dx, dy, r in ((-90, 10, 70), (0, -30, 95), (95, 5, 75), (-40, 40, 70), (50, 45, 70)): d.c(x + dx * s, y + dy * s, r * s, col)

def moon(d, x, y, r, phase, sky=hx('#1B2350'), face=False, wink=False):
    # phase: 0 new, 0.25 crescent, 0.5 half(right lit), 1 full
    if phase <= 0.02:
        d.c(x, y, r, hx('#3A4270'), hx('#8A93C8'), 3); return
    if phase >= 0.99: d.c(x, y, r * 1.35, hx('#FFF6C0', 50))
    m = Image.new('L', d.img.size, 0); md = ImageDraw.Draw(m); B_ = lambda a, b, c, e: [a * K, b * K, c * K, e * K]
    if phase < 0.5:
        md.ellipse(B_(x - r, y - r, x + r, y + r), 255); o = r * (0.35 + 0.65 * (1 - phase * 2)) * 1.0
        md.ellipse(B_(x - r - o * 0 - r * (1 - phase * 2) * 0.9 - r * 0.15, y - r * 1.05, x + r - r * (1 - phase * 2) * 0.9 - r * 0.15, y + r * 1.05), 0)
    elif phase < 0.99:
        md.pieslice(B_(x - r, y - r, x + r, y + r), -90, 90, 255); rx = r * (phase - 0.5) * 2; md.ellipse(B_(x - rx, y - r, x + rx, y + r), 255)
    else: md.ellipse(B_(x - r, y - r, x + r, y + r), 255)
    d.img.paste(Image.new(d.img.mode, d.img.size, hx('#FFF1A8')[:len(d.img.mode)]), (0, 0), m)
    for dx, dy, cr in ((-0.3, -0.25, 0.14), (0.25, 0.3, 0.1), (0.35, -0.35, 0.08)):
        if phase >= 0.99: d.c(x + dx * r, y + dy * r, cr * r, hx('#F2DC86'))
    if face:
        d.c(x - r * .3, y - r * .1, r * .08, hx('#5A4A2A'))
        if wink: d.a(x + r * .3, y - r * .1, r * .1, 200, 340, hx('#5A4A2A'), 5)
        else: d.c(x + r * .3, y - r * .1, r * .08, hx('#5A4A2A'))
        d.a(x, y + r * .15, r * .3, 20, 160, hx('#5A4A2A'), 6)

def sun(d, x, y, r):
    for i in range(12):
        a = i * math.pi / 6; d.l([(x + math.cos(a) * r * 1.2, y + math.sin(a) * r * 1.2), (x + math.cos(a) * r * 1.55, y + math.sin(a) * r * 1.55)], hx('#FFC93C'), 14)
    d.c(x, y, r * 1.1, hx('#FFE27A', 90)); d.c(x, y, r, hx('#FFC93C'))
    d.c(x - r * .3, y - r * .1, r * .08, hx('#8A4B1A')); d.c(x + r * .3, y - r * .1, r * .08, hx('#8A4B1A')); d.a(x, y + r * .1, r * .3, 20, 160, hx('#8A4B1A'), 5)

def earth(d, x, y, r):
    d.c(x, y, r, hx('#4FA8F0')); d.oval(x - r * .3, y - r * .2, r * .35, r * .25, hx('#6CC255')); d.oval(x + r * .35, y + r * .3, r * .3, r * .22, hx('#6CC255'))
    d.oval(x + r * .1, y - r * .55, r * .2, r * .12, hx('#6CC255')); d.c(x, y, r, None, hx('#FFFFFF', 120), 4)

def puddle(d, x, y, w): d.oval(x, y, w, w * .22, hx('#6FC3F2')); d.oval(x - w * .2, y - w * .05, w * .4, w * .06, hx('#BFE9FF'))
def drycrack(d, x, y):
    d.oval(x, y, 220, 45, hx('#C9A877')); d.l([(x - 120, y), (x - 40, y - 10), (x + 10, y + 12), (x + 100, y - 4)], hx('#9C7A4E'), 4)
def bush(d, x, y):
    for dx, dy, r in ((-90, 0, 100), (60, -10, 110), (0, -90, 110), (130, 40, 80)): d.c(x + dx, y + dy, r, hx('#4FA03C'))
    rnd = random.Random(4)
    for _ in range(16): d.c(x + rnd.randint(-170, 190), y + rnd.randint(-170, 90), 16, hx('#4A63C9'));
def log(d, x, y): d.r(x - 230, y - 70, x + 230, y + 10, 40, hx('#8B5A33')); d.oval(x + 225, y - 30, 30, 40, hx('#D8A56E')); d.oval(x + 225, y - 30, 14, 18, hx('#B47E46'))
def blanket(d, x, y):
    d.p([(x - 470, y + 50), (x + 470, y + 50), (x + 380, y - 90), (x - 380, y - 90)], hx('#FF8FA3'))
    for i in range(-4, 5): d.l([(x + i * 90, y + 50), (x + i * 75, y - 90)], hx('#FFFFFF', 150), 10)
    for dx in (-120, 0, 120): d.c(x + dx, y - 20, 30, hx('#4A63C9'))
def sunflower(d, x, y):
    d.l([(x, y), (x, y - 520)], hx('#4E9A3A'), 22); d.oval(x - 60, y - 260, 70, 28, hx('#5FB548')); d.oval(x + 60, y - 350, 70, 28, hx('#5FB548'))
    for i in range(14):
        a = i * math.pi / 7; d.oval(x + math.cos(a) * 95, y - 560 + math.sin(a) * 95, 50, 50, hx('#FFC93C'))
    d.c(x, y - 560, 85, hx('#8A4B1A'))
def qmark(d, x, y, ch="?", col='#5B3E96'):
    d.c(x, y, 70, hx('#FFFFFF', 235)); d.t(x, y + 4, ch, 96, hx(col))
def bulb(d, x, y):
    for i in range(8):
        a = i * math.pi / 4; d.l([(x + math.cos(a) * 75, y + math.sin(a) * 75), (x + math.cos(a) * 100, y + math.sin(a) * 100)], hx('#FFC93C'), 8)
    d.c(x, y, 58, hx('#FFE45C')); d.r(x - 25, y + 50, x + 25, y + 85, 8, hx('#9AA5B1'))
def umbrella(d, x, y):
    d.pie(x, y, 220, 180, 360, hx('#5FB548')); d.l([(x, y - 215), (x, y)], hx('#3E8A30'), 6)
    for a in (200, 230, 310, 340): d.l([(x, y), (x + 210 * math.cos(math.radians(a)), y + 210 * math.sin(math.radians(a)))], hx('#3E8A30'), 4)
    d.l([(x, y), (x, y + 260)], hx('#7A5232'), 12)
def rainbow(d, x, y, r, w=None, cols=None, alpha=230):
    cols = cols or ['#FF4D4D', '#FF9F40', '#FFE14D', '#5ED36B', '#4DA6FF', '#5A5ADB', '#A45BE0']
    w = w or r * 0.06
    for i, c in enumerate(cols): d.a(x, y, r - i * w, 180, 360, hx(c, alpha), int(w) + 1)
def cycle(d):
    cx, cy, R = 540, 820, 330
    d.c(cx, cy, R, None, hx('#7AA7D8'), 10)
    for a in (-60, 30, 120, 210):
        t = math.radians(a); x, y = cx + R * math.cos(t), cy + R * math.sin(t)
        d.p([(x - 26, y - 20), (x + 26, y), (x - 26, y + 20)] if False else arrow(x, y, t + math.pi / 2), hx('#7AA7D8'))
def arrow(x, y, ang):
    pts = [(28, 0), (-20, -24), (-20, 24)]
    return [(x + px * math.cos(ang) - py * math.sin(ang), y + px * math.sin(ang) + py * math.cos(ang)) for px, py in pts]
def droplet(d, x, y, s=1.0, face=True, col='#5DB8F5'):
    d.p([(x, y - 60 * s), (x - 34 * s, y), (x + 34 * s, y)], hx(col)); d.c(x, y + 4 * s, 36 * s, hx(col))
    if face:
        d.c(x - 12 * s, y, 5 * s, hx('#1E3A5A')); d.c(x + 12 * s, y, 5 * s, hx('#1E3A5A')); d.a(x, y + 10 * s, 10 * s, 20, 160, hx('#1E3A5A'), max(2, int(3 * s)))
    d.c(x - 14 * s, y - 16 * s, 7 * s, hx('#FFFFFF', 170))
def phase_icon(d, x, y, ph): d.c(x, y, 120, hx('#1B2350')); moon(d, x, y, 90, ph, sky=hx('#1B2350'))
def bed(d, x, y): d.r(x - 300, y - 220, x - 270, y + 20, 12, hx('#8C6A4F')); d.r(x + 270, y - 160, x + 300, y + 20, 12, hx('#8C6A4F'))
def blanket_front(d, x, y, lit=False):
    d.r(x - 290, y - 260, x + 290, y - 20, 60, hx('#7FA7E8') if lit else hx('#4E6AA8'))
    for i in range(4): d.l([(x - 250 + i * 150, y - 240), (x - 200 + i * 150, y - 40)], hx('#FFFFFF', 80), 8)
    d.r(x - 300, y - 40, x + 300, y + 20, 20, hx('#8C6A4F'))
def plush(d, x, y, s=1.0): draw_plush(d, x, y, s)
def shadow(d, kind, x, y, s=1.0, a=110):
    c = (20, 10, 40, a)
    if kind == 'monster':
        d.oval(x, y, 260 * s, 320 * s, c); d.oval(x - 120 * s, y - 330 * s, 60 * s, 160 * s, c); d.oval(x + 120 * s, y - 330 * s, 60 * s, 160 * s, c)
    elif kind == 'bunny':
        d.oval(x, y, 70 * s, 60 * s, c); d.c(x, y - 70 * s, 50 * s, c); d.oval(x - 25 * s, y - 150 * s, 18 * s, 55 * s, c); d.oval(x + 25 * s, y - 150 * s, 18 * s, 55 * s, c)
    elif kind == 'bird':
        d.oval(x, y, 70 * s, 35 * s, c); d.p([(x - 20 * s, y), (x - 130 * s, y - 90 * s), (x + 30 * s, y - 10 * s)], c); d.p([(x + 20 * s, y), (x + 130 * s, y - 90 * s), (x - 10 * s, y - 10 * s)], c)
        d.p([(x + 65 * s, y - 10 * s), (x + 100 * s, y), (x + 65 * s, y + 10 * s)], c)
def beam(d, x0, y0, x1, y1, w=60, col='#FFF2B0', a=150): d.l([(x0, y0), (x1, y1)], hx(col, a), w)
def prism(d):
    beam(d, -20, 760, 470, 900, 50, '#FFFFFF', 230)
    cols = ['#FF4D4D', '#FF9F40', '#FFE14D', '#5ED36B', '#4DA6FF', '#5A5ADB', '#A45BE0']
    for i, c in enumerate(cols): d.l([(600, 920), (1100, 700 + i * 75)], hx(c, 230), 26)
    droplet(d, 540, 940, 3.2, face=True, col='#8FD3FF')
def timer(d, x, y):
    d.r(x - 160, y - 260, x + 160, y - 220, 20, hx('#9C6E45')); d.r(x - 160, y + 220, x + 160, y + 260, 20, hx('#9C6E45'))
    d.p([(x - 130, y - 220), (x + 130, y - 220), (x + 15, y), (x + 130, y + 220), (x - 130, y + 220), (x - 15, y)], hx('#DFF6FF', 220))
def big_brush(d, x, y):
    d.r(x - 320, y - 35, x + 220, y + 35, 30, hx('#43B3E8')); d.r(x + 180, y - 70, x + 400, y - 20, 16, hx('#FFFFFF'))
    for i in range(10): d.l([(x + 195 + i * 21, y - 70), (x + 195 + i * 21, y - 140)], hx('#E8F6FF'), 10)
def paste(d, x, y): d.oval(x, y, 60, 34, hx('#7FE0C4')); d.oval(x - 15, y - 10, 25, 12, hx('#FFFFFF', 200))
def honeycomb(d, x, y):
    for i in range(3):
        for j in range(2):
            cx, cy = x + i * 90 + (45 if j else 0), y + j * 78
            d.p([(cx + 45 * math.cos(a * math.pi / 3), cy + 45 * math.sin(a * math.pi / 3)) for a in range(6)], hx('#F2B33D'), hx('#C97B22'))
def text(d, x, y, s, size=110, col='#5B3E96'): d.t(x, y, s, size, hx(col), stroke=8, sf=hx('#FFFFFF'))
def sunicon(d, x, y): sun(d, x, y, 90)
def moonicon(d, x, y): d.c(x, y, 120, hx('#1B2350')); moon(d, x, y, 90, 0.25)
def dotcircle(d, x, y, r):
    for i in range(36): a = i * math.pi / 18; d.c(x + r * math.cos(a), y + r * math.sin(a), 6, hx('#FFFFFF', 160))
def lightdiag(d):
    beam(d, 200, 900, 470, 900, 220, '#FFF2B0', 120); d.r(560, 900 - 300, 600, 900 + 300, 0, hx('#FFFFFF', 0))
    shadow(d, 'bunny', 880, 980, 1.5, 150)
    d.r(1000, 400, 1080, 1420, 0, hx('#E7D5F8'))

PROPS = dict(cloud=cloud, moon=moon, sun=sun, earth=earth, puddle=puddle, drycrack=drycrack, bush=bush, log=log, blanket=blanket,
             sunflower=sunflower, qmark=qmark, bulb=bulb, umbrella=umbrella, rainbow=rainbow, cycle=cycle, droplet=droplet,
             phase=phase_icon, bed=bed, blanketf=blanket_front, plush=plush, shadow=shadow, beam=beam, prism=prism, timer=timer,
             bigbrush=big_brush, paste=paste, honeycomb=honeycomb, text=text, sunicon=sunicon, moonicon=moonicon,
             dotcircle=dotcircle, lightdiag=lightdiag)

def layer(specs):
    im = canvas(W, H); d = D(im)
    for sp in specs:
        PROPS[sp[0]](d, *sp[1:])
    im = down(im); bb = im.getbbox()
    if not bb: return None
    return im.crop(bb), bb[:2]

# ---------------------------------------------------------------- dynamic effects (drawn at 1x, per frame)
def fx(frame, name, t, T, args, rnd):
    dr = ImageDraw.Draw(frame, 'RGBA')
    if name == 'rain':
        x0, x1 = args if args else (0, W)
        for i in range(70):
            x = x0 + (i * 137) % (x1 - x0); y = (i * 263 + t * 1400) % 1500 + 450
            dr.line([(x, y), (x - 6, y + 34)], fill=(220, 240, 255, 200), width=5)
    elif name == 'sparkle':
        x, y, r = args
        for i in range(10):
            ph = (t * 1.5 + i * 0.37) % 1.0; a = i * 2.4
            px, py = x + math.cos(a) * r * (0.4 + 0.6 * ((i * 7) % 10) / 10), y + math.sin(a) * r * (0.4 + 0.6 * ((i * 3) % 10) / 10)
            s = 18 * math.sin(ph * math.pi)
            dr.polygon([(px, py - s), (px + s / 3, py), (px, py + s), (px - s / 3, py)], fill=(255, 245, 160, 230))
            dr.polygon([(px - s, py), (px, py + s / 3), (px + s, py), (px, py - s / 3)], fill=(255, 245, 160, 230))
    elif name == 'fireflies':
        for i in range(14):
            px = (i * 173 + 40 * math.sin(t * 1.3 + i)) % W; py = 300 + (i * 97) % 1000 + 30 * math.cos(t + i)
            a = int(120 + 120 * math.sin(t * 3 + i))
            dr.ellipse([px - 14, py - 14, px + 14, py + 14], fill=(255, 230, 90, a // 3)); dr.ellipse([px - 6, py - 6, px + 6, py + 6], fill=(255, 240, 150, a))
    elif name == 'waves':
        x, y = args
        for i in range(3):
            r = 60 + ((t * 140 + i * 80) % 240); a = int(220 * (1 - (r - 60) / 240))
            dr.arc([x - r, y - r, x + r, y + r], -40, 40, fill=(90, 60, 150, a), width=8); dr.arc([x - r, y - r, x + r, y + r], 140, 220, fill=(90, 60, 150, a), width=8)
    elif name == 'rise':
        x, y = args; spr = get_fx('drop')
        for i in range(6):
            ph = (t / 3.0 + i / 6) % 1.0; px = x + (i - 2.5) * 110 + 30 * math.sin(t * 2 + i); py = y - ph * 1000
            im = spr.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * min(1, (1 - ph) * 2)))); frame.alpha_composite(im, (int(px - im.width / 2), int(py - im.height / 2)))
    elif name == 'steam':
        x, y = args
        for i in range(5):
            ph = (t * 0.6 + i / 5) % 1.0; px = x + (i - 2) * 70; py = y - ph * 300
            pts = [(px + 15 * math.sin(k / 3 + t * 4 + i), py - k * 8) for k in range(10)]
            dr.line(pts, fill=(255, 255, 255, int(200 * (1 - ph))), width=7)
    elif name == 'shrink':
        x, y, w = args; ww = w * max(0.15, 1 - t / T * 0.85)
        dr.ellipse([x - ww, y - ww * .22, x + ww, y + ww * .22], fill=(111, 195, 242, 255))
    elif name == 'cloudform':
        x, y = args; s = 0.4 + 0.8 * min(1, t / T)
        spr = get_fx('cloud'); im = scaled(spr, round(s, 2)); frame.alpha_composite(im, (int(x - im.width / 2), int(y - im.height / 2)))
        d = get_fx('drop')
        for i in range(5):
            ph = (t * 0.5 + i / 5) % 1.0; ang = i * 1.256
            px, py = x + math.cos(ang) * 420 * (1 - ph), y + 200 + math.sin(ang) * 300 * (1 - ph)
            frame.alpha_composite(d, (int(px - d.width / 2), int(py - d.height / 2)))
    elif name == 'orbit':
        x, y, r = args; ang = -math.pi / 2 + t / T * math.pi * 1.6
        mx, my = x + r * math.cos(ang), y + r * math.sin(ang)
        dr.ellipse([mx - 80, my - 80, mx + 80, my + 80], fill=(255, 241, 168, 255)); dr.pieslice([mx - 81, my - 81, mx + 81, my + 81], 270, 90, fill=(40, 28, 80, 255))
    elif name == 'growmoon':
        x, y, r = args; ph = 0.25 + 0.75 * min(1, t / (T * 0.8))
        im = get_layer(('moon', x, y, r, round(ph, 2)))
        frame.alpha_composite(im[0], im[1])
    elif name == 'pop':
        items = args; n = len(items)
        for k, it in enumerate(items):
            t0 = 0.4 + k * (T - 1.2) / n
            if t >= t0:
                spr, pos = get_layer(it); s = min(1.0, 0.6 + (t - t0) * 2.5)
                if s >= 1: frame.alpha_composite(spr, pos)
                else:
                    im = spr.resize((max(1, int(spr.width * s)), max(1, int(spr.height * s)))); cx, cy = pos[0] + spr.width / 2, pos[1] + spr.height / 2
                    frame.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))
    elif name == 'fadein':
        spr, pos = get_layer(args[0]); a = min(1, max(0, (t - args[1]) / 1.0))
        if a > 0:
            im = spr.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * a))); frame.alpha_composite(im, pos)
    elif name == 'leaf':
        px = -100 + (t / T) * (W + 200); py = 900 + 120 * math.sin(t * 2)
        dr.ellipse([px - 30, py - 14, px + 30, py + 14], fill=(200, 140, 60, 255))
    elif name == 'hearts':
        x, y = args
        for i in range(4):
            ph = (t * 0.6 + i / 4) % 1.0; px = x + (i - 1.5) * 70; py = y - ph * 220; s = 26
            a = int(255 * (1 - ph)); c = (255, 90, 120, a)
            dr.ellipse([px - s, py - s, px, py], fill=c); dr.ellipse([px, py - s, px + s, py], fill=c); dr.polygon([(px - s, py - s / 2), (px + s, py - s / 2), (px, py + s)], fill=c)
    elif name == 'sweat':
        x, y = args; ph = (t * 1.5) % 1
        dr.ellipse([x - 14, y + ph * 60 - 20, x + 14, y + ph * 60 + 14], fill=(140, 210, 255, int(255 * (1 - ph))))
    elif name == 'puff':
        x, y = args; ph = (t * 0.8) % 1; r = 20 + ph * 60
        dr.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, int(200 * (1 - ph))))
    elif name == 'splash':
        x, y = args; ph = (t % 1.2) / 1.2
        for i in range(9):
            a = math.pi + i * math.pi / 8; r = 40 + ph * 260
            px, py = x + math.cos(a) * r, y + math.sin(a) * r * 0.9 + ph * ph * 200
            dr.ellipse([px - 16, py - 16, px + 16, py + 16], fill=(120, 200, 245, int(255 * (1 - ph))))
    elif name == 'mist':
        x, y = args
        for i in range(40):
            ph = (t * 0.9 + i / 40) % 1; px = x + ph * 450 + 40 * math.sin(i); py = y - ph * 250 + (i % 7) * 18 + ph * ph * 200
            dr.ellipse([px - 7, py - 7, px + 7, py + 7], fill=(220, 240, 255, int(200 * (1 - ph))))
    elif name == 'bugs' or name == 'bugsflee':
        rng = random.Random(1)
        for i in range(9):
            bx = 130 + (i % 5) * 200 + rng.randint(-40, 40); by = [560, 1360][i % 2] + rng.randint(-120, 120)
            if name == 'bugsflee':
                k = max(0, t - i * 0.25) / 1.2
                bx += k * (600 if i % 2 else -600); by += math.sin(k * 6) * 30
                if bx < -80 or bx > W + 80: continue
            wob = 8 * math.sin(t * 8 + i); r = 42
            dr.ellipse([bx - r, by - r + wob, bx + r, by + r - wob], fill=(150, 90, 210, 255))
            dr.ellipse([bx - 18, by - 12, bx - 4, by + 2], fill=(255, 255, 255)); dr.ellipse([bx + 4, by - 12, bx + 18, by + 2], fill=(255, 255, 255))
            dr.ellipse([bx - 13, by - 7, bx - 7, by - 1], fill=(30, 20, 40)); dr.ellipse([bx + 9, by - 7, bx + 15, by - 1], fill=(30, 20, 40))
            dr.arc([bx - 14, by, bx + 14, by + 20], 20, 160, fill=(30, 20, 40), width=4)
    elif name == 'bubbles':
        for i in range(30):
            ph = (t * 0.5 + i / 30) % 1; px = (i * 137) % W; py = 1500 - ph * 1300; r = 14 + (i % 5) * 8
            dr.ellipse([px - r, py - r, px + r, py + r], outline=(255, 255, 255, int(230 * (1 - ph * .5))), width=4, fill=(255, 255, 255, 60))
    elif name == 'brushmove':
        spr = get_fx('brush'); px = 540 + 260 * math.cos(t * 5); py = 960 + 140 * math.sin(t * 5)
        frame.alpha_composite(spr, (int(px - spr.width / 2), int(py - spr.height / 2)))
    elif name == 'sand':
        x, y = args; k = (t / T)
        top = int(180 * (1 - k)); bot = int(180 * k)
        dr.polygon([(x - 110 + (180 - top) * 0.55, y - 40 - top), (x + 110 - (180 - top) * 0.55, y - 40 - top), (x, y - 10)], fill=(240, 200, 110, 255))
        dr.polygon([(x - 20 - bot * 0.6, y + 210), (x + 20 + bot * 0.6, y + 210), (x, y + 210 - bot)], fill=(240, 200, 110, 255))
        dr.line([(x, y - 10), (x, y + 210)], fill=(240, 200, 110, 255), width=4)
    elif name == 'shadowmove':
        kind, y = args; px = 150 + (t / T) * 600; py = y + (abs(math.sin(t * 4)) * -120 if kind == 'bunny' else 40 * math.sin(t * 3))
        spr = get_layer(('shadow', kind, 400, 400, 1.3, 120))[0]
        if kind == 'bird' and int(t * 4) % 2: spr = spr.resize((spr.width, int(spr.height * 0.6)))
        frame.alpha_composite(spr, (int(px - spr.width / 2), int(py - spr.height / 2)))
    elif name == 'warm':  # crossfade dark -> lit room (args: lit layer image key)
        a = min(1, t / (T * 0.7)); lit = get_bg('roomlit')
        frame.paste(Image.blend(frame.convert('RGB'), lit.convert('RGB'), a * 0.85).convert('RGBA'))
    elif name == 'dim':
        a = min(1, t / T) * 0.45; ov = Image.new('RGBA', frame.size, (20, 15, 50, int(255 * a))); frame.alpha_composite(ov)
    elif name == 'glowpulse':
        x, y = args; r = 260 + 40 * math.sin(t * 2.5); ov = get_fx('glow'); im = scaled(ov, round(r / 260, 2))
        frame.alpha_composite(im, (int(x - im.width / 2), int(y - im.height / 2)))
    elif name == 'confetti':
        for i in range(40):
            ph = (t * 0.4 + i / 40) % 1; px = (i * 97 + 30 * math.sin(t * 3 + i)) % W; py = -40 + ph * 1600
            col = [(255, 77, 77), (255, 225, 77), (94, 211, 107), (77, 166, 255), (164, 91, 224)][i % 5]
            dr.rectangle([px - 8, py - 12, px + 8, py + 12], fill=col + (230,))

_FX = {}
def get_fx(n):
    if n not in _FX:
        if n == 'drop': _FX[n] = layer([('droplet', 200, 200, 0.9)])[0]
        elif n == 'cloud': _FX[n] = layer([('cloud', 540, 600, 1.6)])[0]
        elif n == 'brush': _FX[n] = layer([('bigbrush', 540, 900)])[0]
        elif n == 'glow':
            im = Image.new('RGBA', (520, 520), (0, 0, 0, 0)); ImageDraw.Draw(im).ellipse([60, 60, 460, 460], fill=(255, 220, 100, 110))
            _FX[n] = im.filter(ImageFilter.GaussianBlur(60))
    return _FX[n]
_L = {}
def get_layer(spec):
    k = repr(spec)
    if k not in _L: _L[k] = layer([spec])
    return _L[k]
_BG = {}
def get_bg(n):
    if n not in _BG:
        im = Image.new('RGB', (W * K, H * K)); BG[n](D(im)); _BG[n] = down(im).convert('RGBA')
    return _BG[n]

# ---------------------------------------------------------------- scene specs
def B(x=330, y=1480, s=1.0, **kw): return dict(n='bobo', x=x, y=y, s=s, **kw)
def L(x=760, y=950, s=1.0, **kw): return dict(n='lumi', x=x, y=y, s=s, **kw)
def BE(x=540, y=900, s=1.0, **kw): return dict(n='bella', x=x, y=y, s=s, **kw)
def F(n, x, y, s=1.0, **kw): return dict(n=n, x=x, y=y, s=s, **kw)
NSKY = hx('#2A3570')
FRIENDS = [F('hedgehog', 170, 1500, 0.9), F('bunny', 900, 1510, 0.9), F('duck', 700, 1520, 0.8)]
SC = {
'001': [
 dict(bg='night', st=[('moon', 800, 420, 130, 0.25, NSKY), ('qmark', 560, 850, '!', '#E0393E')], a=[B(380, act='jump')]),
 dict(bg='night', st=[('moon', 800, 420, 130, 0.25, NSKY)], a=[B(330), L(to=(1250, 500), x=760, y=950, frm=True)], fx=[('sparkle', 760, 950, 200)]),
 dict(bg='space', st=[('sun', 170, 520, 150), ('earth', 820, 1250, 150), ('beam', 300, 600, 520, 880, 70)], a=[L(820, 520, 0.8)], fx=[('orbit', 820, 1250, 1)]) if False else
 dict(bg='space', st=[('sun', 170, 520, 150), ('beam', 300, 600, 470, 860, 70), ('earth', 820, 1250, 150)], a=[L(830, 520, 0.8)], fx=[('fadein', ('moon', 540, 920, 95, 0.5, hx('#1E1640')), 0.0)]),
 dict(bg='night', st=[], a=[B(330, hold='ball'), L(840, 980)]),
 dict(bg='space', st=[('sun', 140, 300, 110), ('dotcircle', 540, 1000, 340), ('earth', 540, 1000, 140)], a=[], fx=[('orbit', 540, 1000, 340)]),
 dict(bg='paper', st=[], a=[L(540, 1330, 0.85)], fx=[('pop', [('phase', 180, 800, 0.0), ('phase', 430, 800, 0.25), ('phase', 680, 800, 0.6), ('phase', 920, 800, 1.0)])]),
 dict(bg='night', st=[('moon', 800, 420, 130, 0.25, NSKY), ('qmark', 720, 820)], a=[B(450), L(880, 1000, 0.8)]),
 dict(bg='night', st=[], a=[B(330), L(790, 980)], fx=[('growmoon', 600, 480, 150)]),
 dict(bg='night', st=[('moon', 600, 440, 150, 1.0, NSKY, True, True)], a=[B(340, act='wave'), L(780, 960)], fx=[('fireflies',)]),
 dict(bg='endnight', st=[('moon', 900, 860, 90, 1.0, hx('#5A4690'), True)], a=[B(330, 1460, 0.9, act='wave'), L(780, 1180)]),
],
'002': [
 dict(bg='day', st=[('drycrack', 420, 1500)], a=[B(420, act='jump')]),
 dict(bg='day', st=[('sun', 880, 260, 110)], a=[B(270), L(850, 1000, 0.85)], fx=[('shrink', 600, 1500, 240), ('steam', 600, 1460)]),
 dict(bg='day', st=[('sun', 880, 260, 110)], a=[B(230), L(880, 900, 0.85)], fx=[('rise', 560, 1450)]),
 dict(bg='day', st=[], a=[B(420, act='flap'), L(820, 900, act='loop')]),
 dict(bg='day', st=[], a=[L(820, 1150, 0.9)], fx=[('cloudform', 520, 600)]),
 dict(bg='rain', st=[('cloud', 540, 380, 1.6, hx('#A9B4C6'))], a=[B(330), L(800, 1020)], fx=[('rain', 120, 960)]),
 dict(bg='rain', st=[('cloud', 540, 300, 1.4, hx('#A9B4C6'))], a=[B(430, act='spin'), L(860, 1000, 0.8)], fx=[('rain', 0, 1080)], fr=[('umbrella', 430, 880)]),
 dict(bg='paper', st=[('cycle',)], a=[L(540, 830, 0.8)], fx=[('pop', [('sunicon', 540, 400), ('droplet', 920, 820, 1.4), ('cloud', 540, 1190, 0.9, hx('#A9B4C6')), ('puddle', 160, 840, 120)])]),
 dict(bg='day', st=[('puddle', 500, 1500, 400)], a=[B(500, act='jump'), L(870, 880, 0.85)], fx=[('splash', 500, 1490)]),
 dict(bg='end', st=[('droplet', 860, 1000, 1.8)], a=[B(330, 1460, 0.9, act='wave'), L(780, 1200)]),
],
'003': [
 dict(bg='day', st=[('bush', 820, 1330)], a=[B(360, hold='basket')], fx=[('sparkle', 360, 1050, 200)]),
 dict(bg='day', st=[('bush', 900, 1330)], a=[B(330, hold='basket'), L(780, 980)]),
 dict(bg='day', st=[('bush', 900, 1330)], a=[B(420, hold='basket', flip=True, act='shake'), L(840, 940, 0.85)]),
 dict(bg='day', mute=True, st=[('log', 470, 1500)], a=[B(470, 1440, hold='basket')], fx=[('leaf',)]),
 dict(bg='day', mute=True, st=[('log', 380, 1500)], a=[B(380, 1440), L(920, 1050, 0.55, sad=True)]),
 dict(bg='day', st=[], a=[B(250, hold='basket', to=(560, 1480)), L(880, 1000, 0.8)]),
 dict(bg='day', st=[], a=[B(330, hold='basket'), L(780, 960, 1.15, act='loop', glow=1.6)], fx=[('sparkle', 780, 960, 220)]),
 dict(bg='day', st=[('blanket', 540, 1460)], a=[B(430, hold='basket'), L(780, 930)], fx=[('pop', [('droplet', -500, -500, 0.01)])], pops=FRIENDS),
 dict(bg='day', st=[('blanket', 540, 1460)], a=FRIENDS + [B(430, act='jump'), L(780, 930, act='loop')], fx=[('hearts', 540, 900)]),
 dict(bg='end', st=[], a=[F('hedgehog', 150, 1480, .8), F('bunny', 920, 1480, .8), B(380, 1460, 0.85, hold='basket', act='wave'), L(720, 1180)]),
],
'004': [
 dict(bg='flowers', st=[], a=[B(380, act='shake')], fx=[('waves', 800, 800)]),
 dict(bg='flowers', st=[('sunflower', 820, 1420)], a=[B(250), BE(820, 800, 0.9), L(560, 950, 0.9, to=(200, 800), frm=True)]),
 dict(bg='flowers', st=[], a=[BE(540, 900, 2.4, act='flutter')], fx=[('waves', 540, 900)]),
 dict(bg='flowers', st=[('text', 540, 420, '200×', 150)], a=[BE(540, 980, 1.8, act='flutter')], fx=[('waves', 540, 980)]),
 dict(bg='flowers', st=[], a=[B(540, act='flap')], fx=[('puff', 760, 1000)]),
 dict(bg='flowers', st=[], a=[BE(330, 880, 1.2), L(760, 950, act='loop')]),
 dict(bg='flowers', st=[], a=[BE(180, 1250, 1.1, to=(880, 950), act='hop')], fx=[('sparkle', 540, 1150, 380)]),
 dict(bg='flowers', st=[('honeycomb', 760, 760)], a=[B(420, hold='honey'), BE(830, 1150, 0.8)], fx=[('hearts', 420, 870)]),
 dict(bg='flowers', st=[], a=[B(300, act='wave'), BE(570, 820, 1.0), L(830, 1000)]),
 dict(bg='end', st=[], a=[B(330, 1460, 0.9, act='wave'), BE(800, 1000, 1.1), L(760, 1250, 0.8)]),
],
'005': [
 dict(bg='room', st=[('shadow', 'monster', 320, 760, 1.0, 140), ('plush', 210, 1040, 0.8)], a=[B(640, 1500, 0.9, act='shake')], fr=[('blanketf', 640, 1500)]),
 dict(bg='room', st=[('shadow', 'monster', 320, 760, 1.0, 140), ('plush', 210, 1040, 0.8)], a=[B(640, 1500, 0.9), L(800, 700, 0.9)], fr=[('blanketf', 640, 1500)], fx=[('warm',)], fxpost=True),
 dict(bg='roomlit', st=[('shadow', 'bunny', 330, 860, 1.4, 90), ('plush', 210, 1040, 0.8)], a=[B(640, 1500, 0.9), L(820, 900, 0.9)], fr=[('blanketf', 640, 1500, True)], fx=[('sparkle', 210, 1020, 120)]),
 dict(bg='roomlit', st=[('plush', 210, 1040, 0.8)], a=[B(640, 1470, 0.9), L(860, 900, 0.85)], fr=[('blanketf', 640, 1500, True)]),
 dict(bg='paper', st=[('lightdiag',), ('plush', 560, 960, 1.3)], a=[L(180, 900, 1.0, glow=1.7)]),
 dict(bg='roomlit', st=[], a=[B(330), L(820, 1150, 0.85)], fx=[('shadowmove', 'bird', 700)]),
 dict(bg='roomlit', st=[], a=[B(330, act='jump'), L(820, 1150, 0.85)], fx=[('shadowmove', 'bunny', 900)]),
 dict(bg='room', st=[], a=[B(640, 1500, 0.9, hold='plush', blink_slow=True)], fr=[('blanketf', 640, 1500)], fx=[('glowpulse', 300, 1150)]),
 dict(bg='room', st=[('r', 0)], a=[B(640, 1500, 0.9, sleep=True), L(260, 1200, 0.7, glow=1.4)], fr=[('blanketf', 640, 1500)], fx=[('glowpulse', 260, 1220)]),
 dict(bg='endnight', st=[], a=[B(330, 1460, 0.9, hold='plush', act='wave'), L(780, 1180)]),
],
'006': [
 dict(bg='day', st=[('rainbow', 760, 1350, 650)], a=[B(220, act='run', to=(560, 1480))]),
 dict(bg='day', st=[('rainbow', 900, 1350, 650)], a=[B(500, act='run', to=(820, 1480)), L(200, 900, to=(620, 900))]),
 dict(bg='day', st=[('rainbow', 1000, 1350, 650)], a=[B(460, 1500, act='shake'), L(860, 950, 0.85)], fx=[('sweat', 640, 980)]),
 dict(bg='rain', st=[('sun', 140, 350, 110), ('cloud', 820, 420, 1.2, hx('#A9B4C6')), ('rainbow', 640, 1350, 520)], a=[B(300), L(560, 900, 0.8)], fx=[('rain', 640, 1080)]),
 dict(bg='paper', st=[('prism',)], a=[L(200, 1350, 0.8)]),
 dict(bg='paper', st=[], a=[L(540, 1360, 0.8)], fx=[('pop', [('rainbow', 540, 1150, 520 - i * 40, 38, [c]) for i, c in enumerate(['#FF4D4D', '#FF9F40', '#FFE14D', '#5ED36B', '#4DA6FF', '#5A5ADB', '#A45BE0'])])]),
 dict(bg='day', st=[('bulb', 380, 640)], a=[B(380, hold='hose')]),
 dict(bg='day', st=[('sun', 120, 300, 100)], a=[B(300, hold='hose')], fx=[('mist', 500, 1100), ('fadein', ('rainbow', 780, 1250, 260, 18), 1.2)]),
 dict(bg='day', st=[('rainbow', 760, 1250, 260, 18)], a=[B(330, act='jump'), L(820, 900, act='loop')], fx=[('confetti',)]),
 dict(bg='end', st=[('rainbow', 540, 1440, 420)], a=[B(330, 1460, 0.9, act='wave'), L(780, 1180)]),
],
'007': [
 dict(bg='bath', st=[], a=[B(420, flip=True, act='shake')]),
 dict(bg='teeth', st=[], a=[], fx=[('bugs',)]),
 dict(bg='bath', st=[('qmark', 620, 760, '!', '#E0393E')], a=[B(420, hold='brush')]),
 dict(bg='bath', st=[('bigbrush', 420, 1100)], a=[L(820, 700, 0.9)], fx=[('fadein', ('paste', 720, 990), 0.6)]),
 dict(bg='teeth', st=[], a=[], fx=[('bugsflee',), ('bubbles',), ('brushmove',)]),
 dict(bg='teeth', st=[], a=[], fx=[('bugsflee',), ('bubbles',)]),
 dict(bg='paper', st=[('timer', 540, 760), ('sunicon', 200, 1200), ('moonicon', 880, 1200)], a=[L(540, 1260, 0.7)], fx=[('sand', 540, 760)]),
 dict(bg='bath', st=[], a=[B(420, hold='brush')], fx=[('sparkle', 420, 1080, 120)]),
 dict(bg='bath', st=[], a=[B(380, act='jump'), L(820, 900, act='loop')], fx=[('confetti',)]),
 dict(bg='end', st=[], a=[B(330, 1460, 0.9, hold='brush', act='wave'), L(780, 1180)]),
],
}

# ---------------------------------------------------------------- subtitles
NAMECOL = {'LUMI': '#1FA3A3', 'BOBO': '#E0393E'}
def sub_img(text, speaker, L):
    font = ImageFont.truetype(FONT, 60); nf = ImageFont.truetype(FONT, 38)
    words, lines, cur = text.split(), [], ''
    tmp = ImageDraw.Draw(Image.new('RGB', (1, 1)))
    for w_ in words:
        t = (cur + ' ' + w_).strip()
        if tmp.textlength(t, font=font) > 900 and cur: lines.append(cur); cur = w_
        else: cur = t
    lines.append(cur)
    lh = 76; h = len(lines) * lh + 50; im = Image.new('RGBA', (W, h + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    wmax = max(tmp.textlength(l, font=font) for l in lines)
    x0 = (W - wmax) / 2 - 36
    d.rounded_rectangle([x0, 40, W - x0, 40 + h], 36, fill=(30, 20, 60, 190))
    for i, l in enumerate(lines): d.text((W / 2, 40 + 25 + lh * i + lh / 2), l, font=font, fill=(255, 255, 255), anchor='mm')
    if speaker in NAMECOL:
        name = speaker.title(); tw = tmp.textlength(name, font=nf)
        d.rounded_rectangle([x0 + 10, 10, x0 + 10 + tw + 40, 64], 26, fill=hx(NAMECOL[speaker])); d.text((x0 + 30 + tw / 2, 37), name, font=nf, fill='white', anchor='mm')
    return im

# ---------------------------------------------------------------- audio
def load_wav(p):
    with wave.open(p) as w: return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768

def music(total):
    n = int(total * SR); out = np.zeros(n, np.float32); rnd = np.random.default_rng(1)
    bpm = 96; beat = 60 / bpm
    chords = [[261.6, 329.6, 392.0], [196.0, 246.9, 293.7], [220.0, 261.6, 329.6], [174.6, 220.0, 261.6]]
    def pluck(f, dur=1.2):
        N = int(SR / f); buf = rnd.uniform(-1, 1, N).astype(np.float32); m = int(dur * SR); o = np.zeros(m, np.float32)
        for i in range(m):
            o[i] = buf[i % N]; buf[i % N] = 0.996 * 0.5 * (buf[i % N] + buf[(i + 1) % N])
        return o
    cache = {}
    t = 0.0; step = 0
    while t < total:
        ch = chords[(step // 8) % 4]; f = ch[[0, 1, 2, 1][step % 4]] * (2 if step % 8 >= 4 and step % 2 else 1)
        if f not in cache: cache[f] = pluck(f)
        s = int(t * SR); seg = cache[f][: max(0, n - s)]; out[s:s + len(seg)] += seg * 0.5
        if step % 8 == 0:
            bf = ch[0] / 2
            if bf not in cache: cache[bf] = pluck(bf, 2.0)
            seg = cache[bf][: max(0, n - s)]; out[s:s + len(seg)] += seg * 0.6
        t += beat / 2; step += 1
    out /= max(1e-6, np.abs(out).max())
    fade = int(1.5 * SR); out[-fade:] *= np.linspace(1, 0, fade)
    return out * 0.09

# ---------------------------------------------------------------- main
def timeline(vid):
    v = VIDS[vid]; tl = []; t = 0.0
    for n, s in enumerate(v['seg'], 1):
        dd = max(DUR[f"{vid}/DE/{n:02d}"], DUR[f"{vid}/EN/{n:02d}"])
        T = max(2.6, dd + 0.8); tl.append((t, T)); t += T
    return tl, t

def ease(x): return 0.5 - 0.5 * math.cos(math.pi * max(0, min(1, x)))

def actor_frame(frame, a, t, T, speaking, env, gt):
    x, y = a['x'], a['y']
    if 'to' in a:
        (tx, ty) = a['to']; k = ease(t / (T * 0.8))
        if a.get('frm'): (x, y), (tx, ty) = (tx, ty), (x, y)
        x, y = x + (tx - x) * k, y + (ty - y) * k
    act = a.get('act'); flip = a.get('flip', False); s = a['s']
    n = a['n']; dy = 0; dx = 0
    if n == 'lumi': dy = 18 * math.sin(gt * 3.0)
    elif n == 'bella': dy = 12 * math.sin(gt * 4.0)
    else: dy = -6 * abs(math.sin(gt * 2.2))
    if act == 'jump': dy -= 110 * abs(math.sin(t * 3.2))
    if act == 'run': dy -= 40 * abs(math.sin(t * 9)); flip = False
    if act == 'shake': dx += 6 * math.sin(t * 40)
    if act == 'flap': dy -= 30 * abs(math.sin(t * 8))
    if act == 'spin': flip = int(t * 2.5) % 2 == 1
    if act == 'loop': dx += 90 * math.cos(t * 2.2); dy += 70 * math.sin(t * 2.2)
    if act == 'hop': dy -= 60 * abs(math.sin(t * 5))
    if act == 'wave': dy -= 20 * abs(math.sin(t * 4))
    blink = (gt % 3.3) < 0.13 or a.get('sleep', False)
    if a.get('blink_slow'): blink = (t % 2.5) > 1.6
    mouth = 0
    if speaking: mouth = 0 if env < 0.08 else (1 if env < 0.28 else 2)
    if n == 'bobo': spr = get('bobo', mouth, blink, a.get('hold'), a.get('sleep', False)); ax, ay = 0.5, 0.99
    elif n == 'lumi':
        g = a.get('glow', 1.0)
        spr = get('lumi', mouth, blink, round(g, 1), a.get('sleep', False)); ax, ay = 0.5, 0.5
    elif n == 'bella': spr = get('bella', int(gt * 24) % 2 if act == 'flutter' or True else 0); ax, ay = 0.5, 0.5
    else: spr = get(n); ax, ay = 0.5, 0.95
    im = scaled(spr, s, flip)
    frame.alpha_composite(im, (int(x + dx - im.width * ax), int(y + dy - im.height * ay)))

def render(vid, L):
    v = VIDS[vid]; tl, total = timeline(vid); idx = 3 if L == 'DE' else 4
    # audio
    n = int(total * SR) + SR; voice = np.zeros(n, np.float32); envs = []
    for k, ((t0, T), s) in enumerate(zip(tl, v['seg']), 1):
        w = load_wav(f"{S}/work/{vid}/{L}/{k:02d}.wav"); st = int((t0 + 0.35) * SR); voice[st:st + len(w)] += w
        hop = SR // FPS; e = np.array([np.sqrt(np.mean(w[i:i + hop] ** 2)) if i < len(w) else 0 for i in range(0, len(w) + hop, hop)])
        envs.append(e / max(1e-6, e.max()))
    mix = voice[: int(total * SR)] + music(total)
    mix = np.clip(mix, -1, 1)
    out_dir = f"{S}/out/{vid}"; os.makedirs(out_dir, exist_ok=True)
    wavp = f"{out_dir}/mix_{L}.wav"
    with wave.open(wavp, 'w') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
    # srt with real timings
    def ts(x): ms = int(round(x * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
    srt = []
    for k, ((t0, T), s) in enumerate(zip(tl, v['seg']), 1):
        dd = DUR[f"{vid}/{L}/{k:02d}"]; srt += [str(k), f"{ts(t0 + 0.2)} --> {ts(min(t0 + T - 0.1, t0 + 0.35 + dd + 0.5))}", s[idx], ""]
    open(f"{out_dir}/subtitles_{L}.srt", 'w').write("\n".join(srt))
    # video
    mp4 = f"{out_dir}/VIDEO_{vid}_{L}.mp4"
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-i', wavp, '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k',
                           '-shortest', '-movflags', '+faststart', mp4], stdin=subprocess.PIPE)
    prev = None
    for k, ((t0, T), s) in enumerate(zip(tl, v['seg'])):
        sp = SC[vid][k]
        base = get_bg(sp['bg']).copy()
        st = [x for x in sp.get('st', []) if x[0] in PROPS]
        if st:
            lay = layer(st)
            if lay: base.alpha_composite(lay[0], lay[1])
        if sp.get('mute'): base = ImageEnhance.Color(base.convert('RGB')).enhance(0.35).convert('RGBA'); base = ImageEnhance.Brightness(base).enhance(0.85)
        front = layer(sp['fr']) if sp.get('fr') else None
        sub = sub_img(s[idx], s[2], L); dd = DUR[f"{vid}/{L}/{k + 1:02d}"]
        env = envs[k]; speaker = s[2].lower()
        pops = sp.get('pops', [])
        nfr = int(round((t0 + T) * FPS)) - int(round(t0 * FPS))
        for f in range(nfr):
            t = f / FPS; gt = t0 + t
            fr = base.copy()
            post = sp.get('fxpost')
            for e in sp.get('fx', []):
                if e[0] != 'pop' or e[1][0][1] > -400: fx(fr, e[0], t, T, e[1:] if e[0] != 'pop' else e[1], None)
            for a in sp['a']:
                spk = (a['n'] == speaker)
                ei = int((t - 0.35) * FPS); ev = env[ei] if 0 <= ei < len(env) else 0
                actor_frame(fr, a, t, T, spk, ev, gt)
            for j, a in enumerate(pops):
                if t >= 0.3 + j * (T - 1.0) / len(pops): actor_frame(fr, a, t, T, False, 0, gt)
            if front: fr.alpha_composite(front[0], front[1])
            if 0.2 <= t <= 0.35 + dd + 0.5:
                fr.alpha_composite(sub, (0, 1560))
            if prev is not None and f < 6: fr = Image.blend(prev, fr, (f + 1) / 7)
            ff.stdin.write(fr.convert('RGB').tobytes())
            last = fr
        prev = last
    ff.stdin.close(); ff.wait()
    return mp4, total

if __name__ == '__main__':
    import time
    for arg in sys.argv_real if False else os.environ['JOBS'].split(','):
        vid, L = arg.split(':'); t = time.time(); mp4, tot = render(vid, L); print(mp4, round(tot, 1), 's', round(time.time() - t), 'sec', flush=True)
