# -*- coding: utf-8 -*-
"""Content for BESS carbon footprint / LCA and EU Battery Regulation 2027 article."""

SLUG = "bess-carbon-footprint-lca-eu-battery-regulation-2027"
DATE = "2027-01-02"
READ_TIME = 11
TAGS = [
    "BESS",
    "Carbon Footprint",
    "Life Cycle Assessment",
    "EU Battery Regulation",
    "Battery Passport",
    "Sustainable Procurement",
]

EN = {
    "category": "Sustainability & Compliance",
    "title": "BESS Carbon Footprint & LCA in 2027: EU Battery Regulation Rules, kg CO2e/kWh Benchmarks and a Buyer's Verification Checklist",
    "description": "What a compliant battery carbon footprint declaration actually measures, why 50–75 kg CO2e/kWh capacity is not the same as the EU functional unit, and how B2B buyers should verify LCA data before the February 2027 battery passport deadline.",
    "body": """## Why "kg CO₂e/kWh" Means Nothing Without the Functional Unit

Ask ten BESS suppliers for their product carbon footprint and you will likely get ten numbers between **19 and 145 kg CO₂e/kWh** — none of them directly comparable. The reason is not that some vendors are dishonest; it is that **the denominator changes with the functional unit**. A cradle-to-gate figure **per kWh of nameplate capacity** and a life-cycle figure **per kWh of energy delivered over service life** differ by roughly a factor of 50, because a 1 kWh storage cell delivers 3,000–5,000 kWh over its lifetime.

Under **Regulation (EU) 2023/1542**, a **carbon footprint (CF) declaration** for industrial batteries above 2 kWh will be scored in tenders, labelled by performance class and eventually capped. Meanwhile **the battery passport becomes mandatory on 18 February 2027** with no conditional clause. Accepting an unverified LCA PDF today risks tender disqualification or a customs hold at Rotterdam or Hamburg.

## What the EU Battery Regulation Actually Requires in 2027

The most widespread error in 2026 industry commentary is reading the nominal dates in Article 7 as automatic deadlines. They are not. Article 7(1) sets **"18 February 2026, or 18 months after the relevant delegated and implementing acts enter into force, whichever is later"** for rechargeable industrial batteries above 2 kWh. As of the last verified regulatory reviews in late November and December 2026, **neither the Article 7(1) methodology delegated act nor the declaration-format implementing act had been published in the Official Journal** — so the declaration obligation had not yet legally started.

| Obligation | Legal basis | Nominal date for industrial >2 kWh | Actual status / trigger |
|---|---|---|---|
| **CF declaration** | Art. 7(1) | 18 Feb 2026 | **Conditional**: 18 months after methodology + format acts are published in the OJ, whichever is later; not yet triggered |
| **QR code & battery passport** | Art. 13(6), Art. 77 | **18 Feb 2027** | **Fixed date, no conditional clause**; DPP Registry live since 20 Jul 2026 (Impl. Reg. (EU) 2026/1778) |
| **CF performance class label** | Art. 7(2) | 18 Aug 2027 | Conditional (+18 months after delegated act); **A–E classes shown in a Dec 2025 draft label, no adopted thresholds** |
| **Maximum CF threshold** | Art. 7(3) | 18 Feb 2029 | Conditional (+18 months); no numeric limit adopted |
| **Supply-chain due diligence** | Art. 48–53 | 18 Aug 2027 | Moved by Reg. (EU) 2025/1561 (Omnibus IV); €40m turnover threshold |
| **Recycled content** | Art. 8 | 18 Aug 2028 / 18 Aug 2031 | Disclosure first, then minimum shares (Co 16%, Li 6%, Ni 6%) |

The European Commission's **Digital Battery Passport Guidance** (v2.0, 71 data points; v5 of 23 Dec 2026, 72 points) explicitly marks **data points 17–19** — CF declaration, CF class label and responsible-sourcing disclosure — as *not to be filled* at the 18 February 2027 launch, pending the implementing acts. That is the legally clean reading. In parallel, **industry reports from August 2026** describe EU customs running substantive document checks on imported battery containers, including CF methodology, electricity-mix factors and mineral provenance. Treat that as **enforcement screening practice**, not as the Article 7 obligation itself — but plan your documents as if it were binding.

## CFB-IND: The Method Behind the Declaration

The technical basis for industrial batteries is the Joint Research Centre report **CFB-IND (EUR 40286, 2025)** — guidance for a future delegated act, **not yet law**. Five rules matter to anyone comparing supplier data:

1. **Functional unit:** **kg CO₂e per 1 kWh of total energy delivered over service life** for repetitive-supply batteries. Total energy equals initial usable capacity × **full-equivalent cycles (FEC)**, capped at **1,000 cycles/year**; if cycling is undocumented, the default is **400 FEC/year**. End of life is defined at **≥70% of initial usable capacity**.
2. **Backup exception:** a battery declared as **on-demand** and running **fewer than 40 FEC/year** is assessed per unit of backup service (**power × years**, default **2 years**) instead of per delivered kWh.
3. **System boundary:** raw material acquisition → main production → distribution → end-of-life recycling. **The use phase is excluded** unless design choices have a non-negligible influence; the **PCS/inverter may be excluded** because the core service is DC energy. Second-life and repurposed batteries are outside CFB-IND scope.
4. **Primary data:** per **Annex II**, company-specific data is mandatory for own production and for the **anode, cathode, electrolyte, separator and cell casing of the specific model and plant**; background data must be **ILCD-format**, aligned with **PEF / EF 3.1**.
5. **Verification and end-of-life:** a **notified body** audits the calculation and quality system (Module D1 / G), visiting cell, electrode and active-material plants; public and non-public study versions are required. End-of-life uses the **circular footprint formula** (**95% collection default**); **untraceable recycled content counts as zero**, and **offsets cannot reduce the declared value**.

The sharpest trap is **electricity modelling**. CFB-IND aligns with the EV method: **national average grid mix**, with **guarantees of origin (GOs) and PPAs not credited**; self-generation or a direct line can be reported separately. After 43 industry associations petitioned the Commission in mid-2025 the final act may move, but a supplier's green certificate bundle is **not currently a valid lever** for an EU declaration.

## Benchmarks: Why Published Numbers Disagree

| Study / source | Boundary & unit | Reported figure | What it does **not** tell you |
|---|---|---|---|
| **Peiseler et al., Nature Communications (2024)** | Cradle-to-gate, per kWh **capacity** | **LFP 54 / 62 / 69** (5th/50th/95th pct); **NMC811 59 / 74 / 115** kg CO₂e/kWh | Nothing about delivered kWh or cycle life |
| **Chinese factory-data pack LCA, EIA Review (2025/26)** | Cradle-to-gate, per kWh **pack capacity** | **LFP 75.5** vs layered-oxide **Na-ion 56.8** kg CO₂e/kWh | Fraunhofer/RWTH 2025 found the *opposite* at cell level (Na-ion 75–87 vs LFP 59–70) — boundary and grid dominate |
| **China storage value-chain white paper (Mar 2026, 11 cases)** | Mixed: per system capacity and per kWh **delivered** | Envision AC/DC integrated **63.01** kg CO₂e/FU; Gotion 2.7 MWh air-cooled container **144.89** kg CO₂e per kWh delivered over 10 yr (use & maintenance 41%) | "Use phase >50%" findings are **incompatible with the EU boundary**, which excludes use |

Raw materials and cell manufacturing typically contribute **79–98% of cradle-to-gate emissions**. The practical lesson: **never rank two quotations on a headline kg CO₂e/kWh figure** until you have normalised the boundary, the electricity factor set (EF 3.1, ecoinvent, CLCD or China national factors), the declared lifetime and the functional unit.

## Worked Example: Cycle-Life Assumptions Dominate the Result

Take a **1 kWh LFP cell** with **62 kg CO₂e/kWh capacity** cradle-to-gate. Assume **90% DoD** and an average state of health of **85%** over life:

- At **4,000 FEC** (400 FEC/year × 10 years — also the EU default): delivered energy = 4,000 × 0.90 × 0.85 = **3,060 kWh** → **20.3 g CO₂e/kWh delivered**.
- With a documented **6,000 FEC** duty (600 FEC/year × 10 years): delivered = **4,590 kWh** → **13.5 g CO₂e/kWh delivered**, a **33% reduction** with zero change to the cell or factory.
- At **8,000 FEC**: delivered = **6,120 kWh** → **10.1 g CO₂e/kWh delivered**, roughly half the first result.

This is why **lifetime substantiation is a carbon credential**: warranty terms, measured cycle data, DoD, auxiliary load and the 70% EoL definition move the declared number more than a modest change in cathode supplier. In the opposite direction, an undocumented backup battery falling back to the **2-year default** can look several times worse than a documented 10-year duty.

## China's Parallel Track: MIIT Filing Is Not an EU Declaration

Domestic buyers and export-oriented suppliers must keep **two calculation sets** separate:

- **MIIT 工信厅通装函〔2025〕551号 (30 Dec 2025)** established a mandatory carbon-footprint **filing pilot for EV traction battery packs above 2 kWh sold in China**, running to **31 Dec 2026** and normalising from **1 Jan 2027** on the 汽车动力电池碳足迹信息平台. It **recognises green certificates (绿证) and regional grid factors** and allows physical-direct-connection, specific-supply and national-average electricity models. **Scope is traction packs, not stationary BESS.**
- **T/CECA-G 0419—2026 《磷酸铁锂电池碳足迹核算指南》** (published 6 Jul 2026, effective **1 Aug 2026**) covers **cradle-to-gate** LFP battery accounting from lithium mining through cell/module ex-factory, excluding use and recycling, with functional unit = average capacity × DoD × cycles, under **GB/T 24067—2024**.
- The draft national standard **20243895-T-339** (《温室气体 产品碳足迹量化方法与要求 电能存储系统用锂离子电池》) goes further — it includes **use-phase losses, auxiliary loads and end-of-life**, using the recycled content approach (RCM), which is closer to a full Chinese life-cycle number than to the EU CFB-IND boundary.

So if a vendor says "we already filed with MIIT", that covers **EV traction batteries under Chinese factors with GOs accepted** — it is **not** an EU-compliant industrial-battery declaration. Customs screening reported in 2026 specifically flagged declarations calculated under the wrong method, **green certificates not tied to the production batch/line**, and gaps in **Li, Ni, Co and natural graphite provenance**.

## Three Expensive Misreadings to Avoid

1. **"CBAM will add a carbon tariff to our BESS exports."** False today. **Regulation (EU) 2023/956** applies by 8-digit CN code to six sectors only — **cement, iron and steel, aluminium, fertilisers, electricity and hydrogen**. Batteries and BESS containers are **not listed**. The real financial exposure is tender scoring, Article 7 compliance and due diligence, not a CBAM certificate.
2. **"The February 2026 deadline already passed, so we are non-compliant."** Also wrong — the Article 7 declaration is **act-triggered**, not date-triggered. Conversely, treating the delay as permission to do nothing is a mistake: building primary-data traceability across cell, electrode and material suppliers takes **12–18 months**.
3. **"A notified-body certificate equals the battery passport."** Different regimes. Conformity assessment is product- and site-scoped; the passport under **Art. 77(4)** is a per-battery dynamic data duty whose accuracy and upkeep sit with the **economic operator placing the battery on the market**.

## A 7-Point Verification Checklist for Your BESS Tender

1. Require the **functional unit and boundary in writing**: kg CO₂e per kWh delivered over life, with cycles/year, DoD, 70% EoL and the 400 FEC/year default stated explicitly.
2. Ask for **both** a per-kWh-capacity cradle-to-gate figure **and** a per-kWh-delivered figure, plus the exact factor set and reference year.
3. Confirm **model- and plant-specific primary data** for anode, cathode, electrolyte, separator and casing — not a group-average brochure number.
4. Require the supplier to state the **electricity model** (national average vs contractual instruments) and provide batch-linked energy data if green power is claimed for non-EU reporting.
5. Contract the **trigger, not the date**: CF declaration within a defined number of months after the Article 7 acts appear in the Official Journal, plus **QR/passport readiness by 18 February 2027**.
6. Request the **public and non-public LCA study versions** under NDA, and check notified-body scope (cell, electrode, active-material plants).
7. Add **traceability of Li, Ni, Co and graphite** and recycled-content evidence to your supplier qualification, aligned with the 18 Aug 2027 due-diligence timeline.

## Specifying a Lower-Carbon Storage Platform

Genuine reduction comes from **traceable upstream data, lower-carbon cell manufacturing, verified cycle life and leaner design** — not offsets. High-capacity cells and integrated AC/DC architectures cut steel, cabling and BoP material per kWh, while liquid cooling protects cycle life.

SolarStoragePro supplies **100–500 kWh [C&I battery cabinets](/products/ci-battery-cabinets)** and **1–5 MW [grid-scale BESS containers](/products/energy-storage-system)** built on LFP cells with documented cycle performance and IEC 62619 / UN38.3 / GB/T 36276-2023 / CE / IEC 60730 compliance. [Contact our engineering team](/contact) to discuss project-specific carbon data, battery passport readiness and lifecycle specification for your next tender.
""",
}

