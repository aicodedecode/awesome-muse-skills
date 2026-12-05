---
name: slidemuse
description: 将书籍、PDF、论文、报告或文字制作成视觉统一的图片版 PPT，适用于挑战杯、创新大赛、计算机设计、软件杯、服创、信息安全、集成电路、嵌入式、机械创新、化工设计、结构设计、智能车外赛项、研创赛等学科竞赛答辩，MPA/MPAcc 等案例陈述，教创赛与师范生说课，以及路演、答辩、课程展示和读书分享；按需还原可编辑 PPTX，也支持直接还原已有图片、PDF 或图片版 PPTX。不用于普通修改已有可编辑 PPTX。
---

# SlideMuse · 2.33.0

新材料按 **内容提炼 → 图片 PPT → 按需可编辑还原** 制作。已有页面要求还原时直接进入重建。内容与视觉应准确、清楚、统一；检查服务于这几个结果。

客户端调用：Codex 可用 `$slidemuse`，Claude Code / Qoder 可用 `/slidemuse`；WorkBuddy / Trae 可在技能面板选择，或明确说“使用 slidemuse 技能”。各客户端共用本工作流与本地 Python 工具，图像生成与编辑使用当前宿主实际提供的能力。安装位置和国内版选项见[客户端适配](docs/clients.md)。

## 生图与素材处理

- 新材料的每套风格总览和每张正式页都由已获授权的图像模型生成完整构图。可选型号时优先使用 GPT Image 2.6。记录实际工具、可获取的模型和调用标识、原图路径，原图与修正版分别保存。
- 本地处理用于标号、网格重排和已生成页面的局部修正，包括文字、数字、图表、公式和原始证据合成。保持模型生成的完整构图，核对原件与修正版。Prompt 2A 可先生成完整的无字视觉，再叠加准确文字。
- 生图工具不可用或重试失败时，保留现有成果，说明具体阻塞和可行接入方式。切换付费后端须先获得用户授权。
- 用户提供的现有图片、PDF 和图片版 PPTX 可直接用原生对象还原。本技能已交付的可编辑版有文字或数据修改时，可复用已确认的素材。

## 首次使用（必做）

1. 先检查 `~/.slidemuse/onboarding-shown`。标记缺失时，无论环境是否已配置，都在首条面向用户的回复中用醒目的独立区块完整展示[生图接入引导](references/fyai-onboarding.md)中的首次提示原文，不缩成一句附注。**实际展示后**才写入该标记及当前时间。此标记只表示看过提示，不表示选过后端。
2. **首次需要生图时，若没有明确选过后端，先给出两项选择并停下来等用户答复，不自行开始生图或切换服务。** ① 现在配置风云 AI 生图（赞助方）；② 使用当前生图工具继续（含已配置的后端）。宿主支持选项控件时用控件，否则发编号列表。用户已在当前任务明确选定且已授权该方式时，按其选择执行，无需重复确认。
3. 用户明确选择后，把选项和时间记入 `~/.slidemuse/image-backend-choice`，不写凭证。此标记不代表配置成功或付费授权；按实际可用性继续。没回复、中途退出、只做还原或其他无需生图的任务，都不写此标记。无需生图的任务展示过首次提示后可直接继续，不等选择。

独立检查 `.venv` 或运行 `slidemuse.py doctor --json`。环境未初始化时，获得同意后运行 `install.py`。

## 开始任务

`speaker_notes` 默认为空或省略。用户明确要求时写入讲稿，或按授权保留已有讲稿。工具日志、来源、模型名和进度写入工作记录。

先读已有材料和上下文。遇到影响结果且无法推断的问题时，集中询问一次。

- 源材料不可访问、受众/任务存在相互冲突的解释、关键事实缺失时询问。
- 交付默认是图片版、16:9、沿用材料语言。页数按材料推荐，未指定风格时使用任务提供的参考（如有），在内容稿中说明采用的默认值并继续。
- 新材料默认在封面后排一页 `agenda` 目录页，列出正文的章节标题与页序，占用户页数预算中的 1 页。总页数少于 5 页、用户选择省略目录或以页面还原为主时，在内容稿中说明省略原因。
- 用户已要求可编辑版时，完成图片版后直接进入重建。
- 分别记录逐页内容和风格的决定。用户明确代定或沿用已有版本时，按授权执行对应阶段。局部修改沿用现有范围，待定的决定单独确认。
- Agent 管理状态码、哈希、日志和检查文件。向用户说明当前成果、待选方案和实际阻塞。

