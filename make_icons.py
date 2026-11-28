import os
import sys
from PIL import Image, ImageDraw

if not os.path.exists('icon.png'):
    print('ERROR: icon.png not found in repository root')
    sys.exit(1)

src = Image.open('icon.png').convert('RGBA')
res = 'android/app/src/main/res'
dens = {'mdpi': (48, 108), 'hdpi': (72, 162), 'xhdpi': (96, 216), 'xxhdpi': (144, 324), 'xxxhdpi': (192, 432)}


def masked(img, shape):
    s = img.size[0]
    m = Image.new('L', (s, s), 0)
    d = ImageDraw.Draw(m)
    if shape == 'circle':
        d.ellipse((0, 0, s - 1, s - 1), fill=255)
    else:
        d.rounded_rectangle((0, 0, s - 1, s - 1), radius=int(s * 0.22), fill=255)
    out = Image.new('RGBA', (s, s), (0, 0, 0, 0))
    out.paste(img, (0, 0), m)
    return out


for name, (leg, fgs) in dens.items():
    folder = res + '/mipmap-' + name
    os.makedirs(folder, exist_ok=True)
    art = src.resize((leg, leg), Image.LANCZOS)
    masked(art, 'round').save(folder + '/ic_launcher.png')
    masked(art, 'circle').save(folder + '/ic_launcher_round.png')
    fg = Image.new('RGBA', (fgs, fgs), (0, 0, 0, 0))
    k = int(fgs * 0.62)
    fg.paste(src.resize((k, k), Image.LANCZOS), ((fgs - k) // 2, (fgs - k) // 2))
    fg.save(folder + '/ic_launcher_foreground.png')

os.makedirs(res + '/mipmap-anydpi-v26', exist_ok=True)
os.makedirs(res + '/values', exist_ok=True)

xml = (
    '<?xml version="1.0" encoding="utf-8"?>\n'
    '<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">\n'
    '    <background android:drawable="@color/dots_icon_bg"/>\n'
    '    <foreground android:drawable="@mipmap/ic_launcher_foreground"/>\n'
    '</adaptive-icon>\n'
)
for n in ('ic_launcher', 'ic_launcher_round'):
    with open(res + '/mipmap-anydpi-v26/' + n + '.xml', 'w') as f:
        f.write(xml)

with open(res + '/values/dots_icon_bg.xml', 'w') as f:
    f.write(
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<resources>\n'
        '    <color name="dots_icon_bg">#030A3A</color>\n'
        '</resources>\n'
    )

print('icons written OK')
