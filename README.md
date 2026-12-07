# hep-nature-figure

> **V6.0.0 零 AI 程序化引擎 + 25 项可执行物理硬门禁（2026-12-07）**：新增确定性 **Style B 3D**（Blender 4.5 Cycles `cartoon3d.py` + `svg_overlay.py`）与 **Style A 2.5D 纯原生矢量**（`vector25d.py`）双路线生产库，强制执行 `physics_gate.py`（`P1`–`P25` + Fail-Closed `certify_scene()`，24 正例 + 23/23 负例物理陷阱全通过）与 [物理与诚实性约束](references/sketch-to-journal-constraints.md)（Rules `P20`–`P42`，支持 `COMPLETE` / `PARTIAL` / `ABSTAIN` 显式不确定性分级）。
> **双版 SVG 交付与 V5.3 结构化重绘**：已有成品位图需转可编辑 SVG 时，仍默认交付原生几何 `_edit.svg` + 独立透明纹理 `_texture.svg`（见 [双版制作与验收](references/dual-svg.md)、[保真门禁](references/svg-fidelity.md) 与 [连续渐变流程](references/continuous-gradient-svg.md)）。

**面向高能核物理 3D/2.5D 示意图的配图 Skill。** 从手绘草图或物理描述出发，通过零 AI 程序化 3D/矢量引擎与可执行物理门禁核对几何、符号与守恒关系，对草图中不可辨识的数值或公式显式标注不确定性而非臆测，并交付可编辑 SVG 与高分辨率成品。

