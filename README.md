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
| 6 촬영대 | `06_studio.html` | 카메라·배치·빛 실험과 미션 3개 |

## 고치기
- 내용: `build/data.py` · 가이드 선: `build/guides.py` · 페이지: `build/build.py`
- `python3 build/build.py` → 페이지와 `docs/image_requests/jobs_redo.jsonl`(다시 만들 그림)을 만듭니다. 처음 요청한 82장은 `jobs.jsonl`에 그대로 둡니다.
- 받은 그림에서 본 점과 다시 만들 목록: `build/results.py`
- `python3 -m http.server 8770` 뒤 `python3 build/check_pages.py` → 화면 점검
- 완성 그림을 `assets/img/<키>.webp`로 넣고 다시 빌드하면 그림이 먼저 보이고 가이드 선은 접힙니다.

글 · 안상선 ((주)M-Robo 대표). 캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다.
