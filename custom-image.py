from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random, math, os

# ------------------- SETUP -------------------
W, H = 900, 600
out_path = "custom-image.png"

# Create image & draw object
img = Image.new("RGBA", (W, H), (10, 10, 40, 255))
draw = ImageDraw.Draw(img, "RGBA")

# ------------------- FUNCTIONS -------------------

def draw_gradient_sky(img, top_color=(10,10,40), bottom_color=(40,8,50)):
    px = img.load()
    for y in range(H):
        t = y / (H-1)
        r = int(top_color[0]*(1-t) + bottom_color[0]*t)
        g = int(top_color[1]*(1-t) + bottom_color[1]*t)
        b = int(top_color[2]*(1-t) + bottom_color[2]*t)
        for x in range(W):
            px[x,y] = (r,g,b,255)

def draw_moon(draw, x, y, r):
    for i,alpha in enumerate([20,30,40,60,100]):
        bbox = [x-r- i*8, y-r- i*8, x+r + i*8, y+r + i*8]
        draw.ellipse(bbox, fill=(255,255,200,alpha))
    draw.ellipse([x-r, y-r, x+r, y+r], fill=(255,250,210,255))
    for cx,cy,s in [(x-20,y-10,20),(x+25,y+5,14),(x-5,y+25,10)]:
        draw.ellipse([cx-s,cy-s,cx+s,cy+s], fill=(230,230,190,200))

def draw_star(draw, x, y, size):
    draw.ellipse([x-size, y-size, x+size, y+size], fill=(255,255,255,255))

