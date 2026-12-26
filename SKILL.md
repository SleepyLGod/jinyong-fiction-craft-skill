---
name: jinyong-fiction-craft
description: "基于金庸六部作品（《射雕》《神雕》《天龙》《连城诀》《笑傲》《鹿鼎记》232回约471万字正文语料分析与17篇结构精读）的中文小说写作与改稿 Skill。既教语言文气、章回节奏、人物对白与打斗风物，也接入人物处境、信息差与叙事工艺，内置显式「古风 / 非古风」双开关：默认【古风·金庸武侠】还原金庸半文半白语感、紧实块面与顿挫节奏、江湖气象与实感打斗；切换【非古风·现代白话】则守住现代白话洁净度，借白描动作、关系分寸与叙事结构去除 AI 翻译腔与说教感。不适用于非虚构公文写作或纯事实校对。"
license: "原创文字和反馈模板适用 CC BY 4.0，脚本、测试和自动检查配置适用 MITNC-1.0，小说引文及第三方材料除外。详见 LICENSE 和 THIRD_PARTY_NOTICE.md。"
metadata:
  version: "1.3.1"
---

# 金庸小说笔法与叙事工艺（v1.3.1）

用六部小说的语料与 17 篇细读指导中文小说创作与改稿。区分**语料实测**和**编辑建议**，按人物、处境与节奏取舍。

---

## 第一步：先拨开关（两路隔离，避免文体串味）

**用户指定的文体优先。** 写古代江湖，用户要求现代白话，就用 `非古风`。未指定文体或只说“像金庸一样写”时，现代题材（包括现代武侠）用 `非古风`，其余默认 `古风`。

