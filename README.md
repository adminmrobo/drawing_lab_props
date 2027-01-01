# 드로잉 연구실 · 소품 특집

작은 물건을 주인공으로 만드는 법. 하루·시아·모아·박사·작화선생의 소품 20개를 **기준 → 카메라 구도 → 강조 구도 → 빛의 명암**으로 한 번에 하나씩 바꿔 봅니다.

사이트: https://adminmrobo.github.io/drawing_lab_props/ (GitHub Pages, main 브랜치 루트)

| 장 | 파일 | 소품 |
|---|---|---|
| 1 하루 | `01_haru.html` | 후드 끈, 가운 주머니, 청바지 밑단, 운동화 |
| 2 시아 | `02_sia.html` | 회색 리본, 소맷단 단추, 은색 귀걸이, 앞치마 뒤 리본 |
| 3 모아 | `03_moa.html` | 머리띠와 리본, 체크 리본, 카디건 단추, 로퍼 |
| 4 박사 | `04_doctor.html` | 청록 사각 안경, 둥근 안경, 넥타이 매듭, 넥타이와 조끼 |
| 5 작화선생 | `05_teacher.html` | 연필, 걷은 소매, 크로키북, 셔츠 깃 |
| 6 소품 촬영대 | `06_studio.html` | 카메라·배치·빛 실험과 미션 3개 |
| 7 착장 촬영대 | `07_outfit_camera.html` | 다섯 사람의 옷 28벌을 입체 인형으로 돌려 보고, 보이는 옷과 숨는 옷을 구조화된 프롬프트로 읽기 |

## 고치기
- 내용: `build/data.py` · 가이드 선: `build/guides.py` · 페이지: `build/build.py`
- `python3 build/build.py` → 페이지와 `docs/image_requests/jobs_redo.jsonl`(다시 만들 그림)을 만듭니다. 처음 요청한 82장은 `jobs.jsonl`에 그대로 둡니다.
- 받은 그림에서 본 점과 다시 만들 목록: `build/results.py`
- 7장의 인형은 [캐릭터 엔진 1부](https://adminmrobo.github.io/drawing_lab_engine_part01/)의 파일을 그대로 불러옵니다. 옷마다 보이는 한계 각도는 `assets/outfit.js`의 `PARTS`, 본문은 `build/outfit.py`입니다.
- 이 저장소와 `drawing_lab_engine_part01`을 나란히 둔 폴더에서 `python3 -m http.server 8771`을 켠 뒤 `python3 build/check_pages.py` → 화면 점검. `PARTS`나 문장을 고치면 `python3 build/outfit_shots.py` → `python3 build/build.py`로 여섯 자리 그림과 글을 다시 만듭니다.
- 7장의 2D 그림 요청문: `docs/image_requests/jobs_outfit.jsonl`(30장). 받은 그림을 `assets/img/outfit_<인물>_<자리>.webp`로 넣으면 여섯 자리의 인형 그림을 대신합니다. 지금은 네 사람 24장을 넣었고 박사 6장이 남았습니다. 인형과 윤곽이 얼마나 겹치는지는 `build/outfit_match.py`로 잽니다.
- 완성 그림을 `assets/img/<키>.webp`로 넣고 다시 빌드하면 그림이 먼저 보이고 가이드 선은 접힙니다.

글 · 안상선 ((주)M-Robo 대표). 캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다.
