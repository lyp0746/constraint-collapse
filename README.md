# 真空球 · The Vacuum Sphere

> **把理想一条条抽掉，看真实世界先塌在哪里——四轴、四开关与七区的反向分类**
>
> **Ablating the Idealizations, One by One — Reverse Classification into Four Axes, Four Switches, and Seven Zones (A Direction-Only Program)**
>
> 35 章 / 7 部分 / 21 图 / 222,692 汉字 · 印刷版 470 页 A4 · 电阅版 638 页 B5
> 状态：已发布（GitHub）；DOI 未申请。

---

## 中文

这本书不主张“第三领域”的统一理论，也不主张同调。它只做一件事：**先造一个没有约束的真空球（S0），再把理想化一条条抽掉，看真实世界在哪里塌。**

抽除是组合，不是一章一洞：单条抽掉只把参数放到极限，真实领域的位置由**同时抽掉哪几条**决定。由此得到四轴（容量 κ、反身 ρ、选择 σ̃、快慢 θ）、四开关（不可通约 M、不对称 A、非对易 N、层级 L/G）、输出向量（代价归属 w）与七区（含 B1／B2 两个窟窿）。上界统计力学、下界美学与诠释之间的各个领域，因此不是被同一个机制解释，而是**在同一张相图上各居其位**。

四层身份：**分类**（七区与 34 行台账）、**代数**（消融构成带单位元的幂等半群；稳定子与轨道；商是带窟窿的半格；分类命题 18.2 由脚本机核）、**谱系**（让出／弱回响／强回响）、**工程**（八例失败学案卷、七页决策卡、可拨的沙盘）。

只给方向，不给年份与幅度；每条主张带 A/B/C 等级，每章带失败线。作用域写死：**只覆盖共享状态的塌陷**；不相交系统记 N/A。

## English

This is not a unified theory and not a claim of homology. It builds a constraint-free **vacuum sphere (S0)**, then ablates the idealizations one by one and records **where the real world collapses first**.

Ablation is combinatorial: a single ablation only pushes a parameter to its limit; a real domain's position is fixed by **which ablations happen together**. Hence four axes (capacity κ, reflexivity ρ, selection σ̃, pace θ), four switches (incommensurability M, asymmetry A, non-commutativity N, layers L/G), an output vector (who pays, w), and seven zones plus two holes (B1/B2). Domains between statistical mechanics (upper bound) and aesthetics/hermeneutics (lower bound) are therefore not explained by one mechanism; they simply **occupy different positions on one phase diagram**.

Four layers: **classification** (seven zones, a 34-row ledger), **algebra** (ablations form an idempotent monoid with identity; stabilizer and orbit; the quotient is a semilattice with holes; the classification proposition 18.2 is machine-checked), **lineage** (yielding, weak/strong reverberation), **engineering** (eight failure case files, seven decision cards, an interactive sandbox).

Directions only — no dates, no magnitudes. Every claim carries an A/B/C grade and a failure line. Scope is fixed: **collapse of shared states only**; disjoint systems are recorded N/A.

---

## 结构 / Structure

| 部分 | 章 | 内容 |
|---|---|---|
| 一 真空球 | 1—3 | 零点、九条理想化、上界与下界、作用域 |
| 二 轴怎么量 | 4—9 | 分层记账；κ／ρ／σ̃／θ；四轴合看 |
| 三 四开关与输出 | 10—15 | M／A／N／L·G／w；开关合看 |
| 四 代数 | 16—20 | 算子、稳定子与轨道、划分与窟窿、判定树与核对器、最小模型 |
| 五 演化 | 21—25 | 跳跃、漂移、锁死、开维、图会动、谱系 |
| 六 前沿 | 26—31 | 大模型与 Agent、推荐、供应链、稳定币、医疗 AI、九问 |
| 七 边界与收束 | 32—35 | 反例清单、同名不同物、不主张什么、停止与接手 |

前置 3 篇（总纲、导论、读法）；后置 5 篇（结语、失败学案卷、术语表、案例索引、参考文献）；附录 A—F（形式化与证明、数据与复现、协议与稳健性、可证伪登记簿、工具与清单、证据与数据缺口）。

## 校次（四道可跑的关）/ Four runnable checks

```bash
python _series/lint/lint.py --item constraint-collapse   # 0 error 0 warn
python analysis/tree_check.py                            # 台账 vs 两棵判定树
python analysis/classify.py                              # 命题 18.2：16 格逐格比对
python analysis/xref.py && python analysis/numbers.py    # 引用与数字一致性
```

## 工作台 / Workbench

`assets/constraint-collapse-station.html`：单文件、零外链、断网可用。中心展品是 **16 格超立方**（命题 18.2 的实物）：四轴取过线／没过线，开关打开时整块“劈分”或“跳出为并列线”；另有四轴滑块沙盘、34 行台账点云、九问清单。

## 重建 / Build

```bash
python build_book.py --pdf        # 印刷版 A4
python build_book.py --ereader --pdf
python build_epub.py && python build_markdown.py
bash scripts/validate.sh && bash scripts/release.sh
```

## 边界 / Scope

只覆盖共享状态的塌陷；不相交系统记 N/A。不称“第三领域”、不称“同调”、不写宣言、不追 A 级证据。

## 许可 / License

正文与图：CC BY 4.0；代码（`analysis/`、`scripts/`）：MIT。见 `LICENSE`。
