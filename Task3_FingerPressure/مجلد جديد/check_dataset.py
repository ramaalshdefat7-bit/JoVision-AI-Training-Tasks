from PIL import Image
import os
from collections import Counter
import openpyxl

files = sorted(
    f for f in os.listdir("task3")
    if f.lower().endswith(".jpg")
)

labels = Counter()

print("Images:", len(files))
print("First image:", files[0] if files else "None")
print("Last image:", files[-1] if files else "None")

if files:
    img = Image.open(os.path.join("task3", files[0]))
    print("Dimensions:", img.size)

for filename in files:
    img = Image.open(
        os.path.join("task3", filename)
    ).convert("RGB")

    width, height = img.size

    strip = img.crop(
        (width // 2, height - 5, width, height)
    )

    pixels = list(strip.getdata())

    red_avg = sum(p[0] for p in pixels) / len(pixels)
    green_avg = sum(p[1] for p in pixels) / len(pixels)

    label = "GREEN" if green_avg > red_avg else "RED"
    labels[label] += 1

print("Indicator labels:", dict(labels))
print("openpyxl:", openpyxl.__version__)