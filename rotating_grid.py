# TODO:  Put imports here
from PIL import Image, ImageDraw

# Step 1: Define the colors
colors = [
    "lime", "orange", "magenta", "yellow", "mediumblue",
    "cyan", "darkgreen", "darkviolet", "dodgerblue", "lightsalmon"
]

# Step 2: Create the initial 10x10 color grid (each row shifted left by 1)
color_grid = []
for row in range(10):
    shifted = colors[row:] + colors[:row]
    color_grid.append(shifted)

# Step 3: Function to draw an image from a given color grid
def draw_grid(grid):
    img = Image.new("RGB", (500, 500), "white")
    draw = ImageDraw.Draw(img)
    square_size = 50
    for r in range(10):
        for c in range(10):
            x0 = c * square_size
            y0 = r * square_size
            x1 = x0 + square_size
            y1 = y0 + square_size
            draw.rectangle([x0, y0, x1, y1], fill=grid[r][c])
    return img

# Step 4: Create the frames for the animation
frames = []
current_grid = color_grid

for i in range(10):
    # Draw and store the current frame
    frames.append(draw_grid(current_grid))
    
    # Shift rows up by 1 (top row goes to bottom)
    current_grid = current_grid[1:] + [current_grid[0]]

# This will save the gif from the frames list
# DO NOT MODIFY!
if __name__ == "__main__":
    frames[0].save('rotating-grid.gif',
                   save_all=True,
                   append_images=frames[1:],
                   disposal=2,
                   duration=200,
                   loop=0)