from embed import embed_watermark
from extract import extract_watermark

original_image = "lion.jpg"
watermark_image = "logo.png"
watermarked_output = "watermarked.jpg"
extracted_output = "extracted.png"

embed_watermark(original_image, watermark_image, watermarked_output)
extract_watermark(original_image, watermarked_output, extracted_output)