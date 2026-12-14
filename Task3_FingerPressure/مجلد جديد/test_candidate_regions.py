
from PIL import Image
import os
import statistics

folder = "task3"

regions = {
    "Region_1": (0, 0, 128, 24),
    "Region_2": (0, 48, 128, 72),
    "Region_3": (0, 80, 128, 104),
    "Region_4": (0, 112, 128, 144),
    "Region_5": (200, 184, 232, 248)
}

records = []

for filename in sorted(os.listdir(folder)):

    if not filename.lower().endswith(".jpg"):
        continue

    img = Image.open(
        os.path.join(folder, filename)
    ).convert("RGB")

    width, height = img.size

    strip = img.crop(
        (width // 2, height - 5, width, height)
    )

    pixels = list(strip.get_flattened_data())

    red_avg = sum(p[0] for p in pixels) / len(pixels)
    green_avg = sum(p[1] for p in pixels) / len(pixels)

    label = "GREEN" if green_avg > red_avg else "RED"

    pressure = img.crop(
        (width // 2, 0, width, height - 8)
    )

    green_channel = pressure.getchannel("G")

    values = {}

    for name, coordinates in regions.items():

        region = green_channel.crop(coordinates)

        values_list = list(region.get_flattened_data())

        values[name] = sum(values_list) / len(values_list)

    records.append((filename, label, values))


# Calculate preliminary thresholds using RED images
thresholds = {}

print("\nRegion Thresholds")
print("-" * 45)

for name in regions:

    red_values = [
        values[name]
        for _, label, values in records
        if label == "RED"
    ]

    threshold = (
        statistics.mean(red_values)
        + 2 * statistics.pstdev(red_values)
    )

    thresholds[name] = threshold

    print(name, ":", round(threshold, 2))


# Compare predictions with the global indicator
print("\nClassification Results")
print("-" * 60)

for filename, label, values in records:

    result = {
        name: int(values[name] > thresholds[name])
        for name in regions
    }

    print(
        filename,
        "| Indicator:", label,
        "| Regions:", list(result.values())
    )

    print(
        "  Predicted any pressure:",
        int(any(result.values()))
    )
