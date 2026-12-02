import math
from PIL import Image

img = Image.open("beluga.png").convert("RGB")

w = 800
DARK = True

new_height = math.floor((img.height * 0.45) / (img.width / w))
img = img.resize((w, new_height), Image.Resampling.LANCZOS)

gray_img = img.convert("L")

ramp = "$@B%8&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/\\|()1{}[]?-_+~<>i!lI;:,\"^`'. "
if DARK:
  ramp = ramp[::-1]

l = len(ramp) - 1
width, height = img.size
lines = []

for y in range(height):
  row = []
  last_rgb = None
  for x in range(width):
    brightness = gray_img.getpixel((x, y))
    char = ramp[math.floor(brightness * l / 255)]

    r, g, b = img.getpixel((x, y))

    row.append(f"\x1b[38;2;{r};{g};{b}m")

    row.append(char)

  row.append("\x1b[0m")
  lines.append("".join(row))

with open("art.txt", "w", encoding="utf-8") as f:
  f.write("\n".join(lines))

print("Saved ANSI art to art.txt!")
