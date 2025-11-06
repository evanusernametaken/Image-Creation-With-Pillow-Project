from PIL import Image, ImageDraw
import random, math

W, H = 900, 600
FRAMES = 240
FRAME_MS = 60
OUT_PATH = "retro_space_warp_controls.gif"
RANDOM_SEED = 7

WARP_LEN   = 40
TITLE_LEN  = 40
MAIN_START = WARP_LEN + TITLE_LEN

PIXEL_SCALE = 3

if RANDOM_SEED is not None:
    random.seed(RANDOM_SEED)

def px(draw, x, y, color, scale=PIXEL_SCALE):
    xs, ys = int(x), int(y)
    draw.rectangle([xs, ys, xs+scale-1, ys+scale-1], fill=color)

def draw_scanlines(draw, spacing=6, alpha=40):
    for y in range(0, H, spacing):
        draw.line([0, y, W, y], fill=(0,0,0,alpha))

def draw_starfield_gradient(img, top=(5,6,20), bottom=(20,10,35)):
    pxs = img.load()
    for y in range(H):
        t = y/(H-1)
        r = int(top[0]*(1-t) + bottom[0]*t)
        g = int(top[1]*(1-t) + bottom[1]*t)
        b = int(top[2]*(1-t) + bottom[2]*t)
        for x in range(W):
            pxs[x, y] = (r, g, b, 255)

def draw_pixel_star(draw, x, y, bright=1.0):
    a = int(110 + 145*bright)
    white = (255, 255, 255, a)
    px(draw, x, y, white)
    if bright > 0.8:
        px(draw, x+PIXEL_SCALE, y, white, scale=1)
        px(draw, x, y+PIXEL_SCALE, white, scale=1)

