**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 기억 3부작 — LLM은 어디까지 기억할 수 있을까

시계열의 창(lookback)에서 출발해 LLM의 문맥 창, 대화 압축, 바깥 저장소, 기억 돌보기, 기억 토큰까지 넓혀 가는 연구실 해설 시리즈입니다. 「시계열 3부작」의 후속입니다.

- 보기: https://adminmrobo.github.io/llm_memory_trilogy/
- 구성: 3부 × 6편 = 18편과 목차 (구성표: `docs/PLAN_series.md`)
- 독자: AI를 처음 접하는 직장인. 코드·수식을 몰라도 읽을 수 있습니다.

| 부 | 편 |
|---|---|
| 1부 시계열의 기억 | [1-1 창 밖은 없는 것](1_1_window_is_memory.html) · [1-2 메아리는 언제 꺼지나](1_2_fading_echo.html) · [1-3 꺼지지 않는 메아리](1_3_long_memory.html) · [1-4 읽으며 기억하기](1_4_reading_state.html) · [1-5 지우개 달린 메모장](1_5_eraser_notepad.html) · [1-6 1부 대결·정리](1_6_duel_summary.html) |
| 2부 LLM의 기억 | [2-1 문맥 창 = 글의 창](2_1_context_window.html) · [2-2 창을 키우면 될까](2_2_bigger_window.html) · [2-3 기억 서랍 셋](2_3_three_drawers.html) · [2-4 대화 압축](2_4_compaction.html) · [2-5 꺼내 읽기](2_5_retrieval.html) · [2-6 2부 대결·정리](2_6_duel_summary.html) |
| 3부 기억 관리 | [3-1 무엇을 기억할까](3_1_what_to_remember.html) · [3-2 언제 적을까](3_2_when_to_write.html) · [3-3 낡은 기억 돌보기](3_3_maintain.html) · [3-4 16개 토큰에 담기](3_4_memorilla.html) · [3-5 경험으로 배우는 에이전트](3_5_agent_experience.html) · [3-6 대결·총정리](3_6_duel_wrapup.html) |

각 페이지는 서버·설치 없이 열리는 단일 HTML입니다. 실험의 숫자는 설명용 모형에서 브라우저가 직접 계산하고, 페이지 끝의 「온톨로지·서지 꾸러미」에서 지식 그래프와 참고문헌을 내려받을 수 있습니다. 3-4와 3-5의 논문 수치는 저자 보고값을 옮긴 것입니다.

글 · 안상선 ((주)M-Robo 대표) · https://adminmrobo.github.io/who_am_i/who_am_i.html

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="en"></a>

# Memory trilogy — How far can an LLM remember?

A lab-commentary series that starts from the time-series lookback window and widens through the LLM's context window, conversation compaction, outside storage, memory upkeep, and memory tokens. It is a sequel to the "Time Series Trilogy."

- View: https://adminmrobo.github.io/llm_memory_trilogy/index.en.html
- Structure: 3 parts × 6 articles = 18 articles, plus an index (plan: `docs/PLAN_series.md`)
- Readers: office workers new to AI. Readable without code or equations.