ZH = {
    "category": "碳足迹与合规",
    "title": "储能系统碳足迹与 LCA 实操指南（2027）：欧盟电池法核算口径、kg CO₂e/kWh 基准与采购核验清单",
    "description": "一份合规的电池碳足迹声明到底算的是什么？为什么 50–75 kg CO₂e/kWh 容量口径不能直接等同于欧盟申报值？面向工商业与出口项目，拆解 CFB-IND 功能单位、寿命假设、国内外双轨核算与 2027 年 2 月护照节点。",
    "body": """## 同一个「kg CO₂e/kWh」，为什么十家厂商给出十个数字

向十家储能供应商索要产品碳足迹，很可能拿到 **19 至 145 kg CO₂e/kWh** 之间彼此无法比较的十个结果。问题通常不是造假，而是**分母定义不同**：按**每 kWh 额定容量**核算的「摇篮到大门」数值，与按**全生命周期每 kWh 实际放电量**核算的欧盟口径，相差约 50 倍——因为 1 kWh 储能电芯在寿命内要吞吐 3,000–5,000 kWh 电量。

对工商业业主、EPC 与出口集成商而言，这已不是学术问题。依据 **欧盟《电池与废电池法规》(EU) 2023/1542**，容量大于 2 kWh 的可充电工业电池（含固定式储能）将面临**碳足迹声明、性能等级标签和后续最大限值**；而**数字电池护照在 2027 年 2 月 18 日强制落地，且没有条件顺延条款**。采购阶段收下一份未经核验的 LCA 报告，可能在投标评分或鹿特丹、汉堡港清关时直接变成损失。

## 欧盟电池法 2027 年到底要求什么

2026 年行业传播中最常见的误读，是把第 7 条的名义日期当成自动生效日。事实并非如此：第 7(1) 条对 >2 kWh 工业电池的原文是 **「2026 年 2 月 18 日，或相关授权/实施法案生效后 18 个月，以较晚者为准」**。截至 2026 年 11 月底至 12 月的最新法规核查，**第 7(1) 条的方法学授权法案与声明格式实施法案均未在《欧盟官方公报》发布**，因此该声明义务**尚未真正触发**。

| 义务 | 法律依据 | >2 kWh 工业电池名义日期 | 实际状态 / 触发条件 |
|---|---|---|---|
| **碳足迹声明** | 第 7(1) 条 | 2026-02-18 | **附条件**：方法学与格式法案在 OJ 发布后 18 个月，以较晚者为准；尚未触发 |
| **二维码与电池护照** | 第 13(6)、77 条 | **2027-02-18** | **固定日期、无顺延条款**；DPP 注册库已于 2026-07-20 上线（(EU) 2026/1778） |
| **碳足迹等级标签** | 第 7(2) 条 | 2027-08-18 | 附条件（授权法案后 18 个月）；2025 年 12 月标签草案展示 **A–E 五档**，**尚无已通过的数值阈值** |
| **碳足迹最大限值** | 第 7(3) 条 | 2029-02-18 | 附条件（+18 个月），尚无正式限值 |
| **供应链尽职调查** | 第 48–53 条 | 2027-08-18 | 经 (EU) 2025/1561（Omnibus IV）调整；营业额门槛 4,000 万欧元 |
| **再生材料含量** | 第 8 条 | 2028-08-18 / 2031-08-18 | 先披露，后设最低比例（Co 16%、Li 6%、Ni 6%） |

欧盟委员会《数字电池护照指南》（v2.0 共 71 项数据点；2026-12-23 的 v5 为 72 项）明确标注：**数据点 17–19**（碳足迹声明、碳足迹标签、负责任采购信息）「截至 2027 年 2 月 18 日暂不填报」，等待配套法案。这是法律层面的准确口径。与此同时，**2026 年 8 月起行业内披露欧盟海关已对进口电池柜开展实质单证抽检**，重点核验原材料来源代码、电力混合因子与绿电凭证批次匹配。应将其理解为**海关审查实践**而非第 7 条义务本身——但文件准备必须按最高标准执行。

## CFB-IND：声明背后的计算方法

工业电池的技术基础是欧盟委员会联合研究中心报告 **CFB-IND（EUR 40286，2025）**，它是未来授权法案的依据，**本身尚非法律**。以下五条直接决定供应商数据是否可用：

1. **功能单位**：循环供电型电池为**寿命内每交付 1 kWh 总电量的 kg CO₂e**。总电量 = 初始可用容量 × **完全等效循环次数（FEC）**，**上限 1,000 次/年**；无运行记录时默认 **400 FEC/年**；寿命终点定义为**可用容量保持率 ≥70%**。
2. **备用电源例外**：申报为**按需供电**且 **<40 FEC/年**的电池，改用「备电功率 × 运行年限」为功能单位，默认 **2 年**。
3. **系统边界**：原材料获取 → 生产 → 分销 → 报废回收；**使用阶段原则上排除**（除非电池设计对使用阶段有不可忽略的影响），**PCS/逆变器可排除**（核心服务为直流电能）。梯次利用与再制造电池不在 CFB-IND 范围内。
4. **初级数据**：自有生产环节，以及**阳极、阴极、电解液、隔膜、电芯壳体**必须提供**具体型号 + 具体工厂**的企业级数据；背景数据需为 **ILCD 格式**并经外部核验，企业需具备 ISO 9001/14001 类管理体系，方法对齐 **PEF / EF 3.1**。
5. **核查与报废**：由**公告机构（NB）**按 D1（批产）/ G（非批产）模块核查，并对电芯、电极与活性材料工厂现场审核；需提交公开与非公开两版研究报告。报废采用循环足迹公式，**回收率默认 95%**；**再生材料无溯源证据按零计**，**碳抵消不得抵扣声明值**。

最隐蔽的坑是**电力建模**。CFB-IND 与动力电池方法对齐：采用**本国电网平均排放因子**，**绿证（GO）与 PPA 等合同类工具不得抵扣**，自发自用或直供电线路可单列。2025 年 9 月已有 43 家行业组织联名呼吁重新考虑 PPA 处理，最终法案仍有变数，但**当前用国内绿证压低欧盟申报值并不合规**。

## 公开基准数据为何互相「打架」

| 来源 | 边界与单位 | 报告数值 | 不能直接推出的结论 |
|---|---|---|---|
| **Peiseler 等，Nature Communications (2024)** | 摇篮到大门，每 kWh **容量** | **LFP 54 / 62 / 69**（5/50/95 分位）；**NMC811 59 / 74 / 115** kg CO₂e/kWh | 无法换算为寿命交付电量口径 |
| **中国工厂实测电芯/电池包 LCA，EIA Review** | 摇篮到大门，每 kWh **电池包容量** | **LFP 75.5**，层状氧化物钠电 **56.8** kg CO₂e/kWh | 弗劳恩霍夫/RWTH 2025 电芯级结论**相反**（钠电 75–87、LFP 59–70）——边界与电网结构主导结果 |
| **储能价值链碳足迹白皮书（2026-03，11 个实证案例）** | 混合：按系统容量及按**交付电量** | 远景交直流一体化 **63.01** kg CO₂e/FU；国轩 2.7 MWh 风冷集装箱 10 年 **144.89** kg CO₂e/交付 kWh（使用与运维占 41%） | 「使用阶段占比 >50%」类结论**与欧盟边界不兼容**，欧盟排除使用阶段 |

原材料与电芯制造通常占摇篮到大门排放的 **79%–98%**。实操结论很明确：**在统一边界、排放因子集（EF 3.1 / ecoinvent / CLCD / 全国电力平均因子）、寿命假设与功能单位之前，不要拿两家的 kg CO₂e/kWh 直接比价排序。**

## 算例：寿命假设比换供应商影响更大

以 **1 kWh LFP 电芯、摇篮到大门 62 kg CO₂e/kWh 容量**为例，假设 **90% DoD**、寿命内平均健康状态 **85%**：

- **4,000 FEC**（400 次/年 × 10 年，亦为欧盟默认值）：交付电量 = 4,000 × 0.90 × 0.85 = **3,060 kWh** → **20.3 g CO₂e/交付 kWh**。
- 有实测运行记录支持 **6,000 FEC**（600 次/年 × 10 年）：交付 **4,590 kWh** → **13.5 g CO₂e/交付 kWh**，电芯与工厂一字未改，声明值下降 **33%**。
- **8,000 FEC**：交付 **6,120 kWh** → **10.1 g CO₂e/交付 kWh**，约为第一种情形的一半。

由此可知**寿命佐证本身就是碳资产**：质保条款、实测循环数据、DoD、辅助能耗与 70% EoL 定义对声明值的影响，往往超过更换正极供应商带来的小幅改善。反之，缺少运行记录的备用型电池一旦落入**默认 2 年**，结果可能成倍恶化。

## 国内双轨：工信部备案 ≠ 欧盟合规声明

出口型供应商与国内项目方必须把**两套账分开**：

- **工信厅通装函〔2025〕551 号（2025-12-30）** 针对**在中国销售的 >2 kWh 电动汽车动力电池包**建立碳足迹备案试点，试运行至 **2026-12-31**，**2027-01-01 起常态化申报**，平台为「汽车动力电池碳足迹信息平台」。该体系**认可绿证与区域电网因子**，提供物理直连、特定供应、全国平均三类电力模型。**范围是动力电池包，不是固定式储能电池。**
- **T/CECA-G 0419—2026《磷酸铁锂电池碳足迹核算指南》**（2026-07-06 发布、**2026-08-01 实施**）规定 LFP 电池**摇篮到大门**核算，覆盖锂矿开采至电芯/模组出厂，不含使用与回收；功能单位为寿命总交付电量（平均容量 × DoD × 循环次数），遵循 **GB/T 24067—2024**。
- 国标征求意见稿 **20243895-T-339《温室气体 产品碳足迹量化方法与要求 电能存储系统用锂离子电池》** 进一步纳入**使用阶段损耗、辅助用电与生命末期**，并采用再生成分法（RCM），更接近「中国版全生命周期值」，而非欧盟 CFB-IND 边界。

因此，供应商若说「我们已完成工信部备案」，那只覆盖**按中国因子核算、认可绿证的动力电池**，**不能等同于欧盟工业电池合规声明**。2026 年海关抽检披露的三类问题——**方法学/边界不符、绿电凭证与生产批次对不上、锂/镍/钴/天然石墨溯源断档**——正是双轨混用最典型的后果。

## 三个代价高昂的误判

1. **「CBAM 会对储能出口加征碳关税」。** 目前不成立。**(EU) 2023/956** 按 8 位 CN 编码仅覆盖**水泥、钢铁、铝、化肥、电力、氢**六大类，电池与储能集装箱**不在清单内**。真正的成本敞口在投标碳评分、第 7 条合规与尽职调查，而非 CBAM 证书。
2. **「2026 年 2 月已过期，我们已违规」。** 同样错误：第 7 条声明是**法案触发**而非日期触发。但把顺延当成「可以不做」同样危险——打通电芯、电极与材料厂的初级数据链通常需要 **12–18 个月**。
3. **「拿到公告机构证书就等于有了电池护照」。** 两者是不同制度：符合性评估针对产品与工厂；**第 77(4) 条的护照**是「每块电池」的动态数据义务，准确性与维护责任在**将电池投放市场的经济运营商**。

## 储能招标文件中的 7 项核验清单

1. 书面锁定**功能单位与边界**：寿命内每交付 kWh 的 kg CO₂e，并写明循环次数/年、DoD、70% EoL 与 400 FEC/年默认值。
2. 同时索取**每 kWh 容量的摇篮到大门值**与**每 kWh 交付电量值**，附排放因子集与参考年份。
3. 核验阳极、阴极、电解液、隔膜、壳体的**型号级/工厂级初级数据**，拒绝集团平均宣传值。
4. 要求供应商说明**电力模型**（电网平均或合同工具）；如为非欧盟报告主张绿电，须提供与生产批次对应的电量凭证。
5. 合同写**触发条件而非死日期**：第 7 条法案在 OJ 发布后 X 个月内交付声明，并明确 **2027-02-18 前的二维码/护照就绪义务**。
6. 在 NDA 下审阅**公开与非公开两版 LCA 研究报告**，核查公告机构是否覆盖电芯、电极与活性材料工厂。
7. 将**锂、镍、钴、石墨溯源**与再生材料证据纳入供应商准入，提前对齐 2027-08-18 尽职调查节点。

## 用工程手段真正降碳

可信的减排来自**可追溯的上游数据、低碳电芯制造、经实证的更长循环寿命与更精简的系统设计**，而非购买抵消额度。大容量电芯与交直流一体化架构可降低单位 kWh 的钢结构、线缆与 BOP 材料用量；液冷与合理充放电策略则在实际工况下守住循环寿命，直接拉低「每交付 kWh」分母对应的排放强度。

SolarStoragePro 提供 **100–500 kWh [工商业储能柜](/products/ci-battery-cabinets)** 与 **1–5 MW [电网级储能集装箱](/products/energy-storage-system)**，采用 LFP 电芯并具备 IEC 62619、UN38.3、GB/T 36276-2023、CE、IEC 60730 认证与可查证的循环性能数据。[联系我们的工程团队](/contact)，获取项目级碳数据口径、电池护照准备方案与面向欧盟及国内招标的寿命规格建议。
""",
}