def draw_planet(draw, cx, cy, r, base, ring=False):
    steps = max(3, r//5)
    for i in range(steps, 0, -1):
        t = i/steps
        c = (int(base[0]*t), int(base[1]*t), int(base[2]*t), 255)
        draw.ellipse([cx-r*t, cy-r*t, cx+r*t, cy+r*t], fill=c)
    if ring:
        ry = r*0.38
        draw.ellipse([cx-r*1.35, cy-ry, cx+r*1.35, cy+ry], outline=(220,220,220,200), width=2)

def draw_astronaut(draw, x, y, t):
    bob = 2*math.sin(0.08*t)
    s = PIXEL_SCALE
    helmet = (230, 230, 240, 255)
    visor = (40, 80, 120, 255)
    suit  = (200, 200, 210, 255)
    jet   = (255, 130, 60, 200)
    px(draw, x, y+bob, suit, 6*s)
    px(draw, x-2*s, y+2*s+bob, (170,170,180,255), 3*s)
    draw.ellipse([x-1*s, y-3*s+bob, x+7*s, y+5*s+bob], fill=helmet)
    draw.ellipse([x+1*s, y-1*s+bob, x+5*s, y+3*s+bob], fill=visor)
    px(draw, x-2*s, y+6*s+bob, suit, 2*s)
    px(draw, x+6*s, y+6*s+bob, suit, 2*s)
    px(draw, x, y+10*s+bob, suit, 2*s)
    px(draw, x+4*s, y+10*s+bob, suit, 2*s)
    if (t//2) % 2 == 0:
        px(draw, x-2*s, y+5*s+bob, jet, 2*s)

def draw_ufo(draw, x, y, t):
    body = (180, 180, 200, 255)
    dome = (150, 200, 255, 200)
    rim  = (120, 120, 150, 255)
    s = PIXEL_SCALE
    draw.ellipse([x-12*s, y-4*s, x+12*s, y+4*s], fill=body, outline=rim)
    draw.ellipse([x-6*s, y-10*s, x+6*s, y], fill=dome, outline=rim)
    for i in range(-10, 12, 4):
        on = ((t//6) + (i//4)) % 2 == 0
        color = (255, 240, 120, 220) if on else (80,80,80,200)
        px(draw, x+i*s//2, y+4*s, color, scale=2)

def draw_comet(draw, x, y, vx, vy):
    head = (255, 250, 200, 255)
    px(draw, x, y, head, 4*PIXEL_SCALE)
    for k in range(1, 11):
        fade = 220 - k*20
        color = (255, 200, 120, max(0, fade))
        px(draw, x - vx*k*PIXEL_SCALE, y - vy*k*PIXEL_SCALE, color, 2*PIXEL_SCALE)

FONT_5x7 = {
    "A":["01110","10001","10001","11111","10001","10001","10001"],
    "C":["01110","10001","10000","10000","10000","10001","01110"],
    "E":["11111","10000","11110","10000","10000","10000","11111"],
    "I":["11111","00100","00100","00100","00100","00100","11111"],
    "N":["10001","11001","10101","10011","10001","10001","10001"],
    "O":["01110","10001","10001","10001","10001","10001","01110"],
    "P":["11110","10001","10001","11110","10000","10000","10000"],
    "R":["11110","10001","10001","11110","10100","10010","10001"],
    "S":["01111","10000","10000","01110","00001","00001","11110"],
    "T":["11111","00100","00100","00100","00100","00100","00100"],
    "U":["10001","10001","10001","10001","10001","10001","01110"],
    " ":"00000\n00000\n00000\n00000\n00000\n00000\n00000".split("\n"),
    "↑":["00100","01110","10101","00100","00100","00100","00100"],
    "↓":["00100","00100","00100","00100","10101","01110","00100"],
    "←":["00100","01000","10000","11111","10000","01000","00100"],
    "→":["00100","00010","00001","11111","00001","00010","00100"],
}

def draw_pixel_char(draw, ch, x, y, color=(255,255,255,255), scale=2):
    ch = ch.upper()
    grid = FONT_5x7.get(ch, FONT_5x7[" "])
    for r, row in enumerate(grid):
        for c, bit in enumerate(row):
            if bit == "1":
                px(draw, x + c*scale, y + r*scale, color, scale=scale)

def draw_pixel_text(draw, text, x, y, color=(255,255,255,255), scale=2, spacing=1):
    cx = x
    for ch in text:
        draw_pixel_char(draw, ch, cx, y, color, scale)
        cx += (5+spacing)*scale

def draw_controls_panel(draw, t):
    text = "↑  ↓  ←  →    START   PAUSE"
    SCALE = 4
    GAP = 2
    text_width = len(text) * (5 + GAP) * SCALE
    x = (W - text_width) // 2
    y = H - 90
    draw_pixel_text(draw, text, x, y, color=(255,255,255,255), scale=SCALE, spacing=GAP)

stars = []
for i in range(48):
    stars.append({
        "x": random.randint(8, W-8),
        "y": random.randint(8, H-240),
        "r": random.choice([1, 2]),
        "phase": random.uniform(0, math.tau),
        "speed": random.uniform(0.02, 0.045),
        "layer": random.choice([1,2,3])
    })

planets = [
    {"x": 140, "y": 120, "r": 46, "color": (140, 80, 180), "dx": 0.10, "ring": True},
    {"x": 700, "y": 100, "r": 36, "color": (80, 160, 220), "dx": 0.05, "ring": False},
    {"x": 380, "y": 180, "r": 28, "color": (220, 120, 80), "dx": 0.16, "ring": False},
    {"x": 820, "y": 160, "r": 22, "color": (180, 180, 200), "dx": 0.20, "ring": False},
    {"x": 240, "y": 220, "r": 24, "color": (120, 200, 160), "dx": 0.13, "ring": False},
]

comets = [
    {"x0": -120, "y0":  60, "vx": 3.2, "vy": 1.2, "delay": 10},
    {"x0": -160, "y0": 220, "vx": 2.6, "vy": 0.8, "delay": 90},
    {"x0": -100, "y0": 140, "vx": 3.0, "vy": 0.6, "delay": 150},
    {"x0": -140, "y0": 260, "vx": 2.4, "vy": 0.9, "delay": 200},
]

warp_stars = []
center = (W//2, H//2)
for i in range(120):
    angle = random.uniform(0, math.tau)
    dist0 = random.uniform(0.1*min(W,H), 0.8*max(W,H))
    speed = random.uniform(12, 22)
    warp_stars.append((angle, dist0, speed))

frames = []

for t in range(FRAMES):
    frame = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    d = ImageDraw.Draw(frame, "RGBA")
    draw_starfield_gradient(frame)

    if t < WARP_LEN:
        progress = (t+1) / WARP_LEN
        for (ang, dist0, speed) in warp_stars:
            r0 = max(0, dist0*(1-progress))
            r1 = r0 + speed*progress*4
            x0 = center[0] + r0*math.cos(ang)
            y0 = center[1] + r0*math.sin(ang)
            x1 = center[0] + r1*math.cos(ang)
            y1 = center[1] + r1*math.sin(ang)
            d.line([x0, y0, x1, y1], fill=(255,255,255, 80 + int(120*progress)), width=2)
        draw_scanlines(d, spacing=6, alpha=30)

    elif t < MAIN_START:
        for s in stars:
            b = 0.55 + 0.45 * math.sin(s["phase"] + s["speed"]*t*0.6)
            draw_pixel_star(d, s["x"], s["y"], b)
        title = "RETRO SPACE"
        sub   = "INSERT COIN"
        SCALE_TITLE = 6
        SCALE_SUB   = 4
        title_w = len(title) * (5+1) * SCALE_TITLE
        title_x = (W - title_w)//2
        title_y = H//2 - 80
        draw_pixel_text(d, title, title_x, title_y, color=(255,240,120,255), scale=SCALE_TITLE)
        if ((t//10) % 2) == 0:
            sub_w = len(sub) * (5+1) * SCALE_SUB
            sub_x = (W - sub_w)//2
            sub_y = title_y + 80
            draw_pixel_text(d, sub, sub_x, sub_y, color=(180,220,255,255), scale=SCALE_SUB)
        draw_scanlines(d, spacing=6, alpha=40)

    else:
        for p in planets:
            x = (p["x"] + p["dx"]*t) % (W + p["r"]*3) - p["r"]*1.5
            draw_planet(d, x, p["y"], p["r"], p["color"], ring=p["ring"])
        for s in stars:
            b = 0.55 + 0.45 * math.sin(s["phase"] + s["speed"]*t)
            draw_pixel_star(d, s["x"], s["y"], b)
        ufo_x = (80 + 2.8*t) % (W + 160) - 80
        ufo_y = 90 + 10*math.sin(0.05*t)
        draw_ufo(d, ufo_x, ufo_y, t)
        astro_x = 520 + 24*math.sin(0.02*t)
        astro_y = 300 + 18*math.sin(0.06*t + 1.2)
        draw_astronaut(d, astro_x, astro_y, t)
        sat_x = (W - 120) - 0.7*t % (W + 240) - 60
        sat_y = 40 + 12*math.sin(0.015*t + 2.3)
        d.rectangle([sat_x-14, sat_y-4, sat_x+14, sat_y+4], fill=(150,160,170,255))
        d.rectangle([sat_x-26, sat_y-2, sat_y-2+sat_x-14 + 0, sat_y+2], fill=(80,110,150,240))  # keep pixel-y
        d.rectangle([sat_x+14, sat_y-2, sat_x+26, sat_y+2], fill=(80,110,150,240))
        d.ellipse([sat_x-4, sat_y-6, sat_x+4, sat_y+2], fill=(210,220,230,255))
        sparks = []
        for c in comets:
            if t >= c["delay"]:
                age = t - c["delay"]
                x = c["x0"] + c["vx"]*age*3
                y = c["y0"] + c["vy"]*age*2
                if -50 < x < W+50 and -50 < y < H+50:
                    draw_comet(d, x, y, c["vx"], c["vy"])
                    for sp in range(4):
                        sx = x - c["vx"]*random.uniform(6,12) + random.uniform(-4,4)
                        sy = y - c["vy"]*random.uniform(6,12) + random.uniform(-3,3)
                        sparks.append((sx, sy))
        for (sx, sy) in sparks:
            px(d, sx, sy, (255, 220, 140, 160), 2)
        draw_controls_panel(d, t)
        draw_scanlines(d, spacing=6, alpha=30)

    frames.append(frame.convert("P", palette=Image.ADAPTIVE))

frames[0].save(
    OUT_PATH,
    save_all=True,
    append_images=frames[1:],
    duration=FRAME_MS,
    loop=0,
    optimize=False,
    disposal=2
)

print(f"Saved: {OUT_PATH}  ({FRAMES} frames, {W}x{H})")
