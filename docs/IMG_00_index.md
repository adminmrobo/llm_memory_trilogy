# 기억 3부작 — 시리즈 공용 이미지 명세서

캐릭터 기준: `adminmrobo/fruitfly-lab-expressions` 공식 표정 그림(캐릭터 팩).

## 1. 그림 전체 목록 (2027-01-01 완료)

| 키 | 종류 | 쓰이는 곳 | 만드는 법 |
|---|---|---|---|
| `cover_index`, `cover_1_1`~`cover_3_6` | 16비트 픽셀 표지 19장 (1600×900, 800×450 사본) | 모든 언어판의 표지, 목차 카드 | GPT 그림 → `_build/import_gpt.py` |
| `art_1_1`~`art_3_6` | 정리 절의 복습 그림 18장 (1200×675, 800×450 사본) | 모든 언어판 | GPT 그림 → `_build/import_gpt.py` |
| `og_*` | 공유 미리보기 (1200×630) | 모든 언어판 | `_build/import_gpt.py` |
| `assets/lab/scenes.js` | 움직이는 그림 20개 | 모든 언어판 18편(2-2, 3-5는 두 개) | 편마다 함수 하나 |
| `_build/scenes_data.py` | 시아·모아·X1·X2·X3 대화 | 한국어판 | 대사만 고치면 됨. 고친 문장은 아래 번역 파일에도 넣는다 |
| `_build/i18n/<언어>.json` | 대화·설명·그림 속 글자의 번역 (한국어 → 번역) | 외국어판 6종 | `assets/lab/scenes.<언어>.js`는 `add_scenes.py`가 만든다 |

다시 빌드할 때: `gen.py` → `build_index.py` → `kg/reapply.py` → **`_build/add_scenes.py`** 순서로 돌린다.
새 그림을 받으면 `python3 _build/import_gpt.py <out 폴더>`로 크기를 맞춰 넣는다. 복습 그림의 설명과 캡션은 `_build/scenes_data.py`의 `ART`에서 고친다.
`_build/make_covers.py`는 예전 표지(캐릭터 팩 합성)를 만들던 도구이며 `--force`를 붙여야 실행된다.
