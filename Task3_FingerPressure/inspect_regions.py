
from PIL import Image

img = Image.open("pressure_difference_map.png").convert("L")

width, height = img.size

print("Image size:", img.size)
print("\nAverage brightness by horizontal band:")

for y in range(0, height, 16):
    values = [
        img.getpixel((x, yy))
        for x in range(width)
        for yy in range(y, min(y + 16, height))
    ]

    average = sum(values) / len(values)

    print(f"Y {y:3}-{min(y+15, height-1):3}: {average:.2f}")

print("\nAverage brightness by vertical band:")

for x in range(0, width, 16):
    values = [
        img.getpixel((xx, y))
        for xx in range(x, min(x + 16, width))
        for y in range(height)
    ]

    average = sum(values) / len(values)

    print(f"X {x:3}-{min(x+15, width-1):3}: {average:.2f}")
