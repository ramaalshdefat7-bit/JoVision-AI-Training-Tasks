
from PIL import Image, ImageDraw

img = Image.open(
    "pressure_difference_map.png"
).convert("RGB")

draw = ImageDraw.Draw(img)

regions = {
    "Region_1": (0, 0, 128, 24),
    "Region_2": (0, 48, 128, 72),
    "Region_3": (0, 80, 128, 104),
    "Region_4": (0, 112, 128, 144),
    "Region_5": (200, 184, 232, 248)
}

for name, (x1, y1, x2, y2) in regions.items():

    draw.rectangle(
        (x1, y1, x2, y2),
        outline="red",
        width=2
    )

    draw.text(
        (x1 + 3, y1 + 3),
        name,
        fill="yellow"
    )

img.save("candidate_regions.png")

print("Candidate regions image saved!")
