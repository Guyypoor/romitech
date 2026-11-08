"""יוצר img/feed/<n>.jpg – תמונה מרופדת בלבן 320x320 לכל תמונת מוצר שהצלע הקצרה שלה מתחת ל-250 פיקסל (דרישת גוגל שופינג).
מריצים מקומית אחרי הוספת תמונות: python3 tools/make_feed_images.py"""
import glob, os
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(os.path.join(ROOT, 'img', 'feed'), exist_ok=True)
n = 0
for f in glob.glob(os.path.join(ROOT, 'img', '*.webp')):
    im = Image.open(f)
    if min(im.size) >= 250:
        continue
    im = im.convert('RGBA')
    sc = 300 / max(im.size)
    im = im.resize((max(1, round(im.width * sc)), max(1, round(im.height * sc))), Image.LANCZOS)
    c = Image.new('RGB', (320, 320), 'white')
    c.paste(im, ((320 - im.width) // 2, (320 - im.height) // 2), im)
    c.save(os.path.join(ROOT, 'img', 'feed', os.path.basename(f)[:-5] + '.jpg'), quality=80)
    n += 1
print('feed images:', n)
