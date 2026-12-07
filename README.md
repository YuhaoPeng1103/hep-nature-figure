# hep-nature-figure (V6.0.0)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**面向高能核物理（HEP）的零 AI 程序化科研示意图生成与物理认证引擎。**

V6.0.0 彻底摆脱「AI 生图好看但物理错」的不可控路径，以**双路线程序化渲染（Blender 4.5 Cycles 3D + 原生可编辑 2.5D SVG）**为核心，配合 **25 项可执行物理硬门禁（`P1`–`P25`）** 与 **Fail-Closed 三态认证（`COMPLETE` / `PARTIAL` / `ABSTAIN`）**，将手绘草图或物理描述转化为结构清晰、可编辑、物理可核验的高能核物理期刊示意图。

> **版本定位与边界**：V6.0.0 为程序化渲染、实验性物理门禁与显式不确定性披露的研究里程碑版，尚非无人值守的全自动投稿级生成器；涉及定量数据曲线或特定文献约定时，须由作者提供核验数据与公式定义。历史演进记录见 [CHANGELOG.md](CHANGELOG.md)。

---

## V6.0.0 示例效果（100% 零 AI 程序化生成）

以下示例全部由 V6.0.0 零 AI 引擎（Blender 4.5 Cycles + 原生可编辑 SVG）直接生成并通过 `physics_gate.py` 物理门禁：

### Style B — 3D 写实明暗（`cartoon3d.py` + `svg_overlay.py`）

| QGP 电磁场、无散 RK4 细磁力线与扁平洛伦兹收缩核（`P1`/`P2`/`P5` PASS） | 各向异性 QGP 体积渲染与解析高斯 $-\nabla P$ 膨胀（`P1`/`P8`/`P17` PASS） |
|---|---|
| ![QGP EM Fields 3D](assets/v6-showcase/styleB_qgp_em_fields_3d.png) | ![Anisotropic Hydro 3D](assets/v6-showcase/styleB_anisotropic_hydro_3d.png) |

### Style A — 2.5D 纯原生可编辑矢量（`vector25d.py`）

| 重离子碰撞五阶段演化（$t<0$ 碰撞前 + $\tau \ge 0$，`P15` PASS） | 重子–反重子夸克重排与规范 QCD 色单态（`P16` PASS） |
|---|---|
| ![Heavy-Ion 5-Stage Evolution](assets/v6-showcase/styleA_heavy_ion_5stage_evolution.png) | ![Baryon Rearrangement QCD Color](assets/v6-showcase/styleA_baryon_rearrangement_qcd_color.png) |

| 纵向膨胀洛伦兹力与楞次感应反向磁场（`P1`/`P18` PASS） | $D^0 \to K^-\pi^+$ 次级顶点正交 $\text{DCA}=L\sin\theta$ 与反向偏转（`P12` PASS） |
|---|---|
| ![Lorentz Force and Lenz Induction](assets/v6-showcase/styleA_lorentz_lenz_induction.png) | ![D0 Displaced Vertex](assets/v6-showcase/styleA_d0_displaced_vertex.png) |

---

## 核心架构：双路线零 AI 渲染引擎

根据题材几何特征自动路由，不强行用单一工具画所有图：

| 路线 | 后端库 | 适用高能核物理题材 | 核心特性 |
|---|---|---|---|
| **Style B（3D 写实明暗）** | `assets/blender-cartoon-lib/cartoon3d.py` + `svg_overlay.py`（Blender 4.5 Cycles） | 3D 核碰撞几何、QGP 火球、电磁场/涡旋、喷注淬火、桶形探测器剖视、全息 3D 弦 | 多形态 QGP 体渲染（`rich_partonic_plasma` / `anisotropic_dome` / `hydro_contour_core` / `vortical_swirl` / `hadronizing_cool_cloud`）、32 小夸克 + 12 细胶子、RK4 无散毕奥-萨伐尔细磁力线、扁平规则洛伦兹收缩核圆盘、解析高斯压强梯度 $-\nabla P$ 耦合、哑光陶瓷默认材质（`roughness ≈ 0.46–0.58`）、3D→2D 相机投影原生 SVG 标注 |
| **Style A（2.5D 原生矢量）** | `assets/blender-cartoon-lib/vector25d.py`（纯原生 SVG + CairoSVG） | 费曼图与偶极子散射、QCD 相图、Bjorken 光锥、多阶段演化条、核交叠与方位角、次级顶点拓扑、神经网络架构 | 闭合卷曲费曼胶子线（`feynman_gluon_spring_path`）、中点箭头费曼线（`mid_arrow_line_svg`）、解析切线贝塞尔箭头（`bezier_arrow_svg`）、双圆交叠解析透镜（`two_circle_lens_svg`）、规范 QCD 色语义锁（`QCD_COLOR_SEMANTICS`）、两遍白光晕防遮挡文字（`halo_text_svg`）、原生 `\vec`/`\hat`/`\bar` 矢量重音 |

