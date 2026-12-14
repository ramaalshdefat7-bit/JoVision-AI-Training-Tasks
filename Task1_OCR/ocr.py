import pytesseract
from PIL import Image

# Connect Python with Tesseract OCR
pytesseract.pytesseract.tesseract_cmd = r"D:\Tesseract-OCR\tesseract.exe"

# Ask the user to enter the image path
image_path = input("Enter image path: ").strip()
try:
    # Open the image
    img = Image.open(image_path)

    # Convert image to grayscale
    img = img.convert("L")

    
    # Save the processed image
    img.save("processed_image.png")

    # Extract text using OCR
    extracted_text = pytesseract.image_to_string(
        img,
        lang="eng",
        config="--psm 3"
    )

    # Display extracted text
    print("\nExtracted Text:")
    print("--------------------")
    print(extracted_text)

    print("\nProcessed image saved successfully!")

except FileNotFoundError:
    print("Error: Image file not found!")

except Exception as e:
    print("Error:", e)