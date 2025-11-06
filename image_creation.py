from PIL import Image, ImageDraw
import random

width, height = 600, 500
img = Image.new("RGB", (width, height), (0, 0, 0))  # black background
draw = ImageDraw.Draw(img)

w, h = 200, 150
cx, cy = 300, 315
upper_left = (cx - w/2, cy - h/2)
bottom_right = (cx + w/2, cy + h/2)
draw.rectangle([upper_left, bottom_right], fill="firebrick")

roof_points = [(150, 170), (250, 170), (100, 140)]
draw.polygon(roof_points, fill="navy")

# TODO:  draw rectangle representing door
door_w, door_h = 50, 80
door_cx, door_cy = 300, 350
door_upper_left = (door_cx - door_w/2, door_cy - door_h/2)
door_bottom_right = (door_cx + door_w/2, door_cy + door_h/2)
draw.rectangle([door_upper_left, door_bottom_right], fill="navy")

# ---------------------------
# Function to draw realistic grass
# ---------------------------
def draw_grass(draw, width, height, layers=6):
    base_colors = [(20, 80, 20), (25, 100, 25), (30, 120, 30)]
    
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
                highlight = (min(color[0]+20, 255), min(color[1]+20, 255), min(color[2]+20, 255))
                draw.line([(x + sway, y - length), (x + sway, y - length + 1)], fill=highlight, width=1)


# ---------------------------
# Create image
# ---------------------------

# Grass
draw_grass(draw, width, height, layers=6)


# Show the image
if __name__ == "__main__":
    img.show()