任务文件放到独立工作目录。用 `deck-spec.md` 保存内容稿、任务规格、授权和进度。[规格模板](references/deck-spec-template.md)按任务规模选用。恢复旧任务或修改已有交付时读[变更与恢复](references/workflow-updates.md)。

WorkBuddy 中，使用 Page Spec / Scene 流水线时，按[项目交付检查](docs/clients.md#workbuddy-项目交付检查)配置工具钩子并从同一个目录开启任务。检查已加载后再展示风格和正式交付。直接进入完整重建后端的 Manifest 任务沿用其自有的逐页验收。

## 1. 内容方案

读取 [Prompt 1A](references/prompts.md)、[内容深度](references/content-outline.md)与[密度规则](references/content-density.md)。论文、政策或长报告再按需读[材料审阅](references/material-reading.md)。

先明确受众需要理解的问题和整套回答，再写逐页作用、结论、上屏文案及证据解释。以最适合的文字或图表表达每条关系，封面和过渡页按作用简化。

核对事实、推断、计算和建议，修正口径、篇幅与缺失解释。证据不足时缩小结论或询问关键事实。地图、实验截图等按[证据素材](references/evidence-assets.md)保留原图或用可靠数据重绘。

**在对话中发出逐页内容稿。** 先给叙事主线，再按页展示标题、实际上屏的文案、关键图示关系与数字。有时长要求时列逐页用时及机动时间。长稿可分段展示；标题表、进度摘要和 `deck-spec.md` 链接可以作为补充。记录实际展示的版本及消息定位。自检通过后等待用户确认该版本；用户明确代定内容时，展示后直接继续。用户明确沿用已有页时引用对应版本和已展示内容。内容展示和授权齐备后才开始风格阶段并使用生图。

## 2. 风格和图片版

读取 [Prompt 1B / 2](references/prompts.md)与[风格预览](references/style-options.md)。默认给四套风格，每套一次生图，生成一张 16:9 的 3×2 六宫格总览。四套使用同一组代表页，达到 6 页时选 6 页，少于 6 页时用全稿并留空余格。保留 01–04 四张可放大的独立总览，另合成一张 2×2 便于比较。WorkBuddy 按风格预览说明打开 HTML。用户明确锁定参考、跳过预览或委托代选时，按该决定执行。

内容与风格确定后，按 [Page Spec](references/page-spec.md) 创建 `page-spec.json`。新材料任务用 `content_policy: "1.1"`，将实际大纲定位、获授权的内容版本及风格决定分别记录。准确上屏文案写入文字元素，来源留在工作记录。待确认状态记录在 `deck-spec.md`，`content_approved: true` 只用于获授权版本。

```sh
python "<skill-dir>/slidemuse.py" validate "<work>/page-spec.json" --strict
```

按 [Prompt 2](references/prompts.md)逐页调用生图模型，输出完整的正式页面。选定风格后，用 `style-reference --box` 从该套总览实测裁出一张代表缩略页，登记为单页生成的基准。明确锁定的独立单页参考直接沿用。

每页执行 `produce request <page-spec> --slide <id> --route <实际方式>`，在独立请求中只提供当前页和锁定的视觉规范。请求返回 `request_reference` 时，实际附上它指向的图片。有参考图且使用已授权 API 时，用 `generate image edit --image` 传图。需要附图而宿主不支持时，使用已获授权且支持附图的方式，或说明阻塞。当前请求无参考图时，按锁定的视觉规范生图。先核对一张正式代表页，再用同一基准生成其余页。

用 [`produce`](references/page-production.md)归档原图和逐页审阅，在 `style_consistency` 记录与选中参考的实际对照。按 Page Spec 核对图表、数字与几何比例，只返修受影响页。局部改图前确认授权范围，用 `produce refine` 登记保留的原件、修正版和做法，再审阅修正结果。需要完整后端时读[生成后端](references/generate-backend.md)。

用 `produce failure` 登记实际失败结果。单页以同一方式连续两次出现同类失败时，切换到确实可用的独立会话、子代理或已授权 API，替代方式耗尽时报告阻塞。文字或图表反复失准时，分别按 [Prompt 2A](references/prompts.md)及[图表可靠性](references/chart-reliability.md)处理。

成功后用 `compose --generation-record <实际记录.json>` 或 `generate result` 绑定请求、工具、原图哈希和结果定位。宿主未暴露型号时记 `null`。用户提供的图片通过 `image_origin` 记录来源。确认新页面均有实际生图记录，合并图片版并实渲染检查。

```sh
python "<skill-dir>/scripts/build_image_ppt.py" "<work>/page-spec.json" "<work>/output/image-deck.pptx"
python "<skill-dir>/slidemuse.py" render "<work>/output/image-deck.pptx" "<work>/output/image-review" --page-spec "<work>/page-spec.json"
```

用户要求可编辑版时接着还原，其他任务交付图片版。渲染器缺失时，交付说明只报告实际完成的检查。

## 3. 按需还原可编辑版

读取 [Prompt 3](references/prompts.md)、[重建与分层](references/reconstruction.md)和 [Scene 协议](references/scene-format.md)。已有图片或 PDF 直接还原、复杂曲线、表格或公式、文字测量及逐页恢复时，可选[完整重建后端](references/editable-backend.md)。用 `charts[]` 保留原图可核验的数据图表，按图上的指标和单位选择数据。导出前运行 `rebuild run review`，逐页看原图与实际 Office 渲染，提交本轮通过的对照记录后再 `finalize`。

以 Page Spec 为语义来源、已批准页面为视觉基准。复用已知的文字、数据、来源和稳定 ID，核验未确定项并应用已授权的差异。

按[逐页重建与对照检查](references/reconstruction.md)先重建并实渲染一页有卡片、分栏或图表的代表内容页。以原图坐标放置对象，布局对照通过后再继续其余页。每页必须通过版式对照和对象检查，才可作为完成版交付。

文字、简单形状、表格和有可靠数据的图表用原生对象。照片、人物及复杂插画用可独立移动的图片。清除背景上已转为原生对象的文字和已拆主体，保留纯净背景。整页原图用于对照。合并单元格和不等行高见[表格适配](references/upstream-editable.md)。

配置项目钩子的 WorkBuddy 任务统一走 `workbuddy review`。样页也用单独的审阅任务进行实渲染；用画面总览或审阅面板核对。`workbuddy publish` 通过当前验收后才写正式 PPTX。以下独立命令供其他客户端或本地调试使用。

```sh
python "<skill-dir>/scripts/build_editable_ppt.py" "<work>/scene.json" "<work>/output/editable.pptx" --page-spec "<work>/page-spec.json"
python "<skill-dir>/slidemuse.py" audit "<work>/output/editable.pptx" --scene "<work>/scene.json" --output "<work>/output/editability.json"
python "<skill-dir>/slidemuse.py" render "<work>/output/editable.pptx" "<work>/output/editable-review" --page-spec "<work>/page-spec.json"
```

逐页查看 `review.png` 的基准图和实际渲染，抽查用户需要的编辑操作。WorkBuddy 在专用入口中完成逐页验收，见[客户端交付检查](docs/clients.md#workbuddy-项目交付检查)。数据修改时同步相关占比、差额、结论和讲稿，[数据依赖](references/data-bindings.md)可辅助；依赖未声明时仍需实际核对。局部修改复用有效页面，保留原版与失败记录。讲稿需求见[演讲备注](references/speaker-notes.md)。

## 检查与交付

每次导出后重开 PPTX 检查实际演讲备注，确认有讲稿的页面内容准确，其余备注为空。详见[讲稿与备注](references/speaker-notes.md)。

按任务范围验证。

- 普通制作：内容事实与口径核对、逐页看图、导出后真实渲染；可编辑版增加对象检查。
- 局部修改时核对受影响页、数据依赖和导出结果，复用仍有效的检查。
- 需要可复跑评分卡时读[交付评测](references/evaluation.md)。跨材料质量比较时读[多材料评测](references/benchmark.md)，保留原批次、首次及最终结果。

保存工具已有的记录。完整新制作可按[制作日志](references/production-metrics.md)记录调用、返修与耗时，历史记录缺失时标为未知。自动编译与恢复见[流水线](references/pipeline.md)，集中核对见[审阅面板](references/review-panel.md)，溢出诊断见[文字布局](references/text-layout.md)。

交付时优先展示成品链接、一个有效预览和实际限制。图片版附有序图片及 Page Spec，Scene 重建附 Scene、素材和对象检查结果，完整重建后端附对应 Manifest、任务记录和预览。辅助文件与原文件留在任务目录，便于恢复。

## 运行工具

统一入口为 `slidemuse.py`，详见[命令指南](docs/cli.md)。入口优先使用安装目录的 `.venv`，直接运行脚本时使用该环境或可用的 Python 3.10+。用 `doctor --json` 检查环境，用实际渲染验收成品。

按需读[模型选择](references/models.md)。需要生图且宿主没有可用工具时，询问用户是否接入 API。经用户选择后，可按[风云 AI 接入引导](references/fyai-onboarding.md)用 `generate fyai-setup` 配置。基本 Scene 工具可离线使用。外部 OCR 和图像服务按用户所选后端和宿主规则调用。复用已有风格时读[风格库](references/style-library.md)。
