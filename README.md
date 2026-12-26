# jinyong-fiction-craft-skill

**[v1.3.0](https://github.com/SleepyLGod/jinyong-fiction-craft-skill/releases/tag/v1.3.0)** · 用金庸六部小说的语言和叙事手法辅助中文小说创作与改稿。收录四份指南和 **17 篇结构精读**，语料统计覆盖 **232 回、约 471 万汉字、46,264 段正文**。

## 选择文体

- **`古风`** 借鉴金庸半文半白的叙述、江湖人物的声口、打斗与风物描写。连续动作可以连写，突转处可单独成段。
- **`非古风`** 保留现代白话与稿件原有的视角。借鉴人物怎样接话、怎样照顾对方、怎样受眼前的事影响而改了主意，不读古风词表。

用户指定的文体优先。没有指定时，现代题材（包括现代武侠）走 `非古风`，其余默认 `古风`。

---

## 快速上手（开箱即用，无需本地原书）

[下载 v1.3.0 压缩包](https://github.com/SleepyLGod/jinyong-fiction-craft-skill/archive/refs/tags/v1.3.0.zip)，解压后保留完整目录。使用能读取本地文件的 Agent 时，把下面第一行换成本机的实际路径，再附上原稿。

```text
请使用 /你的解压路径/jinyong-fiction-craft-skill-1.3.0/SKILL.md，选非古风。
两个人还在生对方的气，但今晚得把活干完。
请只改最后一段，保留第一人称和原有分工，不替他们决定是否和好。
```

[完整改稿示例《一盏台灯修好了，两个人就和好了吗？》](examples/choosing-a-method.md)列出原稿、查库过程、三种选择、实际改稿和得失。

## 按问题选读

日常创作和润色先读对应文体的指南。要诊断人物为何改口、关系怎样变化或跨场情节如何接续，可从入口或指南进入相关细读，比较书中条件与当前稿件。

- **总入口、双开关与双线终检**：[SKILL.md](SKILL.md)
- **古风开关指南（默认）**：
  - [guides/01-voice-and-lexicon.md](guides/01-voice-and-lexicon.md) — 六书文风、段落节奏与词表，谁先知道内情、何时补说明、怎样写反讽
  - [guides/02-character-and-dialogue.md](guides/02-character-and-dialogue.md) — 人物出场与江湖声口，心理转折怎样写、对方的回应怎样改变说法和关系
  - [guides/03-action-and-scenery.md](guides/03-action-and-scenery.md) — 打斗、风物与章回节奏，怎样写等待、交替推进多线、接续情节与收束回末
- **非古风开关指南**：
  - [guides/04-modern-adaptation.md](guides/04-modern-adaptation.md) — 现代白话中的详略、幽默、信息差、互动与细节，怎样按人物处境选择写法
- **进阶结构精读库（17 篇，按需查阅）**：[`chapters/`](chapters/)（涵盖关系信任、称呼内省、危局旧习、措辞进退、接话应声、误读证据链、多人同场杠杆、多线救援等）

## v1.3.0 更新说明

相对 v0.4.0，本版沿用六部书和 17 篇细读。

- 新增古风与现代白话双开关、四份指南，区分日常选读和深入查例。成稿后分别回看叙事逻辑、改稿要求和所选文体。
- 补入叙述者插话、句式与声口、动作和景物的对读。在已有细读中补写段誉拼酒、欧阳锋传功、郭靖练剑与射雕等例子，修正黄药师认错和补过的表述。
- 分清狄云受人照料和替人分辩时的不同顾虑，补明戚芳怎样借纸蝶引导万震山猜疑。
- 新增本地语料统计脚本及使用说明。带段号的文本按段号统计，指定来源清单时检查缺章，写报告时检查输入文件是否会被覆盖。
- 明确[许可范围](LICENSE)。原创文字采用 CC BY 4.0，脚本采用 MITNC-1.0，小说引文和第三方材料单独说明。

---

## 书源与范围

本版使用电子书《金庸作品全集（新修版）（全36册）》中的六部小说。“新修版”沿用电子书标注，未核实纸本出版社、ISBN、版次和印次。段号按电子书每个文件从 P0001 起算，含回数和回目。上面的正文统计不计这两项，也不含序、后记、附录及图片。

各书的回目、定位规则与文件指纹见[射雕英雄传](sources/shediaoyingxiongzhuan.json)、[神雕侠侣](sources/shendiaoxialv.json)、[天龙八部](sources/tianlongbabu.json)、[连城诀](sources/lianchengjue.json)、[笑傲江湖](sources/xiaoaojianghu.json)、[鹿鼎记](sources/ludingji.json)。

早期整理和覆盖记录见[首轮试点](docs/pilot-review.md)、[两书整理](docs/two-books-batch.md)与[三书整理](docs/three-books-batch.md)。书例的取舍是编辑分析，示例和统计数据都不能证明成稿质量稳定提高。

## 本地自备书源

- 本仓库**不包含**任何金庸小说原始电子书文件或受版权保护的大段原文；`.gitignore` 已默认忽略 `data/` 与 `.local/`，防止误提交版权语料。
- 如你个人合法拥有电子书，并希望在本地扩展语料统计，可参考 [docs/local-corpus.md](docs/local-corpus.md) 并运行零外部依赖脚本 [scripts/analyze_corpus.py](scripts/analyze_corpus.py)（输出指标为近似参考统计）。

## 许可

| 材料 | 适用范围 |
|---|---|
| 原创指南、细读、示例、说明与资料编排 | [CC BY 4.0](LICENSES/CC-BY-4.0.txt) 允许分享、改编和商用，分享时须适当署名、提供许可链接并标明修改。 |
| `scripts/` 下的脚本 | [MITNC-1.0](LICENSES/MITNC-1.0.txt) 允许符合条件的使用者商用，明确排除 Anthropic 及第 2 条所列其他主体。 |
| 小说引文、回目及其他第三方受保护材料 | 不在上述授权范围内，详见[小说及第三方材料声明](THIRD_PARTY_NOTICE.md)。 |

具体文件范围和署名示例见 [LICENSE](LICENSE)。脚本的排除条款不限制按 CC BY 4.0 使用原创文字。
