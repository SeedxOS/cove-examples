# Photos and Pillow: opens the system photo picker with `photos.pick_image()`, adds a warm tint
# and white border using Pillow, saves the result to output/framed_photo.png, and optionally saves
# it back to your Photos library.
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageOps
import photos

here = Path(__file__).parent
output = here / "output" / "framed_photo.png"
output.parent.mkdir(exist_ok=True)

print("Opening the Photos picker (cancel to use a generated sample image)...")
picked = photos.pick_image(timeout=60)

if picked is not None:
    print(f"Picked {picked.filename} ({picked.width} x {picked.height})")
    image = Image.open(picked.path).convert("RGB")
else:
    print("No photo picked — painting a sample sunset instead.")
    image = Image.new("RGB", (720, 480))
    draw = ImageDraw.Draw(image)
    for y in range(480):
        t = y / 479
        color = (int(40 + 205 * t), int(50 + 115 * (1 - abs(t - 0.5))), int(110 + 70 * (1 - t)))
        draw.line([(0, y), (720, y)], fill=color)
    draw.ellipse((290, 140, 430, 280), fill=(255, 224, 130))

image.thumbnail((1200, 1200))
warm = ImageEnhance.Color(image).enhance(0.85)
r, g, b = warm.split()
r = r.point(lambda v: min(255, int(v * 1.08)))
b = b.point(lambda v: int(v * 0.88))
framed = ImageOps.expand(Image.merge("RGB", (r, g, b)), border=32, fill="white")
framed.save(output)
print(f"Saved {output.relative_to(here)} ({framed.width} x {framed.height})")

answer = input("Save this framed photo to your Photos library? [y/N] ").strip().lower()
if answer == "y":
    result = photos.save_image(framed)
    print("Saved to Photos:", result.ok)