---

## 物理硬门禁与 Fail-Closed 三态认证

所有出图脚本在渲染前必须通过 `assets/blender-cartoon-lib/physics_gate.py`（纯 Python 零外部依赖），覆盖 **25 项物理校验（`P1`–`P25`）**：

- **碰撞与电磁几何**：右手坐标系与束流 $z$ 轴（`P1`）、毕奥-萨伐尔磁场符号（`P2`）、轨道角动量（`P3`）、喷注淬火路径差 $L_1 < L_2$（`P4`）、碰撞参数 $b \perp \text{beam}$（`P5`）、超边缘碰撞 $b > 2R_A$ 与线偏振（`P6`）、洛伦兹力与楞次感应反向磁场（`P18`）。
- **流体、核结构与自旋**：涡旋与 $\Lambda$ 整体极化（`P7`）、形变核短轴 $-\nabla P$ 膨胀与高斯压强梯度解析耦合（`P8` / `P17`）、$^{16}\text{O}$ 四面体 $\alpha$ 团簇（`P9`）、自旋-1 排列 $\rho_{00}$ 宇称守恒（`P10`）、自旋机制–方程族语义锁（`P19`，严格区分 spin-$1/2$ 线性 $\cos\theta^*$ 弱衰变极化率与 spin-$1$ $\cos^2\theta^*$ 自旋排列）、螺旋度基正交性（`P25`）。
- **运动学、色单态与拓扑**：HBT 逆尺度 $\Delta q \sim \hbar/R$（`P11`）、次级顶点正交 $\text{DCA} = L\sin\theta$ 与相反电荷磁场偏转（`P12`）、横动量守恒（`P13`）、DIS/TMD 3D 横平面（`P14`）、非负 Bjorken 固有时间 $\tau \ge 0$（`P15`，碰撞前强制用 $t < 0$）、规范 QCD 色单态配对（`P16`）、质量加权雅可比质心（`P20`）、$q\bar{q}$ 偶极子费曼数流反向（`P21`）、有向闭合回路（`P23`）、多视角坐标一致性（`P24`）。
- **Fail-Closed 认证 (`certify_scene` + `P22`)**：严格依据校验结果输出 `COMPLETE`（全部关键物理与标注核验通过）、`PARTIAL`（保留可见几何并对模糊/缺失处显式标注 `[?]` 或 `Illustrative reconstruction — numerical data unverified`）、`ABSTAIN`（机制歧义时拒绝对话臆测）或 `PHYSICS_ERROR`，严禁跳过未解项自宣完成。

完整规则清单（Rules `P20`–`P42`）见 [`references/sketch-to-journal-constraints.md`](references/sketch-to-journal-constraints.md)。

---

## 快速开始

### 1. 环境依赖

- Python 3.10+、`cairosvg`、`Pillow`
- Blender 4.5+（仅 Style B 3D 渲染需要）

### 2. 运行物理门禁自检（24 正例 + 23/23 负例物理陷阱）

```bash
python assets/blender-cartoon-lib/physics_gate.py --selftest
```

### 3. 调用方式

将本仓库安装为 Agent Skill（入口见 [`SKILL.md`](SKILL.md)），直接向 Agent 提供**高能核物理手绘草图**或**物理场景描述**：

- 3D 场景（如重离子碰撞、QGP 电磁场、探测器剖视）→ 自动调用 `cartoon3d.py` + `physics_gate.py` + `svg_overlay.py` 导出透明 3D 渲染与原生 SVG 复合稿（`.svg` + `.png`）。
- 2.5D 场景（如费曼图、偶极子演化、QCD 相图、次级顶点）→ 自动调用 `vector25d.py` + `physics_gate.py` 导出纯原生可编辑 `.svg` 与高分辨率 `.png`。

---

## 目录结构（V6.0.0 核心）

```text
hep-nature-figure/
├── SKILL.md                                   # V6.0.0 Agent 技能入口与执行协议
├── README.md                                  # 项目总览（本文件）
├── CHANGELOG.md                               # 版本变更历史
├── assets/
│   ├── blender-cartoon-lib/
│   │   ├── cartoon3d.py                       # Style B: Blender 4.5 Cycles 3D 资产与材质库
│   │   ├── svg_overlay.py                     # 3D->2D 相机投影锚点 + 原生 SVG 标注合成器
│   │   ├── vector25d.py                       # Style A: 2.5D 纯原生可编辑矢量图元库
│   │   └── physics_gate.py                    # P1-P25 物理硬门禁 + Fail-Closed certify_scene()
│   └── spec-profiles/
│       └── journal-clean-vector-25d.json      # 2.5D 期刊矢量配色与字号规范
└── references/
    └── sketch-to-journal-constraints.md       # 物理约束、排版与三态认证规则（Rules P20-P42）
```

---

## 许可

代码与文档采用 [MIT License](LICENSE)。
