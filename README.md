# jinyong-fiction-craft-skill

**[v1.4.0](https://github.com/SleepyLGod/jinyong-fiction-craft-skill/releases/tag/v1.4.0)** · 用金庸六部小说的语言和叙事手法辅助中文小说创作与改稿。收录四份指南、七篇选读专题和 **17 篇结构精读**，语料统计覆盖 **232 回、约 471 万汉字、46,264 段正文**。

[安装与验证](#安装与验证) · [完整改稿示例](examples/choosing-a-method.md) · [提交使用反馈](https://github.com/SleepyLGod/jinyong-fiction-craft-skill/issues/new?template=usage-feedback.yml)

## 选择文体

- **`古风`** 借鉴金庸半文半白的叙述、江湖人物的声口、打斗与风物描写。连续动作可以连写，突转处可单独成段。
- **`非古风`** 保留现代白话与稿件原有的视角。借鉴人物怎样接话、怎样照顾对方、怎样受眼前的事影响而改了主意，不读古风词表。

用户指定的文体优先。没有指定时，现代题材（包括现代武侠）走 `非古风`，其余默认 `古风`。

---

## 安装与验证

使用指南、专题和细读无需自备原书。以下两种方式任选一种，保留完整目录，单独复制 `SKILL.md` 会丢失配套材料。

### 在 Codex 项目中安装

在写作项目根目录执行以下命令，按标签安装 v1.4.0。已有同名目录时请先检查版本和本地改动，避免覆盖。

```sh
mkdir -p .agents/skills
git clone --branch v1.4.0 --depth 1 https://github.com/SleepyLGod/jinyong-fiction-craft-skill.git .agents/skills/jinyong-fiction-craft
```

按标签克隆时，Git 可能提示 `detached HEAD`。在该项目中打开 Codex，用 `$jinyong-fiction-craft` 选择技能。若找不到，检查 `.agents/skills/jinyong-fiction-craft/SKILL.md` 是否存在、是否多嵌套了一层目录，再重新打开项目。

可选的首次查例提问如下。

> 使用 $jinyong-fiction-craft，选非古风。查 LCJ-R，指出细读文件路径和一处书源定位。两个人继续合作，能否说明已经和好？先不写小说。

可对照[现代指南](guides/04-modern-adaptation.md#熟人之间哪些事还照旧)和 [LCJ-R](chapters/lcj-gift-and-trust.md) 核查。该例在《连城诀》第八回，分食与继续合作并不足以确认两人已经和好。能复述答案也可能只是读过这段说明，判断实际读取情况要看工具记录。

详见[安装验证记录与范围](docs/installation.md)和 [Codex 官方说明](https://learn.chatgpt.com/docs/build-skills)。

### 解压后按路径调用

[下载 v1.4.0 压缩包](https://github.com/SleepyLGod/jinyong-fiction-craft-skill/archive/refs/tags/v1.4.0.zip)。使用能读取本地文件的 Agent 时，把第一行换成解压后的实际路径，再附上原稿。

```text
请使用 /你的解压路径/jinyong-fiction-craft-skill-1.4.0/SKILL.md，选非古风。
两个人还在生对方的气，但今晚得把活干完。
请只改最后一段，保留第一人称和原有分工，不替他们决定是否和好。
```

[完整改稿示例《一盏台灯修好了，两个人就和好了吗？》](examples/choosing-a-method.md)列出原稿、查库过程、三种选择、实际改稿和得失。

## 按问题选读

日常创作和润色先读对应文体的指南。想比较几种写法，按问题打开同一文体的专题。想追查书中一次转折怎样成立，可从入口或指南直达细读。

- **总入口、双开关与双线终检**：[SKILL.md](SKILL.md)
- **古风开关指南（默认）**：
  - [guides/01-voice-and-lexicon.md](guides/01-voice-and-lexicon.md) — 六书文风、段落节奏与词表，谁先知道内情、何时补说明、怎样写反讽
  - [guides/02-character-and-dialogue.md](guides/02-character-and-dialogue.md) — 人物出场与江湖声口，心理转折怎样写、对方的回应怎样改变说法和关系
  - [guides/03-action-and-scenery.md](guides/03-action-and-scenery.md) — 打斗、风物与章回节奏，怎样写等待、交替推进多线、接续情节与收束回末
  - **古风专题**　[旁白与节奏](topics/classical/narrator-and-rhythm.md) · [人物声口](topics/classical/character-voice.md) · [动作与感知](topics/classical/perception-and-details.md) · [旧物与章回接续](topics/classical/plot-and-chapters.md)
- **非古风开关指南**：
  - [guides/04-modern-adaptation.md](guides/04-modern-adaptation.md) — 现代白话中的详略、幽默、信息差、互动与细节，怎样按人物处境选择写法
  - **现代专题**　[叙述与接话](topics/modern/narration-and-dialogue.md) · [动作与细节](topics/modern/actions-and-details.md) · [物件与情节](topics/modern/objects-and-plot.md)
- **进阶结构精读库（17 篇，按需查阅）**：[`chapters/`](chapters/)（涵盖关系信任、称呼内省、危局旧习、措辞进退、接话应声、误读证据链、多人同场杠杆、多线救援等）

## 使用反馈

[填写一次使用反馈](https://github.com/SleepyLGod/jinyong-fiction-craft-skill/issues/new?template=usage-feedback.yml)或[查看表单字段](.github/ISSUE_TEMPLATE/usage-feedback.yml)。安装失败、写法有用、没帮助或改差了都可以反馈。写明版本与使用环境、原始任务、第一次结果和具体得失即可。

如果遇到文体混用，请写明希望用哪种文体，以及哪句话出了问题。读取记录和可能原因选填，不必评分、重跑或自行归因。**Issue 公开可见**，请勿上传原书、私密稿件或含有个人信息的日志。

## 维护检查

在仓库或解压目录的根目录运行以下命令。使用 Python 3.11，只需标准库，无需原书或模型账号。

```sh
python3 -B scripts/check_skill.py
python3 -B -m unittest discover -s scripts -p 'test_*.py'
```

[GitHub Actions](.github/workflows/check.yml) 在推送到 `main`、提交 PR 或手动触发时执行同样的两项检查。检查覆盖入口与版本、文体对应的指南与专题、17 篇细读的直达链接、相对链接与锚点、六份来源清单的 232 回、完整定位的段号范围，以及打包文件和许可标识。语料统计脚本用自编短文本做回归。

完整定位形如 `lcj:part0307:P0089–P0104`。自动检查只能按清单判断段号范围，简写和上下文仍需人工回查。检查通过不能证明原文解释准确、模型实际选对了文体或改稿效果更好。

## v1.4.0 更新说明

- 保留古风与非古风双开关。将四份指南中的深入分析分为四篇古风专题和三篇现代专题，按写作问题选读。两种文体都可直接查阅原有的 17 篇细读。
- 古风指南保留借话解围的例子，现代指南补回顺着对方的话推演后果的反讽写法。补出语序、对举的入口，修正韦小宝掷骰和岳不群误会来客两处提示。
- 自动检查新增专题文件、指南入口和跨文体链接核对。更新安装说明、使用反馈模板及专题的许可范围说明。

## v1.3.1 更新说明

增加 Codex 项目内安装说明与发现验证、自动检查、回归测试和使用反馈入口。保留原有双开关、四份指南、17 篇细读和六份来源清单。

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
| 原创指南、专题、细读、示例、说明、资料编排与反馈模板 | [CC BY 4.0](LICENSES/CC-BY-4.0.txt) 允许分享、改编和商用，分享时须适当署名、提供许可链接并标明修改。 |
| `scripts/` 下的脚本、回归测试和 `.github/workflows/` 下的自动检查配置 | [MITNC-1.0](LICENSES/MITNC-1.0.txt) 允许符合条件的使用者商用，明确排除 Anthropic 及第 2 条所列其他主体。 |
| 小说引文、回目及其他第三方受保护材料 | 不在上述授权范围内，详见[小说及第三方材料声明](THIRD_PARTY_NOTICE.md)。 |

具体文件范围和署名示例见 [LICENSE](LICENSE)。脚本的排除条款不限制按 CC BY 4.0 使用原创文字。
