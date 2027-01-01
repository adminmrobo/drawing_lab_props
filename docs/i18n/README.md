# 외국어판 다시 만들기
1. 한국어판을 `python3 build/build.py`로 만든다. (이때 한국어판의 언어 고르기가 빠지므로 아래까지 이어서 한다.)
2. 새 폴더에 언어팩(https://github.com/adminmrobo/ahnboat_lab_langpack 의 `langpack/`), 이름에 언어 표시가 없는 `*.html`, `README.md`의 한국어 부분, `build/i18n/zz_keys.html`을 둔다. `config.json`과 `glossary_props.json`(→ `langpack/rules/glossary/20_topic_props.json`)은 이 폴더의 것을, 번역 기억은 `tm/<언어>.json`(→ `langpack/work/<언어>/tm.json`)을 쓴다.
3. `extract → pending all → 바뀐 문장 번역 → check → merge`
4. `python3 build/i18n/assemble.py <그 폴더>` → 편 링크, 실험 화면 글자표(`assets/i18n/<언어>.js`), 공용 스크립트를 맞춘다.
5. `python3 build/i18n/check_i18n.py` → 여섯 언어 × 8쪽 × 두 너비 점검

6·7장 실험 화면의 한국어 글자를 고치면 `build/i18n/zz_keys.html`에도 같은 글자를 넣는다. 원어민 검수는 아직 받지 않았다.
