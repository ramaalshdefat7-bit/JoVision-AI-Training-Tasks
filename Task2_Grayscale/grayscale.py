
from PIL import Image

def color_to_black(img):

    # Get image dimensions
    width, height = img.size

    # Create a new RGB image
    gray_img = Image.new("RGB", (width, height))

    # Loop through every pixel
    for x in range(width):
        for y in range(height):

            # Get RGB values
            r, g, b = img.getpixel((x, y))

            # Calculate grayscale value manually
            gray = int(0.299 * r + 0.587 * g + 0.114 * b)

            # Replace original colors with gray
            gray_img.putpixel((x, y), (gray, gray, gray))

    return gray_img


# Open the original image
img = Image.open("test2.png").convert("RGB")
# Convert image to grayscale
gray_image = color_to_black(img)
# Verify grayscale conversion
is_grayscale = True

for x in range(gray_image.width):
    for y in range(gray_image.height):
        r, g, b = gray_image.getpixel((x, y))

        if not (r == g == b):
            is_grayscale = False
            break

    if not is_grayscale:
        break

print("Grayscale verification:", is_grayscale)


# Save the result
gray_image.save("grayscale_result.png")

print("Image converted to grayscale successfully!")
