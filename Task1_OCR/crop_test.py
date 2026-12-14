from PIL import Image

# Open the original image
img = Image.open("Test2.png")

# Crop the upper questions region
top = img.crop((0, 0, 660, 215))

# Crop the lower paragraphs region
bottom = img.crop((0, 205, 660, 464))

# Save both regions
top.save(r"D:\JoVisionAITasks\Task1_OCR\top_region_new.png")
bottom.save("bottom_region.png")

print("Both regions saved successfully!")