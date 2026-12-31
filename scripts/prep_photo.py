
from pathlib import Path
from rembg import remove
from PIL import Image
import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent.parent

INPUT = ROOT / "data/source-photo.png"
OUTPUT = ROOT / "data/source-prepped.png"

# 1. Load original photo
image = Image.open(INPUT).convert("RGB")

# 2. Crop to head and shoulders
w, h = image.size

image = image.crop((
    int(w * 0.27),
    int(h * 0.21),
    int(w * 0.69),
    int(h * 0.65)
))

# 3. Remove background
image = remove(image).convert("RGBA")

# 4. Convert to grayscale
arr = np.array(image)

gray = cv2.cvtColor(arr[:, :, :3], cv2.COLOR_RGB2GRAY)

# 5. Improve contrast using CLAHE
clahe = cv2.createCLAHE(
    clipLimit=2.5,
    tileGridSize=(8, 8)
)

enhanced = clahe.apply(gray)

# 6. Composite onto white background
alpha = arr[:, :, 3] / 255.0

result = (
    enhanced * alpha + 255 * (1 - alpha)
).astype(np.uint8)

# 7. Save processed image
Image.fromarray(result).save(OUTPUT)

print("Photo prepared successfully!")
print(f"Saved: {OUTPUT}")
