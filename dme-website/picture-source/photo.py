"""Turn real product photos into website pictures.

  python photo.py still  photo.jpg            wheelchair    -> ../img/wheelchair.webp
  python photo.py spin   video.mp4 or folder/  wheelchair    -> ../img/spin-wheelchair.webp  (24 views, 6 by 4)

Cuts the product out of its background and sets it on a soft shadow. The product itself is not redrawn.
Needs: pip install "rembg[cpu]" pillow imageio-ffmpeg
"""
import sys, glob, os, tempfile, subprocess
from PIL import Image, ImageOps, ImageFilter, ImageDraw
from rembg import new_session, remove
OUT = os.environ.get('OUT') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'img')
S = new_session('isnet-general-use')

def cut(path):
    im = ImageOps.exif_transpose(Image.open(path)).convert('RGB'); im.thumbnail((2000, 2000))
    o = remove(im, session=S, post_process_mask=True)
    return o.crop(o.getchannel('A').point(lambda a: 255 if a > 40 else 0).getbbox())

def place(o, size, scale):
    w, h = max(1, round(o.width * scale)), max(1, round(o.height * scale)); o = o.resize((w, h), Image.LANCZOS)
    x, y = (size - w) // 2, round(size * .92) - h
    sh = Image.new('L', (size, size), 0); d = ImageDraw.Draw(sh); b = y + h
    d.ellipse((x + w * .04, b - size * .045, x + w * .96, b + size * .03), fill=120)
    sh = sh.filter(ImageFilter.GaussianBlur(size * .022))
    c = Image.new('RGBA', (size, size), (20, 32, 56, 0)); c.putalpha(sh); c.alpha_composite(o, (x, max(0, y))); return c

def fit(objs, size): return min(size * .86 / max(o.width for o in objs), size * .84 / max(o.height for o in objs))

kind, src, name = sys.argv[1:4]
if kind == 'still':
    o = cut(src); place(o, 900, fit([o], 900)).save(f'{OUT}/{name}.webp', quality=88); print('saved', name, 'from', o.size)
else:
    if os.path.isdir(src): files = sorted(f for f in glob.glob(src + '/*') if f.lower().endswith(('.jpg', '.jpeg', '.png', '.webp')))
    else:
        import imageio_ffmpeg
        tmp = tempfile.mkdtemp(); subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), '-v', 'error', '-i', src, '-vf', 'fps=10,scale=1280:-2', tmp + '/%04d.png'], check=True); files = sorted(glob.glob(tmp + '/*.png'))
    if len(files) < 24: sys.exit(f'Need at least 24 views all the way around, found {len(files)}')
    objs = [cut(files[int(i * len(files) / 24)]) for i in range(24)]; k = fit(objs, 460)
    sheet = Image.new('RGBA', (460 * 6, 460 * 4))
    for i, o in enumerate(objs): sheet.paste(place(o, 460, k), (460 * (i % 6), 460 * (i // 6)))
    sheet.save(f'{OUT}/spin-{name}.webp', quality=82); print('saved spin', name, 'from', len(files), 'views')
