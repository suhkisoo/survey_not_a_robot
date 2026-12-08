"""sign.html을 인쇄용 PNG(A5, 약 300dpi)로 만든다:  pip install playwright  →  python3 bearwithme/tools/make_sign.py"""
import asyncio
from pathlib import Path
from playwright.async_api import async_playwright

HERE = Path(__file__).resolve().parent.parent


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        # 148mm x 210mm = 559 x 794 CSS px. 3.125배로 찍으면 1748 x 2481 px(300dpi)
        pg = await b.new_page(viewport={'width': 559, 'height': 794}, device_scale_factor=3.125)
        await pg.goto((HERE / 'sign.html').as_uri())
        await pg.wait_for_timeout(500)
        await pg.locator('.sheet').screenshot(path=str(HERE / 'qr' / 'sign-a5.png'))
        await b.close()

asyncio.run(main())
