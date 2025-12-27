from PIL import Image

# Create 3 colored frames (red, green, blue)
frames = []
colors = [(255, 0, 0), (0, 255, 0), (0, 0, 255)]

for color in colors:
    img = Image.new('RGB', (200, 200), color)
    frames.append(img)

# Save as GIF
frames[0].save(
    "custome.gif",
    format="GIF",
    append_images=frames[1:],
    save_all=True,
    duration=500,
    loop=0
)

print("custome.gif created successfully!")