def draw_pumpkin(draw, x, y, scale=1.0):
    w = int(60*scale)
    h = int(48*scale)
    for dx in [-w*0.22, 0, w*0.22]:
        draw.ellipse([x+dx - w//2, y - h//2, x+dx + w//2, y + h//2], fill=(255,120,20,255))
    draw.rectangle([x-6*scale, y-h//2-12*scale, x+6*scale, y-h//2+4*scale], fill=(60,40,20,255))
    draw.polygon([(x-18*scale,y-4*scale),(x-10*scale,y-8*scale),(x-6*scale,y-4*scale),(x-14*scale,y+6*scale)], fill=(10,10,10,255))
    draw.polygon([(x+18*scale,y-4*scale),(x+10*scale,y-8*scale),(x+6*scale,y-4*scale),(x+14*scale,y+6*scale)], fill=(10,10,10,255))
    mouth = [(x-20*scale,y+14*scale),(x+20*scale,y+14*scale),(x+14*scale,y+22*scale),(x+6*scale,y+16*scale),
             (x-6*scale,y+20*scale),(x-14*scale,y+16*scale)]
    draw.polygon(mouth, fill=(10,10,10,255))

def draw_bat(draw, x, y, scale=1.0, wing_flip=False):
    s = 18*scale
    draw.ellipse([x-6*scale, y-6*scale, x+6*scale, y+6*scale], fill=(10,10,10,255))
    draw.ellipse([x-10*scale, y-12*scale, x-2*scale, y-4*scale], fill=(10,10,10,255))
    sign = -1 if wing_flip else 1
    left = [(x,y),(x - s*1.6*sign,y-6*scale),(x - s*2.4*sign,y+3*scale),(x - s*1.2*sign,y+8*scale)]
    right = [(x,y),(x + s*1.6*sign,y-6*scale),(x + s*2.4*sign,y+3*scale),(x + s*1.2*sign,y+8*scale)]
    draw.polygon(left, fill=(10,10,10,255))
    draw.polygon(right, fill=(10,10,10,255))

def draw_house(draw, x, y, scale=1.0):
    w = int(160*scale); h = int(160*scale)
    draw.rectangle([x-w//2,y-h//2,x+w//2,y+h//2], fill=(25,15,30,255))
    draw.polygon([(x-w//2-10,y-h//2+10),(x+w//2+10,y-h//2+10),(x,y-h//2-60)], fill=(60,20,20,255))
    for dx in [-w//4, w//8, w//3]:
        draw.rectangle([x+dx-14,y-h//4-18,x+dx+14,y-h//4+18], fill=(240,200,60,200))
    draw.rectangle([x-22,y+h//4-40,x+22,y+h//2], fill=(15,10,10,255))

def draw_ghost(draw, x, y, scale=1.0):
    w = 48*scale; h = 64*scale
    draw.ellipse([x-w/2,y-h/2,x+w/2,y+h/2], fill=(250,250,255,230))
    bottom = [(x - w/2 + i*(w/5), y + h/2 - (6 - (i%3))*scale) for i in range(6)]
    bottom += [(x+w/2,y+h/2),(x-w/2,y+h/2)]
    draw.polygon(bottom, fill=(250,250,255,230))
    draw.ellipse([x-12*scale,y-6*scale,x-6*scale,y+6*scale], fill=(12,12,20,255))
    draw.ellipse([x+6*scale,y-6*scale,x+12*scale,y+6*scale], fill=(12,12,20,255))

def draw_tombstone(draw, x, y, scale=1.0):
    w = 48*scale; h = 64*scale
    draw.rectangle([x-w/2,y-h/2+10*scale,x+w/2,y+h/2], fill=(90,90,100,255))
    draw.ellipse([x-w/2,y-h/2-6*scale,x+w/2,y-h/2+20*scale], fill=(90,90,100,255))
    cx, cy = x, y-6*scale
    draw.rectangle([cx-3*scale,cy-14*scale,cx+3*scale,cy+12*scale], fill=(60,60,70,255))
    draw.rectangle([cx-10*scale,cy-2*scale,cx+10*scale,cy+6*scale], fill=(60,60,70,255))

def draw_tree(draw, x, y, size=1.0):
    trunk_w = int(18*size); trunk_h = int(80*size)
    draw.rectangle([x-trunk_w//2,y-trunk_h,x+trunk_w//2,y], fill=(30,18,12,255))
    for i in range(8):
        angle = -math.pi/2 + (i-3)*0.28
        length = 40*size + i*6
        bx = x + math.cos(angle)*length
        by = y - trunk_h + math.sin(angle)*length + 10*size
        draw.line([x,y-trunk_h//2,bx,by], fill=(30,18,12,255), width=max(1,int(6*size - i*0.5)))

def draw_grass(draw, width, height, layers=10):
    base_colors = [
        (20, 70, 30),   # deep mossy green
        (30, 90, 40),   # forest green
        (25, 60, 50),   # eerie teal-ish green
        (35, 50, 70),   # spooky blue-purple tone
    ]
    
    for layer in range(layers):
        density = 120 + layer * 50
        y_start = height - 60 - layer * 10
        y_end = height - layer * 5
        
        for _ in range(density):
            x = random.randint(0, width)
            y = random.randint(y_start, y_end)
            length = random.randint(8, 18)
            sway = random.randint(-3, 3)
            color = random.choice(base_colors)
            
            draw.line([(x, y), (x + sway, y - length)], fill=color, width=1)
            
            if random.random() < 0.2:
                highlight = (
                    min(color[0] + 15, 255),
                    min(color[1] + 15, 255),
                    min(color[2] + 15, 255)
                )
                draw.line([(x + sway, y - length), (x + sway, y - length + 1)], fill=highlight, width=1)

# ------------------- SCENE -------------------
def draw_scene():
    draw_gradient_sky(img)
    draw_moon(draw, 700, 120, 60)

    for _ in range(50):
        draw_star(draw, random.randint(10, W-10), random.randint(10, 220), random.uniform(1, 3.5))

    draw_house(draw, 300, 350, 1.0)
    draw.rectangle([0, H-120, W, H], fill=(12,6,12,255))

    for i in range(5):
        draw.ellipse([-200 + i*220, H-260, 400 + i*220, H-40], fill=(18,8,18,255))

    draw_grass(draw, W, H, layers=10)

    for i, pos in enumerate([(120 + i*120, H-80) for i in range(5)]):
        draw_pumpkin(draw, pos[0], pos[1], scale=0.8 + (i%3)*0.15)

    for i in range(7):
        draw_bat(draw, 60 + i*110, 60 + (i%3)*40 + (i*7 % 30), scale=0.9 - (i%3)*0.12, wing_flip=(i%2==0))

    for gx, gy in [(random.randint(400, 850), random.randint(150, 300)) for _ in range(4)]:
        draw_ghost(draw, gx, gy, scale=0.7 + random.uniform(-0.1, 0.2))

    for _ in range(random.randint(1, 3)):
        draw_tombstone(draw, random.randint(100, W-100), H-120, scale=0.8 + random.uniform(-0.1, 0.2))

    draw_tree(draw, 100, H-130, 1.2)
    draw_tree(draw, 720, H-130, 1.5)

    text = "Happy Halloween!"
    FONT_SIZE = 72
    try:
        font = ImageFont.truetype("/Library/Fonts/Arial.ttf", FONT_SIZE)
    except:
        font = ImageFont.load_default()

    bbox = font.getbbox(text)
    text_w = bbox[2] - bbox[0]
    draw.text(((W - text_w) // 2, 24), text, fill=(255,200,70,255), font=font)

# ------------------- MAIN -------------------
if __name__ == "__main__":
    draw_scene()
    img.show() 
