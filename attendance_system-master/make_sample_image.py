from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

out_dir = Path('known_faces')
out_dir.mkdir(parents=True, exist_ok=True)
img_path = out_dir / 'sample_student.jpg'

# create simple placeholder image
img = Image.new('RGB', (512, 512), color=(73, 109, 137))
d = ImageDraw.Draw(img)
try:
    font = ImageFont.truetype('arial.ttf', 40)
except Exception:
    font = ImageFont.load_default()
text = 'Sample Student'
try:
    # Pillow 8+ has textbbox
    bbox = d.textbbox((0, 0), text, font=font)
    w = bbox[2] - bbox[0]
    h = bbox[3] - bbox[1]
except Exception:
    try:
        w, h = font.getsize(text)
    except Exception:
        w, h = 200, 40
d.text(((512-w)/2, (512-h)/2), text, fill=(255, 255, 255), font=font)
img.save(img_path)
print(img_path.resolve())