| Part | Episode |
|---|---|
| Part 1 Memory of Time Series | [1-1 Outside the window is nothing](1_1_window_is_memory.en.html) · [1-2 When does an echo fade?](1_2_fading_echo.en.html) · [1-3 The echo that doesn't fade](1_3_long_memory.en.html) · [1-4 Remembering by reading](1_4_reading_state.en.html) · [1-5 A notepad with an eraser](1_5_eraser_notepad.en.html) · [1-6 Part 1 Showdown and wrap-up](1_6_duel_summary.en.html) |
| Part 2 Memory of LLMs | [2-1 The context window = the text's window](2_1_context_window.en.html) · [2-2 Would a bigger window be enough?](2_2_bigger_window.en.html) · [2-3 Three memory drawers](2_3_three_drawers.en.html) · [2-4 Conversation compaction](2_4_compaction.en.html) · [2-5 Retrieval](2_5_retrieval.en.html) · [2-6 Part 2 Showdown and wrap-up](2_6_duel_summary.en.html) |
| Part 3 Memory Management | [3-1 What to remember](3_1_what_to_remember.en.html) · [3-2 When to write](3_2_when_to_write.en.html) · [3-3 Maintaining stale memory](3_3_maintain.en.html) · [3-4 Fitting into 16 tokens](3_4_memorilla.en.html) · [3-5 Agents that learn from experience](3_5_agent_experience.en.html) · [3-6 Showdown and wrap-up](3_6_duel_wrapup.en.html) |

Each page is a single HTML file that opens without a server or installation. The experimental numbers are computed in the browser from explanatory models, and the "Ontology & bibliography package" at the bottom of each page lets you download the knowledge graph and references. The paper figures in 3-4 and 3-5 are the authors' reported values.

Written by Ahn Sangsun (CEO, M-Robo Inc.) · https://adminmrobo.github.io/who_am_i/who_am_i.html

## Language

This series is available in the original Korean and six foreign-language editions.

- How to choose: pick from the 🌐 language selector in the top menu, or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: on your first visit to a Korean page, if your browser language is supported, it moves you to that language edition. If you open a translated address, it stays there.
- Append `?lang=en` (and so on) to the address to open that language directly.
- Translated files are named in the form `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="zh"></a>

# 记忆三部曲 — LLM 能记住多远？

这是一个研究室解说系列，从时间序列的窗口（lookback）出发，延伸到 LLM 的上下文窗口、对话压缩、外部存储、记忆维护以及记忆词元。是《时间序列三部曲》的续篇。

- 访问：https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html
- 结构：3 部 × 6 篇 = 18 篇，以及目录（结构表：`docs/PLAN_series.md`）
- 读者：初次接触 AI 的上班族。不懂代码与公式也能阅读。

| 部 | 篇 |
|---|---|
| 第 1 部 时间序列的记忆 | [1-1 窗口之外什么都没有](1_1_window_is_memory.zh.html) · [1-2 回声何时消失](1_2_fading_echo.zh.html) · [1-3 不消失的回声](1_3_long_memory.zh.html) · [1-4 边读边记](1_4_reading_state.zh.html) · [1-5 带橡皮擦的备忘录](1_5_eraser_notepad.zh.html) · [1-6 第 1 部 对决与总结](1_6_duel_summary.zh.html) |
| 第 2 部 LLM 的记忆 | [2-1 上下文窗口 = 文字的窗口](2_1_context_window.zh.html) · [2-2 把窗口做大就行吗](2_2_bigger_window.zh.html) · [2-3 记忆的三个抽屉](2_3_three_drawers.zh.html) · [2-4 对话压缩](2_4_compaction.zh.html) · [2-5 翻阅](2_5_retrieval.zh.html) · [2-6 第 2 部 对决与总结](2_6_duel_summary.zh.html) |
| 第 3 部 记忆管理 | [3-1 该记住什么](3_1_what_to_remember.zh.html) · [3-2 何时记下](3_2_when_to_write.zh.html) · [3-3 维护过时的记忆](3_3_maintain.zh.html) · [3-4 装进 16 个词元](3_4_memorilla.zh.html) · [3-5 从经验中学习的智能体](3_5_agent_experience.zh.html) · [3-6 对决与总结](3_6_duel_wrapup.zh.html) |

每个页面都是无需服务器或安装即可打开的单一 HTML。实验数字由浏览器在说明用模型上直接计算，页面末尾的「本体·文献包」可下载知识图谱和参考文献。3-4 与 3-5 的论文数值转录自作者报告。

作者 · 安相善（M-Robo 公司 CEO） · https://adminmrobo.github.io/who_am_i/who_am_i.html

## 语言

本系列提供韩语原版以及 6 种外语版本。

- 选择方法：可从页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会记存在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言是受支持的语言，就会切换到对应语言版。通过翻译版地址进入时则直接打开。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="ja"></a>

# 記憶3部作 — LLMはどこまで覚えていられるか

時系列の窓（lookback）から出発し、LLMの文脈の窓、会話の圧縮、外の保管場所、記憶の手入れ、記憶トークンへと広げていく研究室解説シリーズです。「時系列三部作」の続編です。

- 閲覧：https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html
- 構成：3部 × 6編 = 18編と目次（構成表：`docs/PLAN_series.md`）
- 読者：AIに初めて触れる会社員。コードや数式を知らなくても読めます。

| 部 | 編 |
|---|---|
| 1部 時系列の記憶 | [1-1 窓の外はないもの](1_1_window_is_memory.ja.html) · [1-2 こだまはいつ消えるか](1_2_fading_echo.ja.html) · [1-3 消えないこだま](1_3_long_memory.ja.html) · [1-4 読みながら覚える](1_4_reading_state.ja.html) · [1-5 消しゴム付きのメモ帳](1_5_eraser_notepad.ja.html) · [1-6 1部 対決・まとめ](1_6_duel_summary.ja.html) |
| 2部 LLMの記憶 | [2-1 文脈の窓＝文章の窓](2_1_context_window.ja.html) · [2-2 窓を大きくすれば良いか](2_2_bigger_window.ja.html) · [2-3 記憶の引き出し3つ](2_3_three_drawers.ja.html) · [2-4 会話の圧縮](2_4_compaction.ja.html) · [2-5 取り出し読み](2_5_retrieval.ja.html) · [2-6 2部 対決・まとめ](2_6_duel_summary.ja.html) |
| 3部 記憶の管理 | [3-1 何を覚えるか](3_1_what_to_remember.ja.html) · [3-2 いつ書き残すか](3_2_when_to_write.ja.html) · [3-3 古い記憶の手入れ](3_3_maintain.ja.html) · [3-4 16トークンに収める](3_4_memorilla.ja.html) · [3-5 経験で学ぶエージェント](3_5_agent_experience.ja.html) · [3-6 対決・総まとめ](3_6_duel_wrapup.ja.html) |

各ページは、サーバーや設定なしで開ける単一のHTMLです。実験の数字は説明用のモデルからブラウザが直接計算し、ページ末尾の「オントロジー・書誌パッケージ」からナレッジグラフと参考文献をダウンロードできます。3-4と3-5の論文の数値は著者報告値を写したものです。

文・アン・サンソン（株式会社M-Robo 代表）・https://adminmrobo.github.io/who_am_i/who_am_i.html

## 言語

このシリーズは、韓国語の原本と外国語版6つで読めます。

- 選び方：画面最上部のメニューの🌐言語選択ボックス、または右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語ページに初めて訪れたとき、ブラウザの言語が対応言語であれば、その言語版に切り替わります。翻訳版のアドレスで開いた場合は、そのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="uz"></a>

# Xotira 3-qism — LLM qancha eslay oladi

Vaqt qatorining oynasidan (lookback) boshlab LLM ning kontekst oynasi, suhbat siqish, tashqi ombor, xotirani parvarish qilish va xotira tokenlarigacha kengayib boradigan ilmiy-tahliliy seriya. «Vaqt qatori trilogiyasi» ning davomi.

- Koʻrish: https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html
- Tuzilishi: 3 qism × 6 bob = 18 bob va mundarija (reja: `docs/PLAN_series.md`)
- Oʻquvchi: AI bilan endi tanishayotgan ishchi. Kod va formulani bilmasa ham oʻqiy oladi.

| Bo‘lim | bob |
|---|---|
| 1-qism Vaqt qatorining xotirasi | [1-1 Oyna tashqarisi — yoʻq narsa](1_1_window_is_memory.uz.html) · [1-2 Aks-sado qachon oʻchadi](1_2_fading_echo.uz.html) · [1-3 Oʻchmaydigan aks-sado](1_3_long_memory.uz.html) · [1-4 Oʻqib eslash](1_4_reading_state.uz.html) · [1-5 Oʻchirgichli daftar](1_5_eraser_notepad.uz.html) · [1-6 1-qism bellashuvi va xulosa](1_6_duel_summary.uz.html) |
| 2-qism LLM xotirasi | [2-1 Kontekst oynasi = matn oynasi](2_1_context_window.uz.html) · [2-2 Oynani kattalashtirish yetadimi](2_2_bigger_window.uz.html) · [2-3 Xotiraning uch javoni](2_3_three_drawers.uz.html) · [2-4 Suhbatni siqish](2_4_compaction.uz.html) · [2-5 Qidirib olish](2_5_retrieval.uz.html) · [2-6 2-qism bellashuvi va xulosa](2_6_duel_summary.uz.html) |
| 3-qism Xotirani boshqarish | [3-1 Nimani eslab qolish kerak](3_1_what_to_remember.uz.html) · [3-2 Qachon yozish kerak](3_2_when_to_write.uz.html) · [3-3 Eskirgan xotirani parvarish qilish](3_3_maintain.uz.html) · [3-4 16 ta tokenga sigʻdirish](3_4_memorilla.uz.html) · [3-5 Tajriba orqali oʻrganadigan agent](3_5_agent_experience.uz.html) · [3-6 Bellashuv va yakun](3_6_duel_wrapup.uz.html) |

Har bir sahifa server va oʻrnatishsiz ochiladigan yagona HTML. Tajriba raqamlari tushuntirish modelida brauzer tomonidan hisoblanadi, sahifa oxiridagi «Ontologiya va bibliografiya toʻplami» dan bilimlar grafi va adabiyotlar roʻyxatini yuklab olish mumkin. 3-4 va 3-5 dagi maqola raqamlari muallif bildirgan qiymatlardan olingan.

Muallif · Ahn Sangsun (M-Robo kompaniyasi rahbari) · https://adminmrobo.github.io/who_am_i/who_am_i.html

## Til

Bu seriyani koreys asl nusxasi va 6 ta chet el tilidagi variantda koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlovi yoki oʻng pastdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi marta kirilganda, brauzer tili qoʻllanadigan boʻlsa, oʻsha tildagi variantga oʻtiladi. Tarjima manzili bilan kirilsa, oʻsha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tilli fayl nomi `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Bevosita koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="ru"></a>

# Память, трилогия — Насколько далеко может помнить LLM?

Лабораторная серия комментариев, которая идёт от окна временного ряда (lookback) к окну контекста LLM, сжатию разговора, внешнему хранилищу, уходу за памятью и токенам памяти. Продолжение «Трилогии о временных рядах».

- Открыть: https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html
- Состав: 3 части × 6 статей = 18 статей и оглавление (план: `docs/PLAN_series.md`)
- Читатели: офисные работники, впервые сталкивающиеся с ИИ. Читать можно без кода и формул.

| Часть | Раздел |
|---|---|
| Часть 1 Память временных рядов | [1-1 Вне окна ничего нет](1_1_window_is_memory.ru.html) · [1-2 Когда гаснет эхо](1_2_fading_echo.ru.html) · [1-3 Эхо, которое не гаснет](1_3_long_memory.ru.html) · [1-4 Помнить, читая](1_4_reading_state.ru.html) · [1-5 Блокнот с ластиком](1_5_eraser_notepad.ru.html) · [1-6 Поединок и итоги части 1](1_6_duel_summary.ru.html) |
| Часть 2 Память LLM | [2-1 Окно контекста = окно текста](2_1_context_window.ru.html) · [2-2 Можно ли просто расширить окно?](2_2_bigger_window.ru.html) · [2-3 Три ящика памяти](2_3_three_drawers.ru.html) · [2-4 Сжатие разговора](2_4_compaction.ru.html) · [2-5 Поиск и чтение](2_5_retrieval.ru.html) · [2-6 Поединок и итоги части 2](2_6_duel_summary.ru.html) |
| Часть 3 Управление памятью | [3-1 Что помнить](3_1_what_to_remember.ru.html) · [3-2 Когда записывать](3_2_when_to_write.ru.html) · [3-3 Уход за устаревшей памятью](3_3_maintain.ru.html) · [3-4 Уместить в 16 токенов](3_4_memorilla.ru.html) · [3-5 Агент, который учится на опыте](3_5_agent_experience.ru.html) · [3-6 Поединок и общие итоги](3_6_duel_wrapup.ru.html) |

Каждая страница — один HTML-файл, который открывается без сервера и установки. Цифры опытов вычисляются браузером на учебных моделях; на странице «Пакет онтологии и библиографии» в конце можно скачать граф знаний и список литературы. Цифры статей 3-4 и 3-5 перенесены из отчётов авторов.

Автор · Ан Сансон (генеральный директор M-Robo) · https://adminmrobo.github.io/who_am_i/who_am_i.html

## Язык

Эту серию можно читать на корейском оригинале и на шести переводах.

- Как выбрать: в верхнем меню выберите 🌐 язык или нажмите 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, страница переходит на соответствующий перевод. Если вы открыли адрес перевода, он откроется как есть.
- Добавьте в конец адреса `?lang=en` (или другой код), чтобы открыть нужный язык сразу.
- Файлы переводов имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="vi"></a>

# Bộ ba ký ức — LLM có thể nhớ đến đâu?

Đây là loạt giải thích phòng thí nghiệm mở rộng từ cửa sổ (lookback) của chuỗi thời gian sang cửa sổ ngữ cảnh của LLM, nén hội thoại, kho lưu trữ ngoài, chăm sóc ký ức và mã ký ức. Là phần tiếp nối của "Bộ ba chuỗi thời gian".

- Xem tại: https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html
- Cấu trúc: 3 phần × 6 bài = 18 bài và mục lục (bảng cấu trúc: `docs/PLAN_series.md`)
- Đối tượng: nhân viên văn phòng mới tiếp cận AI. Đọc được mà không cần biết mã hay công thức.

| Phần | Bài |
|---|---|
| Phần 1 Ký ức chuỗi thời gian | [1-1 Ngoài cửa sổ là không có](1_1_window_is_memory.vi.html) · [1-2 Tiếng vọng tắt khi nào](1_2_fading_echo.vi.html) · [1-3 Tiếng vọng không tắt](1_3_long_memory.vi.html) · [1-4 Nhớ bằng cách đọc](1_4_reading_state.vi.html) · [1-5 Sổ ghi chú có tẩy](1_5_eraser_notepad.vi.html) · [1-6 Phần 1 đối đầu·tổng kết](1_6_duel_summary.vi.html) |
| Phần 2 Ký ức của LLM | [2-1 Cửa sổ ngữ cảnh = cửa sổ của văn bản](2_1_context_window.vi.html) · [2-2 Mở rộng cửa sổ có đủ không](2_2_bigger_window.vi.html) · [2-3 Ba ngăn ký ức](2_3_three_drawers.vi.html) · [2-4 Nén hội thoại](2_4_compaction.vi.html) · [2-5 Tìm rồi đọc](2_5_retrieval.vi.html) · [2-6 Phần 2 đối đầu·tổng kết](2_6_duel_summary.vi.html) |
| Phần 3 Quản lý ký ức | [3-1 Nên nhớ gì](3_1_what_to_remember.vi.html) · [3-2 Khi nào nên ghi](3_2_when_to_write.vi.html) · [3-3 Chăm sóc ký ức cũ](3_3_maintain.vi.html) · [3-4 Gói vào 16 token](3_4_memorilla.vi.html) · [3-5 Tác tử học từ kinh nghiệm](3_5_agent_experience.vi.html) · [3-6 Đối đầu·tổng kết](3_6_duel_wrapup.vi.html) |

Mỗi trang là một HTML đơn lẻ mở được mà không cần máy chủ hay cài đặt. Các con số thí nghiệm do trình duyệt tự tính từ mô hình minh họa, và bạn có thể tải đồ thị tri thức cùng tài liệu tham khảo ở phần "Gói bản thể học · thư mục" cuối trang. Con số bài báo ở 3-4 và 3-5 là giá trị tác giả báo cáo.

Viết bởi Ahn Sangsun (Giám đốc M-Robo) · https://adminmrobo.github.io/who_am_i/who_am_i.html

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: chọn ở hộp 🌐 Chọn ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="en"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Memory trilogy — How far can an LLM remember?

A lab-commentary series that starts from the time-series lookback window and widens through the LLM's context window, conversation compaction, outside storage, memory upkeep, and memory tokens. It is a sequel to the "Time Series Trilogy."

- View: https://adminmrobo.github.io/llm_memory_trilogy/index.en.html
- Structure: 3 parts × 6 articles = 18 articles, plus an index (plan: `docs/PLAN_series.md`)
- Readers: office workers new to AI. Readable without code or equations.

| Part | Episode |
|---|---|
| Part 1 Memory of Time Series | [1-1 Outside the window is nothing](1_1_window_is_memory.en.html) · [1-2 When does an echo fade?](1_2_fading_echo.en.html) · [1-3 The echo that doesn't fade](1_3_long_memory.en.html) · [1-4 Remembering by reading](1_4_reading_state.en.html) · [1-5 A notepad with an eraser](1_5_eraser_notepad.en.html) · [1-6 Part 1 Showdown and wrap-up](1_6_duel_summary.en.html) |
| Part 2 Memory of LLMs | [2-1 The context window = the text's window](2_1_context_window.en.html) · [2-2 Would a bigger window be enough?](2_2_bigger_window.en.html) · [2-3 Three memory drawers](2_3_three_drawers.en.html) · [2-4 Conversation compaction](2_4_compaction.en.html) · [2-5 Retrieval](2_5_retrieval.en.html) · [2-6 Part 2 Showdown and wrap-up](2_6_duel_summary.en.html) |
| Part 3 Memory Management | [3-1 What to remember](3_1_what_to_remember.en.html) · [3-2 When to write](3_2_when_to_write.en.html) · [3-3 Maintaining stale memory](3_3_maintain.en.html) · [3-4 Fitting into 16 tokens](3_4_memorilla.en.html) · [3-5 Agents that learn from experience](3_5_agent_experience.en.html) · [3-6 Showdown and wrap-up](3_6_duel_wrapup.en.html) |

Each page is a single HTML file that opens without a server or installation. The experimental numbers are computed in the browser from explanatory models, and the "Ontology & bibliography package" at the bottom of each page lets you download the knowledge graph and references. The paper figures in 3-4 and 3-5 are the authors' reported values.

Written by Ahn Sangsun (CEO, M-Robo Inc.) · https://adminmrobo.github.io/who_am_i/who_am_i.html

## Language

This series is available in the original Korean and six foreign-language editions.

- How to choose: pick from the 🌐 language selector in the top menu, or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: on your first visit to a Korean page, if your browser language is supported, it moves you to that language edition. If you open a translated address, it stays there.
- Append `?lang=en` (and so on) to the address to open that language directly.
- Translated files are named in the form `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="en"></a>

# Memory trilogy — How far can an LLM remember?

A lab-commentary series that starts from the time-series lookback window and widens through the LLM's context window, conversation compaction, outside storage, memory upkeep, and memory tokens. It is a sequel to the "Time Series Trilogy."

- View: https://adminmrobo.github.io/llm_memory_trilogy/index.en.html
- Structure: 3 parts × 6 articles = 18 articles, plus an index (plan: `docs/PLAN_series.md`)
- Readers: office workers new to AI. Readable without code or equations.

| Part | Episode |
|---|---|
| Part 1 Memory of Time Series | [1-1 Outside the window is nothing](1_1_window_is_memory.en.html) · [1-2 When does an echo fade?](1_2_fading_echo.en.html) · [1-3 The echo that doesn't fade](1_3_long_memory.en.html) · [1-4 Remembering by reading](1_4_reading_state.en.html) · [1-5 A notepad with an eraser](1_5_eraser_notepad.en.html) · [1-6 Part 1 Showdown and wrap-up](1_6_duel_summary.en.html) |
| Part 2 Memory of LLMs | [2-1 The context window = the text's window](2_1_context_window.en.html) · [2-2 Would a bigger window be enough?](2_2_bigger_window.en.html) · [2-3 Three memory drawers](2_3_three_drawers.en.html) · [2-4 Conversation compaction](2_4_compaction.en.html) · [2-5 Retrieval](2_5_retrieval.en.html) · [2-6 Part 2 Showdown and wrap-up](2_6_duel_summary.en.html) |
| Part 3 Memory Management | [3-1 What to remember](3_1_what_to_remember.en.html) · [3-2 When to write](3_2_when_to_write.en.html) · [3-3 Maintaining stale memory](3_3_maintain.en.html) · [3-4 Fitting into 16 tokens](3_4_memorilla.en.html) · [3-5 Agents that learn from experience](3_5_agent_experience.en.html) · [3-6 Showdown and wrap-up](3_6_duel_wrapup.en.html) |

Each page is a single HTML file that opens without a server or installation. The experimental numbers are computed in the browser from explanatory models, and the "Ontology & bibliography package" at the bottom of each page lets you download the knowledge graph and references. The paper figures in 3-4 and 3-5 are the authors' reported values.

Written by Ahn Sangsun (CEO, M-Robo Inc.) · https://adminmrobo.github.io/who_am_i/who_am_i.html

## Language

This series is available in the original Korean and six foreign-language editions.

- How to choose: pick from the 🌐 language selector in the top menu, or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: on your first visit to a Korean page, if your browser language is supported, it moves you to that language edition. If you open a translated address, it stays there.
- Append `?lang=en` (and so on) to the address to open that language directly.
- Translated files are named in the form `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="zh"></a>

# 记忆三部曲 — LLM 能记住多远？

这是一个研究室解说系列，从时间序列的窗口（lookback）出发，延伸到 LLM 的上下文窗口、对话压缩、外部存储、记忆维护以及记忆词元。是《时间序列三部曲》的续篇。

- 访问：https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html
- 结构：3 部 × 6 篇 = 18 篇，以及目录（结构表：`docs/PLAN_series.md`）
- 读者：初次接触 AI 的上班族。不懂代码与公式也能阅读。

| 部 | 篇 |
|---|---|
| 第 1 部 时间序列的记忆 | [1-1 窗口之外什么都没有](1_1_window_is_memory.zh.html) · [1-2 回声何时消失](1_2_fading_echo.zh.html) · [1-3 不消失的回声](1_3_long_memory.zh.html) · [1-4 边读边记](1_4_reading_state.zh.html) · [1-5 带橡皮擦的备忘录](1_5_eraser_notepad.zh.html) · [1-6 第 1 部 对决与总结](1_6_duel_summary.zh.html) |
| 第 2 部 LLM 的记忆 | [2-1 上下文窗口 = 文字的窗口](2_1_context_window.zh.html) · [2-2 把窗口做大就行吗](2_2_bigger_window.zh.html) · [2-3 记忆的三个抽屉](2_3_three_drawers.zh.html) · [2-4 对话压缩](2_4_compaction.zh.html) · [2-5 翻阅](2_5_retrieval.zh.html) · [2-6 第 2 部 对决与总结](2_6_duel_summary.zh.html) |
| 第 3 部 记忆管理 | [3-1 该记住什么](3_1_what_to_remember.zh.html) · [3-2 何时记下](3_2_when_to_write.zh.html) · [3-3 维护过时的记忆](3_3_maintain.zh.html) · [3-4 装进 16 个词元](3_4_memorilla.zh.html) · [3-5 从经验中学习的智能体](3_5_agent_experience.zh.html) · [3-6 对决与总结](3_6_duel_wrapup.zh.html) |

每个页面都是无需服务器或安装即可打开的单一 HTML。实验数字由浏览器在说明用模型上直接计算，页面末尾的「本体·文献包」可下载知识图谱和参考文献。3-4 与 3-5 的论文数值转录自作者报告。

作者 · 安相善（M-Robo 公司 CEO） · https://adminmrobo.github.io/who_am_i/who_am_i.html

## 语言

本系列提供韩语原版以及 6 种外语版本。

- 选择方法：可从页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会记存在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言是受支持的语言，就会切换到对应语言版。通过翻译版地址进入时则直接打开。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="ja"></a>

# 記憶3部作 — LLMはどこまで覚えていられるか

時系列の窓（lookback）から出発し、LLMの文脈の窓、会話の圧縮、外の保管場所、記憶の手入れ、記憶トークンへと広げていく研究室解説シリーズです。「時系列三部作」の続編です。

- 閲覧：https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html
- 構成：3部 × 6編 = 18編と目次（構成表：`docs/PLAN_series.md`）
- 読者：AIに初めて触れる会社員。コードや数式を知らなくても読めます。

| 部 | 編 |
|---|---|
| 1部 時系列の記憶 | [1-1 窓の外はないもの](1_1_window_is_memory.ja.html) · [1-2 こだまはいつ消えるか](1_2_fading_echo.ja.html) · [1-3 消えないこだま](1_3_long_memory.ja.html) · [1-4 読みながら覚える](1_4_reading_state.ja.html) · [1-5 消しゴム付きのメモ帳](1_5_eraser_notepad.ja.html) · [1-6 1部 対決・まとめ](1_6_duel_summary.ja.html) |
| 2部 LLMの記憶 | [2-1 文脈の窓＝文章の窓](2_1_context_window.ja.html) · [2-2 窓を大きくすれば良いか](2_2_bigger_window.ja.html) · [2-3 記憶の引き出し3つ](2_3_three_drawers.ja.html) · [2-4 会話の圧縮](2_4_compaction.ja.html) · [2-5 取り出し読み](2_5_retrieval.ja.html) · [2-6 2部 対決・まとめ](2_6_duel_summary.ja.html) |
| 3部 記憶の管理 | [3-1 何を覚えるか](3_1_what_to_remember.ja.html) · [3-2 いつ書き残すか](3_2_when_to_write.ja.html) · [3-3 古い記憶の手入れ](3_3_maintain.ja.html) · [3-4 16トークンに収める](3_4_memorilla.ja.html) · [3-5 経験で学ぶエージェント](3_5_agent_experience.ja.html) · [3-6 対決・総まとめ](3_6_duel_wrapup.ja.html) |

各ページは、サーバーや設定なしで開ける単一のHTMLです。実験の数字は説明用のモデルからブラウザが直接計算し、ページ末尾の「オントロジー・書誌パッケージ」からナレッジグラフと参考文献をダウンロードできます。3-4と3-5の論文の数値は著者報告値を写したものです。

文・アン・サンソン（株式会社M-Robo 代表）・https://adminmrobo.github.io/who_am_i/who_am_i.html

## 言語

このシリーズは、韓国語の原本と外国語版6つで読めます。

- 選び方：画面最上部のメニューの🌐言語選択ボックス、または右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語ページに初めて訪れたとき、ブラウザの言語が対応言語であれば、その言語版に切り替わります。翻訳版のアドレスで開いた場合は、そのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="uz"></a>

# Xotira 3-qism — LLM qancha eslay oladi

Vaqt qatorining oynasidan (lookback) boshlab LLM ning kontekst oynasi, suhbat siqish, tashqi ombor, xotirani parvarish qilish va xotira tokenlarigacha kengayib boradigan ilmiy-tahliliy seriya. «Vaqt qatori trilogiyasi» ning davomi.

- Koʻrish: https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html
- Tuzilishi: 3 qism × 6 bob = 18 bob va mundarija (reja: `docs/PLAN_series.md`)
- Oʻquvchi: AI bilan endi tanishayotgan ishchi. Kod va formulani bilmasa ham oʻqiy oladi.

| Bo‘lim | bob |
|---|---|
| 1-qism Vaqt qatorining xotirasi | [1-1 Oyna tashqarisi — yoʻq narsa](1_1_window_is_memory.uz.html) · [1-2 Aks-sado qachon oʻchadi](1_2_fading_echo.uz.html) · [1-3 Oʻchmaydigan aks-sado](1_3_long_memory.uz.html) · [1-4 Oʻqib eslash](1_4_reading_state.uz.html) · [1-5 Oʻchirgichli daftar](1_5_eraser_notepad.uz.html) · [1-6 1-qism bellashuvi va xulosa](1_6_duel_summary.uz.html) |
| 2-qism LLM xotirasi | [2-1 Kontekst oynasi = matn oynasi](2_1_context_window.uz.html) · [2-2 Oynani kattalashtirish yetadimi](2_2_bigger_window.uz.html) · [2-3 Xotiraning uch javoni](2_3_three_drawers.uz.html) · [2-4 Suhbatni siqish](2_4_compaction.uz.html) · [2-5 Qidirib olish](2_5_retrieval.uz.html) · [2-6 2-qism bellashuvi va xulosa](2_6_duel_summary.uz.html) |
| 3-qism Xotirani boshqarish | [3-1 Nimani eslab qolish kerak](3_1_what_to_remember.uz.html) · [3-2 Qachon yozish kerak](3_2_when_to_write.uz.html) · [3-3 Eskirgan xotirani parvarish qilish](3_3_maintain.uz.html) · [3-4 16 ta tokenga sigʻdirish](3_4_memorilla.uz.html) · [3-5 Tajriba orqali oʻrganadigan agent](3_5_agent_experience.uz.html) · [3-6 Bellashuv va yakun](3_6_duel_wrapup.uz.html) |

Har bir sahifa server va oʻrnatishsiz ochiladigan yagona HTML. Tajriba raqamlari tushuntirish modelida brauzer tomonidan hisoblanadi, sahifa oxiridagi «Ontologiya va bibliografiya toʻplami» dan bilimlar grafi va adabiyotlar roʻyxatini yuklab olish mumkin. 3-4 va 3-5 dagi maqola raqamlari muallif bildirgan qiymatlardan olingan.

Muallif · Ahn Sangsun (M-Robo kompaniyasi rahbari) · https://adminmrobo.github.io/who_am_i/who_am_i.html

## Til

Bu seriyani koreys asl nusxasi va 6 ta chet el tilidagi variantda koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlovi yoki oʻng pastdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi marta kirilganda, brauzer tili qoʻllanadigan boʻlsa, oʻsha tildagi variantga oʻtiladi. Tarjima manzili bilan kirilsa, oʻsha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tilli fayl nomi `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Bevosita koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="ru"></a>

# Память, трилогия — Насколько далеко может помнить LLM?

Лабораторная серия комментариев, которая идёт от окна временного ряда (lookback) к окну контекста LLM, сжатию разговора, внешнему хранилищу, уходу за памятью и токенам памяти. Продолжение «Трилогии о временных рядах».

- Открыть: https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html
- Состав: 3 части × 6 статей = 18 статей и оглавление (план: `docs/PLAN_series.md`)
- Читатели: офисные работники, впервые сталкивающиеся с ИИ. Читать можно без кода и формул.

| Часть | Раздел |
|---|---|
| Часть 1 Память временных рядов | [1-1 Вне окна ничего нет](1_1_window_is_memory.ru.html) · [1-2 Когда гаснет эхо](1_2_fading_echo.ru.html) · [1-3 Эхо, которое не гаснет](1_3_long_memory.ru.html) · [1-4 Помнить, читая](1_4_reading_state.ru.html) · [1-5 Блокнот с ластиком](1_5_eraser_notepad.ru.html) · [1-6 Поединок и итоги части 1](1_6_duel_summary.ru.html) |
| Часть 2 Память LLM | [2-1 Окно контекста = окно текста](2_1_context_window.ru.html) · [2-2 Можно ли просто расширить окно?](2_2_bigger_window.ru.html) · [2-3 Три ящика памяти](2_3_three_drawers.ru.html) · [2-4 Сжатие разговора](2_4_compaction.ru.html) · [2-5 Поиск и чтение](2_5_retrieval.ru.html) · [2-6 Поединок и итоги части 2](2_6_duel_summary.ru.html) |
| Часть 3 Управление памятью | [3-1 Что помнить](3_1_what_to_remember.ru.html) · [3-2 Когда записывать](3_2_when_to_write.ru.html) · [3-3 Уход за устаревшей памятью](3_3_maintain.ru.html) · [3-4 Уместить в 16 токенов](3_4_memorilla.ru.html) · [3-5 Агент, который учится на опыте](3_5_agent_experience.ru.html) · [3-6 Поединок и общие итоги](3_6_duel_wrapup.ru.html) |

Каждая страница — один HTML-файл, который открывается без сервера и установки. Цифры опытов вычисляются браузером на учебных моделях; на странице «Пакет онтологии и библиографии» в конце можно скачать граф знаний и список литературы. Цифры статей 3-4 и 3-5 перенесены из отчётов авторов.

Автор · Ан Сансон (генеральный директор M-Robo) · https://adminmrobo.github.io/who_am_i/who_am_i.html

## Язык

Эту серию можно читать на корейском оригинале и на шести переводах.

- Как выбрать: в верхнем меню выберите 🌐 язык или нажмите 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, страница переходит на соответствующий перевод. Если вы открыли адрес перевода, он откроется как есть.
- Добавьте в конец адреса `?lang=en` (или другой код), чтобы открыть нужный язык сразу.
- Файлы переводов имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="vi"></a>

# Bộ ba ký ức — LLM có thể nhớ đến đâu?

Đây là loạt giải thích phòng thí nghiệm mở rộng từ cửa sổ (lookback) của chuỗi thời gian sang cửa sổ ngữ cảnh của LLM, nén hội thoại, kho lưu trữ ngoài, chăm sóc ký ức và mã ký ức. Là phần tiếp nối của "Bộ ba chuỗi thời gian".

- Xem tại: https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html
- Cấu trúc: 3 phần × 6 bài = 18 bài và mục lục (bảng cấu trúc: `docs/PLAN_series.md`)
- Đối tượng: nhân viên văn phòng mới tiếp cận AI. Đọc được mà không cần biết mã hay công thức.

| Phần | Bài |
|---|---|
| Phần 1 Ký ức chuỗi thời gian | [1-1 Ngoài cửa sổ là không có](1_1_window_is_memory.vi.html) · [1-2 Tiếng vọng tắt khi nào](1_2_fading_echo.vi.html) · [1-3 Tiếng vọng không tắt](1_3_long_memory.vi.html) · [1-4 Nhớ bằng cách đọc](1_4_reading_state.vi.html) · [1-5 Sổ ghi chú có tẩy](1_5_eraser_notepad.vi.html) · [1-6 Phần 1 đối đầu·tổng kết](1_6_duel_summary.vi.html) |
| Phần 2 Ký ức của LLM | [2-1 Cửa sổ ngữ cảnh = cửa sổ của văn bản](2_1_context_window.vi.html) · [2-2 Mở rộng cửa sổ có đủ không](2_2_bigger_window.vi.html) · [2-3 Ba ngăn ký ức](2_3_three_drawers.vi.html) · [2-4 Nén hội thoại](2_4_compaction.vi.html) · [2-5 Tìm rồi đọc](2_5_retrieval.vi.html) · [2-6 Phần 2 đối đầu·tổng kết](2_6_duel_summary.vi.html) |
| Phần 3 Quản lý ký ức | [3-1 Nên nhớ gì](3_1_what_to_remember.vi.html) · [3-2 Khi nào nên ghi](3_2_when_to_write.vi.html) · [3-3 Chăm sóc ký ức cũ](3_3_maintain.vi.html) · [3-4 Gói vào 16 token](3_4_memorilla.vi.html) · [3-5 Tác tử học từ kinh nghiệm](3_5_agent_experience.vi.html) · [3-6 Đối đầu·tổng kết](3_6_duel_wrapup.vi.html) |

Mỗi trang là một HTML đơn lẻ mở được mà không cần máy chủ hay cài đặt. Các con số thí nghiệm do trình duyệt tự tính từ mô hình minh họa, và bạn có thể tải đồ thị tri thức cùng tài liệu tham khảo ở phần "Gói bản thể học · thư mục" cuối trang. Con số bài báo ở 3-4 và 3-5 là giá trị tác giả báo cáo.

Viết bởi Ahn Sangsun (Giám đốc M-Robo) · https://adminmrobo.github.io/who_am_i/who_am_i.html

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: chọn ở hộp 🌐 Chọn ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="zh"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 记忆三部曲 — LLM 能记住多远？

这是一个研究室解说系列，从时间序列的窗口（lookback）出发，延伸到 LLM 的上下文窗口、对话压缩、外部存储、记忆维护以及记忆词元。是《时间序列三部曲》的续篇。

- 访问：https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html
- 结构：3 部 × 6 篇 = 18 篇，以及目录（结构表：`docs/PLAN_series.md`）
- 读者：初次接触 AI 的上班族。不懂代码与公式也能阅读。

| 部 | 篇 |
|---|---|
| 第 1 部 时间序列的记忆 | [1-1 窗口之外什么都没有](1_1_window_is_memory.zh.html) · [1-2 回声何时消失](1_2_fading_echo.zh.html) · [1-3 不消失的回声](1_3_long_memory.zh.html) · [1-4 边读边记](1_4_reading_state.zh.html) · [1-5 带橡皮擦的备忘录](1_5_eraser_notepad.zh.html) · [1-6 第 1 部 对决与总结](1_6_duel_summary.zh.html) |
| 第 2 部 LLM 的记忆 | [2-1 上下文窗口 = 文字的窗口](2_1_context_window.zh.html) · [2-2 把窗口做大就行吗](2_2_bigger_window.zh.html) · [2-3 记忆的三个抽屉](2_3_three_drawers.zh.html) · [2-4 对话压缩](2_4_compaction.zh.html) · [2-5 翻阅](2_5_retrieval.zh.html) · [2-6 第 2 部 对决与总结](2_6_duel_summary.zh.html) |
| 第 3 部 记忆管理 | [3-1 该记住什么](3_1_what_to_remember.zh.html) · [3-2 何时记下](3_2_when_to_write.zh.html) · [3-3 维护过时的记忆](3_3_maintain.zh.html) · [3-4 装进 16 个词元](3_4_memorilla.zh.html) · [3-5 从经验中学习的智能体](3_5_agent_experience.zh.html) · [3-6 对决与总结](3_6_duel_wrapup.zh.html) |

每个页面都是无需服务器或安装即可打开的单一 HTML。实验数字由浏览器在说明用模型上直接计算，页面末尾的「本体·文献包」可下载知识图谱和参考文献。3-4 与 3-5 的论文数值转录自作者报告。

作者 · 安相善（M-Robo 公司 CEO） · https://adminmrobo.github.io/who_am_i/who_am_i.html

## 语言

本系列提供韩语原版以及 6 种外语版本。

- 选择方法：可从页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会记存在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言是受支持的语言，就会切换到对应语言版。通过翻译版地址进入时则直接打开。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="en"></a>

# Memory trilogy — How far can an LLM remember?

A lab-commentary series that starts from the time-series lookback window and widens through the LLM's context window, conversation compaction, outside storage, memory upkeep, and memory tokens. It is a sequel to the "Time Series Trilogy."

- View: https://adminmrobo.github.io/llm_memory_trilogy/index.en.html
- Structure: 3 parts × 6 articles = 18 articles, plus an index (plan: `docs/PLAN_series.md`)
- Readers: office workers new to AI. Readable without code or equations.

| Part | Episode |
|---|---|
| Part 1 Memory of Time Series | [1-1 Outside the window is nothing](1_1_window_is_memory.en.html) · [1-2 When does an echo fade?](1_2_fading_echo.en.html) · [1-3 The echo that doesn't fade](1_3_long_memory.en.html) · [1-4 Remembering by reading](1_4_reading_state.en.html) · [1-5 A notepad with an eraser](1_5_eraser_notepad.en.html) · [1-6 Part 1 Showdown and wrap-up](1_6_duel_summary.en.html) |
| Part 2 Memory of LLMs | [2-1 The context window = the text's window](2_1_context_window.en.html) · [2-2 Would a bigger window be enough?](2_2_bigger_window.en.html) · [2-3 Three memory drawers](2_3_three_drawers.en.html) · [2-4 Conversation compaction](2_4_compaction.en.html) · [2-5 Retrieval](2_5_retrieval.en.html) · [2-6 Part 2 Showdown and wrap-up](2_6_duel_summary.en.html) |
| Part 3 Memory Management | [3-1 What to remember](3_1_what_to_remember.en.html) · [3-2 When to write](3_2_when_to_write.en.html) · [3-3 Maintaining stale memory](3_3_maintain.en.html) · [3-4 Fitting into 16 tokens](3_4_memorilla.en.html) · [3-5 Agents that learn from experience](3_5_agent_experience.en.html) · [3-6 Showdown and wrap-up](3_6_duel_wrapup.en.html) |

Each page is a single HTML file that opens without a server or installation. The experimental numbers are computed in the browser from explanatory models, and the "Ontology & bibliography package" at the bottom of each page lets you download the knowledge graph and references. The paper figures in 3-4 and 3-5 are the authors' reported values.

Written by Ahn Sangsun (CEO, M-Robo Inc.) · https://adminmrobo.github.io/who_am_i/who_am_i.html

## Language

This series is available in the original Korean and six foreign-language editions.

- How to choose: pick from the 🌐 language selector in the top menu, or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: on your first visit to a Korean page, if your browser language is supported, it moves you to that language edition. If you open a translated address, it stays there.
- Append `?lang=en` (and so on) to the address to open that language directly.
- Translated files are named in the form `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="zh"></a>

# 记忆三部曲 — LLM 能记住多远？

这是一个研究室解说系列，从时间序列的窗口（lookback）出发，延伸到 LLM 的上下文窗口、对话压缩、外部存储、记忆维护以及记忆词元。是《时间序列三部曲》的续篇。

- 访问：https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html
- 结构：3 部 × 6 篇 = 18 篇，以及目录（结构表：`docs/PLAN_series.md`）
- 读者：初次接触 AI 的上班族。不懂代码与公式也能阅读。

| 部 | 篇 |
|---|---|
| 第 1 部 时间序列的记忆 | [1-1 窗口之外什么都没有](1_1_window_is_memory.zh.html) · [1-2 回声何时消失](1_2_fading_echo.zh.html) · [1-3 不消失的回声](1_3_long_memory.zh.html) · [1-4 边读边记](1_4_reading_state.zh.html) · [1-5 带橡皮擦的备忘录](1_5_eraser_notepad.zh.html) · [1-6 第 1 部 对决与总结](1_6_duel_summary.zh.html) |
| 第 2 部 LLM 的记忆 | [2-1 上下文窗口 = 文字的窗口](2_1_context_window.zh.html) · [2-2 把窗口做大就行吗](2_2_bigger_window.zh.html) · [2-3 记忆的三个抽屉](2_3_three_drawers.zh.html) · [2-4 对话压缩](2_4_compaction.zh.html) · [2-5 翻阅](2_5_retrieval.zh.html) · [2-6 第 2 部 对决与总结](2_6_duel_summary.zh.html) |
| 第 3 部 记忆管理 | [3-1 该记住什么](3_1_what_to_remember.zh.html) · [3-2 何时记下](3_2_when_to_write.zh.html) · [3-3 维护过时的记忆](3_3_maintain.zh.html) · [3-4 装进 16 个词元](3_4_memorilla.zh.html) · [3-5 从经验中学习的智能体](3_5_agent_experience.zh.html) · [3-6 对决与总结](3_6_duel_wrapup.zh.html) |

每个页面都是无需服务器或安装即可打开的单一 HTML。实验数字由浏览器在说明用模型上直接计算，页面末尾的「本体·文献包」可下载知识图谱和参考文献。3-4 与 3-5 的论文数值转录自作者报告。

作者 · 安相善（M-Robo 公司 CEO） · https://adminmrobo.github.io/who_am_i/who_am_i.html

## 语言

本系列提供韩语原版以及 6 种外语版本。

- 选择方法：可从页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会记存在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言是受支持的语言，就会切换到对应语言版。通过翻译版地址进入时则直接打开。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="ja"></a>

# 記憶3部作 — LLMはどこまで覚えていられるか

時系列の窓（lookback）から出発し、LLMの文脈の窓、会話の圧縮、外の保管場所、記憶の手入れ、記憶トークンへと広げていく研究室解説シリーズです。「時系列三部作」の続編です。

- 閲覧：https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html
- 構成：3部 × 6編 = 18編と目次（構成表：`docs/PLAN_series.md`）
- 読者：AIに初めて触れる会社員。コードや数式を知らなくても読めます。

| 部 | 編 |
|---|---|
| 1部 時系列の記憶 | [1-1 窓の外はないもの](1_1_window_is_memory.ja.html) · [1-2 こだまはいつ消えるか](1_2_fading_echo.ja.html) · [1-3 消えないこだま](1_3_long_memory.ja.html) · [1-4 読みながら覚える](1_4_reading_state.ja.html) · [1-5 消しゴム付きのメモ帳](1_5_eraser_notepad.ja.html) · [1-6 1部 対決・まとめ](1_6_duel_summary.ja.html) |
| 2部 LLMの記憶 | [2-1 文脈の窓＝文章の窓](2_1_context_window.ja.html) · [2-2 窓を大きくすれば良いか](2_2_bigger_window.ja.html) · [2-3 記憶の引き出し3つ](2_3_three_drawers.ja.html) · [2-4 会話の圧縮](2_4_compaction.ja.html) · [2-5 取り出し読み](2_5_retrieval.ja.html) · [2-6 2部 対決・まとめ](2_6_duel_summary.ja.html) |
| 3部 記憶の管理 | [3-1 何を覚えるか](3_1_what_to_remember.ja.html) · [3-2 いつ書き残すか](3_2_when_to_write.ja.html) · [3-3 古い記憶の手入れ](3_3_maintain.ja.html) · [3-4 16トークンに収める](3_4_memorilla.ja.html) · [3-5 経験で学ぶエージェント](3_5_agent_experience.ja.html) · [3-6 対決・総まとめ](3_6_duel_wrapup.ja.html) |

各ページは、サーバーや設定なしで開ける単一のHTMLです。実験の数字は説明用のモデルからブラウザが直接計算し、ページ末尾の「オントロジー・書誌パッケージ」からナレッジグラフと参考文献をダウンロードできます。3-4と3-5の論文の数値は著者報告値を写したものです。

文・アン・サンソン（株式会社M-Robo 代表）・https://adminmrobo.github.io/who_am_i/who_am_i.html

## 言語

このシリーズは、韓国語の原本と外国語版6つで読めます。

- 選び方：画面最上部のメニューの🌐言語選択ボックス、または右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語ページに初めて訪れたとき、ブラウザの言語が対応言語であれば、その言語版に切り替わります。翻訳版のアドレスで開いた場合は、そのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="uz"></a>

# Xotira 3-qism — LLM qancha eslay oladi

Vaqt qatorining oynasidan (lookback) boshlab LLM ning kontekst oynasi, suhbat siqish, tashqi ombor, xotirani parvarish qilish va xotira tokenlarigacha kengayib boradigan ilmiy-tahliliy seriya. «Vaqt qatori trilogiyasi» ning davomi.

- Koʻrish: https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html
- Tuzilishi: 3 qism × 6 bob = 18 bob va mundarija (reja: `docs/PLAN_series.md`)
- Oʻquvchi: AI bilan endi tanishayotgan ishchi. Kod va formulani bilmasa ham oʻqiy oladi.

| Bo‘lim | bob |
|---|---|
| 1-qism Vaqt qatorining xotirasi | [1-1 Oyna tashqarisi — yoʻq narsa](1_1_window_is_memory.uz.html) · [1-2 Aks-sado qachon oʻchadi](1_2_fading_echo.uz.html) · [1-3 Oʻchmaydigan aks-sado](1_3_long_memory.uz.html) · [1-4 Oʻqib eslash](1_4_reading_state.uz.html) · [1-5 Oʻchirgichli daftar](1_5_eraser_notepad.uz.html) · [1-6 1-qism bellashuvi va xulosa](1_6_duel_summary.uz.html) |
| 2-qism LLM xotirasi | [2-1 Kontekst oynasi = matn oynasi](2_1_context_window.uz.html) · [2-2 Oynani kattalashtirish yetadimi](2_2_bigger_window.uz.html) · [2-3 Xotiraning uch javoni](2_3_three_drawers.uz.html) · [2-4 Suhbatni siqish](2_4_compaction.uz.html) · [2-5 Qidirib olish](2_5_retrieval.uz.html) · [2-6 2-qism bellashuvi va xulosa](2_6_duel_summary.uz.html) |
| 3-qism Xotirani boshqarish | [3-1 Nimani eslab qolish kerak](3_1_what_to_remember.uz.html) · [3-2 Qachon yozish kerak](3_2_when_to_write.uz.html) · [3-3 Eskirgan xotirani parvarish qilish](3_3_maintain.uz.html) · [3-4 16 ta tokenga sigʻdirish](3_4_memorilla.uz.html) · [3-5 Tajriba orqali oʻrganadigan agent](3_5_agent_experience.uz.html) · [3-6 Bellashuv va yakun](3_6_duel_wrapup.uz.html) |

Har bir sahifa server va oʻrnatishsiz ochiladigan yagona HTML. Tajriba raqamlari tushuntirish modelida brauzer tomonidan hisoblanadi, sahifa oxiridagi «Ontologiya va bibliografiya toʻplami» dan bilimlar grafi va adabiyotlar roʻyxatini yuklab olish mumkin. 3-4 va 3-5 dagi maqola raqamlari muallif bildirgan qiymatlardan olingan.

Muallif · Ahn Sangsun (M-Robo kompaniyasi rahbari) · https://adminmrobo.github.io/who_am_i/who_am_i.html

## Til

Bu seriyani koreys asl nusxasi va 6 ta chet el tilidagi variantda koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlovi yoki oʻng pastdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi marta kirilganda, brauzer tili qoʻllanadigan boʻlsa, oʻsha tildagi variantga oʻtiladi. Tarjima manzili bilan kirilsa, oʻsha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tilli fayl nomi `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Bevosita koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="ru"></a>

# Память, трилогия — Насколько далеко может помнить LLM?

Лабораторная серия комментариев, которая идёт от окна временного ряда (lookback) к окну контекста LLM, сжатию разговора, внешнему хранилищу, уходу за памятью и токенам памяти. Продолжение «Трилогии о временных рядах».

- Открыть: https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html
- Состав: 3 части × 6 статей = 18 статей и оглавление (план: `docs/PLAN_series.md`)
- Читатели: офисные работники, впервые сталкивающиеся с ИИ. Читать можно без кода и формул.

| Часть | Раздел |
|---|---|
| Часть 1 Память временных рядов | [1-1 Вне окна ничего нет](1_1_window_is_memory.ru.html) · [1-2 Когда гаснет эхо](1_2_fading_echo.ru.html) · [1-3 Эхо, которое не гаснет](1_3_long_memory.ru.html) · [1-4 Помнить, читая](1_4_reading_state.ru.html) · [1-5 Блокнот с ластиком](1_5_eraser_notepad.ru.html) · [1-6 Поединок и итоги части 1](1_6_duel_summary.ru.html) |
| Часть 2 Память LLM | [2-1 Окно контекста = окно текста](2_1_context_window.ru.html) · [2-2 Можно ли просто расширить окно?](2_2_bigger_window.ru.html) · [2-3 Три ящика памяти](2_3_three_drawers.ru.html) · [2-4 Сжатие разговора](2_4_compaction.ru.html) · [2-5 Поиск и чтение](2_5_retrieval.ru.html) · [2-6 Поединок и итоги части 2](2_6_duel_summary.ru.html) |
| Часть 3 Управление памятью | [3-1 Что помнить](3_1_what_to_remember.ru.html) · [3-2 Когда записывать](3_2_when_to_write.ru.html) · [3-3 Уход за устаревшей памятью](3_3_maintain.ru.html) · [3-4 Уместить в 16 токенов](3_4_memorilla.ru.html) · [3-5 Агент, который учится на опыте](3_5_agent_experience.ru.html) · [3-6 Поединок и общие итоги](3_6_duel_wrapup.ru.html) |

Каждая страница — один HTML-файл, который открывается без сервера и установки. Цифры опытов вычисляются браузером на учебных моделях; на странице «Пакет онтологии и библиографии» в конце можно скачать граф знаний и список литературы. Цифры статей 3-4 и 3-5 перенесены из отчётов авторов.

Автор · Ан Сансон (генеральный директор M-Robo) · https://adminmrobo.github.io/who_am_i/who_am_i.html

## Язык

Эту серию можно читать на корейском оригинале и на шести переводах.

- Как выбрать: в верхнем меню выберите 🌐 язык или нажмите 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, страница переходит на соответствующий перевод. Если вы открыли адрес перевода, он откроется как есть.
- Добавьте в конец адреса `?lang=en` (или другой код), чтобы открыть нужный язык сразу.
- Файлы переводов имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="vi"></a>

# Bộ ba ký ức — LLM có thể nhớ đến đâu?

Đây là loạt giải thích phòng thí nghiệm mở rộng từ cửa sổ (lookback) của chuỗi thời gian sang cửa sổ ngữ cảnh của LLM, nén hội thoại, kho lưu trữ ngoài, chăm sóc ký ức và mã ký ức. Là phần tiếp nối của "Bộ ba chuỗi thời gian".

- Xem tại: https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html
- Cấu trúc: 3 phần × 6 bài = 18 bài và mục lục (bảng cấu trúc: `docs/PLAN_series.md`)
- Đối tượng: nhân viên văn phòng mới tiếp cận AI. Đọc được mà không cần biết mã hay công thức.

| Phần | Bài |
|---|---|
| Phần 1 Ký ức chuỗi thời gian | [1-1 Ngoài cửa sổ là không có](1_1_window_is_memory.vi.html) · [1-2 Tiếng vọng tắt khi nào](1_2_fading_echo.vi.html) · [1-3 Tiếng vọng không tắt](1_3_long_memory.vi.html) · [1-4 Nhớ bằng cách đọc](1_4_reading_state.vi.html) · [1-5 Sổ ghi chú có tẩy](1_5_eraser_notepad.vi.html) · [1-6 Phần 1 đối đầu·tổng kết](1_6_duel_summary.vi.html) |
| Phần 2 Ký ức của LLM | [2-1 Cửa sổ ngữ cảnh = cửa sổ của văn bản](2_1_context_window.vi.html) · [2-2 Mở rộng cửa sổ có đủ không](2_2_bigger_window.vi.html) · [2-3 Ba ngăn ký ức](2_3_three_drawers.vi.html) · [2-4 Nén hội thoại](2_4_compaction.vi.html) · [2-5 Tìm rồi đọc](2_5_retrieval.vi.html) · [2-6 Phần 2 đối đầu·tổng kết](2_6_duel_summary.vi.html) |
| Phần 3 Quản lý ký ức | [3-1 Nên nhớ gì](3_1_what_to_remember.vi.html) · [3-2 Khi nào nên ghi](3_2_when_to_write.vi.html) · [3-3 Chăm sóc ký ức cũ](3_3_maintain.vi.html) · [3-4 Gói vào 16 token](3_4_memorilla.vi.html) · [3-5 Tác tử học từ kinh nghiệm](3_5_agent_experience.vi.html) · [3-6 Đối đầu·tổng kết](3_6_duel_wrapup.vi.html) |

Mỗi trang là một HTML đơn lẻ mở được mà không cần máy chủ hay cài đặt. Các con số thí nghiệm do trình duyệt tự tính từ mô hình minh họa, và bạn có thể tải đồ thị tri thức cùng tài liệu tham khảo ở phần "Gói bản thể học · thư mục" cuối trang. Con số bài báo ở 3-4 và 3-5 là giá trị tác giả báo cáo.

Viết bởi Ahn Sangsun (Giám đốc M-Robo) · https://adminmrobo.github.io/who_am_i/who_am_i.html

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: chọn ở hộp 🌐 Chọn ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="ja"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 記憶3部作 — LLMはどこまで覚えていられるか

時系列の窓（lookback）から出発し、LLMの文脈の窓、会話の圧縮、外の保管場所、記憶の手入れ、記憶トークンへと広げていく研究室解説シリーズです。「時系列三部作」の続編です。

- 閲覧：https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html
- 構成：3部 × 6編 = 18編と目次（構成表：`docs/PLAN_series.md`）
- 読者：AIに初めて触れる会社員。コードや数式を知らなくても読めます。

| 部 | 編 |
|---|---|
| 1部 時系列の記憶 | [1-1 窓の外はないもの](1_1_window_is_memory.ja.html) · [1-2 こだまはいつ消えるか](1_2_fading_echo.ja.html) · [1-3 消えないこだま](1_3_long_memory.ja.html) · [1-4 読みながら覚える](1_4_reading_state.ja.html) · [1-5 消しゴム付きのメモ帳](1_5_eraser_notepad.ja.html) · [1-6 1部 対決・まとめ](1_6_duel_summary.ja.html) |
| 2部 LLMの記憶 | [2-1 文脈の窓＝文章の窓](2_1_context_window.ja.html) · [2-2 窓を大きくすれば良いか](2_2_bigger_window.ja.html) · [2-3 記憶の引き出し3つ](2_3_three_drawers.ja.html) · [2-4 会話の圧縮](2_4_compaction.ja.html) · [2-5 取り出し読み](2_5_retrieval.ja.html) · [2-6 2部 対決・まとめ](2_6_duel_summary.ja.html) |
| 3部 記憶の管理 | [3-1 何を覚えるか](3_1_what_to_remember.ja.html) · [3-2 いつ書き残すか](3_2_when_to_write.ja.html) · [3-3 古い記憶の手入れ](3_3_maintain.ja.html) · [3-4 16トークンに収める](3_4_memorilla.ja.html) · [3-5 経験で学ぶエージェント](3_5_agent_experience.ja.html) · [3-6 対決・総まとめ](3_6_duel_wrapup.ja.html) |

各ページは、サーバーや設定なしで開ける単一のHTMLです。実験の数字は説明用のモデルからブラウザが直接計算し、ページ末尾の「オントロジー・書誌パッケージ」からナレッジグラフと参考文献をダウンロードできます。3-4と3-5の論文の数値は著者報告値を写したものです。

文・アン・サンソン（株式会社M-Robo 代表）・https://adminmrobo.github.io/who_am_i/who_am_i.html

## 言語

このシリーズは、韓国語の原本と外国語版6つで読めます。

- 選び方：画面最上部のメニューの🌐言語選択ボックス、または右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語ページに初めて訪れたとき、ブラウザの言語が対応言語であれば、その言語版に切り替わります。翻訳版のアドレスで開いた場合は、そのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="en"></a>

# Memory trilogy — How far can an LLM remember?

A lab-commentary series that starts from the time-series lookback window and widens through the LLM's context window, conversation compaction, outside storage, memory upkeep, and memory tokens. It is a sequel to the "Time Series Trilogy."

- View: https://adminmrobo.github.io/llm_memory_trilogy/index.en.html
- Structure: 3 parts × 6 articles = 18 articles, plus an index (plan: `docs/PLAN_series.md`)
- Readers: office workers new to AI. Readable without code or equations.

| Part | Episode |
|---|---|
| Part 1 Memory of Time Series | [1-1 Outside the window is nothing](1_1_window_is_memory.en.html) · [1-2 When does an echo fade?](1_2_fading_echo.en.html) · [1-3 The echo that doesn't fade](1_3_long_memory.en.html) · [1-4 Remembering by reading](1_4_reading_state.en.html) · [1-5 A notepad with an eraser](1_5_eraser_notepad.en.html) · [1-6 Part 1 Showdown and wrap-up](1_6_duel_summary.en.html) |
| Part 2 Memory of LLMs | [2-1 The context window = the text's window](2_1_context_window.en.html) · [2-2 Would a bigger window be enough?](2_2_bigger_window.en.html) · [2-3 Three memory drawers](2_3_three_drawers.en.html) · [2-4 Conversation compaction](2_4_compaction.en.html) · [2-5 Retrieval](2_5_retrieval.en.html) · [2-6 Part 2 Showdown and wrap-up](2_6_duel_summary.en.html) |
| Part 3 Memory Management | [3-1 What to remember](3_1_what_to_remember.en.html) · [3-2 When to write](3_2_when_to_write.en.html) · [3-3 Maintaining stale memory](3_3_maintain.en.html) · [3-4 Fitting into 16 tokens](3_4_memorilla.en.html) · [3-5 Agents that learn from experience](3_5_agent_experience.en.html) · [3-6 Showdown and wrap-up](3_6_duel_wrapup.en.html) |

Each page is a single HTML file that opens without a server or installation. The experimental numbers are computed in the browser from explanatory models, and the "Ontology & bibliography package" at the bottom of each page lets you download the knowledge graph and references. The paper figures in 3-4 and 3-5 are the authors' reported values.

Written by Ahn Sangsun (CEO, M-Robo Inc.) · https://adminmrobo.github.io/who_am_i/who_am_i.html

## Language

This series is available in the original Korean and six foreign-language editions.

- How to choose: pick from the 🌐 language selector in the top menu, or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: on your first visit to a Korean page, if your browser language is supported, it moves you to that language edition. If you open a translated address, it stays there.
- Append `?lang=en` (and so on) to the address to open that language directly.
- Translated files are named in the form `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="zh"></a>

# 记忆三部曲 — LLM 能记住多远？

这是一个研究室解说系列，从时间序列的窗口（lookback）出发，延伸到 LLM 的上下文窗口、对话压缩、外部存储、记忆维护以及记忆词元。是《时间序列三部曲》的续篇。

- 访问：https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html
- 结构：3 部 × 6 篇 = 18 篇，以及目录（结构表：`docs/PLAN_series.md`）
- 读者：初次接触 AI 的上班族。不懂代码与公式也能阅读。

| 部 | 篇 |
|---|---|
| 第 1 部 时间序列的记忆 | [1-1 窗口之外什么都没有](1_1_window_is_memory.zh.html) · [1-2 回声何时消失](1_2_fading_echo.zh.html) · [1-3 不消失的回声](1_3_long_memory.zh.html) · [1-4 边读边记](1_4_reading_state.zh.html) · [1-5 带橡皮擦的备忘录](1_5_eraser_notepad.zh.html) · [1-6 第 1 部 对决与总结](1_6_duel_summary.zh.html) |
| 第 2 部 LLM 的记忆 | [2-1 上下文窗口 = 文字的窗口](2_1_context_window.zh.html) · [2-2 把窗口做大就行吗](2_2_bigger_window.zh.html) · [2-3 记忆的三个抽屉](2_3_three_drawers.zh.html) · [2-4 对话压缩](2_4_compaction.zh.html) · [2-5 翻阅](2_5_retrieval.zh.html) · [2-6 第 2 部 对决与总结](2_6_duel_summary.zh.html) |
| 第 3 部 记忆管理 | [3-1 该记住什么](3_1_what_to_remember.zh.html) · [3-2 何时记下](3_2_when_to_write.zh.html) · [3-3 维护过时的记忆](3_3_maintain.zh.html) · [3-4 装进 16 个词元](3_4_memorilla.zh.html) · [3-5 从经验中学习的智能体](3_5_agent_experience.zh.html) · [3-6 对决与总结](3_6_duel_wrapup.zh.html) |

每个页面都是无需服务器或安装即可打开的单一 HTML。实验数字由浏览器在说明用模型上直接计算，页面末尾的「本体·文献包」可下载知识图谱和参考文献。3-4 与 3-5 的论文数值转录自作者报告。

作者 · 安相善（M-Robo 公司 CEO） · https://adminmrobo.github.io/who_am_i/who_am_i.html

## 语言

本系列提供韩语原版以及 6 种外语版本。

- 选择方法：可从页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会记存在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言是受支持的语言，就会切换到对应语言版。通过翻译版地址进入时则直接打开。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="ja"></a>

# 記憶3部作 — LLMはどこまで覚えていられるか

時系列の窓（lookback）から出発し、LLMの文脈の窓、会話の圧縮、外の保管場所、記憶の手入れ、記憶トークンへと広げていく研究室解説シリーズです。「時系列三部作」の続編です。

- 閲覧：https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html
- 構成：3部 × 6編 = 18編と目次（構成表：`docs/PLAN_series.md`）
- 読者：AIに初めて触れる会社員。コードや数式を知らなくても読めます。

| 部 | 編 |
|---|---|
| 1部 時系列の記憶 | [1-1 窓の外はないもの](1_1_window_is_memory.ja.html) · [1-2 こだまはいつ消えるか](1_2_fading_echo.ja.html) · [1-3 消えないこだま](1_3_long_memory.ja.html) · [1-4 読みながら覚える](1_4_reading_state.ja.html) · [1-5 消しゴム付きのメモ帳](1_5_eraser_notepad.ja.html) · [1-6 1部 対決・まとめ](1_6_duel_summary.ja.html) |
| 2部 LLMの記憶 | [2-1 文脈の窓＝文章の窓](2_1_context_window.ja.html) · [2-2 窓を大きくすれば良いか](2_2_bigger_window.ja.html) · [2-3 記憶の引き出し3つ](2_3_three_drawers.ja.html) · [2-4 会話の圧縮](2_4_compaction.ja.html) · [2-5 取り出し読み](2_5_retrieval.ja.html) · [2-6 2部 対決・まとめ](2_6_duel_summary.ja.html) |
| 3部 記憶の管理 | [3-1 何を覚えるか](3_1_what_to_remember.ja.html) · [3-2 いつ書き残すか](3_2_when_to_write.ja.html) · [3-3 古い記憶の手入れ](3_3_maintain.ja.html) · [3-4 16トークンに収める](3_4_memorilla.ja.html) · [3-5 経験で学ぶエージェント](3_5_agent_experience.ja.html) · [3-6 対決・総まとめ](3_6_duel_wrapup.ja.html) |

各ページは、サーバーや設定なしで開ける単一のHTMLです。実験の数字は説明用のモデルからブラウザが直接計算し、ページ末尾の「オントロジー・書誌パッケージ」からナレッジグラフと参考文献をダウンロードできます。3-4と3-5の論文の数値は著者報告値を写したものです。

文・アン・サンソン（株式会社M-Robo 代表）・https://adminmrobo.github.io/who_am_i/who_am_i.html

## 言語

このシリーズは、韓国語の原本と外国語版6つで読めます。

- 選び方：画面最上部のメニューの🌐言語選択ボックス、または右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語ページに初めて訪れたとき、ブラウザの言語が対応言語であれば、その言語版に切り替わります。翻訳版のアドレスで開いた場合は、そのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="uz"></a>

# Xotira 3-qism — LLM qancha eslay oladi

Vaqt qatorining oynasidan (lookback) boshlab LLM ning kontekst oynasi, suhbat siqish, tashqi ombor, xotirani parvarish qilish va xotira tokenlarigacha kengayib boradigan ilmiy-tahliliy seriya. «Vaqt qatori trilogiyasi» ning davomi.

- Koʻrish: https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html
- Tuzilishi: 3 qism × 6 bob = 18 bob va mundarija (reja: `docs/PLAN_series.md`)
- Oʻquvchi: AI bilan endi tanishayotgan ishchi. Kod va formulani bilmasa ham oʻqiy oladi.

| Bo‘lim | bob |
|---|---|
| 1-qism Vaqt qatorining xotirasi | [1-1 Oyna tashqarisi — yoʻq narsa](1_1_window_is_memory.uz.html) · [1-2 Aks-sado qachon oʻchadi](1_2_fading_echo.uz.html) · [1-3 Oʻchmaydigan aks-sado](1_3_long_memory.uz.html) · [1-4 Oʻqib eslash](1_4_reading_state.uz.html) · [1-5 Oʻchirgichli daftar](1_5_eraser_notepad.uz.html) · [1-6 1-qism bellashuvi va xulosa](1_6_duel_summary.uz.html) |
| 2-qism LLM xotirasi | [2-1 Kontekst oynasi = matn oynasi](2_1_context_window.uz.html) · [2-2 Oynani kattalashtirish yetadimi](2_2_bigger_window.uz.html) · [2-3 Xotiraning uch javoni](2_3_three_drawers.uz.html) · [2-4 Suhbatni siqish](2_4_compaction.uz.html) · [2-5 Qidirib olish](2_5_retrieval.uz.html) · [2-6 2-qism bellashuvi va xulosa](2_6_duel_summary.uz.html) |
| 3-qism Xotirani boshqarish | [3-1 Nimani eslab qolish kerak](3_1_what_to_remember.uz.html) · [3-2 Qachon yozish kerak](3_2_when_to_write.uz.html) · [3-3 Eskirgan xotirani parvarish qilish](3_3_maintain.uz.html) · [3-4 16 ta tokenga sigʻdirish](3_4_memorilla.uz.html) · [3-5 Tajriba orqali oʻrganadigan agent](3_5_agent_experience.uz.html) · [3-6 Bellashuv va yakun](3_6_duel_wrapup.uz.html) |

Har bir sahifa server va oʻrnatishsiz ochiladigan yagona HTML. Tajriba raqamlari tushuntirish modelida brauzer tomonidan hisoblanadi, sahifa oxiridagi «Ontologiya va bibliografiya toʻplami» dan bilimlar grafi va adabiyotlar roʻyxatini yuklab olish mumkin. 3-4 va 3-5 dagi maqola raqamlari muallif bildirgan qiymatlardan olingan.

Muallif · Ahn Sangsun (M-Robo kompaniyasi rahbari) · https://adminmrobo.github.io/who_am_i/who_am_i.html

## Til

Bu seriyani koreys asl nusxasi va 6 ta chet el tilidagi variantda koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlovi yoki oʻng pastdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi marta kirilganda, brauzer tili qoʻllanadigan boʻlsa, oʻsha tildagi variantga oʻtiladi. Tarjima manzili bilan kirilsa, oʻsha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tilli fayl nomi `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Bevosita koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="ru"></a>

# Память, трилогия — Насколько далеко может помнить LLM?

Лабораторная серия комментариев, которая идёт от окна временного ряда (lookback) к окну контекста LLM, сжатию разговора, внешнему хранилищу, уходу за памятью и токенам памяти. Продолжение «Трилогии о временных рядах».

- Открыть: https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html
- Состав: 3 части × 6 статей = 18 статей и оглавление (план: `docs/PLAN_series.md`)
- Читатели: офисные работники, впервые сталкивающиеся с ИИ. Читать можно без кода и формул.

| Часть | Раздел |
|---|---|
| Часть 1 Память временных рядов | [1-1 Вне окна ничего нет](1_1_window_is_memory.ru.html) · [1-2 Когда гаснет эхо](1_2_fading_echo.ru.html) · [1-3 Эхо, которое не гаснет](1_3_long_memory.ru.html) · [1-4 Помнить, читая](1_4_reading_state.ru.html) · [1-5 Блокнот с ластиком](1_5_eraser_notepad.ru.html) · [1-6 Поединок и итоги части 1](1_6_duel_summary.ru.html) |
| Часть 2 Память LLM | [2-1 Окно контекста = окно текста](2_1_context_window.ru.html) · [2-2 Можно ли просто расширить окно?](2_2_bigger_window.ru.html) · [2-3 Три ящика памяти](2_3_three_drawers.ru.html) · [2-4 Сжатие разговора](2_4_compaction.ru.html) · [2-5 Поиск и чтение](2_5_retrieval.ru.html) · [2-6 Поединок и итоги части 2](2_6_duel_summary.ru.html) |
| Часть 3 Управление памятью | [3-1 Что помнить](3_1_what_to_remember.ru.html) · [3-2 Когда записывать](3_2_when_to_write.ru.html) · [3-3 Уход за устаревшей памятью](3_3_maintain.ru.html) · [3-4 Уместить в 16 токенов](3_4_memorilla.ru.html) · [3-5 Агент, который учится на опыте](3_5_agent_experience.ru.html) · [3-6 Поединок и общие итоги](3_6_duel_wrapup.ru.html) |

Каждая страница — один HTML-файл, который открывается без сервера и установки. Цифры опытов вычисляются браузером на учебных моделях; на странице «Пакет онтологии и библиографии» в конце можно скачать граф знаний и список литературы. Цифры статей 3-4 и 3-5 перенесены из отчётов авторов.

Автор · Ан Сансон (генеральный директор M-Robo) · https://adminmrobo.github.io/who_am_i/who_am_i.html

## Язык

Эту серию можно читать на корейском оригинале и на шести переводах.

- Как выбрать: в верхнем меню выберите 🌐 язык или нажмите 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, страница переходит на соответствующий перевод. Если вы открыли адрес перевода, он откроется как есть.
- Добавьте в конец адреса `?lang=en` (или другой код), чтобы открыть нужный язык сразу.
- Файлы переводов имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="vi"></a>

# Bộ ba ký ức — LLM có thể nhớ đến đâu?

Đây là loạt giải thích phòng thí nghiệm mở rộng từ cửa sổ (lookback) của chuỗi thời gian sang cửa sổ ngữ cảnh của LLM, nén hội thoại, kho lưu trữ ngoài, chăm sóc ký ức và mã ký ức. Là phần tiếp nối của "Bộ ba chuỗi thời gian".

- Xem tại: https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html
- Cấu trúc: 3 phần × 6 bài = 18 bài và mục lục (bảng cấu trúc: `docs/PLAN_series.md`)
- Đối tượng: nhân viên văn phòng mới tiếp cận AI. Đọc được mà không cần biết mã hay công thức.

| Phần | Bài |
|---|---|
| Phần 1 Ký ức chuỗi thời gian | [1-1 Ngoài cửa sổ là không có](1_1_window_is_memory.vi.html) · [1-2 Tiếng vọng tắt khi nào](1_2_fading_echo.vi.html) · [1-3 Tiếng vọng không tắt](1_3_long_memory.vi.html) · [1-4 Nhớ bằng cách đọc](1_4_reading_state.vi.html) · [1-5 Sổ ghi chú có tẩy](1_5_eraser_notepad.vi.html) · [1-6 Phần 1 đối đầu·tổng kết](1_6_duel_summary.vi.html) |
| Phần 2 Ký ức của LLM | [2-1 Cửa sổ ngữ cảnh = cửa sổ của văn bản](2_1_context_window.vi.html) · [2-2 Mở rộng cửa sổ có đủ không](2_2_bigger_window.vi.html) · [2-3 Ba ngăn ký ức](2_3_three_drawers.vi.html) · [2-4 Nén hội thoại](2_4_compaction.vi.html) · [2-5 Tìm rồi đọc](2_5_retrieval.vi.html) · [2-6 Phần 2 đối đầu·tổng kết](2_6_duel_summary.vi.html) |
| Phần 3 Quản lý ký ức | [3-1 Nên nhớ gì](3_1_what_to_remember.vi.html) · [3-2 Khi nào nên ghi](3_2_when_to_write.vi.html) · [3-3 Chăm sóc ký ức cũ](3_3_maintain.vi.html) · [3-4 Gói vào 16 token](3_4_memorilla.vi.html) · [3-5 Tác tử học từ kinh nghiệm](3_5_agent_experience.vi.html) · [3-6 Đối đầu·tổng kết](3_6_duel_wrapup.vi.html) |

Mỗi trang là một HTML đơn lẻ mở được mà không cần máy chủ hay cài đặt. Các con số thí nghiệm do trình duyệt tự tính từ mô hình minh họa, và bạn có thể tải đồ thị tri thức cùng tài liệu tham khảo ở phần "Gói bản thể học · thư mục" cuối trang. Con số bài báo ở 3-4 và 3-5 là giá trị tác giả báo cáo.

Viết bởi Ahn Sangsun (Giám đốc M-Robo) · https://adminmrobo.github.io/who_am_i/who_am_i.html

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: chọn ở hộp 🌐 Chọn ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="uz"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Xotira 3-qism — LLM qancha eslay oladi

Vaqt qatorining oynasidan (lookback) boshlab LLM ning kontekst oynasi, suhbat siqish, tashqi ombor, xotirani parvarish qilish va xotira tokenlarigacha kengayib boradigan ilmiy-tahliliy seriya. «Vaqt qatori trilogiyasi» ning davomi.

- Koʻrish: https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html
- Tuzilishi: 3 qism × 6 bob = 18 bob va mundarija (reja: `docs/PLAN_series.md`)
- Oʻquvchi: AI bilan endi tanishayotgan ishchi. Kod va formulani bilmasa ham oʻqiy oladi.

| Bo‘lim | bob |
|---|---|
| 1-qism Vaqt qatorining xotirasi | [1-1 Oyna tashqarisi — yoʻq narsa](1_1_window_is_memory.uz.html) · [1-2 Aks-sado qachon oʻchadi](1_2_fading_echo.uz.html) · [1-3 Oʻchmaydigan aks-sado](1_3_long_memory.uz.html) · [1-4 Oʻqib eslash](1_4_reading_state.uz.html) · [1-5 Oʻchirgichli daftar](1_5_eraser_notepad.uz.html) · [1-6 1-qism bellashuvi va xulosa](1_6_duel_summary.uz.html) |
| 2-qism LLM xotirasi | [2-1 Kontekst oynasi = matn oynasi](2_1_context_window.uz.html) · [2-2 Oynani kattalashtirish yetadimi](2_2_bigger_window.uz.html) · [2-3 Xotiraning uch javoni](2_3_three_drawers.uz.html) · [2-4 Suhbatni siqish](2_4_compaction.uz.html) · [2-5 Qidirib olish](2_5_retrieval.uz.html) · [2-6 2-qism bellashuvi va xulosa](2_6_duel_summary.uz.html) |
| 3-qism Xotirani boshqarish | [3-1 Nimani eslab qolish kerak](3_1_what_to_remember.uz.html) · [3-2 Qachon yozish kerak](3_2_when_to_write.uz.html) · [3-3 Eskirgan xotirani parvarish qilish](3_3_maintain.uz.html) · [3-4 16 ta tokenga sigʻdirish](3_4_memorilla.uz.html) · [3-5 Tajriba orqali oʻrganadigan agent](3_5_agent_experience.uz.html) · [3-6 Bellashuv va yakun](3_6_duel_wrapup.uz.html) |

Har bir sahifa server va oʻrnatishsiz ochiladigan yagona HTML. Tajriba raqamlari tushuntirish modelida brauzer tomonidan hisoblanadi, sahifa oxiridagi «Ontologiya va bibliografiya toʻplami» dan bilimlar grafi va adabiyotlar roʻyxatini yuklab olish mumkin. 3-4 va 3-5 dagi maqola raqamlari muallif bildirgan qiymatlardan olingan.

Muallif · Ahn Sangsun (M-Robo kompaniyasi rahbari) · https://adminmrobo.github.io/who_am_i/who_am_i.html

## Til

Bu seriyani koreys asl nusxasi va 6 ta chet el tilidagi variantda koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlovi yoki oʻng pastdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi marta kirilganda, brauzer tili qoʻllanadigan boʻlsa, oʻsha tildagi variantga oʻtiladi. Tarjima manzili bilan kirilsa, oʻsha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tilli fayl nomi `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Bevosita koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="en"></a>

# Memory trilogy — How far can an LLM remember?

A lab-commentary series that starts from the time-series lookback window and widens through the LLM's context window, conversation compaction, outside storage, memory upkeep, and memory tokens. It is a sequel to the "Time Series Trilogy."

- View: https://adminmrobo.github.io/llm_memory_trilogy/index.en.html
- Structure: 3 parts × 6 articles = 18 articles, plus an index (plan: `docs/PLAN_series.md`)
- Readers: office workers new to AI. Readable without code or equations.

| Part | Episode |
|---|---|
| Part 1 Memory of Time Series | [1-1 Outside the window is nothing](1_1_window_is_memory.en.html) · [1-2 When does an echo fade?](1_2_fading_echo.en.html) · [1-3 The echo that doesn't fade](1_3_long_memory.en.html) · [1-4 Remembering by reading](1_4_reading_state.en.html) · [1-5 A notepad with an eraser](1_5_eraser_notepad.en.html) · [1-6 Part 1 Showdown and wrap-up](1_6_duel_summary.en.html) |
| Part 2 Memory of LLMs | [2-1 The context window = the text's window](2_1_context_window.en.html) · [2-2 Would a bigger window be enough?](2_2_bigger_window.en.html) · [2-3 Three memory drawers](2_3_three_drawers.en.html) · [2-4 Conversation compaction](2_4_compaction.en.html) · [2-5 Retrieval](2_5_retrieval.en.html) · [2-6 Part 2 Showdown and wrap-up](2_6_duel_summary.en.html) |
| Part 3 Memory Management | [3-1 What to remember](3_1_what_to_remember.en.html) · [3-2 When to write](3_2_when_to_write.en.html) · [3-3 Maintaining stale memory](3_3_maintain.en.html) · [3-4 Fitting into 16 tokens](3_4_memorilla.en.html) · [3-5 Agents that learn from experience](3_5_agent_experience.en.html) · [3-6 Showdown and wrap-up](3_6_duel_wrapup.en.html) |

Each page is a single HTML file that opens without a server or installation. The experimental numbers are computed in the browser from explanatory models, and the "Ontology & bibliography package" at the bottom of each page lets you download the knowledge graph and references. The paper figures in 3-4 and 3-5 are the authors' reported values.

Written by Ahn Sangsun (CEO, M-Robo Inc.) · https://adminmrobo.github.io/who_am_i/who_am_i.html

## Language

This series is available in the original Korean and six foreign-language editions.

- How to choose: pick from the 🌐 language selector in the top menu, or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: on your first visit to a Korean page, if your browser language is supported, it moves you to that language edition. If you open a translated address, it stays there.
- Append `?lang=en` (and so on) to the address to open that language directly.
- Translated files are named in the form `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="zh"></a>

# 记忆三部曲 — LLM 能记住多远？

这是一个研究室解说系列，从时间序列的窗口（lookback）出发，延伸到 LLM 的上下文窗口、对话压缩、外部存储、记忆维护以及记忆词元。是《时间序列三部曲》的续篇。

- 访问：https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html
- 结构：3 部 × 6 篇 = 18 篇，以及目录（结构表：`docs/PLAN_series.md`）
- 读者：初次接触 AI 的上班族。不懂代码与公式也能阅读。

| 部 | 篇 |
|---|---|
| 第 1 部 时间序列的记忆 | [1-1 窗口之外什么都没有](1_1_window_is_memory.zh.html) · [1-2 回声何时消失](1_2_fading_echo.zh.html) · [1-3 不消失的回声](1_3_long_memory.zh.html) · [1-4 边读边记](1_4_reading_state.zh.html) · [1-5 带橡皮擦的备忘录](1_5_eraser_notepad.zh.html) · [1-6 第 1 部 对决与总结](1_6_duel_summary.zh.html) |
| 第 2 部 LLM 的记忆 | [2-1 上下文窗口 = 文字的窗口](2_1_context_window.zh.html) · [2-2 把窗口做大就行吗](2_2_bigger_window.zh.html) · [2-3 记忆的三个抽屉](2_3_three_drawers.zh.html) · [2-4 对话压缩](2_4_compaction.zh.html) · [2-5 翻阅](2_5_retrieval.zh.html) · [2-6 第 2 部 对决与总结](2_6_duel_summary.zh.html) |
| 第 3 部 记忆管理 | [3-1 该记住什么](3_1_what_to_remember.zh.html) · [3-2 何时记下](3_2_when_to_write.zh.html) · [3-3 维护过时的记忆](3_3_maintain.zh.html) · [3-4 装进 16 个词元](3_4_memorilla.zh.html) · [3-5 从经验中学习的智能体](3_5_agent_experience.zh.html) · [3-6 对决与总结](3_6_duel_wrapup.zh.html) |

每个页面都是无需服务器或安装即可打开的单一 HTML。实验数字由浏览器在说明用模型上直接计算，页面末尾的「本体·文献包」可下载知识图谱和参考文献。3-4 与 3-5 的论文数值转录自作者报告。

作者 · 安相善（M-Robo 公司 CEO） · https://adminmrobo.github.io/who_am_i/who_am_i.html

## 语言

本系列提供韩语原版以及 6 种外语版本。

- 选择方法：可从页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会记存在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言是受支持的语言，就会切换到对应语言版。通过翻译版地址进入时则直接打开。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="ja"></a>

# 記憶3部作 — LLMはどこまで覚えていられるか

時系列の窓（lookback）から出発し、LLMの文脈の窓、会話の圧縮、外の保管場所、記憶の手入れ、記憶トークンへと広げていく研究室解説シリーズです。「時系列三部作」の続編です。

- 閲覧：https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html
- 構成：3部 × 6編 = 18編と目次（構成表：`docs/PLAN_series.md`）
- 読者：AIに初めて触れる会社員。コードや数式を知らなくても読めます。

| 部 | 編 |
|---|---|
| 1部 時系列の記憶 | [1-1 窓の外はないもの](1_1_window_is_memory.ja.html) · [1-2 こだまはいつ消えるか](1_2_fading_echo.ja.html) · [1-3 消えないこだま](1_3_long_memory.ja.html) · [1-4 読みながら覚える](1_4_reading_state.ja.html) · [1-5 消しゴム付きのメモ帳](1_5_eraser_notepad.ja.html) · [1-6 1部 対決・まとめ](1_6_duel_summary.ja.html) |
| 2部 LLMの記憶 | [2-1 文脈の窓＝文章の窓](2_1_context_window.ja.html) · [2-2 窓を大きくすれば良いか](2_2_bigger_window.ja.html) · [2-3 記憶の引き出し3つ](2_3_three_drawers.ja.html) · [2-4 会話の圧縮](2_4_compaction.ja.html) · [2-5 取り出し読み](2_5_retrieval.ja.html) · [2-6 2部 対決・まとめ](2_6_duel_summary.ja.html) |
| 3部 記憶の管理 | [3-1 何を覚えるか](3_1_what_to_remember.ja.html) · [3-2 いつ書き残すか](3_2_when_to_write.ja.html) · [3-3 古い記憶の手入れ](3_3_maintain.ja.html) · [3-4 16トークンに収める](3_4_memorilla.ja.html) · [3-5 経験で学ぶエージェント](3_5_agent_experience.ja.html) · [3-6 対決・総まとめ](3_6_duel_wrapup.ja.html) |

各ページは、サーバーや設定なしで開ける単一のHTMLです。実験の数字は説明用のモデルからブラウザが直接計算し、ページ末尾の「オントロジー・書誌パッケージ」からナレッジグラフと参考文献をダウンロードできます。3-4と3-5の論文の数値は著者報告値を写したものです。

文・アン・サンソン（株式会社M-Robo 代表）・https://adminmrobo.github.io/who_am_i/who_am_i.html

## 言語

このシリーズは、韓国語の原本と外国語版6つで読めます。

- 選び方：画面最上部のメニューの🌐言語選択ボックス、または右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語ページに初めて訪れたとき、ブラウザの言語が対応言語であれば、その言語版に切り替わります。翻訳版のアドレスで開いた場合は、そのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="uz"></a>

# Xotira 3-qism — LLM qancha eslay oladi

Vaqt qatorining oynasidan (lookback) boshlab LLM ning kontekst oynasi, suhbat siqish, tashqi ombor, xotirani parvarish qilish va xotira tokenlarigacha kengayib boradigan ilmiy-tahliliy seriya. «Vaqt qatori trilogiyasi» ning davomi.

- Koʻrish: https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html
- Tuzilishi: 3 qism × 6 bob = 18 bob va mundarija (reja: `docs/PLAN_series.md`)
- Oʻquvchi: AI bilan endi tanishayotgan ishchi. Kod va formulani bilmasa ham oʻqiy oladi.

| Bo‘lim | bob |
|---|---|
| 1-qism Vaqt qatorining xotirasi | [1-1 Oyna tashqarisi — yoʻq narsa](1_1_window_is_memory.uz.html) · [1-2 Aks-sado qachon oʻchadi](1_2_fading_echo.uz.html) · [1-3 Oʻchmaydigan aks-sado](1_3_long_memory.uz.html) · [1-4 Oʻqib eslash](1_4_reading_state.uz.html) · [1-5 Oʻchirgichli daftar](1_5_eraser_notepad.uz.html) · [1-6 1-qism bellashuvi va xulosa](1_6_duel_summary.uz.html) |
| 2-qism LLM xotirasi | [2-1 Kontekst oynasi = matn oynasi](2_1_context_window.uz.html) · [2-2 Oynani kattalashtirish yetadimi](2_2_bigger_window.uz.html) · [2-3 Xotiraning uch javoni](2_3_three_drawers.uz.html) · [2-4 Suhbatni siqish](2_4_compaction.uz.html) · [2-5 Qidirib olish](2_5_retrieval.uz.html) · [2-6 2-qism bellashuvi va xulosa](2_6_duel_summary.uz.html) |
| 3-qism Xotirani boshqarish | [3-1 Nimani eslab qolish kerak](3_1_what_to_remember.uz.html) · [3-2 Qachon yozish kerak](3_2_when_to_write.uz.html) · [3-3 Eskirgan xotirani parvarish qilish](3_3_maintain.uz.html) · [3-4 16 ta tokenga sigʻdirish](3_4_memorilla.uz.html) · [3-5 Tajriba orqali oʻrganadigan agent](3_5_agent_experience.uz.html) · [3-6 Bellashuv va yakun](3_6_duel_wrapup.uz.html) |

Har bir sahifa server va oʻrnatishsiz ochiladigan yagona HTML. Tajriba raqamlari tushuntirish modelida brauzer tomonidan hisoblanadi, sahifa oxiridagi «Ontologiya va bibliografiya toʻplami» dan bilimlar grafi va adabiyotlar roʻyxatini yuklab olish mumkin. 3-4 va 3-5 dagi maqola raqamlari muallif bildirgan qiymatlardan olingan.

Muallif · Ahn Sangsun (M-Robo kompaniyasi rahbari) · https://adminmrobo.github.io/who_am_i/who_am_i.html

## Til

Bu seriyani koreys asl nusxasi va 6 ta chet el tilidagi variantda koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlovi yoki oʻng pastdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi marta kirilganda, brauzer tili qoʻllanadigan boʻlsa, oʻsha tildagi variantga oʻtiladi. Tarjima manzili bilan kirilsa, oʻsha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tilli fayl nomi `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Bevosita koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="ru"></a>

# Память, трилогия — Насколько далеко может помнить LLM?

Лабораторная серия комментариев, которая идёт от окна временного ряда (lookback) к окну контекста LLM, сжатию разговора, внешнему хранилищу, уходу за памятью и токенам памяти. Продолжение «Трилогии о временных рядах».

- Открыть: https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html
- Состав: 3 части × 6 статей = 18 статей и оглавление (план: `docs/PLAN_series.md`)
- Читатели: офисные работники, впервые сталкивающиеся с ИИ. Читать можно без кода и формул.

| Часть | Раздел |
|---|---|
| Часть 1 Память временных рядов | [1-1 Вне окна ничего нет](1_1_window_is_memory.ru.html) · [1-2 Когда гаснет эхо](1_2_fading_echo.ru.html) · [1-3 Эхо, которое не гаснет](1_3_long_memory.ru.html) · [1-4 Помнить, читая](1_4_reading_state.ru.html) · [1-5 Блокнот с ластиком](1_5_eraser_notepad.ru.html) · [1-6 Поединок и итоги части 1](1_6_duel_summary.ru.html) |
| Часть 2 Память LLM | [2-1 Окно контекста = окно текста](2_1_context_window.ru.html) · [2-2 Можно ли просто расширить окно?](2_2_bigger_window.ru.html) · [2-3 Три ящика памяти](2_3_three_drawers.ru.html) · [2-4 Сжатие разговора](2_4_compaction.ru.html) · [2-5 Поиск и чтение](2_5_retrieval.ru.html) · [2-6 Поединок и итоги части 2](2_6_duel_summary.ru.html) |
| Часть 3 Управление памятью | [3-1 Что помнить](3_1_what_to_remember.ru.html) · [3-2 Когда записывать](3_2_when_to_write.ru.html) · [3-3 Уход за устаревшей памятью](3_3_maintain.ru.html) · [3-4 Уместить в 16 токенов](3_4_memorilla.ru.html) · [3-5 Агент, который учится на опыте](3_5_agent_experience.ru.html) · [3-6 Поединок и общие итоги](3_6_duel_wrapup.ru.html) |

Каждая страница — один HTML-файл, который открывается без сервера и установки. Цифры опытов вычисляются браузером на учебных моделях; на странице «Пакет онтологии и библиографии» в конце можно скачать граф знаний и список литературы. Цифры статей 3-4 и 3-5 перенесены из отчётов авторов.

Автор · Ан Сансон (генеральный директор M-Robo) · https://adminmrobo.github.io/who_am_i/who_am_i.html

## Язык

Эту серию можно читать на корейском оригинале и на шести переводах.

- Как выбрать: в верхнем меню выберите 🌐 язык или нажмите 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, страница переходит на соответствующий перевод. Если вы открыли адрес перевода, он откроется как есть.
- Добавьте в конец адреса `?lang=en` (или другой код), чтобы открыть нужный язык сразу.
- Файлы переводов имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="vi"></a>

# Bộ ba ký ức — LLM có thể nhớ đến đâu?

Đây là loạt giải thích phòng thí nghiệm mở rộng từ cửa sổ (lookback) của chuỗi thời gian sang cửa sổ ngữ cảnh của LLM, nén hội thoại, kho lưu trữ ngoài, chăm sóc ký ức và mã ký ức. Là phần tiếp nối của "Bộ ba chuỗi thời gian".

- Xem tại: https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html
- Cấu trúc: 3 phần × 6 bài = 18 bài và mục lục (bảng cấu trúc: `docs/PLAN_series.md`)
- Đối tượng: nhân viên văn phòng mới tiếp cận AI. Đọc được mà không cần biết mã hay công thức.

| Phần | Bài |
|---|---|
| Phần 1 Ký ức chuỗi thời gian | [1-1 Ngoài cửa sổ là không có](1_1_window_is_memory.vi.html) · [1-2 Tiếng vọng tắt khi nào](1_2_fading_echo.vi.html) · [1-3 Tiếng vọng không tắt](1_3_long_memory.vi.html) · [1-4 Nhớ bằng cách đọc](1_4_reading_state.vi.html) · [1-5 Sổ ghi chú có tẩy](1_5_eraser_notepad.vi.html) · [1-6 Phần 1 đối đầu·tổng kết](1_6_duel_summary.vi.html) |
| Phần 2 Ký ức của LLM | [2-1 Cửa sổ ngữ cảnh = cửa sổ của văn bản](2_1_context_window.vi.html) · [2-2 Mở rộng cửa sổ có đủ không](2_2_bigger_window.vi.html) · [2-3 Ba ngăn ký ức](2_3_three_drawers.vi.html) · [2-4 Nén hội thoại](2_4_compaction.vi.html) · [2-5 Tìm rồi đọc](2_5_retrieval.vi.html) · [2-6 Phần 2 đối đầu·tổng kết](2_6_duel_summary.vi.html) |
| Phần 3 Quản lý ký ức | [3-1 Nên nhớ gì](3_1_what_to_remember.vi.html) · [3-2 Khi nào nên ghi](3_2_when_to_write.vi.html) · [3-3 Chăm sóc ký ức cũ](3_3_maintain.vi.html) · [3-4 Gói vào 16 token](3_4_memorilla.vi.html) · [3-5 Tác tử học từ kinh nghiệm](3_5_agent_experience.vi.html) · [3-6 Đối đầu·tổng kết](3_6_duel_wrapup.vi.html) |

Mỗi trang là một HTML đơn lẻ mở được mà không cần máy chủ hay cài đặt. Các con số thí nghiệm do trình duyệt tự tính từ mô hình minh họa, và bạn có thể tải đồ thị tri thức cùng tài liệu tham khảo ở phần "Gói bản thể học · thư mục" cuối trang. Con số bài báo ở 3-4 và 3-5 là giá trị tác giả báo cáo.

Viết bởi Ahn Sangsun (Giám đốc M-Robo) · https://adminmrobo.github.io/who_am_i/who_am_i.html

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: chọn ở hộp 🌐 Chọn ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="ru"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Память, трилогия — Насколько далеко может помнить LLM?

Лабораторная серия комментариев, которая идёт от окна временного ряда (lookback) к окну контекста LLM, сжатию разговора, внешнему хранилищу, уходу за памятью и токенам памяти. Продолжение «Трилогии о временных рядах».

- Открыть: https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html
- Состав: 3 части × 6 статей = 18 статей и оглавление (план: `docs/PLAN_series.md`)
- Читатели: офисные работники, впервые сталкивающиеся с ИИ. Читать можно без кода и формул.

| Часть | Раздел |
|---|---|
| Часть 1 Память временных рядов | [1-1 Вне окна ничего нет](1_1_window_is_memory.ru.html) · [1-2 Когда гаснет эхо](1_2_fading_echo.ru.html) · [1-3 Эхо, которое не гаснет](1_3_long_memory.ru.html) · [1-4 Помнить, читая](1_4_reading_state.ru.html) · [1-5 Блокнот с ластиком](1_5_eraser_notepad.ru.html) · [1-6 Поединок и итоги части 1](1_6_duel_summary.ru.html) |
| Часть 2 Память LLM | [2-1 Окно контекста = окно текста](2_1_context_window.ru.html) · [2-2 Можно ли просто расширить окно?](2_2_bigger_window.ru.html) · [2-3 Три ящика памяти](2_3_three_drawers.ru.html) · [2-4 Сжатие разговора](2_4_compaction.ru.html) · [2-5 Поиск и чтение](2_5_retrieval.ru.html) · [2-6 Поединок и итоги части 2](2_6_duel_summary.ru.html) |
| Часть 3 Управление памятью | [3-1 Что помнить](3_1_what_to_remember.ru.html) · [3-2 Когда записывать](3_2_when_to_write.ru.html) · [3-3 Уход за устаревшей памятью](3_3_maintain.ru.html) · [3-4 Уместить в 16 токенов](3_4_memorilla.ru.html) · [3-5 Агент, который учится на опыте](3_5_agent_experience.ru.html) · [3-6 Поединок и общие итоги](3_6_duel_wrapup.ru.html) |

Каждая страница — один HTML-файл, который открывается без сервера и установки. Цифры опытов вычисляются браузером на учебных моделях; на странице «Пакет онтологии и библиографии» в конце можно скачать граф знаний и список литературы. Цифры статей 3-4 и 3-5 перенесены из отчётов авторов.

Автор · Ан Сансон (генеральный директор M-Robo) · https://adminmrobo.github.io/who_am_i/who_am_i.html

## Язык

Эту серию можно читать на корейском оригинале и на шести переводах.

- Как выбрать: в верхнем меню выберите 🌐 язык или нажмите 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, страница переходит на соответствующий перевод. Если вы открыли адрес перевода, он откроется как есть.
- Добавьте в конец адреса `?lang=en` (или другой код), чтобы открыть нужный язык сразу.
- Файлы переводов имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="en"></a>

# Memory trilogy — How far can an LLM remember?

A lab-commentary series that starts from the time-series lookback window and widens through the LLM's context window, conversation compaction, outside storage, memory upkeep, and memory tokens. It is a sequel to the "Time Series Trilogy."

- View: https://adminmrobo.github.io/llm_memory_trilogy/index.en.html
- Structure: 3 parts × 6 articles = 18 articles, plus an index (plan: `docs/PLAN_series.md`)
- Readers: office workers new to AI. Readable without code or equations.

| Part | Episode |
|---|---|
| Part 1 Memory of Time Series | [1-1 Outside the window is nothing](1_1_window_is_memory.en.html) · [1-2 When does an echo fade?](1_2_fading_echo.en.html) · [1-3 The echo that doesn't fade](1_3_long_memory.en.html) · [1-4 Remembering by reading](1_4_reading_state.en.html) · [1-5 A notepad with an eraser](1_5_eraser_notepad.en.html) · [1-6 Part 1 Showdown and wrap-up](1_6_duel_summary.en.html) |
| Part 2 Memory of LLMs | [2-1 The context window = the text's window](2_1_context_window.en.html) · [2-2 Would a bigger window be enough?](2_2_bigger_window.en.html) · [2-3 Three memory drawers](2_3_three_drawers.en.html) · [2-4 Conversation compaction](2_4_compaction.en.html) · [2-5 Retrieval](2_5_retrieval.en.html) · [2-6 Part 2 Showdown and wrap-up](2_6_duel_summary.en.html) |
| Part 3 Memory Management | [3-1 What to remember](3_1_what_to_remember.en.html) · [3-2 When to write](3_2_when_to_write.en.html) · [3-3 Maintaining stale memory](3_3_maintain.en.html) · [3-4 Fitting into 16 tokens](3_4_memorilla.en.html) · [3-5 Agents that learn from experience](3_5_agent_experience.en.html) · [3-6 Showdown and wrap-up](3_6_duel_wrapup.en.html) |

Each page is a single HTML file that opens without a server or installation. The experimental numbers are computed in the browser from explanatory models, and the "Ontology & bibliography package" at the bottom of each page lets you download the knowledge graph and references. The paper figures in 3-4 and 3-5 are the authors' reported values.

Written by Ahn Sangsun (CEO, M-Robo Inc.) · https://adminmrobo.github.io/who_am_i/who_am_i.html

## Language

This series is available in the original Korean and six foreign-language editions.

- How to choose: pick from the 🌐 language selector in the top menu, or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: on your first visit to a Korean page, if your browser language is supported, it moves you to that language edition. If you open a translated address, it stays there.
- Append `?lang=en` (and so on) to the address to open that language directly.
- Translated files are named in the form `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="zh"></a>

# 记忆三部曲 — LLM 能记住多远？

这是一个研究室解说系列，从时间序列的窗口（lookback）出发，延伸到 LLM 的上下文窗口、对话压缩、外部存储、记忆维护以及记忆词元。是《时间序列三部曲》的续篇。

- 访问：https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html
- 结构：3 部 × 6 篇 = 18 篇，以及目录（结构表：`docs/PLAN_series.md`）
- 读者：初次接触 AI 的上班族。不懂代码与公式也能阅读。

| 部 | 篇 |
|---|---|
| 第 1 部 时间序列的记忆 | [1-1 窗口之外什么都没有](1_1_window_is_memory.zh.html) · [1-2 回声何时消失](1_2_fading_echo.zh.html) · [1-3 不消失的回声](1_3_long_memory.zh.html) · [1-4 边读边记](1_4_reading_state.zh.html) · [1-5 带橡皮擦的备忘录](1_5_eraser_notepad.zh.html) · [1-6 第 1 部 对决与总结](1_6_duel_summary.zh.html) |
| 第 2 部 LLM 的记忆 | [2-1 上下文窗口 = 文字的窗口](2_1_context_window.zh.html) · [2-2 把窗口做大就行吗](2_2_bigger_window.zh.html) · [2-3 记忆的三个抽屉](2_3_three_drawers.zh.html) · [2-4 对话压缩](2_4_compaction.zh.html) · [2-5 翻阅](2_5_retrieval.zh.html) · [2-6 第 2 部 对决与总结](2_6_duel_summary.zh.html) |
| 第 3 部 记忆管理 | [3-1 该记住什么](3_1_what_to_remember.zh.html) · [3-2 何时记下](3_2_when_to_write.zh.html) · [3-3 维护过时的记忆](3_3_maintain.zh.html) · [3-4 装进 16 个词元](3_4_memorilla.zh.html) · [3-5 从经验中学习的智能体](3_5_agent_experience.zh.html) · [3-6 对决与总结](3_6_duel_wrapup.zh.html) |

每个页面都是无需服务器或安装即可打开的单一 HTML。实验数字由浏览器在说明用模型上直接计算，页面末尾的「本体·文献包」可下载知识图谱和参考文献。3-4 与 3-5 的论文数值转录自作者报告。

作者 · 安相善（M-Robo 公司 CEO） · https://adminmrobo.github.io/who_am_i/who_am_i.html

## 语言

本系列提供韩语原版以及 6 种外语版本。

- 选择方法：可从页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会记存在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言是受支持的语言，就会切换到对应语言版。通过翻译版地址进入时则直接打开。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="ja"></a>

# 記憶3部作 — LLMはどこまで覚えていられるか

時系列の窓（lookback）から出発し、LLMの文脈の窓、会話の圧縮、外の保管場所、記憶の手入れ、記憶トークンへと広げていく研究室解説シリーズです。「時系列三部作」の続編です。

- 閲覧：https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html
- 構成：3部 × 6編 = 18編と目次（構成表：`docs/PLAN_series.md`）
- 読者：AIに初めて触れる会社員。コードや数式を知らなくても読めます。

| 部 | 編 |
|---|---|
| 1部 時系列の記憶 | [1-1 窓の外はないもの](1_1_window_is_memory.ja.html) · [1-2 こだまはいつ消えるか](1_2_fading_echo.ja.html) · [1-3 消えないこだま](1_3_long_memory.ja.html) · [1-4 読みながら覚える](1_4_reading_state.ja.html) · [1-5 消しゴム付きのメモ帳](1_5_eraser_notepad.ja.html) · [1-6 1部 対決・まとめ](1_6_duel_summary.ja.html) |
| 2部 LLMの記憶 | [2-1 文脈の窓＝文章の窓](2_1_context_window.ja.html) · [2-2 窓を大きくすれば良いか](2_2_bigger_window.ja.html) · [2-3 記憶の引き出し3つ](2_3_three_drawers.ja.html) · [2-4 会話の圧縮](2_4_compaction.ja.html) · [2-5 取り出し読み](2_5_retrieval.ja.html) · [2-6 2部 対決・まとめ](2_6_duel_summary.ja.html) |
| 3部 記憶の管理 | [3-1 何を覚えるか](3_1_what_to_remember.ja.html) · [3-2 いつ書き残すか](3_2_when_to_write.ja.html) · [3-3 古い記憶の手入れ](3_3_maintain.ja.html) · [3-4 16トークンに収める](3_4_memorilla.ja.html) · [3-5 経験で学ぶエージェント](3_5_agent_experience.ja.html) · [3-6 対決・総まとめ](3_6_duel_wrapup.ja.html) |

各ページは、サーバーや設定なしで開ける単一のHTMLです。実験の数字は説明用のモデルからブラウザが直接計算し、ページ末尾の「オントロジー・書誌パッケージ」からナレッジグラフと参考文献をダウンロードできます。3-4と3-5の論文の数値は著者報告値を写したものです。

文・アン・サンソン（株式会社M-Robo 代表）・https://adminmrobo.github.io/who_am_i/who_am_i.html

## 言語

このシリーズは、韓国語の原本と外国語版6つで読めます。

- 選び方：画面最上部のメニューの🌐言語選択ボックス、または右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語ページに初めて訪れたとき、ブラウザの言語が対応言語であれば、その言語版に切り替わります。翻訳版のアドレスで開いた場合は、そのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="uz"></a>

# Xotira 3-qism — LLM qancha eslay oladi

Vaqt qatorining oynasidan (lookback) boshlab LLM ning kontekst oynasi, suhbat siqish, tashqi ombor, xotirani parvarish qilish va xotira tokenlarigacha kengayib boradigan ilmiy-tahliliy seriya. «Vaqt qatori trilogiyasi» ning davomi.

- Koʻrish: https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html
- Tuzilishi: 3 qism × 6 bob = 18 bob va mundarija (reja: `docs/PLAN_series.md`)
- Oʻquvchi: AI bilan endi tanishayotgan ishchi. Kod va formulani bilmasa ham oʻqiy oladi.

| Bo‘lim | bob |
|---|---|
| 1-qism Vaqt qatorining xotirasi | [1-1 Oyna tashqarisi — yoʻq narsa](1_1_window_is_memory.uz.html) · [1-2 Aks-sado qachon oʻchadi](1_2_fading_echo.uz.html) · [1-3 Oʻchmaydigan aks-sado](1_3_long_memory.uz.html) · [1-4 Oʻqib eslash](1_4_reading_state.uz.html) · [1-5 Oʻchirgichli daftar](1_5_eraser_notepad.uz.html) · [1-6 1-qism bellashuvi va xulosa](1_6_duel_summary.uz.html) |
| 2-qism LLM xotirasi | [2-1 Kontekst oynasi = matn oynasi](2_1_context_window.uz.html) · [2-2 Oynani kattalashtirish yetadimi](2_2_bigger_window.uz.html) · [2-3 Xotiraning uch javoni](2_3_three_drawers.uz.html) · [2-4 Suhbatni siqish](2_4_compaction.uz.html) · [2-5 Qidirib olish](2_5_retrieval.uz.html) · [2-6 2-qism bellashuvi va xulosa](2_6_duel_summary.uz.html) |
| 3-qism Xotirani boshqarish | [3-1 Nimani eslab qolish kerak](3_1_what_to_remember.uz.html) · [3-2 Qachon yozish kerak](3_2_when_to_write.uz.html) · [3-3 Eskirgan xotirani parvarish qilish](3_3_maintain.uz.html) · [3-4 16 ta tokenga sigʻdirish](3_4_memorilla.uz.html) · [3-5 Tajriba orqali oʻrganadigan agent](3_5_agent_experience.uz.html) · [3-6 Bellashuv va yakun](3_6_duel_wrapup.uz.html) |

Har bir sahifa server va oʻrnatishsiz ochiladigan yagona HTML. Tajriba raqamlari tushuntirish modelida brauzer tomonidan hisoblanadi, sahifa oxiridagi «Ontologiya va bibliografiya toʻplami» dan bilimlar grafi va adabiyotlar roʻyxatini yuklab olish mumkin. 3-4 va 3-5 dagi maqola raqamlari muallif bildirgan qiymatlardan olingan.

Muallif · Ahn Sangsun (M-Robo kompaniyasi rahbari) · https://adminmrobo.github.io/who_am_i/who_am_i.html

## Til

Bu seriyani koreys asl nusxasi va 6 ta chet el tilidagi variantda koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlovi yoki oʻng pastdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi marta kirilganda, brauzer tili qoʻllanadigan boʻlsa, oʻsha tildagi variantga oʻtiladi. Tarjima manzili bilan kirilsa, oʻsha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tilli fayl nomi `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Bevosita koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="ru"></a>

# Память, трилогия — Насколько далеко может помнить LLM?

Лабораторная серия комментариев, которая идёт от окна временного ряда (lookback) к окну контекста LLM, сжатию разговора, внешнему хранилищу, уходу за памятью и токенам памяти. Продолжение «Трилогии о временных рядах».

- Открыть: https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html
- Состав: 3 части × 6 статей = 18 статей и оглавление (план: `docs/PLAN_series.md`)
- Читатели: офисные работники, впервые сталкивающиеся с ИИ. Читать можно без кода и формул.

| Часть | Раздел |
|---|---|
| Часть 1 Память временных рядов | [1-1 Вне окна ничего нет](1_1_window_is_memory.ru.html) · [1-2 Когда гаснет эхо](1_2_fading_echo.ru.html) · [1-3 Эхо, которое не гаснет](1_3_long_memory.ru.html) · [1-4 Помнить, читая](1_4_reading_state.ru.html) · [1-5 Блокнот с ластиком](1_5_eraser_notepad.ru.html) · [1-6 Поединок и итоги части 1](1_6_duel_summary.ru.html) |
| Часть 2 Память LLM | [2-1 Окно контекста = окно текста](2_1_context_window.ru.html) · [2-2 Можно ли просто расширить окно?](2_2_bigger_window.ru.html) · [2-3 Три ящика памяти](2_3_three_drawers.ru.html) · [2-4 Сжатие разговора](2_4_compaction.ru.html) · [2-5 Поиск и чтение](2_5_retrieval.ru.html) · [2-6 Поединок и итоги части 2](2_6_duel_summary.ru.html) |
| Часть 3 Управление памятью | [3-1 Что помнить](3_1_what_to_remember.ru.html) · [3-2 Когда записывать](3_2_when_to_write.ru.html) · [3-3 Уход за устаревшей памятью](3_3_maintain.ru.html) · [3-4 Уместить в 16 токенов](3_4_memorilla.ru.html) · [3-5 Агент, который учится на опыте](3_5_agent_experience.ru.html) · [3-6 Поединок и общие итоги](3_6_duel_wrapup.ru.html) |

Каждая страница — один HTML-файл, который открывается без сервера и установки. Цифры опытов вычисляются браузером на учебных моделях; на странице «Пакет онтологии и библиографии» в конце можно скачать граф знаний и список литературы. Цифры статей 3-4 и 3-5 перенесены из отчётов авторов.

Автор · Ан Сансон (генеральный директор M-Robo) · https://adminmrobo.github.io/who_am_i/who_am_i.html

## Язык

Эту серию можно читать на корейском оригинале и на шести переводах.

- Как выбрать: в верхнем меню выберите 🌐 язык или нажмите 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, страница переходит на соответствующий перевод. Если вы открыли адрес перевода, он откроется как есть.
- Добавьте в конец адреса `?lang=en` (или другой код), чтобы открыть нужный язык сразу.
- Файлы переводов имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="vi"></a>

# Bộ ba ký ức — LLM có thể nhớ đến đâu?

Đây là loạt giải thích phòng thí nghiệm mở rộng từ cửa sổ (lookback) của chuỗi thời gian sang cửa sổ ngữ cảnh của LLM, nén hội thoại, kho lưu trữ ngoài, chăm sóc ký ức và mã ký ức. Là phần tiếp nối của "Bộ ba chuỗi thời gian".

- Xem tại: https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html
- Cấu trúc: 3 phần × 6 bài = 18 bài và mục lục (bảng cấu trúc: `docs/PLAN_series.md`)
- Đối tượng: nhân viên văn phòng mới tiếp cận AI. Đọc được mà không cần biết mã hay công thức.

| Phần | Bài |
|---|---|
| Phần 1 Ký ức chuỗi thời gian | [1-1 Ngoài cửa sổ là không có](1_1_window_is_memory.vi.html) · [1-2 Tiếng vọng tắt khi nào](1_2_fading_echo.vi.html) · [1-3 Tiếng vọng không tắt](1_3_long_memory.vi.html) · [1-4 Nhớ bằng cách đọc](1_4_reading_state.vi.html) · [1-5 Sổ ghi chú có tẩy](1_5_eraser_notepad.vi.html) · [1-6 Phần 1 đối đầu·tổng kết](1_6_duel_summary.vi.html) |
| Phần 2 Ký ức của LLM | [2-1 Cửa sổ ngữ cảnh = cửa sổ của văn bản](2_1_context_window.vi.html) · [2-2 Mở rộng cửa sổ có đủ không](2_2_bigger_window.vi.html) · [2-3 Ba ngăn ký ức](2_3_three_drawers.vi.html) · [2-4 Nén hội thoại](2_4_compaction.vi.html) · [2-5 Tìm rồi đọc](2_5_retrieval.vi.html) · [2-6 Phần 2 đối đầu·tổng kết](2_6_duel_summary.vi.html) |
| Phần 3 Quản lý ký ức | [3-1 Nên nhớ gì](3_1_what_to_remember.vi.html) · [3-2 Khi nào nên ghi](3_2_when_to_write.vi.html) · [3-3 Chăm sóc ký ức cũ](3_3_maintain.vi.html) · [3-4 Gói vào 16 token](3_4_memorilla.vi.html) · [3-5 Tác tử học từ kinh nghiệm](3_5_agent_experience.vi.html) · [3-6 Đối đầu·tổng kết](3_6_duel_wrapup.vi.html) |

Mỗi trang là một HTML đơn lẻ mở được mà không cần máy chủ hay cài đặt. Các con số thí nghiệm do trình duyệt tự tính từ mô hình minh họa, và bạn có thể tải đồ thị tri thức cùng tài liệu tham khảo ở phần "Gói bản thể học · thư mục" cuối trang. Con số bài báo ở 3-4 và 3-5 là giá trị tác giả báo cáo.

Viết bởi Ahn Sangsun (Giám đốc M-Robo) · https://adminmrobo.github.io/who_am_i/who_am_i.html

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: chọn ở hộp 🌐 Chọn ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="vi"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Bộ ba ký ức — LLM có thể nhớ đến đâu?

Đây là loạt giải thích phòng thí nghiệm mở rộng từ cửa sổ (lookback) của chuỗi thời gian sang cửa sổ ngữ cảnh của LLM, nén hội thoại, kho lưu trữ ngoài, chăm sóc ký ức và mã ký ức. Là phần tiếp nối của "Bộ ba chuỗi thời gian".

- Xem tại: https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html
- Cấu trúc: 3 phần × 6 bài = 18 bài và mục lục (bảng cấu trúc: `docs/PLAN_series.md`)
- Đối tượng: nhân viên văn phòng mới tiếp cận AI. Đọc được mà không cần biết mã hay công thức.

| Phần | Bài |
|---|---|
| Phần 1 Ký ức chuỗi thời gian | [1-1 Ngoài cửa sổ là không có](1_1_window_is_memory.vi.html) · [1-2 Tiếng vọng tắt khi nào](1_2_fading_echo.vi.html) · [1-3 Tiếng vọng không tắt](1_3_long_memory.vi.html) · [1-4 Nhớ bằng cách đọc](1_4_reading_state.vi.html) · [1-5 Sổ ghi chú có tẩy](1_5_eraser_notepad.vi.html) · [1-6 Phần 1 đối đầu·tổng kết](1_6_duel_summary.vi.html) |
| Phần 2 Ký ức của LLM | [2-1 Cửa sổ ngữ cảnh = cửa sổ của văn bản](2_1_context_window.vi.html) · [2-2 Mở rộng cửa sổ có đủ không](2_2_bigger_window.vi.html) · [2-3 Ba ngăn ký ức](2_3_three_drawers.vi.html) · [2-4 Nén hội thoại](2_4_compaction.vi.html) · [2-5 Tìm rồi đọc](2_5_retrieval.vi.html) · [2-6 Phần 2 đối đầu·tổng kết](2_6_duel_summary.vi.html) |
| Phần 3 Quản lý ký ức | [3-1 Nên nhớ gì](3_1_what_to_remember.vi.html) · [3-2 Khi nào nên ghi](3_2_when_to_write.vi.html) · [3-3 Chăm sóc ký ức cũ](3_3_maintain.vi.html) · [3-4 Gói vào 16 token](3_4_memorilla.vi.html) · [3-5 Tác tử học từ kinh nghiệm](3_5_agent_experience.vi.html) · [3-6 Đối đầu·tổng kết](3_6_duel_wrapup.vi.html) |

Mỗi trang là một HTML đơn lẻ mở được mà không cần máy chủ hay cài đặt. Các con số thí nghiệm do trình duyệt tự tính từ mô hình minh họa, và bạn có thể tải đồ thị tri thức cùng tài liệu tham khảo ở phần "Gói bản thể học · thư mục" cuối trang. Con số bài báo ở 3-4 và 3-5 là giá trị tác giả báo cáo.

Viết bởi Ahn Sangsun (Giám đốc M-Robo) · https://adminmrobo.github.io/who_am_i/who_am_i.html

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: chọn ở hộp 🌐 Chọn ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="en"></a>

# Memory trilogy — How far can an LLM remember?

A lab-commentary series that starts from the time-series lookback window and widens through the LLM's context window, conversation compaction, outside storage, memory upkeep, and memory tokens. It is a sequel to the "Time Series Trilogy."

- View: https://adminmrobo.github.io/llm_memory_trilogy/index.en.html
- Structure: 3 parts × 6 articles = 18 articles, plus an index (plan: `docs/PLAN_series.md`)
- Readers: office workers new to AI. Readable without code or equations.

| Part | Episode |
|---|---|
| Part 1 Memory of Time Series | [1-1 Outside the window is nothing](1_1_window_is_memory.en.html) · [1-2 When does an echo fade?](1_2_fading_echo.en.html) · [1-3 The echo that doesn't fade](1_3_long_memory.en.html) · [1-4 Remembering by reading](1_4_reading_state.en.html) · [1-5 A notepad with an eraser](1_5_eraser_notepad.en.html) · [1-6 Part 1 Showdown and wrap-up](1_6_duel_summary.en.html) |
| Part 2 Memory of LLMs | [2-1 The context window = the text's window](2_1_context_window.en.html) · [2-2 Would a bigger window be enough?](2_2_bigger_window.en.html) · [2-3 Three memory drawers](2_3_three_drawers.en.html) · [2-4 Conversation compaction](2_4_compaction.en.html) · [2-5 Retrieval](2_5_retrieval.en.html) · [2-6 Part 2 Showdown and wrap-up](2_6_duel_summary.en.html) |
| Part 3 Memory Management | [3-1 What to remember](3_1_what_to_remember.en.html) · [3-2 When to write](3_2_when_to_write.en.html) · [3-3 Maintaining stale memory](3_3_maintain.en.html) · [3-4 Fitting into 16 tokens](3_4_memorilla.en.html) · [3-5 Agents that learn from experience](3_5_agent_experience.en.html) · [3-6 Showdown and wrap-up](3_6_duel_wrapup.en.html) |

Each page is a single HTML file that opens without a server or installation. The experimental numbers are computed in the browser from explanatory models, and the "Ontology & bibliography package" at the bottom of each page lets you download the knowledge graph and references. The paper figures in 3-4 and 3-5 are the authors' reported values.

Written by Ahn Sangsun (CEO, M-Robo Inc.) · https://adminmrobo.github.io/who_am_i/who_am_i.html

## Language

This series is available in the original Korean and six foreign-language editions.

- How to choose: pick from the 🌐 language selector in the top menu, or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: on your first visit to a Korean page, if your browser language is supported, it moves you to that language edition. If you open a translated address, it stays there.
- Append `?lang=en` (and so on) to the address to open that language directly.
- Translated files are named in the form `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="zh"></a>

# 记忆三部曲 — LLM 能记住多远？

这是一个研究室解说系列，从时间序列的窗口（lookback）出发，延伸到 LLM 的上下文窗口、对话压缩、外部存储、记忆维护以及记忆词元。是《时间序列三部曲》的续篇。

- 访问：https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html
- 结构：3 部 × 6 篇 = 18 篇，以及目录（结构表：`docs/PLAN_series.md`）
- 读者：初次接触 AI 的上班族。不懂代码与公式也能阅读。

| 部 | 篇 |
|---|---|
| 第 1 部 时间序列的记忆 | [1-1 窗口之外什么都没有](1_1_window_is_memory.zh.html) · [1-2 回声何时消失](1_2_fading_echo.zh.html) · [1-3 不消失的回声](1_3_long_memory.zh.html) · [1-4 边读边记](1_4_reading_state.zh.html) · [1-5 带橡皮擦的备忘录](1_5_eraser_notepad.zh.html) · [1-6 第 1 部 对决与总结](1_6_duel_summary.zh.html) |
| 第 2 部 LLM 的记忆 | [2-1 上下文窗口 = 文字的窗口](2_1_context_window.zh.html) · [2-2 把窗口做大就行吗](2_2_bigger_window.zh.html) · [2-3 记忆的三个抽屉](2_3_three_drawers.zh.html) · [2-4 对话压缩](2_4_compaction.zh.html) · [2-5 翻阅](2_5_retrieval.zh.html) · [2-6 第 2 部 对决与总结](2_6_duel_summary.zh.html) |
| 第 3 部 记忆管理 | [3-1 该记住什么](3_1_what_to_remember.zh.html) · [3-2 何时记下](3_2_when_to_write.zh.html) · [3-3 维护过时的记忆](3_3_maintain.zh.html) · [3-4 装进 16 个词元](3_4_memorilla.zh.html) · [3-5 从经验中学习的智能体](3_5_agent_experience.zh.html) · [3-6 对决与总结](3_6_duel_wrapup.zh.html) |

每个页面都是无需服务器或安装即可打开的单一 HTML。实验数字由浏览器在说明用模型上直接计算，页面末尾的「本体·文献包」可下载知识图谱和参考文献。3-4 与 3-5 的论文数值转录自作者报告。

作者 · 安相善（M-Robo 公司 CEO） · https://adminmrobo.github.io/who_am_i/who_am_i.html

## 语言

本系列提供韩语原版以及 6 种外语版本。

- 选择方法：可从页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会记存在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言是受支持的语言，就会切换到对应语言版。通过翻译版地址进入时则直接打开。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="ja"></a>

# 記憶3部作 — LLMはどこまで覚えていられるか

時系列の窓（lookback）から出発し、LLMの文脈の窓、会話の圧縮、外の保管場所、記憶の手入れ、記憶トークンへと広げていく研究室解説シリーズです。「時系列三部作」の続編です。

- 閲覧：https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html
- 構成：3部 × 6編 = 18編と目次（構成表：`docs/PLAN_series.md`）
- 読者：AIに初めて触れる会社員。コードや数式を知らなくても読めます。

| 部 | 編 |
|---|---|
| 1部 時系列の記憶 | [1-1 窓の外はないもの](1_1_window_is_memory.ja.html) · [1-2 こだまはいつ消えるか](1_2_fading_echo.ja.html) · [1-3 消えないこだま](1_3_long_memory.ja.html) · [1-4 読みながら覚える](1_4_reading_state.ja.html) · [1-5 消しゴム付きのメモ帳](1_5_eraser_notepad.ja.html) · [1-6 1部 対決・まとめ](1_6_duel_summary.ja.html) |
| 2部 LLMの記憶 | [2-1 文脈の窓＝文章の窓](2_1_context_window.ja.html) · [2-2 窓を大きくすれば良いか](2_2_bigger_window.ja.html) · [2-3 記憶の引き出し3つ](2_3_three_drawers.ja.html) · [2-4 会話の圧縮](2_4_compaction.ja.html) · [2-5 取り出し読み](2_5_retrieval.ja.html) · [2-6 2部 対決・まとめ](2_6_duel_summary.ja.html) |
| 3部 記憶の管理 | [3-1 何を覚えるか](3_1_what_to_remember.ja.html) · [3-2 いつ書き残すか](3_2_when_to_write.ja.html) · [3-3 古い記憶の手入れ](3_3_maintain.ja.html) · [3-4 16トークンに収める](3_4_memorilla.ja.html) · [3-5 経験で学ぶエージェント](3_5_agent_experience.ja.html) · [3-6 対決・総まとめ](3_6_duel_wrapup.ja.html) |

各ページは、サーバーや設定なしで開ける単一のHTMLです。実験の数字は説明用のモデルからブラウザが直接計算し、ページ末尾の「オントロジー・書誌パッケージ」からナレッジグラフと参考文献をダウンロードできます。3-4と3-5の論文の数値は著者報告値を写したものです。

文・アン・サンソン（株式会社M-Robo 代表）・https://adminmrobo.github.io/who_am_i/who_am_i.html

## 言語

このシリーズは、韓国語の原本と外国語版6つで読めます。

- 選び方：画面最上部のメニューの🌐言語選択ボックス、または右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語ページに初めて訪れたとき、ブラウザの言語が対応言語であれば、その言語版に切り替わります。翻訳版のアドレスで開いた場合は、そのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="uz"></a>

# Xotira 3-qism — LLM qancha eslay oladi

Vaqt qatorining oynasidan (lookback) boshlab LLM ning kontekst oynasi, suhbat siqish, tashqi ombor, xotirani parvarish qilish va xotira tokenlarigacha kengayib boradigan ilmiy-tahliliy seriya. «Vaqt qatori trilogiyasi» ning davomi.

- Koʻrish: https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html
- Tuzilishi: 3 qism × 6 bob = 18 bob va mundarija (reja: `docs/PLAN_series.md`)
- Oʻquvchi: AI bilan endi tanishayotgan ishchi. Kod va formulani bilmasa ham oʻqiy oladi.

| Bo‘lim | bob |
|---|---|
| 1-qism Vaqt qatorining xotirasi | [1-1 Oyna tashqarisi — yoʻq narsa](1_1_window_is_memory.uz.html) · [1-2 Aks-sado qachon oʻchadi](1_2_fading_echo.uz.html) · [1-3 Oʻchmaydigan aks-sado](1_3_long_memory.uz.html) · [1-4 Oʻqib eslash](1_4_reading_state.uz.html) · [1-5 Oʻchirgichli daftar](1_5_eraser_notepad.uz.html) · [1-6 1-qism bellashuvi va xulosa](1_6_duel_summary.uz.html) |
| 2-qism LLM xotirasi | [2-1 Kontekst oynasi = matn oynasi](2_1_context_window.uz.html) · [2-2 Oynani kattalashtirish yetadimi](2_2_bigger_window.uz.html) · [2-3 Xotiraning uch javoni](2_3_three_drawers.uz.html) · [2-4 Suhbatni siqish](2_4_compaction.uz.html) · [2-5 Qidirib olish](2_5_retrieval.uz.html) · [2-6 2-qism bellashuvi va xulosa](2_6_duel_summary.uz.html) |
| 3-qism Xotirani boshqarish | [3-1 Nimani eslab qolish kerak](3_1_what_to_remember.uz.html) · [3-2 Qachon yozish kerak](3_2_when_to_write.uz.html) · [3-3 Eskirgan xotirani parvarish qilish](3_3_maintain.uz.html) · [3-4 16 ta tokenga sigʻdirish](3_4_memorilla.uz.html) · [3-5 Tajriba orqali oʻrganadigan agent](3_5_agent_experience.uz.html) · [3-6 Bellashuv va yakun](3_6_duel_wrapup.uz.html) |

Har bir sahifa server va oʻrnatishsiz ochiladigan yagona HTML. Tajriba raqamlari tushuntirish modelida brauzer tomonidan hisoblanadi, sahifa oxiridagi «Ontologiya va bibliografiya toʻplami» dan bilimlar grafi va adabiyotlar roʻyxatini yuklab olish mumkin. 3-4 va 3-5 dagi maqola raqamlari muallif bildirgan qiymatlardan olingan.

Muallif · Ahn Sangsun (M-Robo kompaniyasi rahbari) · https://adminmrobo.github.io/who_am_i/who_am_i.html

## Til

Bu seriyani koreys asl nusxasi va 6 ta chet el tilidagi variantda koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlovi yoki oʻng pastdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi marta kirilganda, brauzer tili qoʻllanadigan boʻlsa, oʻsha tildagi variantga oʻtiladi. Tarjima manzili bilan kirilsa, oʻsha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tilli fayl nomi `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Bevosita koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="ru"></a>

# Память, трилогия — Насколько далеко может помнить LLM?

Лабораторная серия комментариев, которая идёт от окна временного ряда (lookback) к окну контекста LLM, сжатию разговора, внешнему хранилищу, уходу за памятью и токенам памяти. Продолжение «Трилогии о временных рядах».

- Открыть: https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html
- Состав: 3 части × 6 статей = 18 статей и оглавление (план: `docs/PLAN_series.md`)
- Читатели: офисные работники, впервые сталкивающиеся с ИИ. Читать можно без кода и формул.

| Часть | Раздел |
|---|---|
| Часть 1 Память временных рядов | [1-1 Вне окна ничего нет](1_1_window_is_memory.ru.html) · [1-2 Когда гаснет эхо](1_2_fading_echo.ru.html) · [1-3 Эхо, которое не гаснет](1_3_long_memory.ru.html) · [1-4 Помнить, читая](1_4_reading_state.ru.html) · [1-5 Блокнот с ластиком](1_5_eraser_notepad.ru.html) · [1-6 Поединок и итоги части 1](1_6_duel_summary.ru.html) |
| Часть 2 Память LLM | [2-1 Окно контекста = окно текста](2_1_context_window.ru.html) · [2-2 Можно ли просто расширить окно?](2_2_bigger_window.ru.html) · [2-3 Три ящика памяти](2_3_three_drawers.ru.html) · [2-4 Сжатие разговора](2_4_compaction.ru.html) · [2-5 Поиск и чтение](2_5_retrieval.ru.html) · [2-6 Поединок и итоги части 2](2_6_duel_summary.ru.html) |
| Часть 3 Управление памятью | [3-1 Что помнить](3_1_what_to_remember.ru.html) · [3-2 Когда записывать](3_2_when_to_write.ru.html) · [3-3 Уход за устаревшей памятью](3_3_maintain.ru.html) · [3-4 Уместить в 16 токенов](3_4_memorilla.ru.html) · [3-5 Агент, который учится на опыте](3_5_agent_experience.ru.html) · [3-6 Поединок и общие итоги](3_6_duel_wrapup.ru.html) |

Каждая страница — один HTML-файл, который открывается без сервера и установки. Цифры опытов вычисляются браузером на учебных моделях; на странице «Пакет онтологии и библиографии» в конце можно скачать граф знаний и список литературы. Цифры статей 3-4 и 3-5 перенесены из отчётов авторов.

Автор · Ан Сансон (генеральный директор M-Robo) · https://adminmrobo.github.io/who_am_i/who_am_i.html

## Язык

Эту серию можно читать на корейском оригинале и на шести переводах.

- Как выбрать: в верхнем меню выберите 🌐 язык или нажмите 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, страница переходит на соответствующий перевод. Если вы открыли адрес перевода, он откроется как есть.
- Добавьте в конец адреса `?lang=en` (или другой код), чтобы открыть нужный язык сразу.
- Файлы переводов имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="vi"></a>

# Bộ ba ký ức — LLM có thể nhớ đến đâu?

Đây là loạt giải thích phòng thí nghiệm mở rộng từ cửa sổ (lookback) của chuỗi thời gian sang cửa sổ ngữ cảnh của LLM, nén hội thoại, kho lưu trữ ngoài, chăm sóc ký ức và mã ký ức. Là phần tiếp nối của "Bộ ba chuỗi thời gian".

- Xem tại: https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html
- Cấu trúc: 3 phần × 6 bài = 18 bài và mục lục (bảng cấu trúc: `docs/PLAN_series.md`)
- Đối tượng: nhân viên văn phòng mới tiếp cận AI. Đọc được mà không cần biết mã hay công thức.

| Phần | Bài |
|---|---|
| Phần 1 Ký ức chuỗi thời gian | [1-1 Ngoài cửa sổ là không có](1_1_window_is_memory.vi.html) · [1-2 Tiếng vọng tắt khi nào](1_2_fading_echo.vi.html) · [1-3 Tiếng vọng không tắt](1_3_long_memory.vi.html) · [1-4 Nhớ bằng cách đọc](1_4_reading_state.vi.html) · [1-5 Sổ ghi chú có tẩy](1_5_eraser_notepad.vi.html) · [1-6 Phần 1 đối đầu·tổng kết](1_6_duel_summary.vi.html) |
| Phần 2 Ký ức của LLM | [2-1 Cửa sổ ngữ cảnh = cửa sổ của văn bản](2_1_context_window.vi.html) · [2-2 Mở rộng cửa sổ có đủ không](2_2_bigger_window.vi.html) · [2-3 Ba ngăn ký ức](2_3_three_drawers.vi.html) · [2-4 Nén hội thoại](2_4_compaction.vi.html) · [2-5 Tìm rồi đọc](2_5_retrieval.vi.html) · [2-6 Phần 2 đối đầu·tổng kết](2_6_duel_summary.vi.html) |
| Phần 3 Quản lý ký ức | [3-1 Nên nhớ gì](3_1_what_to_remember.vi.html) · [3-2 Khi nào nên ghi](3_2_when_to_write.vi.html) · [3-3 Chăm sóc ký ức cũ](3_3_maintain.vi.html) · [3-4 Gói vào 16 token](3_4_memorilla.vi.html) · [3-5 Tác tử học từ kinh nghiệm](3_5_agent_experience.vi.html) · [3-6 Đối đầu·tổng kết](3_6_duel_wrapup.vi.html) |

Mỗi trang là một HTML đơn lẻ mở được mà không cần máy chủ hay cài đặt. Các con số thí nghiệm do trình duyệt tự tính từ mô hình minh họa, và bạn có thể tải đồ thị tri thức cùng tài liệu tham khảo ở phần "Gói bản thể học · thư mục" cuối trang. Con số bài báo ở 3-4 và 3-5 là giá trị tác giả báo cáo.

Viết bởi Ahn Sangsun (Giám đốc M-Robo) · https://adminmrobo.github.io/who_am_i/who_am_i.html

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: chọn ở hộp 🌐 Chọn ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/llm_memory_trilogy/index.vi.html) |
<!-- /i18n:langtable -->
