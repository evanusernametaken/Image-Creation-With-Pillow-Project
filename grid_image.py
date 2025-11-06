from PIL import Image, ImageDraw

# Step 1: Define the list of colors
colors = [
    "lime", "orange", "magenta", "yellow", "mediumblue",
    "cyan", "darkgreen", "darkviolet", "dodgerblue", "lightsalmon"
]

# Step 2: Create the 10x10 color grid with shifted rows
color_grid = []
for row in range(10):
    # Shift colors left by 'row' positions (wrap around)
    shifted = colors[row:] + colors[:row]
    color_grid.append(shifted)

# Step 3: Create a 500x500 white image
img = Image.new("RGB", (500, 500), "white")
draw = ImageDraw.Draw(img)

# Step 4: Draw 10x10 colored squares
square_size = 50  # 500 / 10 = 50 pixels per square
for r in range(10):
    for c in range(10):
        x0 = c * square_size
        y0 = r * square_size
        x1 = x0 + square_size
        y1 = y0 + square_size
        draw.rectangle([x0, y0, x1, y1], fill=color_grid[r][c])

# Display the result
if __name__ == "__main__":
    img.show()