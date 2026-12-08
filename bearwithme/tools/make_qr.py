"""설문 QR을 만든다:  pip install segno pillow  →  python3 bearwithme/tools/make_qr.py
주소가 바뀌면 URL만 고치고 다시 실행한 뒤, tools/make_sign.py로 안내판도 다시 만든다."""
from pathlib import Path
import segno

URL = 'https://suhkisoo.github.io/survey_not_a_robot/bearwithme/'
OUT = Path(__file__).resolve().parent.parent / 'qr'
OUT.mkdir(exist_ok=True)
q = segno.make(URL, error='m')
q.save(str(OUT / 'survey-qr.png'), scale=24, border=4, dark='#34302C', light='#FFFFFF')
q.save(str(OUT / 'survey-qr.svg'), scale=10, border=4, dark='#34302C', light='#FFFFFF')
print(q.designator, URL)
