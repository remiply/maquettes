import sys, asyncio, os, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Usage : python3 _gabarit/shoot.py <dossier>  -> captures ordinateur + mobile dans _gabarit/shots/
# Toutes les pages .html du dossier sont capturées : index.html garde les noms <dossier>-d-top.png, <dossier>-m-full.png…
# et les autres pages donnent <dossier>-<page>-d-top.png, etc.
from playwright.async_api import async_playwright
async def main(name):
    os.makedirs(os.path.join(ROOT, '_gabarit', 'shots'), exist_ok=True)
    pages = sorted(glob.glob(os.path.join(ROOT, name, '*.html')), key=lambda p: (os.path.basename(p) != 'index.html', p))
    async with async_playwright() as p:
        try:
            b = await p.chromium.launch(args=['--no-sandbox'])
        except Exception:  # Chromium de Playwright absent : Chrome installé sur la machine
            b = await p.chromium.launch(channel='chrome', args=['--no-sandbox'])
        for path in pages:
            stem = os.path.splitext(os.path.basename(path))[0]
            pre = name if stem == 'index' else f'{name}-{stem}'
            for w,h,tag in ((1280,800,'d'),(390,800,'m')):
                pg = await b.new_page(viewport={'width':w,'height':h})
                errs=[]
                pg.on('pageerror', lambda e: errs.append(str(e)))
                await pg.goto('file://' + path)
                await pg.wait_for_timeout(600)
                await pg.screenshot(path=os.path.join(ROOT, '_gabarit', 'shots', f'{pre}-{tag}-top.png'))
                await pg.screenshot(path=os.path.join(ROOT, '_gabarit', 'shots', f'{pre}-{tag}-full.png'), full_page=True)
                sw = await pg.evaluate('document.documentElement.scrollWidth')
                print(pre, tag, 'scrollWidth', sw, 'errors', errs)
                await pg.close()
        await b.close()
asyncio.run(main(sys.argv[1]))
