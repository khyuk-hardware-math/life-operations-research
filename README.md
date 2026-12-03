# 🧭 人生优化运筹系统 · Life Operations Research (Life-OR)

> **用运筹学、严格逻辑与百部经典，把同样的人生时间活出 3×–5× 的厚度。**  
> *An Engineering-Grade Personal Operations Research System & 1-Click AI Agent Skill for 3x–5x Life Density, Rigorous Logic, Evidence-Based Health, and High-Stakes Decision Making.*

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![AI Agent Skill](https://img.shields.io/badge/AI%20Agent%20Skill-Ready-brightgreen.svg)](SKILL.md)
[![Books Distilled](https://img.shields.io/badge/Distilled%20Corpus-100%20Classics-orange.svg)](docs/04_100_books_corpus.md)

---

## ✨ 为什么做这个项目？(Why Life-OR?)

市面上大多数“效率/成长指南”都是不可复现的情绪鸡汤。本项目把**工业运筹学（华罗庚《统筹方法》+ CPM）**、**科学巨匠的严格逻辑证明术（伽利略/费曼/图灵/沃德/塞麦尔维斯/贝叶斯）**、**顶级商业与机制设计（贝索斯/高德拉特/维克里/纳瓦尔）**以及 **100 部经典与高星开源书籍**，全部蒸馏成**零废话、可验证、可一键装进 AI Agent 的操作系统**！

```mermaid
flowchart LR
  IN["有限人生时间 (24h/天)"] --> OR["⏱️ 时间折叠与并行运筹<br/>关键路径 + 后台异步 + 批处理 + GTD"]
  OR --> LOGIC["🧠 1秒看穿道理与防大坑<br/>20°特值 + 反证法 + 费曼证伪 + 单双向门"]
  LOGIC --> HEALTH["🩺 循证健康与长寿底盘<br/>自然频数贝叶斯 + Input×Output"]
  HEALTH --> OUT["🚀 3×–5× 人生厚度与复利"]
```

---

## 📦 五大核心模块 (Core Modules)

| 模块 | 文档直达 | 解决什么痛点？ |
| :--- | :--- | :--- |
| **01. 时间折叠与并行运筹** | [docs/01_time_pipelining_and_or.md](docs/01_time_pipelining_and_or.md) | 一趟做多件事：慢任务先起步跑后台、前台并行高脑力、批处理消灭切换税、GTD 清空大脑 |
| **02. 1秒看穿道理与硬核逻辑** | [docs/02_first_principles_logic_weapons.md](docs/02_first_principles_logic_weapons.md) | 10 大突破思维武器（$20^\circ$ MVP特例/极端边界/对称/量纲）+ 6 大科学工程反证与排错武器 |
| **03. 循证健康、商业与沟通决策** | [docs/03_evidence_based_health_and_decisions.md](docs/03_evidence_based_health_and_decisions.md) | 体检 7.8% 真概率贝叶斯防恐慌、单/双向门 + 事前验尸 + TOC 瓶颈 + 维克里机制 + 蓝眼睛对齐 |
| **04. 100 部经典与开源书蒸馏库** | [docs/04_100_books_corpus.md](docs/04_100_books_corpus.md) | 10 大维度 × 每维 10 部 = 100 部零水分第一性公理与触发规则 |
| **05. AI-Native Skill 一键接入** | [SKILL.md](SKILL.md) + [scripts/self_eval.py](scripts/self_eval.py) | 直接装进 Claude Code / Codex / Antigravity / Cursor，让 AI 每一轮自动用这套智慧帮你思考 |

---

## 🤖 1-Click 安装为 AI Agent Skill (Quick Start)

```bash
# 克隆仓库
git clone https://github.com/khyuk-hardware-math/life-operations-research.git

# 方式 A：作为标准 Agent Skill 挂载（兼容 Antigravity / Codex / Claude Code）
cp -r life-operations-research ~/.agents/skills/life-operations-research

# 运行自带 12 场景确定性自测（零外部依赖）
python3 life-operations-research/scripts/self_eval.py
```

---

## 📜 开源协议与声明

* 本项目采用 [MIT License](LICENSE) 开源，欢迎 Fork、PR 补充更多可证伪的高密度人生运筹模型。
* 健康与法律章节仅提供循证逻辑框架与风险自查清单，**不构成医疗诊断或专业法律意见**；涉及重大疾病或重资产签约请务必咨询执业医生与律师。
