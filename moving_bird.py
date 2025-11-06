# TODO:  Put other imports here
from PIL import Image, ImageDraw
import numpy as np
import random

# Function to set background color to transparent
def set_background_color(color, img):
    npimg = np.asarray(img)
    npimg2 = npimg.copy()
    imgflat = np.sum(npimg, axis=2)
    npimg2[imgflat == 0, :] = np.array([(*color, 255)])
    return Image.fromarray(npimg2)


# Function to generate star positions
def generate_star_list(nstars, scene_width, scene_height, grass_height):
    star_list = []
    for i in range(nstars):
        x = random.randint(0, scene_width)
        y = random.randint(0, scene_height - grass_height)
        star_list.append((x, y))
    return star_list


# Scene setup
width, height, bgcolor = 350, 300, (3, 20, 41)
img = Image.new('RGBA', (width, height), bgcolor)
draw = ImageDraw.Draw(img)

# Draw stars
grass_height = height - 230  # since grass starts at y=230
stars = generate_star_list(80, width, height, grass_height)
for (x, y) in stars:
    draw.ellipse((x - 1, y - 1, x + 1, y + 1), fill=(245, 244, 229))

# Draw moon
draw.ellipse((275 - 30, 75 - 30, 275 + 30, 75 + 30), fill=(247, 234, 206))

# Draw grass
grass_top = 230
draw.rectangle([(0, grass_top), (width, height)], fill="green")

# Add grass texture
line_color = (16, 94, 12)
for y in range(grass_top, height, 5):
    x_start = 0 if ((y - grass_top) // 5) % 2 == 0 else 1
    for x in range(x_start, width, 2):
        draw.line([(x, y), (x, y + 5)], fill=line_color)

# Draw house
w, h = 100, 60
cx, cy = 100, 200
upper_left = (cx - w / 2, cy - h / 2)
bottom_right = (cx + w / 2, cy + h / 2)
draw.rectangle([upper_left, bottom_right], fill="firebrick")

# Draw roof
roof_points = [(50, 170), (150, 170), (100, 140)]
draw.polygon(roof_points, fill="blue")

# Draw door
door_w, door_h = 20, 40
door_cx, door_cy = 100, 210
door_upper_left = (door_cx - door_w / 2, door_cy - door_h / 2)
door_bottom_right = (door_cx + door_w / 2, door_cy + door_h / 2)
draw.rectangle([door_upper_left, door_bottom_right], fill="blue")


 # TODO: Put code to create gif here
bird_img = Image.open("bird.png").convert("RGBA")

# Resize bird image
resized_bird_img = bird_img.resize((50, 50))

# Match background color
bird_img = set_background_color(bgcolor, resized_bird_img)

# Create frames list
frames = []

# Bird starting position
x, y = 0, 120

# Generate 350 frames
for frame_num in range(350):
    temp_img = img.copy()
    temp_img.paste(bird_img, (x, y), bird_img)
    frames.append(temp_img)

    # Bird motion: up when near edges, down otherwise
    if x < 100 or x > 240:
        x += 1
        y -= 1
    else:
        x += 1
        y += 1


# ------------------------------------------------------------
# DO NOT MODIFY THIS BLOCK
# ------------------------------------------------------------
if __name__ == "__main__":
    frames[0].save('house-scene.gif',
                   save_all=True,
                   append_images=frames[1:],
                   disposal=2,
                   fps=20,
                   loop=0)