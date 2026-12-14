import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"D:\Tesseract-OCR\tesseract.exe"

print("Tesseract is connected successfully!")
print("Tesseract Version:", pytesseract.get_tesseract_version())