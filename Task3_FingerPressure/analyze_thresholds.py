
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

data = {
    name: {"RED": [], "GREEN": []}
    for name in regions
}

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

    channel = pressure.getchannel("G")

    for name, coordinates in regions.items():

        region = channel.crop(coordinates)

        values = list(region.get_flattened_data())

        average = sum(values) / len(values)

        data[name][label].append(average)


print("REGION STATISTICS")
print("=" * 60)

for name in regions:

    red = data[name]["RED"]
    green = data[name]["GREEN"]

    print("\n", name)

    for label, values in [
        ("RED", red),
        ("GREEN", green)
    ]:

        print(
            label,
            "| Count:", len(values),
            "| Min:", round(min(values), 2),
            "| Max:", round(max(values), 2),
            "| Mean:", round(statistics.mean(values), 2)
        )

    print(
        "Mean Difference:",
        round(
            statistics.mean(green) -
            statistics.mean(red), 2
        )
    )
