from rapidocr_onnxruntime import RapidOCR

ocr = RapidOCR()

def ocr_from_image(image_path):
    result, _ = ocr(image_path)
    if not result:
        print("No text found in the image.")
        return
    # result items are formatted as: [bounding_box, text, confidence]
    detected_lines = [line[1] for line in result]
    full_text = " ".join(detected_lines)
    print(f"Recognized text:\n{full_text}\n")

if __name__ == "__main__":
    ocr_from_image("photo.jpg")