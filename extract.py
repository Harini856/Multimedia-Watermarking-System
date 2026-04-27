import cv2
import numpy as np

def extract_watermark(original_path, watermarked_path, output_path, alpha=20):

    original = cv2.imread(original_path, 0)
    watermarked = cv2.imread(watermarked_path, 0)

    original = np.float32(original)
    watermarked = np.float32(watermarked)

    dct_original = cv2.dct(original)
    dct_watermarked = cv2.dct(watermarked)

    # Extract same region
    diff = (dct_watermarked - dct_original) / alpha

    extracted = diff[100:100+200, 100:100+200]

    extracted = np.abs(extracted)
    extracted = cv2.normalize(extracted, None, 0, 255, cv2.NORM_MINMAX)
    extracted = np.uint8(extracted)

    cv2.imwrite(output_path, extracted)
    print("Watermark Extracted Successfully!")