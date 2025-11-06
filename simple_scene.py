from PIL import Image, ImageDraw

# TODO:  replace width, height, and bgcolor with correct values
width, height, bgcolor = 350, 300, "white"
img = Image.new('RGB', (width, height), bgcolor)


# TODO:  create instance of ImageDraw object
draw = ImageDraw.Draw(img)



# TODO:  draw rectangle representing house
w, h = 100, 60
cx, cy = 100, 200
upper_left = (cx - w/2, cy - h/2)
bottom_right = (cx + w/2, cy + h/2)
draw.rectangle([upper_left, bottom_right], fill="firebrick")

roof_points = [(50, 170), (150, 170), (100, 140)]
draw.polygon(roof_points, fill="navy")

# TODO:  draw rectangle representing door
door_w, door_h = 20, 40
door_cx, door_cy = 100, 210
door_upper_left = (door_cx - door_w/2, door_cy - door_h/2)
door_bottom_right = (door_cx + door_w/2, door_cy + door_h/2)
draw.rectangle([door_upper_left, door_bottom_right], fill="navy")



# TODO:  draw circle representing sun
draw.circle((275,75), 30, fill=(242,234,0))

# TODO:  draw rectangle representing grass
draw.rectangle([(0, 230), (width, height)], fill="green")




# Make sure you keep img.show in this main block
if __name__ == "__main__":
    img.show()