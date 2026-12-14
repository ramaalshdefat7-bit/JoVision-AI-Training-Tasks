from PIL import Image
import os
import statistics
# Open a sample image
img = Image.open("task3/000091.jpg")

# Get image dimensions
width, height = img.size

print("Image size:", width, "x", height)

# Extract the right half of the image
right_half = img.crop((width // 2, 0, width, height))

# Save the extracted pressure image
right_half.save("pressure_sample.png")

print("Right half extracted successfully!")

# Analyze all pressure images
brightness_values = []

for filename in sorted(os.listdir("task3")):

    if filename.lower().endswith(".jpg"):

        img = Image.open(os.path.join("task3", filename))

        width, height = img.size

        right_half = img.crop(
            (width // 2, 0, width, height)
        )

        pressure_map = right_half.crop(
            (0, 0, right_half.width, right_half.height - 8)
        )

        gray_map = pressure_map.convert("L")

        histogram = gray_map.histogram()

        total_pixels = sum(histogram)

        average = sum(
            value * count
            for value, count in enumerate(histogram)
        ) / total_pixels

        brightness_values.append(average)

        print(filename, "Average:", round(average, 2))

print("\nDataset brightness summary:")
print("Number of images:", len(brightness_values))
print("Minimum average:", round(min(brightness_values), 2))
print("Maximum average:", round(max(brightness_values), 2))
print("Overall average:", round(
    sum(brightness_values) / len(brightness_values), 2
))

# Analyze RGB color channels
red_values = []
green_values = []
blue_values = []

for filename in sorted(os.listdir("task3")):

    if filename.lower().endswith(".jpg"):

        img = Image.open(os.path.join("task3", filename)).convert("RGB")

        width, height = img.size

        pressure_map = img.crop(
            (width // 2, 0, width, height - 8)
        )

        red, green, blue = pressure_map.split()

        for channel, values in zip(
            [red, green, blue],
            [red_values, green_values, blue_values]
        ):
            histogram = channel.histogram()
            total = sum(histogram)

            average = sum(
                value * count
                for value, count in enumerate(histogram)
            ) / total

            values.append(average)

print("\nRGB Channel Analysis:")
print("Red average:", round(sum(red_values) / len(red_values), 2))
print("Green average:", round(sum(green_values) / len(green_values), 2))
print("Blue average:", round(sum(blue_values) / len(blue_values), 2))

from PIL import ImageChops, ImageOps

# Create a map showing the maximum sensor activity
activity_map = None

for filename in sorted(os.listdir("task3")):

    if filename.lower().endswith(".jpg"):

        img = Image.open(
            os.path.join("task3", filename)
        ).convert("RGB")

        width, height = img.size

        pressure_map = img.crop(
            (width // 2, 0, width, height - 8)
        )

        green_channel = pressure_map.getchannel("G")

        if activity_map is None:
            activity_map = green_channel
        else:
            activity_map = ImageChops.lighter(
                activity_map,
                green_channel
            )

# Improve visibility
activity_map = ImageOps.autocontrast(activity_map)

activity_map.save("sensor_activity_map.png")

print("Sensor activity map saved successfully!")

# Test the five candidate finger sensor regions
finger_regions = {
    "Finger_1": (0, 0, 112, 24),
    "Finger_2": (0, 48, 112, 72),
    "Finger_3": (0, 80, 112, 112),
    "Finger_4": (0, 120, 112, 144),
    "Finger_5": (200, 144, 240, 256)
}
def calculate_average(channel):
    histogram = channel.histogram()
    total = sum(histogram)

    return sum(
        value * count
        for value, count in enumerate(histogram)
    ) / total


print("\nFinger Sensor Analysis:")

for filename in sorted(os.listdir("task3")):

    if filename.lower().endswith(".jpg"):

        img = Image.open(
            os.path.join("task3", filename)
        ).convert("RGB")

        width, height = img.size

        pressure_map = img.crop(
            (width // 2, 0, width, height - 8)
        )

        green_channel = pressure_map.getchannel("G")

        print("\n", filename)

        for finger, (x1, y1, x2, y2) in finger_regions.items():

            region = green_channel.crop(
                (x1, y1, x2, y2)
            )

            average = calculate_average(region)

            
print(finger, ":", round(average, 2))
# Calculate preliminary thresholds from no-pressure images

records = []

for filename in sorted(os.listdir("task3")):

    if not filename.lower().endswith(".jpg"):
        continue

    img = Image.open(
        os.path.join("task3", filename)
    ).convert("RGB")

    width, height = img.size

    # Detect the bottom line color
    bottom_line = img.crop(
        (width // 2, height - 7, width, height)
    )

    red_avg = calculate_average(bottom_line.getchannel("R"))
    green_avg = calculate_average(bottom_line.getchannel("G"))

    label = "green" if green_avg > red_avg else "red"

    # Extract pressure sensor data
    pressure_map = img.crop(
        (width // 2, 0, width, height - 8)
    )

    green_channel = pressure_map.getchannel("G")

    values = {}

    for finger, (x1, y1, x2, y2) in finger_regions.items():

        region = green_channel.crop((x1, y1, x2, y2))

        values[finger] = calculate_average(region)

    records.append((filename, label, values))


# Calculate a threshold for each candidate region
thresholds = {}

print("\nPreliminary Finger Thresholds:")

for finger in finger_regions:

    no_pressure_values = [
        record[2][finger]
        for record in records
        if record[1] == "red"
    ]

    threshold = (
        statistics.mean(no_pressure_values)
        + 2 * statistics.pstdev(no_pressure_values)
    )

    thresholds[finger] = threshold

    print(finger, "Threshold:", round(threshold, 2))


# Test independent finger classification
print("\nPreliminary Classification:")

for filename, label, values in records:

    result = [
        1 if values[finger] > thresholds[finger] else 0
        for finger in finger_regions
    ]

    print(filename, result)