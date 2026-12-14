
from PIL import Image, ImageOps
import os

folder = "task3"

green_sum = [0] * (256 * 256)
red_sum = [0] * (256 * 256)

green_count = 0
red_count = 0

for filename in sorted(os.listdir(folder)):

    if not filename.lower().endswith(".jpg"):
        continue

    img = Image.open(
        os.path.join(folder, filename)
    ).convert("RGB")

    width, height = img.size

    # Detect the indicator color
    strip = img.crop(
        (width // 2, height - 5, width, height)
    )

    pixels = list(strip.get_flattened_data())

    red_avg = sum(p[0] for p in pixels) / len(pixels)
    green_avg = sum(p[1] for p in pixels) / len(pixels)

    label = "GREEN" if green_avg > red_avg else "RED"

    # Extract the pressure sensor area
    pressure = img.crop(
        (width // 2, 0, width, height - 8)
    )

    channel = pressure.getchannel("G")
    values = channel.get_flattened_data()

    if label == "GREEN":
        green_count += 1
        for i, value in enumerate(values):
            green_sum[i] += value

    else:
        red_count += 1
        for i, value in enumerate(values):
            red_sum[i] += value

# Calculate average difference per pixel
difference = []

for i in range(256 * 256):

    green_average = green_sum[i] / green_count
    red_average = red_sum[i] / red_count

    difference.append(
        max(0, green_average - red_average)
    )

# Create and enhance the difference map
result = Image.new("L", (256, 256))
result.putdata([int(value) for value in difference])

result = ImageOps.autocontrast(result)
result.save("pressure_difference_map.png")

print("Pressure difference map saved!")
print("GREEN images:", green_count)
print("RED images:", red_count)
