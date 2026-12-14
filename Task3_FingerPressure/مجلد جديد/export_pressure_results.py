
from PIL import Image
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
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

# Read and analyze all images
for filename in sorted(os.listdir(folder)):

    if not filename.lower().endswith(".jpg"):
        continue

    img = Image.open(
        os.path.join(folder, filename)
    ).convert("RGB")

    width, height = img.size

    # Detect global pressure indicator
    strip = img.crop(
        (width // 2, height - 5, width, height)
    )

    pixels = list(strip.get_flattened_data())

    red_avg = sum(p[0] for p in pixels) / len(pixels)
    green_avg = sum(p[1] for p in pixels) / len(pixels)

    label = "GREEN" if green_avg > red_avg else "RED"

    # Extract pressure sensor data
    pressure = img.crop(
        (width // 2, 0, width, height - 8)
    )

    green_channel = pressure.getchannel("G")

    values = {}

    for name, coordinates in regions.items():

        region = green_channel.crop(coordinates)

        pixels = list(region.get_flattened_data())

        values[name] = sum(pixels) / len(pixels)

    records.append({
        "filename": filename,
        "indicator": label,
        "values": values
    })


# Calculate thresholds from RED images
thresholds = {}

for name in regions:

    red_values = [
        record["values"][name]
        for record in records
        if record["indicator"] == "RED"
    ]

    thresholds[name] = (
        statistics.mean(red_values)
        + 2 * statistics.pstdev(red_values)
    )


# Create Excel workbook
wb = Workbook()

ws = wb.active
ws.title = "Results"

headers = [
    "Image",
    "Global Indicator"
]

for name in regions:
    headers.extend([
        name + "_Average",
        name + "_Pressure"
    ])

headers.append("Predicted Any Pressure")

ws.append(headers)


# Add image results
for record in records:

    row = [
        record["filename"],
        record["indicator"]
    ]

    predictions = []

    for name in regions:

        average = record["values"][name]

        prediction = int(
            average > thresholds[name]
        )

        predictions.append(prediction)

        row.extend([
            round(average, 2),
            prediction
        ])

    row.append(int(any(predictions)))

    ws.append(row)


# Create thresholds sheet
ts = wb.create_sheet("Thresholds")

ts.append([
    "Region",
    "Threshold",
    "RED Mean",
    "GREEN Mean",
    "Mean Difference"
])

for name in regions:

    red_values = [
        r["values"][name]
        for r in records
        if r["indicator"] == "RED"
    ]

    green_values = [
        r["values"][name]
        for r in records
        if r["indicator"] == "GREEN"
    ]

    red_mean = statistics.mean(red_values)
    green_mean = statistics.mean(green_values)

    ts.append([
        name,
        round(thresholds[name], 2),
        round(red_mean, 2),
        round(green_mean, 2),
        round(green_mean - red_mean, 2)
    ])


# Format worksheets
for sheet in [ws, ts]:

    sheet.freeze_panes = "A2"
    sheet.auto_filter.ref = sheet.dimensions

    for cell in sheet[1]:

        cell.font = Font(
            bold=True,
            color="FFFFFF"
        )

        cell.fill = PatternFill(
            "solid",
            fgColor="1F4E78"
        )

        cell.alignment = Alignment(
            horizontal="center"
        )

    for column in sheet.columns:

        max_length = max(
            len(str(cell.value or ""))
            for cell in column
        )

        column_letter = get_column_letter(
            column[0].column
        )

        sheet.column_dimensions[
            column_letter
        ].width = min(max_length + 3, 25)


# Save Excel file
output_file = "Finger_Pressure_Results.xlsx"

wb.save(output_file)

print("Excel file created successfully!")
print("File:", output_file)
print("Images processed:", len(records))
print("\nCalculated thresholds:")

for name, value in thresholds.items():
    print(name, ":", round(value, 2))
