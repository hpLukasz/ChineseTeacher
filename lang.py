from PIL import Image, ImageDraw, ImageFont
import cv2
import numpy as np

# Chinese text sample
text = "你好，世界！"  # "Hello, World!" in Chinese

# Create a blank white image
img_pil = Image.new("RGB", (400, 100), (255, 255, 255))
draw = ImageDraw.Draw(img_pil)

# Load a font that supports Chinese (update the path if needed)
font_path = "wqy-zenhei.ttc"  # Common on Linux
font = ImageFont.truetype(font_path, 48)

# Draw the Chinese text
draw.text((10, 20), text, font=font, fill=(0, 0, 0))

# Convert to OpenCV format and display
img_cv = np.array(img_pil)
cv2.imshow("Chinese Text", img_cv)
cv2.waitKey(0)
cv2.destroyAllWindows()