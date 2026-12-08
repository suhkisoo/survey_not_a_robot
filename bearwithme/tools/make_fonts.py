"""설문과 안내판에 쓰인 글자만 담은 Pretendard 부분 글꼴을 만든다.

  pip install fonttools brotli
  python3 bearwithme/tools/make_fonts.py

index.html이나 sign.html의 문구를 고치면 다시 실행한다. 빠진 글자는 기기 기본 글꼴로 보인다.
원본 글꼴은 저장소의 fonts/ (Pretendard, OFL).
"""
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent          # bearwithme/
SRC = HERE.parent / 'fonts'
OUT = HERE / 'fonts'
WEIGHTS = {'400': 'Pretendard-Regular.woff2', '600': 'Pretendard-SemiBold.woff2', '800': 'Pretendard-ExtraBold.woff2'}

chars = set(chr(c) for c in range(0x20, 0x7F))
chars |= set('…·〈〉“”‘’→↔')
for name in ('index.html', 'sign.html'):
    p = HERE / name
    if p.exists():
        chars |= set(p.read_text('utf-8'))
chars = ''.join(sorted(c for c in chars if c >= ' '))

OUT.mkdir(exist_ok=True)
with tempfile.NamedTemporaryFile('w', suffix='.txt', encoding='utf-8', delete=False) as f:
    f.write(chars)
    text_file = f.name

for w, src in WEIGHTS.items():
    out = OUT / f'bwm-{w}.woff2'
    subprocess.run([sys.executable, '-m', 'fontTools.subset', str(SRC / src), f'--text-file={text_file}',
                    '--flavor=woff2', f'--output-file={out}', '--layout-features=*', '--no-hinting'], check=True)
    print(out.name, out.stat().st_size, 'bytes')
print(len(chars), 'glyph chars')
