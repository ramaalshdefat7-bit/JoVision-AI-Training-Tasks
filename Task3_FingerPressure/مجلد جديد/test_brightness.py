
import os
from PIL import Image

# Finger sensor regions
finger_regions = {
    "Finger_1": (0, 0, 112, 24),
    "Finger_2": (0, 48, 112, 72),
    "Finger_3": (0, 80, 112, 112),
    "Finger_4": (0, 120, 112, 144),
    "Finger_5": (200, 144, 240, 256)
}

# Test several brightness thresholds
pixel_thresholds = [40, 60, 80]

print("Pixel Brightness Analysis")
print("-" * 60)

for filename in sorted(os.listdir("task3")):

    if not filename.lower().endswith(".jpg"):
        continue

    img = Image.open(os.path.join("task3", filename)).convert("RGB")

    width, height = img.size

    # Extract the right half
    right_half = img.crop((width // 2, 0, width, height - 8))

    # Detect the bottom strip color
    strip = img.crop((width // 2, height - 5, width, height))
    pixels = list(strip.getdata())

    red_avg = sum(p[0] for p in pixels) / len(pixels)
    green_avg = sum(p[1] for p in pixels) / len(pixels)

    label = "GREEN" if green_avg > red_avg else "RED"

    print("\n", filename, "-", label)

    for finger, (x1, y1, x2, y2) in finger_regions.items():

        region = right_half.crop((x1, y1, x2, y2))

        green_channel = region.getchannel("G")
        histogram = green_channel.histogram()

        total_pixels = sum(histogram)

        results = []

        for threshold in pixel_thresholds:

            bright_pixels = sum(histogram[threshold:])
            percentage = (bright_pixels / total_pixels) * 100

            results.append(round(percentage, 2))

        print(finger, ":", results)

# Compare brightness percentages between RED and GREEN images

print("\n\nBrightness Comparison")
print("=" * 60)

pixel_threshold = 50

red_data = {finger: [] for finger in finger_regions}
green_data = {finger: [] for finger in finger_regions}

for filename in sorted(os.listdir("task3")):

    if not filename.lower().endswith(".jpg"):
        continue

    img = Image.open(os.path.join("task3", filename)).convert("RGB")

    width, height = img.size

    right_half = img.crop((width // 2, 0, width, height - 8))

    strip = img.crop((width // 2, height - 5, width, height))
    pixels = list(strip.getdata())

    red_avg = sum(p[0] for p in pixels) / len(pixels)
    green_avg = sum(p[1] for p in pixels) / len(pixels)

    label = "GREEN" if green_avg > red_avg else "RED"

    for finger, coordinates in finger_regions.items():

        region = right_half.crop(coordinates)

        histogram = region.getchannel("G").histogram()

        total_pixels = sum(histogram)
        bright_pixels = sum(histogram[pixel_threshold:])

        percentage = (bright_pixels / total_pixels) * 100

        if label == "RED":
            red_data[finger].append(percentage)
        else:
            green_data[finger].append(percentage)

print("\nPixel threshold:", pixel_threshold)

for finger in finger_regions:

    red_avg = sum(red_data[finger]) / len(red_data[finger])
    green_avg = sum(green_data[finger]) / len(green_data[finger])

    print(f"\n{finger}")
    print("RED average:", round(red_avg, 2), "%")
    print("GREEN average:", round(green_avg, 2), "%")
    print("Difference:", round(green_avg - red_avg, 2), "%")