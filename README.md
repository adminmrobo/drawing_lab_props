**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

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

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_props/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_props/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_props/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_props/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_props/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_props/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_props/index.vi.html) |
<!-- /i18n:langtable -->

## 고치기
- 내용: `build/data.py` · 가이드 선: `build/guides.py` · 페이지: `build/build.py`
- `python3 build/build.py` → 페이지와 `docs/image_requests/jobs_redo.jsonl`(다시 만들 그림)을 만듭니다. 처음 요청한 82장은 `jobs.jsonl`에 그대로 둡니다.
- 받은 그림에서 본 점과 다시 만들 목록: `build/results.py`
- 7장의 인형은 [캐릭터 엔진 1부](https://adminmrobo.github.io/drawing_lab_engine_part01/)의 파일을 그대로 불러옵니다. 옷마다 보이는 한계 각도는 `assets/outfit.js`의 `PARTS`, 본문은 `build/outfit.py`입니다.
- 이 저장소와 `drawing_lab_engine_part01`을 나란히 둔 폴더에서 `python3 -m http.server 8771`을 켠 뒤 `python3 build/check_pages.py` → 화면 점검. `PARTS`나 문장을 고치면 `python3 build/outfit_shots.py` → `python3 build/build.py`로 여섯 자리 그림과 글을 다시 만듭니다.
- 7장의 2D 그림 요청문: `docs/image_requests/jobs_outfit.jsonl`(30장). 받은 그림을 `assets/img/outfit_<who>_<place>.webp`로 넣으면 여섯 자리의 인형 그림을 대신합니다. 지금은 다섯 사람 30장이 모두 들어 있습니다. 인형과 윤곽이 얼마나 겹치는지는 `build/outfit_match.py`로 잽니다.
- 완성 그림을 `assets/img/<key>.webp`로 넣고 다시 빌드하면 그림이 먼저 보이고 가이드 선은 접힙니다.

글 · 안상선 ((주)M-Robo 대표). 캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다.

---

<a id="en"></a>

# Drawing Lab · Accessory Special

How to make small things the star. Take 20 accessories from Haru, Sia, Moa, the Doctor, and the Drawing Teacher and change one thing at a time: **Baseline → Camera angle → Emphasis framing → Light and shade**.

Site: https://adminmrobo.github.io/drawing_lab_props/index.en.html (GitHub Pages, root of the main branch)

| Chapter | Files | Accessories |
|---|---|---|
| 1 Haru | `01_haru.html` | Hoodie drawstrings, lab coat pocket, jeans hem, sneakers |
| 2 Sia | `02_sia.html` | Gray bow, cuff buttons, silver earring, apron back bow |
| 3 Moa | `03_moa.html` | Headband and ribbon, checked bow, cardigan buttons, loafers |
| 4 Doctor | `04_doctor.html` | Teal square glasses, round glasses, necktie knot, necktie and vest |
| 5 Drawing Teacher | `05_teacher.html` | Pencil, rolled-up sleeve, sketchbook, shirt collar |
| 6 Accessory Studio | `06_studio.html` | Camera, layout, and light experiment with 3 missions |
| 7 Outfit Studio | `07_outfit_camera.html` | Turn 28 outfits from five people on 3D dolls, and read what shows and what hides as a structured prompt |

## Languages

This series is available in the Korean original and 6 other languages.

- How to choose: use the 🌐 language box in the menu at the top of the page, or the 🌐 banner at the lower right. Your browser remembers your choice.
- Automatic switching: the first time you open a Korean page, you are taken to your browser's language if it is supported. If you open a translated page directly, it stays as it is.
- Add something like `?lang=en` to the end of the address to open that language directly.
- Language files are named in the form `name.languagecode.html`.

<!-- i18n:langtable -->
| Languages | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/drawing_lab_props/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/drawing_lab_props/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/drawing_lab_props/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/drawing_lab_props/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/drawing_lab_props/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/drawing_lab_props/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/drawing_lab_props/index.vi.html) |
<!-- /i18n:langtable -->

