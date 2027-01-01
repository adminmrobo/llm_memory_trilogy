# 기억 3부작 — 시리즈 공용 이미지 명세서

캐릭터 기준: `adminmrobo/fruitfly-lab-expressions` 공식 표정 그림(캐릭터 팩).

## 1. 그림 전체 목록 (2027-01-01 완료)

| 키 | 종류 | 쓰이는 곳 | 만드는 법 |
|---|---|---|---|
| `cover_index`, `cover_1_1`~`cover_3_6` | 16비트 픽셀 표지 19장 (1600×900, 800×450 사본) | 모든 언어판의 표지, 목차 카드 | `_build/make_covers.py` |
| `og_*` | 공유 미리보기 (1200×630) | 모든 언어판 | `_build/make_covers.py` |
| `assets/lab/scenes.js` | 움직이는 그림 20개 | 한국어판 18편(2-2, 3-5는 두 개) | 편마다 함수 하나 |
| `_build/scenes_data.py` | 시아·모아·X1·X2·X3 대화 | 한국어판 | 대사만 고치면 됨 |

다시 빌드할 때: `gen.py` → `build_index.py` → `kg/reapply.py` → **`_build/add_scenes.py`** 순서로 돌린다.
GPT 표지로 바꾸고 싶으면 같은 파일 이름으로 `assets/img/`에 덮어쓰면 된다.
