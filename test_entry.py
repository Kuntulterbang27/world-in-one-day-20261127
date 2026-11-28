from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent
image = ROOT / 'news.png'
assert image.exists(), 'news.png must be rendered before validation'
with Image.open(image) as im:
    assert im.format == 'PNG'
    assert im.size == (1024, 1024)
    im.verify()
assert image.stat().st_size <= 1048576
print('image gate ok', image.stat().st_size)