当前版本为 [v6.0.0](CHANGELOG.md#v600--2026-12-07)（研究里程碑版：涵盖程序化渲染、实验性物理认证与显式不确定性分级；涉及定量数据曲线或特定文献约定时仍需作者提供核验数据与定义）。

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## V6.0.0 零 AI 双路线引擎与物理门禁（快速开始）

```bash
# 运行 25 项物理硬门禁自检（24 正例 + 23/23 负例物理陷阱）
python assets/blender-cartoon-lib/physics_gate.py --selftest
```

- **Style B（3D 碰撞/QGP/电磁场/探测器）**：`assets/blender-cartoon-lib/cartoon3d.py` + `svg_overlay.py`
  - 多形态 QGP 体渲染（`rich_partonic_plasma` / `anisotropic_dome` / `hydro_contour_core` / `vortical_swirl` / `hadronizing_cool_cloud`）、32 小夸克+12 细胶子、RK4 无散毕奥-萨伐尔细磁力线（`add_biot_savart_field_lines_3d`）、扁平规则洛伦兹收缩核圆盘（`add_lorentz_fragment_disc`）、解析高斯压强梯度耦合（`compute_gaussian_pressure_grad`）与哑光陶瓷材质默认。
- **Style A（2.5D 费曼图/偶极子/相图/演化条）**：`assets/blender-cartoon-lib/vector25d.py`
  - 闭合卷曲费曼胶子线（`feynman_gluon_spring_path`）、中点箭头费曼线（`mid_arrow_line_svg`）、解析切线贝塞尔箭头（`bezier_arrow_svg`）、双圆交叠解析透镜（`two_circle_lens_svg`）、规范 QCD 色语义锁（`QCD_COLOR_SEMANTICS`）与 CairoSVG 安全的两遍白光晕文字（`halo_text_svg`）。
- **可执行物理门禁与三态认证**：`assets/blender-cartoon-lib/physics_gate.py`（`P1`–`P25`）+ `certify_scene()` Fail-Closed 门禁（`COMPLETE` / `PARTIAL` / `ABSTAIN` / `PHYSICS_ERROR`），配合 [sketch-to-journal-constraints.md](references/sketch-to-journal-constraints.md)（Rules `P20`–`P42`）。

---

## 这个 skill 解决什么问题

做科研配图的痛点不是"不会画"，是**花太多时间画**；而且 AI 直接画往往
**"花里胡哨但物理表达不准确"**。

本 skill 的做法：**在动手之前，先把"这张图在物理上表达什么"写成结构化的 IR**，
画完再用**可判定的门禁**验收。

---

## 什么时候用它 / 适合做什么

- **画投稿级示意图** —— 碰撞 / QGP / 介质响应 / 喷注淬火 / 涡旋与整体极化 / 手绘草图转配图。
- **复现已有论文配图** —— 给一张参考图（或论文 PDF），先提取 IR 再生成，并附偏离量化。
- **要 3D 质感的示意图** —— 带光照、连续渐变、圆柱 / 火球 / 核子气的图。
- **多面板复合图** —— 面板标签、拼版保矢量（`assemble_panels.py`）。
- **交付格式检查** —— 是不是纯矢量、文字能不能提取、最小字号、有没有嵌入位图、构图是否重叠。
- **要一张"能改"的图** —— 图层按**物理元素**分组（`nucleus-A` / `photon-B` …），不是按颜色分层。

**不适合**：纯统计图（直方图 / 散点 / 热图）、交互式 dashboard、物理还没想清就要"一键出图"。

## 典型请求

- "参考 `_T3精选` 里的风格，画一张超边缘碰撞（UPC）的物理示意图。"
- "把这张手绘草图做成 Nature 级的 3D 配图，导 SVG + PDF。"
- "复现这张论文图（贴图），给我可编辑矢量，并说明哪里对不上。"
- "用最新的 skill 再跑一次自旋关联的示意图。"（→ 默认走路线③）
- "这张图除了文字都必须是矢量，渐变和阴影要保住。"
- "查一下这张图的 PDF 合不合投稿要求（矢量 / 字号 / 嵌入位图）。"
- "从 Nature / Physical Review 素材库找一张 QGP 或探测器风格的参考图。"

---

## 5.1 示意图素材库

5.1 的核心是**元素级矢量生产链**：结构化 IR（元素、文字、连接关系、画布与物理关系）先由作者确认，再由代码从带许可与生成来源标记的矢量素材库中精确组装。

- **181 个**元素级 SVG 变体：**74 个文章来源素材均为双版**——默认 `_edit.svg` 是可无限缩放的原生几何/渐变/文字版本，`_texture.svg` 是用于逐像素保真审计的独立透明矢量纹理。`article_t330_qgp_fireball` 已去除透视网格、紫色场线和外部箭头，只保留 QGP 火球、辐射、部分子与螺旋；native/texture 对干净参考的误差为 `MAE 0.851 / >32 0.12%`；
- 核子族共 **30 种**，其中 16 种从 CC BY 论文图裁取；同一 `participant_nucleon` 槽位可在原图位置逐一预览和选择；
- 新增 24 个 2020–2026 年论文元素（多色部分子对、部分子介质、涡旋环、事件拓扑、STAR 径迹探测器），并从形变核/碰撞几何图补充 11 个红色质子、蓝色中子和核碎片核子外观；
- `article_element_harvester.py` 从 PMC Open Access S3 取原始媒体与 CC BY PDF；失败文章可重试，许可、PMC 版本、DOI、源 SHA 与 crop box 全部落盘；
- `publisher_figure_harvester.py` 的 APS/PR 与 arXiv 合法来源首轮覆盖 574 篇严格 HEP + CC BY 候选；524 篇成功处理，4,568 条图件记录，其中 3,557 张下载为 300 dpi PDF 图区，余下 1,011 条因题注无法核验保持 metadata-only；
- `figure_element_candidates.py` 对 4,695 条本地图件记录做哈希/HEP 过滤后，得到 3,578 张唯一高能核物理图；其中 408 张高优先级、2,769 张中优先级，生成 8,531 个 review-only 对象候选和 199 张审查拼图，自动 crop 不直接进入 active element index；
- `priority_element_rebuild.py` 已对 408 张高优先级图生成并审核 3,599 个对象 proposal：3,595 个因多物体/文字/坐标/线图风险进入人工拆分；2 张图中的 4 个对象通过保守单对象规则并生成平滑原生 SVG candidate。这 4 个仍需作者确认，均未自动入库；
- 每个元素带授权、署名、SHA-256、物理角色、3D/平面属性和 generation provenance；
- `spec_confirm.py` 将完整 spec 哈希绑定到作者回执，任何元素/文字/连接/尺寸修改都会要求重新确认；
- `spec_compile.py` 确定性组装 SVG，原生 `<text>`、代码生成箭头与连接、固定画布毫米尺寸；
- 同一元素槽位可设置 `asset_family + asset_variant + variant_options`，位置/尺寸不变，只让作者选择形体；
- `nature_gate.py` 检查 89/183 mm 画布、5–12 pt 字号、0.25–3 pt 线宽、语义色板和 600 dpi 输出；
- AI 补充元素必须用 `element_library.py ingest-ai` 登记模型、提示词哈希和审核人；
- `--safe-mode` 排除 AI 像素、AI 生成矢量与嵌入式位图，可直接生成投稿安全版本；
- `--source-derived-only` 进一步排除全部 `software` 占位图元；文章来源素材同时保留 `_texture.svg` 与原生 `_edit.svg`；
- 两版都保留论文 crop、源 SHA 和署名。`_texture.svg` 使用平滑路径、基础色与明度/渐变层匹配原图；`_edit.svg` 用可编辑圆/路径/渐变/原生文字表达同一物体；
- 默认编译使用 `render_mode: edit`；需要与来源 crop 做保真对照时显式设 `render_mode: texture`；元素槽位默认 `fit: contain`，禁止静默拉伸论文裁切；
- 同一 spec 修改后重新编译即可迭代，导出 SVG、PDF、600 dpi PNG 和 provenance manifest。

完整流程见 [`references/element-spec-pipeline.md`](references/element-spec-pipeline.md)，可运行示例见
[`assets/demos/element-spec/`](assets/demos/element-spec/)。

![article-derived element composition](assets/demos/element-spec/source-derived-output/source-elements.png)

QGP-jet 的 canonical 示例为
`assets/spec-examples/qgp-jet-paper-3d.spec.yaml`：Pb 核来自 Nature STAR 核形状图，
QGP 火球来自 arXiv:2512.00739 图重建，喷注运动与辐射语言取自 PRL 125, 122301。
整张图使用一个斜二测相机、一个反应平面和一套共享硬散射顶点；区域、核对称、背向
喷注、标签避让和投影声明均进入 IR。旧的软件图元样例只保留为编译回归对照。

示例默认使用每个文章来源元素的 `_edit.svg` 原生几何版；`render_mode: texture` 只用于与来源 crop 做可选的保真对照。

```bash
python scripts/spec_confirm.py figure.spec.yaml --show
python scripts/spec_confirm.py figure.spec.yaml --record \
  --by client --reply "元素和关系可以，开始编译"
python scripts/spec_compile.py figure.spec.yaml \
  --outdir out --stem figure --safe-mode
python scripts/visual_review.py --spec figure.spec.yaml \
  --svg out/figure.svg --png out/figure.png --pdf out/figure.pdf \
  --record --by client --reply "图和物理关系通过"
python scripts/spec_compile.py figure.spec.yaml \
  --outdir out --stem figure --safe-mode --final
```

另保留整图检索层 `assets/schematic-library/`，把“找图”和“能不能再分发”分开：

- **63 条**已核验的示意图 / 出处记录；
- **20 张**可在本地直接用于 `--ref` 的 CC0 / CC BY 图像；
- **43 条**订阅制、arXiv 默认许可或 NC/ND 的 metadata-only 记录；
- **5,245 篇**由 16 个 HEP 主题在 Nature 系列、APS、Science 系列与核心 HEP 期刊中检索、DOI 去重并剔除词面假阳性后得到的候选论文；OpenAlex 提供跨库种子，Crossref 扩展 Physical Review、Nature 系列与核心 HEP 期刊；
- 覆盖 QGP、初态、集体流、相图、喷注淬火、重味、手征效应、自旋极化、电磁场、UPC、核形变、强子化、小系统、EIC、探测器与观测量。

```bash
python scripts/schematic_library.py stats
python scripts/schematic_library.py search --topic jet-quenching --local-only
python scripts/schematic_library.py search --q detector --for-ref
python scripts/schematic_library.py validate
python scripts/schematic_library.py discover --max-per-query 50
python scripts/schematic_library.py discover-crossref --max-per-query 1000
python scripts/schematic_library.py prune-candidates
python scripts/schematic_library.py harvest-europepmc --query-id qgp --max-records 5
python scripts/article_element_harvester.py discover
python scripts/article_element_harvester.py harvest --retry-failed --download-pdf
python scripts/article_element_harvester.py status
python scripts/article_element_harvester.py harvest-catalog --all-figures --workers 4
python scripts/publisher_figure_harvester.py --dry-run
python scripts/publisher_figure_harvester.py --workers 12
python scripts/figure_element_candidates.py
```

订阅制、默认 arXiv 许可、NC、ND 图**只存 DOI / arXiv / 题目 / 许可 / 获取入口**，不把图片放进仓库。`--for-ref` 只返回本地、可再分发的图像。

PMC 采集按 graphic URL 去重；APS/PR 采集核对 landing page 的 CC BY 声明，并从 PDF 以 300 dpi 重建图区。题注含 `reprinted/adapted/permission/all rights reserved` 或题注无法提取时只留 metadata。`figure_element_candidates.py` 再把所有合法本地图按哈希去重、按 HEP 相关性过滤、按题注和视觉平坦度排序，生成审查拼图与对象候选 crop；自动 crop 不会直接进入元素库，必须经对象审查和原生 SVG 重建。

---

## ★ 分工：谁画、谁约束、谁验收

**IR 和检查脚本约束物理，作者决定构图。** 已给定参考图且要求可编辑 SVG 时，按对象直接绘制。图像模型适用于新图的构图与材质探索。

| 环节 | 谁做 | 为什么 |
|---|---|---|
| **画** | **逐图代码或图像模型** | 直接绘制时由代码控制对象几何、材质和放大效果。新图可用模型探索 |
| **约束** | **IR + `geometry_constraints`** | 防"好看但物理错"——模型单干最爱犯 |
| **验收** | **物理、构图和交付检查** | 核对可量化关系，检查文字、图层和渲染 |
| **返修** | **`repair_brief.py` → 模型改** | 光说"文字重叠"模型只能猜；返修单给归一化坐标 + 具体改多少 |

> 原生线性与径向渐变、透明路径和独立光晕可表达复杂材质。用渲染对照和试编辑检查可见效果。

### 喷注淬火：同草图、同模型 A/B

同一张草图、同一个模型，只差"用不用本 skill"：

| | 不调用 skill | 调用 skill |
|---|---|---|
| 观感 | 一样漂亮 | **一样漂亮** |
| 几何约束 6 项 | **过 2 项** | **过 6 项** |

不调 skill 那版的具体违规：加了 IR 禁止的装饰元素、喷注端点出界、
胶子辐射画在了两条喷注上（应只有淬火那条）、两喷注夹角 173°（应 180°）、
**表面偏置丢了**（|v−C|/R = 0.85，应有 0.72 —— 而这是整张图的物理）。

---

## 完整流程（路线 3）

```
输入（参考图 / 草图 / 描述）
   ↓
① 写 IR —— 物理层 + 元素 + 构图 + geometry_constraints
      用结构化规格记录科学表达；生图简报从 IR 编译
   ↓
② IR → 约束简报              scripts/ir_to_genbrief.py --stage sketch
   ↓
③ 出候选草图：无作者草图走 A→D（文字、风格、替换、物理修正）；
   有作者草图走 A→E（草图+一句话、同句纯文字、风格、从 A/B/C 选元素、物理修正）。
   输入与账本规则见 references/routing.md。
                             scripts/gen_figure.py --stage sketch
   ↓
④ ★ 草图矢量化 —— 人可改的 SVG 草图（必须输出）
                             scripts/sketch_to_vector.py
   ↓
⑤ ★ 闸口①：草图过物理检查（不能跳）      scripts/check_sketch.py
   ↓
⑤.5 ★★ 交接点：候选草图 → 你挑 / 你改   scripts/sketch_handoff.py（交出去）
       你改完传回 → 重过闸口①再用         scripts/sketch_ingest.py（灌回来）
       ★ 你点一下 → 留下**回执**才算问过      scripts/make_picker.py / scripts/choice_gate.py（v3.1）
   ↓
⑥ 出成品位图（--content-ref 草图 + --ref 风格） scripts/gen_figure.py --stage render
      ★ 简报侧先定风格档：ir_to_genbrief.py --stage render --style-mode auto
        （IR 写 3D/半写实 -> render3d 出 3D 渲染简报；参考图是风格书，不是内容模板）
   ↓
⑦ ★ 闸口②：成品位图再过一次同一个闸口    scripts/check_sketch.py --sketch 成品位图
      ★ 多张备选先机器排序（人眼只审没硬伤的）    scripts/pick_best.py
   ↓
⑧ 同时交原生几何与独立透明纹理两版 SVG，各自回渲染并验证不切换纹理的拖动
   ↓
⑨ 交付检查 + 返修单 → 交付（SVG 工作稿 + PDF 成品）
```

**为什么要这两道闸口**：机器判不了物理。草图阶段先拦一次"元素缺失 / 喷注画反"，
成品位图阶段再拦一次"生图模型自作主张改了物理"。**闸口不是装饰，是流水线上的卡尺。**

**为什么第 ④ 环要输出矢量草图**：草图是给人改的。位图草图改不动，
矢量化之后人能在 Illustrator 里直接拖动某个形体，改完再回去生成品位图。

---

## 三条路线，怎么选

|  | **路线 1：直接代码出图** | **路线 2：生图草图 → 代码完善** | **路线 3：生图草图 → 成品位图 → 重绘 SVG** |
|---|---|---|---|
| 中间产物 | 无 | 草图 PNG + **矢量草图 SVG** | 草图 PNG + **矢量草图 SVG** + 成品位图 |
| 谁保证物理 | 代码（`geometry_constraints` 直接可算） | 闸口① | 闸口① + 闸口② |
| 适合 | 精确、可参数化的图形 | 先探索视觉方案，再手工控制几何 | 需要保留生成位图的复杂光照和材质 |
| 成本 | 低 | 中 | 高 |

- **从文字或手稿探索新图**可走路线 3；已有指定成品且要可编辑 SVG，直接重绘。
- **需要按选定草图生成复杂光照和材质** → 路线 3，是 3D 生图任务的默认选择。
- **要批量扫参数 / 要代码直渲** → 路线 1（`scene_render.py` IR 直渲，或 `svg_lib` 手写）
- **要人插手改草图** → 路线 2（矢量草图交给人在 Illustrator 里改，再代码完善）

> 路线 2 和 3 的**前两段完全一样**（IR → 简报 → 生图 → 矢量草图 → 闸口①）。
> 区别只在第三段：2 是代码接着完善草图，3 是多跑一张成品位图再矢量化。
> 路线 3 最耗时，且草图进入成品渲染之前需要作者确认；确认后的位图是后续保真重建的依据。
> 路线 3 的最后一段也按对象直接重绘。

> ⚠️ **生图 key 由使用者自备**（环境变量 `DASHSCOPE_API_KEY`），skill 里不存任何 key；
> 没 key 也能 `gen_figure.py --dry-run` 走通全流程自检。


---

## 现成参考图 → 两版可编辑 SVG

默认同时交付 `<stem>_edit.svg`（原生几何重绘版）与 `<stem>_texture.svg`（独立透明纹理版），各附 PNG、源码和试编辑结果。两版使用同一对象表、viewBox 与原生文字；纹理版拖动仅改变组变换，不关闭纹理或切换重绘稿。 见 [双版 SVG](references/dual-svg.md)。

按对象直接重绘：量参考图的比例与锚点 → 列对象和前后关系 → 画出完整形体（包括可合理补画的遮挡部分） → 用真渐变、独立阴影和原生文字塑形 → 回渲染、隐藏/移动一个对象核对。SVG 不嵌位图；每个物体是可单独编辑的命名组。 操作与两张喷注图的源码见 [直接重绘 SVG](references/direct-svg-redraw.md)。已有位图基准时，用 [位图保真门禁](references/svg-fidelity.md) 分别验两版。复杂渐变按 [连续渐变指南](references/continuous-gradient-svg.md) 检查 4 倍局部和真实编辑。旧算法用于算法对照和已有临摹稿维护。草图快速交接仍可用 `sketch_to_vector.py`。

### 旧临摹工程的备用工具

维护旧稿或显式选择临摹备用时，先用 `raster_to_vector_semantic.py` 按物理对象临摹选定的位图，再从临摹层的掩膜重建几何。v4.27 在临摹前审计同色、弱边缘和遮挡次序的冲突，记录边界调整及其置信度。文字以真正的 SVG 文本保留。复杂光照可用沿对象轮廓裁切的矢量渐变带重建，不需要把整块对象作为 PNG 嵌入。

| 交付物 | 用途 |
|---|---|
| **Visual master** | 尽量保留源图的光照、渐变与轮廓，用于生成成品 PDF |
| **Edit master** | 按物理对象编辑形状、位置和基色 |
| **Pick 层** | 一次点击选中一个物理对象 |
| **发布清单** | 记录源文件、冲突报告和产物哈希，供 `release_gate.py` 检查 |

改动编辑稿后，用 `edit_to_visual.py` 重新生成成品与拾取层。当前支持改色、平移、缩放和适度形变；完全遮挡的几何和不存在于源图中的纹理无法可靠恢复。复杂图仍可能需要人工校正元素分区或文字；评估保真时，应看对象和边界区域的误差，避免白底稀释全图误差。详见[矢量流程](references/bitmap-to-vector.md)及 [v4.27 发布说明](CHANGELOG.md#v427--2026-11-11)。


## 示例预览

| 方向 | 预览 | 看点 |
|---|---|---|
| **位图 → 矢量三种做法对照**（重画 / 混合临摹 / 真渐变开关） | <a href="assets/demos/flow_semantic/cmp_three_ways.png"><img src="assets/demos/flow_semantic/cmp_three_ways.png" width="260" alt="集体流：源位图 / 混合临摹 / 真渐变 / 重画 四格对照"></a> | 同一个末态火球（v2 > 0）四种做法并排：**重画** 12 KB 且**物理量是参数**（`RX, RY = R0(1 +- V2)` 一行同时定火球扁度和箭头各向异性，实测箭头比 **1.55** 是算出来的）；**混合临摹** 38,079 `<path>` / 15 `<text>` / `<image>` **0**、MAE **2.70**、6.67 MB；**真渐变开关**反而更差（右火球 MAE **6.48 -> 7.28**、体积 6.67 -> 6.64 MB —— 占体积的是抗锯齿碎屑，换渐变省不到） |
| **喷注淬火 / 双喷注不对称**（路线③，v2.7.2） | <a href="assets/demos/jet_quenching/cmp_bitmap_vs_svg.png"><img src="assets/demos/jet_quenching/cmp_bitmap_vs_svg.png" width="260" alt="喷注淬火：位图 vs 临摹矢量"></a> | 新闸口**机器量出「IR 自己把几何写反了」**：按 IR 给的端点算，被淬火那侧只有 0.09W 就出射、另一侧反而 0.30W，3/3 草图一致照抄。修 IR 后弦长比 **4.00x**；34,076 `<path>` / **6 `<text>`** / `<image>` **0**，PDF 全图 MAE **1.797** |
| 自旋关联示意图（路线③ 全过程） | <a href="assets/demos/spin_semantic/cmp_preview.png"><img src="assets/demos/spin_semantic/cmp_preview.png" width="260" alt="自旋关联：位图 vs 临摹矢量"></a> | 上 = 生图模型的成品位图，下 = 临摹矢量回渲染；非文字区 MAE **0.518**、`<image>` **0** |
| 形变核 → 火球四阶段链（路线③ 全过程） | <a href="assets/demos/evo_semantic/cmp_preview.png"><img src="assets/demos/evo_semantic/cmp_preview.png" width="260" alt="形变核→火球：位图 vs 临摹矢量"></a> | 上 = 成品位图，下 = 全矢量临摹；MAE **0.626**、31005 `<path>` / `<image>` **0**、PDF 183x102 mm 纯矢量 |
| **形变核 → 火球 3D 版**（v2.6.7 风格档） | <a href="assets/demos/evo3d_semantic/cmp_bitmap_vs_svg.png"><img src="assets/demos/evo3d_semantic/cmp_bitmap_vs_svg.png" width="260" alt="形变核→火球 3D：位图 vs 矢量"></a> | 同一份 IR + 同一张参考图，只把 `--style-mode` 判成 `render3d`：火球从**纯色圆盘**变成内亮外暗的多层半透明 3D 渐变；686 `<path>` / **5 `<text>`** / `<image>` **0**，MAE 0.994 |
| **IR 的 `material` 从没进过简报 → 火球是颗光滑糖球**（v2.6.9） | <a href="assets/demos/evo3d_fireball_spec/cmp_fireball_specs.png"><img src="assets/demos/evo3d_fireball_spec/cmp_fireball_specs.png" width="260" alt="火球 5 方对照"></a> | T3-02 / Gemini / 旧 spec / 两个新 spec：**同一个模型、同一个 seed**，只把 `material` 写清楚并送进简报，火球内部高频能量 0.0103 → 0.0418（2.6~4 倍），从光滑糖球变成有内部结构的等离子体团 |
| **构图参考会把「扁平」当风格一起送进去**（v2.6.8） | <a href="assets/demos/evo3d_layoutref/cmp_refmodes.png"><img src="assets/demos/evo3d_layoutref/cmp_refmodes.png" width="260" alt="content-ref 三种送法的 A/B/C 对照"></a> | 同一份简报 / 同一 seed，只改 `--content-ref` 怎么送：原样送 → **纯色橙盘**；不送 → 3D 但构图跑掉；**降级成 layout-only → 3D 辉光 + 亮核，且构图相关 r 反而最高（0.904）**（★ v4.7 起降级改为 opt-in：它只对**扁平**草图成立；草图本身已经 3D 时降级是纯损失，见 `--content-ref-mode`） |
| UPC 示意图（三条落点并排） | <a href="assets/demos/upc_semantic/cmp_preview.png"><img src="assets/demos/upc_semantic/cmp_preview.png" width="260" alt="UPC：生图位图 / 语义临摹 / 代码直写"></a> | 1 生图位图 / 2 语义临摹 / 3 代码直写 —— 同一条主线的三种落点 |
| 生图模型的成品位图（原图） | <a href="assets/demos/upc_semantic/src_upc.png"><img src="assets/demos/upc_semantic/src_upc.png" width="260" alt="UPC 生图位图"></a> | 路线③ 的中间产物：只当作"更好的草图"，它过了闸口才允许照它画 |
| 手绘草图（路线②③ 的输入） | <a href="assets/demos/sketch_upc.png"><img src="assets/demos/sketch_upc.png" width="260" alt="手绘草图输入"></a> | 草图只要求"构图清晰、元素齐全"，质感由后面的生图负责 |

## 你需要提供

- **物理内容** —— 这张图要表达什么（几句话也行）。它是 IR 里 `physics` 的来源，也是闸口的判据。
- **参考图 / 草图**（可选但强烈建议）—— 上一步的**草图**走 `--content-ref`（构图依据，
  出图本来就该像它；★ 出成品位图时**原样送、不降级**（v4.7 起，`--content-ref-mode auto`
  = `full`）—— 位图这一步就是对草图的润色，形体 / 材质 / 光照 / 文字都该带进去；
  只有草图本身是**扁平稿**时才显式 `--content-ref-mode layout` 去掉扁平风格）；
  **风格参考**走 `--ref`（只给配色/线条/材质）。
  复现任务要另给原图。
- **目标规格** —— 单栏 / 双栏、目标期刊、要 SVG / PDF / PNG 里的哪些。
- **生图模型的 API key**（走路线②③时）—— 本 skill **不携带、不保存**任何 key，用你自己的
  （`gen_figure.py` 读环境变量 `DASHSCOPE_API_KEY`；没 key 可以 `--dry-run` 只出自检计划）。

## 产出

- **可编辑矢量**：按物理元素分层，保留可编辑文字。语义发布链交付 visual master、edit master、pick 层和发布清单。
- **成品 PDF**（默认 183×102 mm 双栏）+ 可选 PNG 预览；提交前请核对目标期刊的图件和 AI 使用要求。
- **中间产物全部落盘**：IR、生图简报、草图 PNG、**矢量化草图 SVG**、成品位图，以及
  每个 seed 的 `calls.jsonl`（model / seed / size / refs / prompt 指纹 / 耗时）。
- **验收记录**：闸口①/② 的逐条结论、SVG 回渲染与试编辑（直接重绘可报告原尺寸、面板及前景 MAE 用于诊断）、交付门禁、构图审计。
- **图层清单**（`*_layers.md`）：每个物理元素一行 —— 在 Illustrator / Inkscape 的图层面板里
  按名字点选就能改，不用在图里找。

---

## 安装

### Claude Code

```bash
git clone https://github.com/YuhaoPeng1103/hep-nature-figure.git \
  ~/.claude/skills/hep-nature-figure
```

或建软链：

```bash
ln -s /path/to/hep-nature-figure ~/.claude/skills/hep-nature-figure
```

装好后用 `/hep-nature-figure` 或在对话里描述任务即可触发。

### 其他平台

`SKILL.md` + `references/` 的内容是**平台无关的方法论**，可移植到
ChatGPT（Instructions + Knowledge 文件）、Cursor、Codex 等。

---

## 环境要求

**核心（必需）**：

```bash
pip install -r requirements.txt
# 或手动：
pip install numpy pillow cairosvg pymupdf matplotlib scipy shapely \
            pyyaml opencv-python
```

**按需**（不同图型需要不同工具）：

| 工具 | 用于 | 安装 |
|---|---|---|
| Inkscape | 人工精修矢量 | `sudo apt install inkscape` |
| LaTeX (pdflatex) | 公式、TikZ | `sudo apt install texlive-latex-recommended texlive-pictures` |
| Blender | 真 3D 几何 | https://www.blender.org/download/ |
| ROOT | `.root` 文件、领域惯例图 | https://root.cern/install/ |
| Asymptote | 程序化矢量图 | `sudo apt install asymptote` |
| Ipe | 公式密集的整图 | `sudo apt install ipe` |

**先用脚本探测本机有什么、缺什么该装什么**：

```bash
python3 scripts/check_tools.py
```

输出示例：

```
✅ 已可用（5）   Python+matplotlib · cairosvg · PyMuPDF · LaTeX · ROOT
❌ 缺失（6）     Inkscape · Ipe · Asymptote · Blender · Mathematica · Illustrator
                 ↑ 每项都给出对应平台的安装命令
```

> **缺工具 = 去装，不是绕开。** 这是这个 skill 的一条硬纪律。

---

## 快速开始

```bash
# 1. 看本机有什么工具
python3 scripts/check_tools.py

# 2. 从论文 PDF 切参考图
python3 scripts/extract_figures.py paper.pdf -o refs/

# 3. 写 IR（参考 references/ir-spec.md 的格式）
#    —— 这一步不可跳过，是物理正确性的保证

# 4. 按 IR 实现，渲染
#    图元库在 scripts/svg_lib.py

# 5. 迭代：与参考图并排对比
python3 scripts/compare_ref.py 参考图.png 我的图.png -o cmp.png

# 6. 交付前检查
python3 scripts/check_delivery.py fig.pdf fig.eps
```

### 多工具联合示例

```bash
python3 scripts/demo_combined.py
# 卡通示意(svg_lib) + 物理公式(TikZ) + 合成(PyMuPDF) → PDF + EPS
```

---

## 目录结构

```
.
├── SKILL.md                     路由器：判任务 → 写 IR → 选后端 → 执行 → 验证
├── CHANGELOG.md                 最近三版（更早见 docs/changelog/；每条都带实测对照）
├── requirements.txt             依赖（numpy / scipy / Pillow / shapely / cairosvg / PyMuPDF …）
├── references/                  写作与排查时翻的规范（见下面「内置参考」）
├── scripts/
│   ├── _console.py             内部：Windows 控制台编码兜底（所有脚本 import 它；拷脚本要一起拷）
│   ├── svg_lib.py               SVG 图元库（火球 / 圆柱 / 核子 / 壳 / 环 / 坐标轴 / 图层）
│   ├── geom.py                  shapely 布尔运算 → SVG path（外轮廓、有机团块）
│   ├── cartoon_lib.py           卡通示意（手绘感）图元
│   ├── scene_render.py          路线 1：IR 直渲（可批量扫参数）
│   ├── verify_scene.py          路线 1 的几何自检（量 IR 里写了数量的元素）
│   ├── ir_to_genbrief.py        IR → 生图简报（--stage sketch / render）
│   ├── ir_brief_audit.py       ★ IR → 简报的无损体检（哨兵法：字段没进简报 = IR 白写）
│   ├── ir_canvas.py            内部：IR 画布的唯一读取口（composition.canvas 优先，兼容 figure.canvas）
│   ├── gen_figure.py            ★ 第③步：生图（简报 → 草图 / 成品位图）。key 自备，支持 --ref
│   ├── trim_border.py           ★ 裁掉生图模型稳定画的 1~2px 外框（幂等）
│   ├── sketch_to_vector.py      ★ 第④步：草图矢量化成可改的 SVG（不用写 panels.py）
│   ├── sketch_handoff.py        ★★ 第⑤步前：多张草图 → 给人挑的一页 + 可编辑 SVG（v3.0 人机交接）
│   ├── sketch_ingest.py         ★★ 人改完的草图灌回流程：规范化画布 + **强制重过闸口①**（v3.0）
│   ├── make_picker.py           ★★ 客户选择入口（v3.1）：handoff 候选 → pick.html（双击可点、底栏给选择码）+ pick_sheet.png
│   ├── choice_gate.py           ★★ 客户拍板闸门（v3.1）：没有 handoff/choice.json 就不许出成品位图；--by 写 agent 判失败
│   ├── ref_guard.py             ★ 参考图角色闸门（v3.1；v4.13 加 LADDER_PREV）：--ref 只许风格书、sketch 的 --content-ref 只许手绘（+ 同一条阶梯上一轮的图）、render 的只许已过闸口①的草图；--run 先查后调
│   ├── ladder_gate.py           ★★ 提示词阶梯闸门：无作者草图 A→D；有作者草图 A→E；按账本核对档位、参考图和位图入口
│   ├── keep_gate.py             ★★ 阶梯相邻两档的「保留」对账（v4.13）：形体删除（上一版有→这一版没了）+ 质感漂移（东西还在但材质被换掉）—— 正是 L11 那条「C 档不许顺手换材质」的对账工具
│   ├── ir_layout_guard.py       ★ IR 版式锁闸门（v3.1）：把简报真的编译出来再扫「版式有没有被写死」
│   ├── check_sketch.py          ★ 闸口①/②：草图与成品位图的物理检查（可一次查多张 + --json + --sketch 量构图保真）
│   ├── pick_best.py             ★ 候选排序：吃 check_sketch --json 的报告，只把人眼留给没硬伤的
│   ├── raster_to_vector.py      位图 → 矢量（临摹备用）：逐像素 + 混合文字 + --groups
│   ├── raster_to_vector_semantic.py  位图 → 语义分层的全矢量 SVG（先理解再临摹）
│   ├── raster_vector/           上面那条的库（quadtree / labels / elements / panels / groupvec / grad_fit / raster_ops）
│   ├── check_tools.py           工具能力探测 + 装机指引
│   ├── check_render.py          渲染静默失败检测（渐变失效 / 字体丢失都不报错）
│   ├── check_delivery.py        投稿检查（矢量？文字可编辑？字号达标？）
│   ├── schematic_library.py     5.1 素材库：校验 / 检索 / OpenAlex+Crossref 发现
│   ├── article_element_harvester.py PMC OA 文章、图件与 CC BY PDF 的可重试采集
│   ├── publisher_figure_harvester.py APS/PR 与 arXiv CC BY 图件采集、题注权利筛查、PDF 300 dpi 图区
│   ├── figure_element_candidates.py 全图库去重、HEP 过滤、示意图排序与 review-only 对象 candidate
│   ├── priority_element_rebuild.py 408 张 high 图的逐对象去背景、审核与 SVG candidate
│   ├── build_element_library.py 生成 107 个可复现 system-primitives
│   ├── source_element_extract.py 从 CC BY 论文图裁取并矢量化 source-derived 元素
│   ├── rebuild_article_vectors.py 将高频文章来源元素按对象重建为原生 SVG
│   ├── element_texture_vectorize.py 生成可选平滑矢量纹理对照并记录 MAE（不改默认 `_edit.svg`）
│   ├── element_variants.py      同一语义槽位的多方案预览、客户选择与 spec 回写
│   ├── element_library.py       元素校验 / 检索 / AI 补充素材入库
│   ├── spec_confirm.py          作者确认完整 spec 并绑定 SHA-256
│   ├── spec_compile.py          spec → SVG / PDF / 600 dpi PNG
│   ├── visual_review.py         最终看图回执与 SVG/PNG 哈希绑定
│   ├── nature_gate.py           Nature 尺寸 / 字号 / 线宽 / 色板 / 安全模式
│   ├── delivery_gate.py         风格档案门禁（偏离超限 → 阻断）
│   ├── audit_composition.py     构图审计（文字重叠 / 线穿文字 / 出界 / 留白）
│   ├── audit_panels.py          多面板对齐审计
│   ├── assemble_panels.py       复合图拼版（保矢量）
│   ├── compare_ref.py           参考图与成图并排对比
│   ├── pdf_roundtrip.py         ★ 排版后的 PDF 回渲染 vs 原成品位图（超采样 + 亚像素对齐）
│   ├── style_bench.py / style_profile.py   风格量化与建档
│   ├── auto_converge.py         自动收敛循环（量 → 定位 → 修正 → 复测）
│   ├── extract_figures.py       从论文 PDF 自动切图
│   ├── repair_brief.py          返修单（归一化坐标 + 具体改多少）
│   └── demo_*.py                多工具联合 / 喷注淬火 / 时间线 示范
├── evals/
│   ├── test_tools.py            87 个回归 case（每个对应一个真实踩过的坑）
│   └── evals.json / README.md   评测清单
└── assets/
    ├── style-profiles.json      风格档案（门禁用；存**区间**不存点值）
    ├── t3-exemplars/            旧版 CC BY 参考图（17 张 + `NOTICE.md`）
    ├── schematic-library/       5.1 许可分级图库、候选索引、分类与采集报告
    ├── element-library/         元素级 SVG、授权/AI provenance、哈希与校验
    ├── spec-profiles/           Nature 2026 尺寸、字体、线宽、色板与 DPI 档
    ├── spec-examples/           元素级 IR schema 与完整示例
    ├── ir/                      8 套 IR 标准答案（含 UPC / 自旋关联 / 形变核→火球 三个完整算例）
    └── demos/
        ├── upc_semantic/        UPC 完整算例（词表 / 元素表 / 源图 / 并排预览）
        ├── spin_semantic/       自旋关联完整算例（同上，v2.6.3）
        ├── evo_semantic/        形变核→火球四阶段链（v2.6.5，含 A/B 实验台 sweep.py）
        ├── evo3d_semantic/     形变核→火球 **3D 风格档**（同一份 IR，--style-mode render3d，v2.6.7）
        ├── evo3d_layoutref/    构图参考的 A/B/C（--content-ref-mode layout，v2.6.8；v4.7 起降级为 opt-in）
        ├── evo3d_fireball_spec/ 火球 5 方对照：material 进简报前后（v2.6.9）
        └── jet_quenching/       喷注淬火全流程（v2.7.2：路径不对称闸口 + --q / --shade 边界）
```

---

## 内置参考（索引）

| 文件 | 什么时候看 |
|---|---|
| `references/routing.md` | 判任务 / 图型、写 IR、选后端、验证、选择草图阶梯之前 |
| `references/generate-flow.md` | 走路线 B、出草图 / 位图、位图→矢量七步之前 |
| `references/element-spec-pipeline.md` | 做元素级 IR、作者确认、矢量素材调用、Nature 规范导出和投稿安全模式时 |
| `references/scripts.md` | 查完整脚本表 / 某个脚本干什么 |
| `references/ir-spec.md` | 写 IR 之前 —— 六层规范（物理 / 元素 / 构图 / 风格 / 执行 / 验收） |
| `references/tool-selection.md` | 不确定该用哪个后端时（内容轴 × 风格轴） |
| `references/svg-cookbook.md` | 手写 SVG 时 —— 技法 + 7 个渲染陷阱 |
| `references/multi-tool.md` | 一张图要多个工具合做，或要定交付格式时 |
| `references/style-bench.md` | 要用风格指标做诊断时 —— 含 4 个测量陷阱 |
| `references/gotchas.md` | 渲染"看着成功其实失败"时（静默失败详解） |
| `evals/test_tools.py` | 改完任何工具之后 —— 跑一遍防"修一个坏一个" |
| `CHANGELOG.md` | 最近三版；更早的 v1.0–v4.21 与「踩过的坑」在 `docs/changelog/` |
| `assets/demos/upc_semantic/`、`assets/demos/spin_semantic/`、`assets/demos/evo_semantic/` | 想照抄一个完整算例（词表 + 元素表 + 命令 + 实测数字） |
| `assets/demos/evo_semantic/README.md` | 想知道「真 `<gradient>` 到底帮不帮忙」—— 那里有 5 档参数的 A/B 表 |
| `assets/demos/evo3d_semantic/` | 想知道「参考图 = 风格书，不是内容模板」怎么落地：同一份 IR 换个风格档，火球从纯色圆盘变成 3D 渐变 |
| `assets/demos/evo3d_layoutref/` | 想知道「出了图又干又平、火球是纯色圆盘」怎么救：`--content-ref` 三种送法的 A/B/C 实测表（**草图是扁平稿**时降级成 layout-only 后风格和构图**同时**变好；v4.7 起降级为 opt-in） |
| `assets/demos/evo3d_fireball_spec/` | 想知道「图看着很'AI'、火球像颗光滑糖球」怎么救：IR 的 `material` 进简报前后的 5 方对照 + 内部结构量化 |
| `assets/demos/jet_quenching/` | 想知道「IR 的几何要自洽」怎么落地：一个**被机器闸口量出写反了**的IR（弦长比 0.09W vs 0.30W），修好后 4.00x；顺带量到「路径数由 `--q` 定不是 `--R`」和「`--shade` 在羽化边缘上会碎」 |
| `assets/demos/flow_semantic/` | 想知道「位图→矢量到底有几种做法、重画和临摹该怎么选」：同一个末态火球的重画 / 混合临摹 / 真渐变开关三者对照 + 三条判据 |
| `assets/schematic-library/` | 按物理主题、图型、3D 风格或许可层级找参考图；先看素材库 README，再运行 `schematic_library.py search` |

---

## 五条硬纪律

写在 `SKILL.md` 里，是踩坑换来的：

0. **不要把版权受限的图打包发布**
   建参考图库前先看许可：CC-BY 可再分发（需署名），
   CC-BY-NC / 版权保留只能内部用。
   *踩坑*：本仓库最初打包了 8 张参考图，推之前查证才发现
   5 张来自 Springer Nature 综述和 Nature 非 OA 文章，已改为只留 CC-BY。

1. **几何量必须【量】，禁止【看】**
   数量、角度、比例、坐标必须写脚本扫像素得出。
   *踩坑*：目测 T3-03 的径向线得出"48 条"，脚本一扫是 **40 条**。

2. **绘制顺序就是 z 序**
   后画的盖住先画的，画反了元素会**凭空消失且不报错**。

3. **风格指标是【诊断工具】，不是【优化目标】**
   指标告诉你往哪看，不告诉你调到多少。
   *踩坑*：按指标"整体降饱和+加深描边"，把不该压暗的平面也压暗，
   3 项指标反而恶化、视觉更差。
   正确流程：**量 → 判断 → 把指标对应的像素可视化、找到具体原因 → 只改那一处 → 复测 → 看图**。

4. **物理正确性无法自动验证**
   复现任务有参考图当 ground truth；创作任务**必须人看**。
   **不要说"自动达到 Nature 级"**——能说的是"把偏离量化、让失败可见"。

---

## 关于参考图的版权

`assets/t3-exemplars/` **只包含 CC BY 4.0 开放获取的图**，现有 **17 张** T3 类风格参考
（STAR / ALICE / CMS，以及若干开放获取的 arXiv 论文；逐张署名与加工说明见
[`assets/t3-exemplars/NOTICE.md`](assets/t3-exemplars/NOTICE.md)）。
另有 **42 张**因版权原因**未随仓库分发**（订阅制 / arXiv 默认许可 / CC BY-NC-ND）——
同一份 NOTICE 里列了它们的出处与自行获取方式。

5.1 的 `assets/schematic-library/redistributable/` 同样只放 CC0 / CC BY 图；订阅制和
metadata-only 条目不含图片。使用前运行：

```bash
python scripts/schematic_library.py validate
python scripts/schematic_library.py search --topic <topic> --for-ref
```

自己建库：

```bash
python3 scripts/extract_figures.py 你的论文.pdf -o refs/
```

> **不要把版权受限的论文配图打包发布。** 这是使用本 skill 时容易踩的坑。

## 适用边界

- 物理检查只覆盖明确写入 IR 并可量化的约束；作者仍要核对科学表达。
- 复现精度随对象、输入分辨率和遮挡情况变化。完全被遮挡的部分没有可供重建的像素，不能把推断画成已知几何。
- 格式检查能核对 SVG/PDF 的位图、文字和字号。出版适用性取决于目标期刊的编辑政策及对图件来源的要求。
- 对可明确表示为图元的示意图，直接绘制 SVG 更易修改；对复杂光照，保真稿可能比编辑稿大。

---

## 与其他 skill / 工具的关系

- **`imagegen`（通用位图生成）** —— 只要一张好看的位图、不涉及物理正确性判定时用它；
  要"可核对的物理约束 + 可编辑矢量 + 交付格式检查"时用本 skill（路线②③自己调生图模型）。
- **`pdf`** —— 需要表单 / 提取 / 更复杂的 PDF 操作时交给它；本 skill 的投稿 PDF 走 Edge
  `--print-to-pdf`（cairosvg 出大 SVG 会 OOM）。
- **`visualize`** —— 交互式、探索式的图表和模拟用它；本 skill 只做**静态投稿图件**。
- **`presentations` / `documents`** —— 图件定稿后要放进 slides / 文稿时，把 SVG/PDF 交给它们。
- 本 skill **不做**统计检验、也不替论文叙事 —— 那部分交给对应工具。

---

## 参考

- [Nature 美术指南](https://www.nature.com/nprot/for-authors/protocols) —
  线稿/示意图首选 AI / EPS / PDF，必须可编辑矢量
- [Nature 配图模板](https://research-figure-guide.nature.com/resources/templates/)

---

## License

MIT
