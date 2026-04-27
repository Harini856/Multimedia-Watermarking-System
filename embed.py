import cv2
import numpy as np

def embed_watermark(original_path, watermark_path, output_path, alpha=50):

    # Read images
    original = cv2.imread(original_path)
    watermark = cv2.imread(watermark_path, 0)  # grayscale logo

    # Split color channels
    b, g, r = cv2.split(original)

    # Convert blue channel to float
    b = np.float32(b)

    # Resize watermark
    watermark = cv2.resize(watermark, (b.shape[1]//4, b.shape[0]//4))

    # Apply DCT
    dct = cv2.dct(b)

    h, w = watermark.shape

    # Embed watermark
    dct[100:100+h, 100:100+w] += alpha * watermark

    # Inverse DCT
    b_watermarked = cv2.idct(dct)

    # Convert back to valid image values
    b_watermarked = np.uint8(np.clip(b_watermarked, 0, 255))

    # Merge channels back (this keeps the image color)
    watermarked = cv2.merge((b_watermarked, g, r))

    # Save result
    cv2.imwrite(output_path, watermarked)

    print("Watermark Embedded Successfully!")