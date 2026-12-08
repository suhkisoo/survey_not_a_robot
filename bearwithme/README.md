# Bear with Me 데모 플레이 설문

주소: https://suhkisoo.github.io/survey_not_a_robot/bearwithme/

- `index.html`: 설문 페이지(한 파일, 빌드 없음). 저장 주소와 필수 문항 처리 방식은 파일 안 `CONFIG`에 있다.
- `apps-script/Code.gs`: 응답을 구글 스프레드시트 `responses` 탭에 쌓는 Apps Script 웹 앱. 저장소의 것은 `SHEET_ID`를 자리표시자로 둔다.
- `sign.html`, `qr/sign-a5.png`: 부스에 붙이는 A5 안내판. `qr/survey-qr.png`, `.svg`는 QR만 따로.
- `fonts/`: 화면에 쓰인 글자만 담은 Pretendard 부분 글꼴(OFL).
- `tools/`: 글꼴, QR, 안내판을 다시 만드는 스크립트.

## 디자인

게임 속 노트와 번역 폰(Drive `BEAR WITH ME/Phone_Note`)의 색과 형태를 그대로 가져왔다. 설문의 네 장은 노트의 색인 탭 네 개이고, 고르기는 노트의 목표 체크리스트, 5점 척도는 설정의 슬라이더, 적기는 줄 쳐진 속지다.

| 이름 | 값 | 쓰는 곳 |
|---|---|---|
| 속지 | `#F0E8D4` | 설문지 바탕 |
| 줄 | `#C8D4D4` | 문항과 선택지 사이 |
| 먹 | `#34302C` | 글자, 테두리 |
| 청록 | `#24544C` | 고른 값, 주 버튼, 1장 |
| 마리골드 | `#D9AE5F` | 2장, 초점 테두리 |
| 슬레이트 | `#6A878D` | 3장 |
| 벽돌 | `#90584B` | 표지, 체크 표시, 빠진 문항 안내, 4장 |

## 고칠 때

1. 문구를 고치면 `python3 bearwithme/tools/make_fonts.py`를 다시 실행한다. 부분 글꼴에 없는 글자는 기기 기본 글꼴로 보인다.
2. 문항을 고치면 `CONFIG.FORM_VERSION`을 올리고, 열이 늘면 `Code.gs`의 `RESP_COLS`와 시트 머리글도 같이 고친다. Apps Script는 배포 관리에서 새 버전으로 다시 배포해야 반영된다.
3. 주소가 바뀌면 `tools/make_qr.py`의 `URL`을 고치고 `make_qr.py`, `make_sign.py` 순서로 다시 실행한다.