## Editing
- Content: `build/data.py` · Guide lines: `build/guides.py` · Pages: `build/build.py`
- `python3 build/build.py` → builds the pages and `docs/image_requests/jobs_redo.jsonl` (pictures to remake). The 82 pictures first requested stay as they are in `jobs.jsonl`.
- Notes on the pictures received and the list to remake: `build/results.py`
- The 3D dolls in Chapter 7 load files directly from [Character Engine, Part 1](https://adminmrobo.github.io/drawing_lab_engine_part01/). The visibility limit angle for each part of an outfit is in `PARTS` in `assets/outfit.js`, and the text is in `build/outfit.py`.
- In a folder that holds this repository and `drawing_lab_engine_part01` side by side, start `python3 -m http.server 8771`, then run `python3 build/check_pages.py` → checks the pages on screen. If you edit `PARTS` or the text, run `python3 build/outfit_shots.py` → `python3 build/build.py` to remake the pictures and text for the six positions.
- Requests for the 2D pictures in Chapter 7: `docs/image_requests/jobs_outfit.jsonl` (30 pictures). Save the pictures you receive as `assets/img/outfit_<who>_<place>.webp` and they replace the 3D doll images for the six positions. All 30 pictures for the five people are in place now. `build/outfit_match.py` measures how much their outlines overlap with the 3D dolls.
- Save a finished picture as `assets/img/<key>.webp` and build again. The picture then shows first, and the guide lines are folded away.

By Ahn Sangsun (CEO, M-Robo Inc.). The character names, settings, and art may not be used without permission from the copyright holder, Ahn Sangsun.

---

<a id="zh"></a>

# 绘画实验室 · 小道具特辑

让小东西当主角的方法。把 Haru、Sia、Moa、博士、作画老师的 20 件小道具按 **基准 → 镜头角度 → 强调构图 → 光影明暗** 的顺序，一次只改一项来看。

网站：https://adminmrobo.github.io/drawing_lab_props/index.zh.html （GitHub Pages，main 分支根目录）

| 章 | 文件 | 小道具 |
|---|---|---|
| 1 Haru | `01_haru.html` | 卫衣帽绳、白大褂口袋、牛仔裤下摆、运动鞋 |
| 2 Sia | `02_sia.html` | 灰色蝴蝶结、袖口纽扣、银色耳环、围裙后的蝴蝶结 |
| 3 Moa | `03_moa.html` | 发箍与蝴蝶结、格纹蝴蝶结、开衫纽扣、乐福鞋 |
| 4 博士 | `04_doctor.html` | 青绿色方框眼镜、圆框眼镜、领带结、领带与马甲 |
| 5 作画老师 | `05_teacher.html` | 铅笔、卷起的袖子、速写本、衬衫领 |
| 6 小道具摄影台 | `06_studio.html` | 镜头·布局·光线实验和 3 个任务 |
| 7 穿搭摄影台 | `07_outfit_camera.html` | 用 3D 人偶转着看五个人的 28 套衣服，并把看得见和被遮住的衣服读成结构化提示词 |

## 语言

本系列有韩语原版和 6 个外语版。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。浏览器会记住所选的语言。
- 自动切换：第一次进入韩语页面时，如果浏览器语言是支持的语言，就会转到对应的语言版。通过翻译版的网址进入时，则直接打开该版本。
- 在网址末尾加上 `?lang=en` 这样的参数，就会直接以该语言打开。
- 各语言版的文件名格式是 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 立即查看 |
|---|---|---|
| 한국어 | `index.html` | [立即查看](https://adminmrobo.github.io/drawing_lab_props/index.html) |
| English | `index.en.html` | [立即查看](https://adminmrobo.github.io/drawing_lab_props/index.en.html) |
| 中文 | `index.zh.html` | [立即查看](https://adminmrobo.github.io/drawing_lab_props/index.zh.html) |
| 日本語 | `index.ja.html` | [立即查看](https://adminmrobo.github.io/drawing_lab_props/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [立即查看](https://adminmrobo.github.io/drawing_lab_props/index.uz.html) |
| Русский | `index.ru.html` | [立即查看](https://adminmrobo.github.io/drawing_lab_props/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [立即查看](https://adminmrobo.github.io/drawing_lab_props/index.vi.html) |
<!-- /i18n:langtable -->

## 修改方法
- 内容：`build/data.py` · 辅助线：`build/guides.py` · 页面：`build/build.py`
- `python3 build/build.py` → 生成页面和 `docs/image_requests/jobs_redo.jsonl`（需要重新生成的图片）。最初请求的 82 张原样保留在 `jobs.jsonl` 中。
- 从收到的图片中观察到的内容和需要重新生成的清单：`build/results.py`
- 第7章的 3D 人偶直接加载 [角色引擎 第1部](https://adminmrobo.github.io/drawing_lab_engine_part01/) 的文件。每件衣服可见的极限角度在 `assets/outfit.js` 的 `PARTS` 中，正文在 `build/outfit.py` 中。
- 在并排放置本仓库和 `drawing_lab_engine_part01` 的文件夹中启动 `python3 -m http.server 8771`，然后运行 `python3 build/check_pages.py` → 检查页面。修改 `PARTS` 或文字后，依次运行 `python3 build/outfit_shots.py` → `python3 build/build.py`，重新生成六个机位的图片和文字。
- 第7章的 2D 图片请求文件：`docs/image_requests/jobs_outfit.jsonl`（30 张）。把收到的图片存为 `assets/img/outfit_<who>_<place>.webp`，就会替换六个机位的 3D 人偶图。目前五个人的 30 张图已全部放入。与 3D 人偶的轮廓重合多少，用 `build/outfit_match.py` 来测量。
- 把成品图存为 `assets/img/<key>.webp` 并重新构建后，会先显示图片，辅助线则会折叠起来。

文 · Ahn Sangsun（M-Robo 公司 CEO）。未经著作权人 Ahn Sangsun 许可，不得使用角色的名字、设定和图片。

---

<a id="ja"></a>

# ドローイング研究室 · 小物特集

小さなものを主役にする方法。ハル・シア・モア・博士・作画先生の小物20個を、**基準 → カメラアングル → 強調の構図 → 光の明暗**の順に、一度に一つずつ変えてみます。

サイト: https://adminmrobo.github.io/drawing_lab_props/index.ja.html (GitHub Pages、main ブランチのルート)

| 章 | ファイル | 小物 |
|---|---|---|
| 1 ハル | `01_haru.html` | フードのひも、白衣のポケット、ジーンズの裾、スニーカー |
| 2 シア | `02_sia.html` | グレーのリボン、袖口のボタン、銀色のイヤリング、エプロン後ろのリボン |
| 3 モア | `03_moa.html` | カチューシャとリボン、チェックのリボン、カーディガンのボタン、ローファー |
| 4 博士 | `04_doctor.html` | 青緑の四角いメガネ、丸メガネ、ネクタイの結び目、ネクタイとベスト |
| 5 作画先生 | `05_teacher.html` | 鉛筆、まくった袖、クロッキー帳、シャツの襟 |
| 6 小物撮影台 | `06_studio.html` | カメラ・配置・光の実験とミッション3個 |
| 7 コーデ撮影台 | `07_outfit_camera.html` | 五人の服28着を3D人形で回して見て、見える服と隠れる服を構造化プロンプトとして読む |

## 言語

このシリーズは、韓国語の原本と外国語版6種類で読めます。

- 選び方: 画面のいちばん上のメニューにある🌐言語選択ボックス、または右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語のページに初めて入ったとき、ブラウザの言語が対応言語であれば、その言語版に移動します。翻訳版のアドレスで入った場合は、そのまま開きます。
- アドレスの末尾に `?lang=en` のようにつけると、その言語ですぐに開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_props/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_props/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_props/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_props/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_props/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_props/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_props/index.vi.html) |
<!-- /i18n:langtable -->

## 直し方
- 内容: `build/data.py` · ガイド線: `build/guides.py` · ページ: `build/build.py`
- `python3 build/build.py` → ページと `docs/image_requests/jobs_redo.jsonl`（作り直す絵）を作ります。最初に頼んだ82枚は `jobs.jsonl` にそのまま残します。
- 受け取った絵で気づいた点と作り直すリスト: `build/results.py`
- 第7章の3D人形は、[キャラクターエンジン 第1部](https://adminmrobo.github.io/drawing_lab_engine_part01/)のファイルをそのまま読み込みます。服ごとの見える限界の角度は `assets/outfit.js` の `PARTS`、本文は `build/outfit.py` です。
- このリポジトリと `drawing_lab_engine_part01` を並べて置いたフォルダで `python3 -m http.server 8771` を起動してから `python3 build/check_pages.py` → 画面の点検。`PARTS` や文を直したら、`python3 build/outfit_shots.py` → `python3 build/build.py` で六つの位置の絵と文章を作り直します。
- 第7章の2Dの絵の依頼文: `docs/image_requests/jobs_outfit.jsonl`（30枚）。受け取った絵を `assets/img/outfit_<who>_<place>.webp` として入れると、六つの位置の3D人形の絵の代わりになります。今は五人の30枚がすべて入っています。3D人形と輪郭がどれくらい重なるかは `build/outfit_match.py` で測ります。
- 完成した絵を `assets/img/<key>.webp` として入れて再ビルドすると、絵が先に見え、ガイド線は折りたたまれます。

文 · Ahn Sangsun（株式会社M-Robo 代表）。キャラクターの名前・設定・絵は、著作権者 Ahn Sangsun の許可なく使用できません。

---

<a id="uz"></a>

# Rasm laboratoriyasi · Aksessuarlar maxsus soni

Kichik narsani bosh qahramonga aylantirish yoʻli. Haru, Sia, Moa, Doktor va Rasm ustozining 20 ta aksessuarini **Asos → Kamera rakursi → Urgʻu kompozitsiyasi → Yorugʻ-soya** tartibida, bir safar bittadan oʻzgartirib koʻramiz.

Sayt: https://adminmrobo.github.io/drawing_lab_props/index.uz.html (GitHub Pages, main tarmogʻi ildizi)

| Bob | Fayllar | Aksessuar |
|---|---|---|
| 1 Haru | `01_haru.html` | Kapyushon bogʻichi, xalat choʻntagi, jinsi etak cheti, krossovka |
| 2 Sia | `02_sia.html` | Kulrang bant, manjet tugmalari, kumushrang sirgʻa, fartuk orqasidagi bant |
| 3 Moa | `03_moa.html` | Soch tasmasi va bant, katakli bant, kardigan tugmasi, lofer |
| 4 Doktor | `04_doctor.html` | Feruza toʻrtburchak koʻzoynak, dumaloq koʻzoynak, galstuk tuguni, galstuk va jilet |
| 5 Rasm ustozi | `05_teacher.html` | Qalam, shimarilgan yeng, eskiz daftari, koʻylak yoqasi |
| 6 Aksessuar studiyasi | `06_studio.html` | Kamera, joylashuv va yorugʻlik tajribasi hamda 3 ta missiya |
| 7 Libos studiyasi | `07_outfit_camera.html` | Besh kishining 28 ta libosini 3D qoʻgʻirchoqda aylantirib koʻrish, koʻrinadigan va yashirinadigan kiyimlarni tuzilmali prompt qilib oʻqish |

## Til

Bu turkumni koreyscha asl nusxada va 6 ta xorijiy tilda koʻrish mumkin.

- Tanlash: ekranning eng yuqorisidagi menyuda 🌐 til tanlash oynasidan yoki oʻng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi marta kirganda brauzer tili qoʻllab-quvvatlanadigan til boʻlsa, oʻsha tildagi nusxaga oʻtadi. Tarjima nusxasining manzili bilan kirilsa, oʻsha sahifaning oʻzi ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshilsa, darrov oʻsha tilda ochiladi.
- Til nusxalari fayllari `nom.til_kodi.html` koʻrinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/drawing_lab_props/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/drawing_lab_props/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/drawing_lab_props/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/drawing_lab_props/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/drawing_lab_props/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/drawing_lab_props/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/drawing_lab_props/index.vi.html) |
<!-- /i18n:langtable -->

## Tahrirlash
- Mazmun: `build/data.py` · Yordamchi chiziqlar: `build/guides.py` · Sahifalar: `build/build.py`
- `python3 build/build.py` → sahifalarni va `docs/image_requests/jobs_redo.jsonl` faylini (qayta yaratiladigan rasmlar) hosil qiladi. Dastlab soʻralgan 82 ta rasm `jobs.jsonl` faylida oʻz holicha qoladi.
- Olingan rasmlar boʻyicha kuzatuvlar va qayta yaratiladiganlar roʻyxati: `build/results.py`
- 7-bobdagi 3D qoʻgʻirchoq [Personaj dvigateli, 1-qism](https://adminmrobo.github.io/drawing_lab_engine_part01/) fayllarini toʻgʻridan-toʻgʻri yuklaydi. Har bir kiyim koʻrinadigan chegara burchagi `assets/outfit.js` ichidagi `PARTS` da, matn esa `build/outfit.py` da.
- Bu repozitoriy va `drawing_lab_engine_part01` yonma-yon turgan papkada `python3 -m http.server 8771` ni ishga tushiring, soʻng `python3 build/check_pages.py` → sahifalarni tekshirish. `PARTS` yoki matn oʻzgartirilsa, `python3 build/outfit_shots.py` → `python3 build/build.py` bilan olti nuqtaning rasmlari va matnlari qayta yaratiladi.
- 7-bobning 2D rasm soʻrovlari: `docs/image_requests/jobs_outfit.jsonl` (30 ta). Olingan rasmlar `assets/img/outfit_<who>_<place>.webp` nomi bilan joylansa, olti nuqtadagi qoʻgʻirchoq rasmlari oʻrnini egallaydi. Hozir besh kishining 30 ta rasmi toʻliq joylangan. Kontur qoʻgʻirchoqqa qanchalik mosligi `build/outfit_match.py` bilan oʻlchanadi.
- Tayyor rasmni `assets/img/<key>.webp` nomi bilan joylab, qayta yigʻsangiz, avval rasm koʻrinadi, yordamchi chiziqlar esa yigʻilib turadi.

Muallif · Ahn Sangsun (M-Robo kompaniyasi rahbari). Personajlarning ismi, tavsifi va rasmlaridan mualliflik huquqi egasi Ahn Sangsun ruxsatisiz foydalanib boʻlmaydi.

---

<a id="ru"></a>

# Лаборатория рисунка · Спецвыпуск об аксессуарах

Как сделать маленькие вещи главными героями. 20 аксессуаров Хару, Сии, Моа, Доктора и Учительницы рисования меняем по одному шагу: **основа → ракурс камеры → акцентная композиция → свет и тень**.

Сайт: https://adminmrobo.github.io/drawing_lab_props/index.ru.html (GitHub Pages, корень ветки main)

| Глава | Файлы | Аксессуары |
|---|---|---|
| 1 Хару | `01_haru.html` | Шнурки капюшона, карман халата, низ джинсов, кеды |
| 2 Сия | `02_sia.html` | Серый бант, пуговицы на манжете, серебряная серьга, бант на фартуке сзади |
| 3 Моа | `03_moa.html` | Ободок и бант, клетчатый бант, пуговицы кардигана, лоферы |
| 4 Доктор | `04_doctor.html` | Бирюзовые прямоугольные очки, круглые очки, узел галстука, галстук и жилет |
| 5 Учительница рисования | `05_teacher.html` | Карандаш, закатанный рукав, скетчбук, воротник рубашки |
| 6 Студия аксессуаров | `06_studio.html` | Эксперименты с камерой, расположением и светом и 3 миссии |
| 7 Студия нарядов | `07_outfit_camera.html` | Поворачиваем 3D-куклы пяти персонажей в 28 нарядах и читаем видимую и скрытую одежду как структурированный промпт |

## Язык

Серия доступна в корейском оригинале и в 6 версиях на других языках.

- Как выбрать: в списке языков 🌐 в верхнем меню или на баннере 🌐 справа внизу. Браузер запомнит выбранный язык.
- Автоматическое переключение: при первом входе на корейскую страницу откроется версия на языке браузера, если он поддерживается. Если открыть адрес переведённой версии, она откроется как есть.
- Добавьте в конец адреса, например, `?lang=en`, и страница сразу откроется на этом языке.
- Файлы языковых версий называются по образцу `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_props/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_props/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_props/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_props/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_props/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_props/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_props/index.vi.html) |
<!-- /i18n:langtable -->

## Как вносить правки
- Содержание: `build/data.py` · направляющие: `build/guides.py` · страницы: `build/build.py`
- `python3 build/build.py` → создаёт страницы и `docs/image_requests/jobs_redo.jsonl` (рисунки, которые нужно переделать). Первые 82 запроса остаются в `jobs.jsonl` без изменений.
- Замечания к полученным рисункам и список на переделку: `build/results.py`
- 3D-куклы в главе 7 загружаются прямо из файлов проекта [Движок персонажей, часть 1](https://adminmrobo.github.io/drawing_lab_engine_part01/). Предельные углы видимости для каждой вещи — в `PARTS` файла `assets/outfit.js`, текст — в `build/outfit.py`.
- В папке, где рядом лежат этот репозиторий и `drawing_lab_engine_part01`, запустите `python3 -m http.server 8771`, затем `python3 build/check_pages.py` → проверка страниц. Если вы изменили `PARTS` или текст, заново создайте рисунки и текст для шести точек: `python3 build/outfit_shots.py` → `python3 build/build.py`.
- Запросы на 2D-рисунки для главы 7: `docs/image_requests/jobs_outfit.jsonl` (30 рисунков). Положите полученные рисунки как `assets/img/outfit_<who>_<place>.webp`, и они заменят рисунки 3D-кукол для шести точек. Сейчас на месте все 30 рисунков пяти персонажей. Насколько контуры совпадают с 3D-куклой, измеряет `build/outfit_match.py`.
- Положите готовый рисунок как `assets/img/<key>.webp` и соберите страницы заново: сначала будет показан рисунок, а направляющие свернутся.

Автор: Ahn Sangsun (генеральный директор M-Robo). Имена, описания и изображения персонажей нельзя использовать без разрешения правообладателя, Ahn Sangsun.

---

<a id="vi"></a>

# Phòng thí nghiệm vẽ · Chuyên đề phụ kiện

Cách biến vật nhỏ thành nhân vật chính. Với 20 phụ kiện của Haru, Sia, Moa, Tiến sĩ và Cô giáo vẽ, ta thay đổi từng thứ một theo thứ tự **Ảnh gốc → Góc máy → Bố cục nhấn mạnh → Sáng tối**.

Trang web: https://adminmrobo.github.io/drawing_lab_props/index.vi.html (GitHub Pages, thư mục gốc của nhánh main)

| Chương | Tệp | Phụ kiện |
|---|---|---|
| 1 Haru | `01_haru.html` | Dây mũ áo, túi áo blouse trắng, gấu quần jean, giày thể thao |
| 2 Sia | `02_sia.html` | Nơ xám, cúc cổ tay áo, bông tai bạc, nơ sau tạp dề |
| 3 Moa | `03_moa.html` | Băng đô và nơ, nơ kẻ ca-rô, cúc áo cardigan, giày lười |
| 4 Tiến sĩ | `04_doctor.html` | Kính vuông xanh ngọc, kính tròn, nút thắt cà vạt, cà vạt và áo gi-lê |
| 5 Cô giáo vẽ | `05_teacher.html` | Bút chì, tay áo xắn lên, sổ ký họa, cổ áo sơ mi |
| 6 Studio phụ kiện | `06_studio.html` | Thí nghiệm máy ảnh · cách sắp đặt · ánh sáng và 3 nhiệm vụ |
| 7 Studio trang phục | `07_outfit_camera.html` | Xoay xem 28 bộ trang phục của năm người bằng búp bê 3D, rồi đọc phần thấy và phần khuất dưới dạng prompt có cấu trúc |

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản tiếng nước ngoài.

- Cách chọn: dùng hộp chọn ngôn ngữ 🌐 ở thanh menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Trình duyệt sẽ ghi nhớ ngôn ngữ đã chọn.
- Tự động chuyển: khi vào trang tiếng Hàn lần đầu, nếu ngôn ngữ trình duyệt được hỗ trợ thì trang sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ của bản dịch thì trang mở nguyên như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng ngôn ngữ đó.
- Tệp của các bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_props/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_props/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_props/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_props/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_props/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_props/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_props/index.vi.html) |
<!-- /i18n:langtable -->

## Chỉnh sửa
- Nội dung: `build/data.py` · Đường dẫn: `build/guides.py` · Trang: `build/build.py`
- `python3 build/build.py` → tạo các trang và `docs/image_requests/jobs_redo.jsonl` (các ảnh cần làm lại). 82 ảnh yêu cầu lần đầu vẫn giữ nguyên trong `jobs.jsonl`.
- Nhận xét về các ảnh đã nhận và danh sách cần làm lại: `build/results.py`
- Búp bê 3D ở chương 7 dùng trực tiếp các tệp của [Character Engine, Phần 1](https://adminmrobo.github.io/drawing_lab_engine_part01/). Góc giới hạn nhìn thấy của từng món đồ nằm ở `PARTS` trong `assets/outfit.js`, còn phần nội dung nằm ở `build/outfit.py`.
- Trong thư mục đặt kho này cạnh `drawing_lab_engine_part01`, chạy `python3 -m http.server 8771`, rồi chạy `python3 build/check_pages.py` → kiểm tra màn hình. Nếu sửa `PARTS` hoặc câu chữ, hãy chạy `python3 build/outfit_shots.py` → `python3 build/build.py` để tạo lại hình và chữ của sáu vị trí.
- Yêu cầu ảnh 2D cho chương 7: `docs/image_requests/jobs_outfit.jsonl` (30 ảnh). Đặt ảnh nhận được vào `assets/img/outfit_<who>_<place>.webp` thì ảnh đó sẽ thay cho hình búp bê 3D ở sáu vị trí. Hiện đã có đủ 30 ảnh của năm người. Mức trùng khớp đường viền với búp bê 3D được đo bằng `build/outfit_match.py`.
- Đặt ảnh hoàn chỉnh vào `assets/img/<key>.webp` rồi build lại thì ảnh sẽ hiện trước và đường dẫn được thu gọn.

Bài viết · Ahn Sangsun (Giám đốc điều hành M-Robo). Không được sử dụng tên, thiết lập và hình ảnh nhân vật khi chưa có sự cho phép của chủ sở hữu bản quyền Ahn Sangsun.