| 开关 | 何时激活 | 主读指南 | 隔离重点 |
|---|---|---|---|
| **开关 1：`古风`（默认 · 金庸武侠/江湖/古风）** | 指定古风、半文半白，或按默认文体写传统武侠、历史江湖等 | 必读 [语感、段落节奏、词表与叙述时机](guides/01-voice-and-lexicon.md)，写旁白时可看[怎样插话、打趣和转折](guides/01-voice-and-lexicon.md#narrator)。按场景加读 [人物心理、江湖声口与关系变化](guides/02-character-and-dialogue.md)、[打斗、风物、多线推进与章回衔接](guides/03-action-and-scenery.md)。从细节写人，可看[日常动作怎样显出体贴或顾虑](guides/03-action-and-scenery.md#everyday-actions)、[旧物怎样牵出心事和新发现](guides/03-action-and-scenery.md#returning-object) | **不读 `guides/04`**；以章回紧实块面为骨、突转处用短段顿挫（禁全篇均质网文碎段）；避开 AI 伪古风与突兀现代词 |
| **开关 2：`非古风`（现代白话 / 都市 / 职场 / 悬疑 / 科幻）** | 指定“非古风 / 现代白话 / 不要古风词”，或未指定文体的现代题材 | 指南**只读** [04 现代白话、心理与情节推进](guides/04-modern-adaptation.md)。想写两人怎样相处，可先看[有了分歧还肯一起做什么、旧习里有何新发现、为谁破例或由谁想出办法](guides/04-modern-adaptation.md#modern-choices)。写谈话，比较[谁肯细听什么、笑处说不说破、谁早已知情](guides/04-modern-adaptation.md#长谈写多细旁白说多少)和[借话解围或反讽、被追问露底、因顾虑改口](guides/04-modern-adaptation.md#怎样接话应付追问或临时改口)。写细节，看[发现不便后怎样调整、怕露馅时怎样失手](guides/04-modern-adaptation.md#日常动作哪一步值得多写)、[等人时什么使他看入神、期限将至怎样留住盼头、松口气后听见什么](guides/04-modern-adaptation.md#怎样借景物写等待借声音写紧张过后的闲情)、[旧物让谁想起往事、让谁发现线索](guides/04-modern-adaptation.md#同一件旧物谁想起往事谁看出了新线索)。 | **不读 `guides/01–03`**；严守现代白话洁净度（禁用旧白话衔接词与武侠式对白标签）、去 AI 翻译腔与全知说教旁白 |

---

## 第二步：选定主气韵（仅 `古风` 开关）

古风按题材选主气韵。《射雕》明快厚重，《神雕》浓烈典雅，《天龙》开阔悲壮，《连城诀》冷峻简短，《笑傲》洒脱讽刺，《鹿鼎记》市井滑稽。适用场景与段落统计见 [01 第四节](guides/01-voice-and-lexicon.md#voice-range)。

---

## 第三步：构思时按人物处境选写法（两个开关共用）

- **日常创作、润色**　先读当前开关的指南。若已有合适的构思，或只需调口吻、节奏、用词，照指南直接写或改即可，不必打开 `chapters/`。
- **深度诊断、改稿，或构思复杂关系**　若要弄清人物为什么偏在此刻改口、一次帮忙能改变多少信任，或前一场怎样影响下一场，可从指南或下方索引选读 `chapters/` 中最相关的 1–2 篇。对照书中转折前的处境和转折后对方的回应，看稿里有没有让这一步成立的条件。

**还没想好他会怎么做？** 同样要护人，[林震南](chapters/xajh-position-and-wording.md#protection-and-dignity)怕直说会伤儿子自尊，惹他出去逞强，便让他留下保护母亲。林夫人话说一半才会意，改口说自己犯了风湿，儿子便答应了。陆冠英怕示警反促人迎敌，另请人调解。想写受助者也有主意，看[水笙](chapters/lcj-gift-and-trust.md)收下两只鹰，连狄云自留的两只也拿去一起烤熟，再交还两只。

**已有构思，还想让人看出什么？** 同样传功，[黄药师沿用旧名](chapters/sdyx-admission.md)，藏住补过的用意。欧阳锋教不下去，手举起来又舍不得打，亲近显在动怒之后。

比较原案与书中写法时，想想换一种安排，谁会改变态度或行动，谁会多知道什么，又会损失哪层意味。有时只需改一句话或晚点交代缘由。原案更合适或须另添前史才能套用，就保留原案。无需另交比较过程。

`非古风` 选例先看想写出什么。同样是替人做事，想写体贴，看他怎样发现对方还有哪一步不便。想写对方也有主意，看他接手后多做了哪一步。想写闹了别扭还得共事，看哪些事照做，两人却还避着什么。可借叙述时机、心理、互动与情节安排，保留现代视角和口吻，不搬古风词句与说书人点评。

<a id="relations"></a>

**人物关系、对白与分寸**

- 做了一件好事，关系就突然好转？[LCJ-R 分食与退礼](chapters/lcj-gift-and-trust.md)，或看[狄云何时沉默、何时出头](chapters/lcj-gift-and-trust.md#同样想到身份高低为什么一次不肯开口一次偏要开口)。
- [SDXL-L 同一称呼变重、联想与实情错开](chapters/sdxl-address-and-inner-life.md)，或看[欧阳锋传功与收手](chapters/sdxl-address-and-inner-life.md#叫过爸爸接下来教什么教不下去又怎么办)。
- [SDXL-T 危局中重拾旧习](chapters/sdxl-intimacy-under-threat.md)，从[补衣两问](chapters/sdxl-intimacy-under-threat.md#两次问谁给他缝衣第二次有了眼前的答案)带出分别后的事。
- [XAJH-I 林震南顾及儿子自尊](chapters/xajh-position-and-wording.md#protection-and-dignity)、[余沧海抢先发难，定逸转而回护仪琳](chapters/xajh-position-and-wording.md#stance-and-response)、[撤去阻拦才肯留下](chapters/xajh-position-and-wording.md#retreat-and-public-explanation)。
- [LDJ-C 看脸色改口、纠正错音反而信了](chapters/ldj-disclosure-and-listener.md)，或[多说一句牵动听者心事](chapters/ldj-disclosure-and-listener.md#已经答应保密他为什么还要多说一句)。
- [LDJ-L 接回断话、重复挑衅、争夺称谓](chapters/ldj-responding-to-words.md)。
- [SDY-E 黄药师认错却不明说补过，陆冠英不直接示警](chapters/sdyx-admission.md#原文的安排)。

**信息差、动作链与长线结构**

- [LCJ-D 细节打断行动、照例发生的事迟迟不来](chapters/lcj-perception.md)。
- [XAJH-D 感受被误读、心里回嘴、拒绝时听懂自己](chapters/xajh-perception-and-help.md)。
- [LCJ-L 限定感知、人散收尾、同词转场](chapters/lcj-sentence-and-ending.md)。
- [LCJ-C 双方误读动作、同句各指旧事](chapters/lcj-misreading.md)。
- [LCJ-P 宝物挡得住什么](chapters/lcj-resource-limits.md)？[收衣申明清白获认可，分宝退让反招疑](chapters/lcj-resource-limits.md#送衣时丁典为什么再问分宝时戚长发为什么不信)。
- [LCJ-N 目击新过程，凭跨章证据重认旧案](chapters/lcj-evidence-chain.md)。
- [SDY-G 苦练仍失手](chapters/sdyx-learning.md)，或看[师父热心添难处、本领先在别处见效](chapters/sdyx-learning.md#回看第五回从练不成剑到一箭双雕再回到那一招)。
- [XAJH-A 同场动作改变攻防、旁观者由迟疑到沉默](chapters/xajh-actions-and-leverage.md)。
- [XAJH-N 验谱澄清误会、旧托付接出私交、山歌重响](chapters/xajh-score-chain.md)。
- [TLBB-N 两路人不知情却互相帮忙](chapters/tlbb-separate-rescue-plans.md)、[老友提旧业引出计策](chapters/tlbb-separate-rescue-plans.md#谁先提起旧营生谁后来邀人入伙)、[搪塞引人查证](chapters/tlbb-separate-rescue-plans.md#金盒递出去以后谁先看懂谁当众说破)。

---

## 第四步：两拍成稿与双线终检（文风 + 叙事逻辑并重）

1. **第一拍（放开立气与立戏）**：
   - `古风` 开关：先按具体人物处境与冲突走向，把江湖气韵、风物、对白机锋与动作交锋一气写透，不被词表绑死手脚。
   - `非古风` 开关：按现代生活真实细节、活人对话与克制行动把戏演完。
2. **第二拍（双线终检：既查故事逻辑，也查文风边界）**：
   - **叙事与改稿底线（两个开关必查）**：
     1. **信息边界**：人物可以猜错、误会或说谎。他此刻凭什么这样想、这样说？有没有把只有叙述者或读者知道的事，当成他也知道的事？
     2. **行动成立条件**：动作、器物、空间方位和受击后果是否物理接得上，有无凭空得手？人物的动机、临时改口或立场变化，在他的性格、过往经历或眼前处境中有依据吗？
     3. **改稿保真与用户硬约束**：改稿时是否保留了原稿的关键事实与关系前史？是否满足字数、视角、开关等明确要求？
   - **文风边界（按开关二选一）**：
     - `古风` 开关：检查是否以紧实块面为骨且在突转处留有节奏反差（避免全篇均质碎段），清掉 AI 伪古风套词与突兀现代词；
     - `非古风` 开关：保留自然的“说”“问”，清掉旧白话衔接词、武侠式对白标签、AI 翻译腔套语、心理说明书及段尾作文式升华句。

---

## 关于本地书源

本 Skill **开箱即用**，无需本地原书。若用户个人合法拥有电子书并希望在本地扩展语料统计或检索其他作品，参见 [本地自备书源扩展指南](docs/local-corpus.md) 与 [scripts/analyze_corpus.py](scripts/analyze_corpus.py)。
