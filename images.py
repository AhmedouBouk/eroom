"""Génère les images du site. Usage : python images.py  (nécessite Pillow >= 11.3)
Placer les sources dans originals/ : serveurs, dechets, solaire, eoliennes (.jpg ou .png).
Pour chaque largeur, garde le plus petit de WebP et AVIF et met à jour les pages."""
import glob, io, os, re
from PIL import Image, ImageOps

pages = {f: open(f, encoding='utf-8').read() for f in glob.glob('*.html')}
for src in glob.glob('originals/*'):
    name = os.path.splitext(os.path.basename(src))[0]
    image = Image.open(src).convert('RGB')
    for width in (1600, 800, 400):
        if image.width < width:
            print(f'Attention : {src} fait moins de {width} px de large')
        resized = ImageOps.fit(image, (width, width * 9 // 16), Image.LANCZOS)  # recadrage 16:9
        results = {}
        for ext, quality in (('webp', 45), ('avif', 38)):
            buffer = io.BytesIO()
            resized.save(buffer, ext.upper(), quality=quality)
            results[ext] = buffer.getvalue()
        ext = min(results, key=lambda e: len(results[e]))
        for old in glob.glob(f'img/{name}-{width}.*'):
            os.remove(old)
        path = f'img/{name}-{width}.{ext}'
        with open(path, 'wb') as out:
            out.write(results[ext])
        for f in pages:
            pages[f] = re.sub(rf'img/{name}-{width}\.\w+:\d+', f'{path}:{len(results[ext])}', pages[f])
        print(path, len(results[ext]))

# Tableau avant/après d'eroom.html, d'après les images de l'accueil.
versions = [v.split() for v in re.findall(r'data-v="([^"]+)"', pages['index.html'])]
for cell, index in (('big', 0), ('small', -1)):
    total = sum(int(v[index].split(':')[1]) for v in versions)
    text = f'{total / 1000:.1f}'.replace('.', ',') + ' Ko'
    pages['eroom.html'] = re.sub(rf'(<td id="{cell}">)[^<]*', rf'\g<1>{text}', pages['eroom.html'])

for f, content in pages.items():
    open(f, 'w', encoding='utf-8', newline='\n').write(content)
print('Vérifier ensuite les textes alt, qui décrivent les images.')
