# Pillow: makes a picture from nothing. Paints a sunset sky, a sun, hills and a line of text,
# then makes a small black-and-white copy with a filter. image.show() opens the picture in a new
# tab; both are saved as PNGs in the output folder. Pillow comes with Cove Python.
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

here = Path(__file__).parent
width, height = 900, 560
postcard = Image.new("RGB", (width, height))
draw = ImageDraw.Draw(postcard)

# The sky: one line per row, from deep blue at the top to orange at the horizon.
top, horizon = (24, 32, 92), (250, 150, 80)
for y in range(height):
    mix = min(y / (height * 0.7), 1)
    draw.line([(0, y), (width, y)], fill=tuple(round(a + (b - a) * mix) for a, b in zip(top, horizon)))

# The sun with a soft glow: a blurred circle under a sharp one.
glow = Image.new("L", (width, height))
ImageDraw.Draw(glow).ellipse((330, 200, 570, 440), fill=200)
postcard.paste((255, 214, 120), mask=glow.filter(ImageFilter.GaussianBlur(40)))
draw.ellipse((380, 250, 520, 390), fill=(255, 226, 140))

# Three rows of hills, darker in front.
for row, (color, base) in enumerate([((70, 60, 90), 390), ((48, 40, 70), 430), ((28, 24, 46), 470)]):
    points = [(0, height)]
    for x in range(0, width + 1, 30):
        wave = ((x * (row + 2)) % 180) - 90
        points.append((x, base - abs(wave) * (0.35 + 0.1 * row)))
    points.append((width, height))
    draw.polygon(points, fill=color)

try:
    font = ImageFont.load_default(size=40)
except TypeError:  # an older Pillow without sizes
    font = ImageFont.load_default()
draw.text((width / 2, 510), "Greetings from Cove", font=font, anchor="mm", fill=(255, 240, 220))

output = here / "output"
output.mkdir(exist_ok=True)
postcard.save(output / "postcard.png")

sketch = ImageOps.grayscale(postcard).filter(ImageFilter.CONTOUR).resize((width // 3, height // 3))
sketch.save(output / "postcard_sketch.png")
print(f"Made a {postcard.width} x {postcard.height} postcard and a {sketch.width} x {sketch.height} sketch in output/")

colors = postcard.resize((1, 1), Image.Resampling.BOX).getpixel((0, 0))
print("Its average color is #%02x%02x%02x" % colors)
postcard.show()
