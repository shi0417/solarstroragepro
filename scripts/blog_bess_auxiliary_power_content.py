# -*- coding: utf-8 -*-
"""Content for BESS auxiliary power consumption / parasitic load / metering boundary article."""

SLUG = "bess-auxiliary-power-consumption-metering-boundary-guide"
DATE = "2026-12-29"
READ_TIME = 11
TAGS = [
    "BESS",
    "Auxiliary Power",
    "Parasitic Load",
    "Round-Trip Efficiency",
    "IEC 62933-2-1",
    "LCOS",
]

EN = {
    "category": "Engineering Design",
    "title": "BESS Auxiliary Power Consumption: How Parasitic Loads and Metering Boundaries Distort RTE and LCOS (2026 Guide)",
    "description": "A 14.7 MW Italian BESS spends 80% of its time idle and consumes 29 kW of auxiliary power on average. Learn how cooling, standby loads and separate auxiliary feeders change real round-trip efficiency, LCOS and contract guarantees, with IEC 62933-2-1 and GB/T 36549 metering rules.",
    "body": """## The Efficiency Number That Doesn't Match Your Electricity Bill

In August 2026, *Batteries* published a 13-month field study of a **14.7 MW / 8.8 MWh LFP BESS** in Italy contracted for Terna's Fast Reserve service (Dimovski et al., *Batteries* 2026, 12, 288). The plant was **idle 80.39% of the time**, and its auxiliary systems — air-cooled HVAC units fed from a **separate fifth feeder** — drew **8.5 to 72 kW, averaging 29 kW**. Measured against total daily exchanged energy, auxiliary consumption had a **median share of 4.5%** but ranged from 1.5% to nearly 100% on mostly idle days.

That spread is the commercial problem. Two bids can quote the same **round-trip efficiency (RTE)** and still deliver different net energy and **levelized cost of storage (LCOS)**, because **auxiliary power** is driven by *operating hours and ambient temperature*, not only by throughput. For buyers, the first question is not "what is your RTE?" but **"at which meter, and does it include cooling and standby?"**

## What Counts as Auxiliary Power — and What Does Not

**Auxiliary power** (parasitic load) is electricity consumed by subsystems that keep the BESS safe, controlled and inside its thermal window without storing or delivering energy. **Auxiliary power** is an instantaneous demand in kW; **auxiliary energy** is its time integral in kWh. A 5 kW chiller running for two hours consumes 10 kWh — not 43,800 kWh a year.

| Subsystem | Typical electrical loads | Duty pattern |
|---|---|---|
| Thermal management | Chiller compressors, glycol pumps, fans, heaters | Intermittent; rises with ambient temperature and C-rate |
| BMS and EMS | Controllers, sensors, switches, communications | Continuous, low fixed draw |
| Fire and safety | Detection panels, off-gas sensors, suppression auxiliaries | Continuous readiness |
| Enclosure | Lighting, ventilation, dehumidification | Continuous or thermostat-driven |
| PCS and transformer auxiliaries | Cabinet fans, control supplies, monitoring circuits | Load-dependent plus standby floor |

Two exclusions matter: **conversion losses** in cells, busbars, PCS and the main transformer belong to the conversion chain, not to auxiliary load; and **active standby consumption** is not **cell self-discharge** — a plant held ready for frequency response can burn kilowatts while SoC barely moves (PNNL/Sandia, PNNL-22010 Rev. 2).

China's **GB/T 36549** (2018 edition in force; 2025 revision draft) encodes this split: **站用电率** (auxiliary rate) = auxiliary energy ÷ off-grid energy, alongside **储能损耗率** and **变配电损耗率**, with **电站综合效率** = on-grid ÷ off-grid energy as the headline metric.

## Why Cooling Sets the Floor: The 1.3–1.4× Multiplier

Thermal management is typically the largest auxiliary consumer. Since **cooling electrical demand ≈ heat dissipated inside the conditioned space ÷ COP**, and chiller **COP is commonly 2.5–3.5**, every **1 W of I²R or converter heat released inside a cooled enclosure costs roughly 1.3–1.4 W at the meter**. Industry analyses put HVAC and auxiliary load at **1.5–5 percentage points of RTE**; a 5 MWh liquid-cooled block with an external PCS draws roughly **11–22 kW (0.8–1.6% of PCS rating)** depending on climate, while DC-block auxiliary energy is often estimated at **1.5–4% of throughput**.

Two consequences follow. **Integration moves converter heat into the battery's cooling loop**: an integrated AC block saves space, but its conversion losses carry the cooling multiplier, so compare architectures on a *thermal-plus-electrical* basis, not PCS datasheet efficiency alone. Conversely, **fixed standby floors dominate low-utilisation sites**: SMA lists Sunny Central Storage self-consumption below 8,100 W maximum, 1,800 W partial load and **300–370 W standby**; Gatta et al. (IEEE PowerTech 2015) found a NaS BESS at 60 equivalent cycles per year reaching ~63% overall efficiency largely due to auxiliary loads — different chemistry, same utilisation mechanism.

Temperature effects are **non-linear and history-dependent**: during idle stretches in the Italian plant, auxiliary power tracked **ambient temperature more closely than BESS power**, because thermal mass delays cooling cycles. One datasheet "cooling power" figure cannot predict annual auxiliary energy.

## Four Different RTEs From the Same Battery

| Measurement boundary | Losses included | Effect on reported RTE | Role in contracts |
|---|---|---|---|
| DC terminals | Cell and rack DC losses only | Highest figure, often above 90% | Bid screening only, never a plant guarantee |
| AC at PCS output | Adds PCS conversion; may omit transformer and off-meter auxiliaries | Typically 2–3 points below DC | Component benchmarking |
| AC at POI, auxiliaries behind meter | PCS, transformer and in-meter auxiliaries | Often 3–8 points below datasheet in real plants | Basis for whole-plant RTE guarantee |
| AC at POI with separate auxiliary feeder | All of the above plus explicitly metered auxiliaries | **85.1% vs 87.6% in PNNL-28379 Glacier baseline test (2.5 points)** | Bankable when the formula is fixed in writing |

**IEC 62933-2-1:2017** requires parameters and RTE to be measured at a defined **point of connection (POC)**, with **standby loss (P_sb)** reported separately across operating points (typically 25–100% of rated power). Where auxiliaries have their own POC, the IEC-based formula in **CNS 62933-2-1:2022** is η_rt = E_o / (E_i + E_aux,i − E_aux,o): add charging and rest auxiliary energy to the input, subtract discharge auxiliary energy from the output. The **PNNL/Sandia protocol (§5.2.2)** uses the same logic. Count every kWh **exactly once** — if the main meter already covers the chiller, adding an auxiliary reading double-counts it.

1. Main meter at the agreed AC boundary: **340.0 kWh** imported during charging, **302.6 kWh** exported during discharge.
2. Separate auxiliary feeder: **4.0 kWh** during charging, **2.0 kWh** during rest, **3.0 kWh** during discharge.
3. Unadjusted ratio: 302.6 ÷ 340.0 = **89.0%**.
4. Auxiliary-inclusive ratio: (302.6 − 3.0) ÷ (340.0 + 4.0 + 2.0) = 299.6 ÷ 346.0 = **86.6%**.
5. Same cycle, **2.4 percentage points** apart — before any seasonal temperature effect. (Illustrative figures following the PNNL/Sandia method.)

For China projects, **GB/T 36549** provides a public cross-check: Guangdong's energy-review approval in February 2026 for the **1,300 MW / 2,600 MWh Huining Shidai** station set **电站综合效率 ≥85.01%**, **站用电率 ≤2.40%**, **储能损耗率 ≤9.36%** and **变配电损耗率 ≤3.23%** — a rare disclosed benchmark for how a 2.4% auxiliary allowance is underwritten at utility scale.

## Worked Economics: 2% vs 5% Auxiliary Energy

Take a hypothetical **5 MWh** system running **one equivalent full cycle per day**: 1,825 MWh of reference annual discharge. At **2%** auxiliary energy that is **36.5 MWh/year**; at **5%**, **91.25 MWh/year**. The **54.75 MWh/year** gap is worth **USD 4,380/year** at USD 80/MWh, or **USD 65,700 over 15 years** undiscounted. These are illustrative scenarios, not industry averages, and the dollar figure is an energy-value difference — not profit, since charging cost, degradation and discounting are excluded.

The penalty is proportionally larger on **backup or peak-shaving-only duty**: a 125 kW / 261 kWh liquid-cooled cabinet with a continuous **0.25 kW** auxiliary draw (illustrative) burns **6 kWh/day, ~180 kWh/month**, even with no dispatch.

## How to Write Auxiliary Load Into the Contract

1. **Number every meter on the single-line diagram.** Show the POI meter, main transformer, PCS, auxiliary feeder and any separately supplied site-service circuit, and mark which loads sit behind each meter.
2. **Require 24-hour, 15-minute logs** for a typical day and a design-hot day: ambient temperature, operating mode, SoC, AC charge/discharge power and a dedicated auxiliary meter. Label values as measured, simulated or estimated.
3. **Specify standby power** at 25 °C and at the site's 95th-percentile ambient temperature, with cooling active and fire/BMS systems energised — never with safety equipment switched off.
4. **Fix the test standard and conditions:** IEC 62933-2-1, or GB/T 36549 and GB/T 36548 in China; C-rate or power setpoint, SoC window, rest period, ambient band, and **0.5-class** energy meters (1.0-class for sub-rated tests) with valid calibration.
5. **Guarantee net RTE at the POI including auxiliaries**, with explicit treatment of charge, rest and discharge auxiliary energy, plus a retest procedure and remedy if the guarantee is missed.
6. **Align settlement and LCOS:** if auxiliaries are fed from the site's own panel, confirm who pays and how that consumption enters the financial model, without deducting the same kWh twice.
7. **Track auxiliary power as a health signal.** A rising baseline at unchanged ambient temperature and SoC often points to clogged filters, refrigerant loss, pump wear or fan degradation — catching it early protects both availability and the efficiency guarantee.

## Designing for Low Auxiliary Energy Without Cutting Safety Corners

Lower auxiliary energy starts with **matching thermal hardware to the actual duty cycle**, not just to peak nameplate power. Variable-speed chillers and pumps, right-sized evaporators, careful temperature set-points within the cell supplier's recommended window, and **cluster-level isolation** so idle strings can rest all reduce parasitic draw. Right-size the main transformer too: an oversized unit carries avoidable no-load losses 24 hours a day. Where cooling, PCS and battery share an enclosure, ask for a **thermal-plus-electrical loss budget** rather than separate efficiency sheets.

The boundary is non-negotiable: **never disable cooling, fire detection or BMS redundancy to improve a test number**. A lower RTE on paper is a recoverable engineering choice; a thermal runaway in a sealed enclosure is not. Demand suppliers who publish **POI-metered acceptance tests** and can evidence **IEC 62619, UN38.3, GB/T 36276-2023, CE and IEC 60730** documentation for the exact configuration quoted.

## Spec an Auxiliary-Efficient BESS With SolarStoragePro

SolarStoragePro manufactures **100–500 kWh [C&I battery cabinets](/products/ci-battery-cabinets)** and **1–5 MW [grid-scale BESS containers](/products/energy-storage-system)** with integrated PCS, BMS and thermal management engineered as one loss budget. We provide single-line diagrams with marked metering boundaries, 24-hour auxiliary-load profiles and POI-based acceptance test plans so your RTE guarantee and your electricity bill agree.

**Comparing bids where 90% and 87% RTE look interchangeable?** Send us your duty cycle, site temperature range and auxiliary supply arrangement. Our engineers will normalise the bids to one metering boundary and recommend a permit-ready [C&I battery cabinet](/products/ci-battery-cabinets) or [integrated energy storage system](/products/energy-storage-system). [Contact SolarStoragePro](/contact) to request a boundary-aligned proposal.
""",
}

ZH = {
    "category": "工程设计与经济性",
    "title": "储能电站站用电与辅助功耗：计量边界如何悄悄改变往返效率与 LCOS（2026 实战指南）",
    "description": "意大利 14.7 MW 储能电站 80% 时间处于待机、辅助用电平均 29 kW，待机日占比最高接近 100%。本文拆解风冷/液冷、待机功耗、独立辅助供电回路与 IEC 62933-2-1、GB/T 36549 计量口径，用算例讲清 RTE、LCOS 与合同验收条款。",
    "body": """## 一份和电费单对不上的效率报告

2026 年 8 月，《Batteries》期刊发布了意大利一座 **14.7 MW / 8.8 MWh 磷酸铁锂储能电站**的 13 个月实测研究（Dimovski 等，*Batteries* 2026, 12, 288），该站承接 Terna 的 Fast Reserve 快速调频服务。电站 **80.39% 的时间处于待机**，其风冷空调机组由**独立的第五路辅助馈线**供电，辅助功率在 **8.5–72 kW 之间波动，平均 29 kW**。以每日总交换电量为分母，辅助用电占比**中位数 4.5%**，但在基本待机的日期里最高接近 **100%**。

这组离散度正是商务分歧的根源。两家投标方可以报出相同的**往返效率（RTE）**、选用相近的电芯与 PCS，最终净输出电量和**平准化储能成本（LCOS）**却明显不同。原因是：**辅助用电**由*运行时长与环境温度*驱动，而不仅仅由吞吐量驱动。对电网运营商、EPC 和集成商来说，第一个问题不该是「RTE 多少」，而是**「在哪个表计上测的？含不含冷却和待机？」**

## 哪些算站用电，哪些不算

**辅助功耗（寄生负载）**指维持储能系统安全、可控、处在允许温度区间内，但不直接参与储放能的设备用电。**辅助功率**是瞬时需求（kW），**辅助电量**是它对时间的积分（kWh）：5 kW 的制冷机运行 2 小时耗电 10 kWh，而不是一年 43,800 kWh。

| 子系统 | 典型用电设备 | 运行特征 |
|---|---|---|
| 热管理 | 压缩机、冷却液泵、风机、加热器 | 间歇运行，随环境温度与倍率上升 |
| BMS 与 EMS | 控制器、传感器、交换机、通信 | 全天候低功率固定负荷 |
| 消防与安全 | 探测主机、可燃气体传感、灭火辅助 | 持续待命 |
| 舱体辅助 | 照明、通风、除湿 | 连续或温控启停 |
| PCS 与变压器辅助 | 柜内风扇、控制电源、监测回路 | 随负荷变化并存在待机底噪 |

核算时必须区分两类边界。**转换损耗**发生在电芯、直流母排、PCS 与主变压器中，属于能量转换链，不是站用电；**主动待机能耗**也不同于**电芯自放电**——为调频待命的电站可以在电芯 SoC 几乎不变的情况下持续消耗数千瓦（PNNL/Sandia，PNNL-22010 Rev. 2）。

中国 **GB/T 36549**（2018 版现行，2025 年修订征求意见稿）把这套口径写得非常清楚：**站用电率**＝站用电量÷下网电量，与**储能损耗率**、**变配电损耗率**并列统计，而**电站综合效率**＝上网电量÷下网电量，作为总评价指标。

## 冷却为何决定底线：1.3–1.4 倍放大系数

热管理通常是最大的辅助负荷。**制冷电耗≈空调区域内发热量÷COP**，而冷水机 **COP 常见为 2.5–3.5**，意味着**每 1 W 产生在受控舱内的 I²R 或变流发热，在关口表上要多付约 1.3–1.4 W**。行业分析普遍给出 HVAC 及辅助负荷拉低 RTE **1.5–5 个百分点**；5 MWh 液冷舱配外置 PCS 的辅助功率约 **11–22 kW（PCS 额定功率的 0.8–1.6%）**，直流一体舱的辅助电量常按吞吐量的 **1.5–4%** 估算。

由此得出两条设计结论。其一，**一体化交直流舱把变流器热量搬进了电池的冷却系统**：集成度高、占地小，但变流损耗开始承担冷却放大系数，选型必须按「电热总损耗」而非 PCS 单体效率表比较。其二，**低利用率项目被固定待机底噪主导**：SMA 公布 Sunny Central Storage 自耗最大低于 8,100 W、部分负载低于 1,800 W、**待机仅 300–370 W**；Gatta 等（IEEE PowerTech 2015）记录某钠硫电站年仅 60 次等效循环时整体效率约 63%，主因正是辅助负荷（不同技术路线与年代，借鉴的是机理而非数值）。

温度影响具有**非线性和热惯性**：上述意大利电站待机期间，辅助功率与**环境温度**的相关性高于与充放电功率的相关性，因为电池热容让制冷周期滞后。因此，用样本上「额定制冷功率」预测全年辅助电量并不可靠。

## 同一座电站，四个不同的 RTE

| 计量边界 | 计入的损耗 | 对 RTE 数值的影响 | 合同用途 |
|---|---|---|---|
| 直流端子 | 仅电芯与电池簇直流损耗 | 最高，常超 90% | 仅用于投标初筛，不可作性能保证 |
| PCS 交流出口 | 增加 PCS 转换损耗，可能不含升压变与表外辅助 | 通常比直流低 2–3 个百分点 | 部件横向对比 |
| 并网点（辅助在表内） | PCS、主变及表内辅助 | 实际电站常比样本低 3–8 个百分点 | 整站 RTE 保证的推荐基准 |
| 并网点 + 独立辅助表 | 上述全部，另计单独计量的辅助电量 | **PNNL-28379 Glacier 基准测试 85.1% 对 87.6%（差 2.5 个百分点）** | 公式写入合同后具备融资可信度 |

**IEC 62933-2-1:2017** 要求在明确的**连接点（POC）**测量单元参数与 RTE，并将**待机损耗（P_sb）**作为独立参数报告，通常在 25%、50%、75%、100% 额定功率多个工况下测效率。若辅助系统有独立连接点，参照 IEC 的 **CNS 62933-2-1:2022** 给出公式 η_rt＝E_o／(E_i＋E_aux,i−E_aux,o)：把充电与静置期间的辅助电量加到输入，把放电期间的辅助电量从输出中扣除；**PNNL/Sandia 性能规程（§5.2.2）**采用同一逻辑。关键是每度电**只计一次**——若主表已覆盖冷机，再叠加独立辅助表读数就是重复扣减，会误伤供应商。

按 PNNL/Sandia 方法的算例：

1. 约定交流边界主表：充电输入 **340.0 kWh**，放电输出 **302.6 kWh**。
2. 独立辅助表：充电期间 **4.0 kWh**、静置 **2.0 kWh**、放电 **3.0 kWh**。
3. 未调整比值：302.6 ÷ 340.0 ＝ **89.0%**。
4. 含辅助比值：(302.6 − 3.0) ÷ (340.0 + 4.0 + 2.0) ＝ 299.6 ÷ 346.0 ＝ **86.6%**。
5. 同一循环相差 **2.4 个百分点**，且尚未计入季节温度差异。（以上为示意数值。）

国内项目可用 **GB/T 36549** 口径横向校验：广东省能源局 2026 年 2 月对 **1,300 MW / 2,600 MWh 汇宁时代储能电站**的节能审查意见明确，**电站综合效率不低于 85.01%**、**站用电率不高于 2.40%**、**储能损耗率不高于 9.36%**、**变配电损耗率不高于 3.23%**——这是极少见的公开数据，展示了电网侧项目如何实际核定 2.4% 的站用电额度。

## 算笔账：辅助用电 2% 与 5% 的差距

假设一座 **5 MWh** 储能系统每天完成 **1 次等效满充放**，年参考放电量 1,825 MWh。辅助电量取 **2%** 为 **36.5 MWh/年**，取 **5%** 为 **91.25 MWh/年**，相差 **54.75 MWh/年**。按 80 USD/MWh 的电量价值折算，每年差 **4,380 USD**，15 年不计折现约 **65,700 USD**。需强调：2% 与 5% 仅为示意情景而非行业均值，该金额是电量差额的价值，并非净增利润（未计入充电成本、衰减与折现）。

在**纯备份或仅削峰**工况下，占比问题更突出：一台 125 kW / 261 kWh 液冷柜每天仅傍晚放电 2 小时，若辅助负荷持续 **0.25 kW**（示意值），即使一次不调度也要耗 **6 kWh/天、约 180 kWh/月**。摊到很少的放电量上，站用电占净输出的比例迅速抬升，且无论电池是否循环都要照付电费。

## 把站用电写进合同的七条清单

1. **在一次接线图上标出每块表**：并网点表、主变、PCS、辅助馈线及站用外供回路，逐一注明各类负荷落在哪块表之后。
2. **要求提供典型日与设计高温日 24 小时、15 分钟粒度日志**：环境温度、运行模式、SoC、交流充放电功率与独立辅助表读数，并标注实测、仿真或估算。
3. **明确待机功耗工况**：分别给出 25 ℃ 与站点 95 分位环境温度下的待机功率，冷却与消防/BMS 均正常投运，禁止关停安全设备测数。
4. **锁定测试标准与条件**：国内按 GB/T 36549、GB/T 36548，海外按 IEC 62933-2-1；写明倍率或功率设定、SoC 区间、静置时长、环境温度带，并采用 **0.5 级**电能表（次额定测试 1.0 级）且在检定有效期内。
5. **并网点净 RTE 保证含辅助用电**：明确充电、静置、放电三段辅助电量的处理方式，配套复测程序与未达标救济条款。
6. **对齐结算与 LCOS 模型**：若辅助电源取自业主配电柜，需写明谁承担电费、如何计入收益测算，避免同一度电被重复扣除。
7. **把辅助功率当作健康指标**：在环境温度与 SoC 相近时基线抬升，往往预示滤网堵塞、冷媒泄漏、水泵磨损或风机劣化，早发现可同时保住可用率与效率保证。

## 降辅助能耗，但不能拿安全换效率

降低站用电首先要让**热管理硬件匹配真实工况**，而不是只按铭牌峰值选型：变频冷机与水泵、合理匹配蒸发器、在电芯厂商建议区间内优化温度设定、采用**簇级隔离**让闲置电池簇休眠，都能有效削减寄生负荷；主变压器也不宜过度放大，否则空载损耗 24 小时持续发生。当冷却、PCS 与电池共用舱体时，应要求供应商提供「电热总损耗预算」，而不是分开的效率单页。

底线不可突破：**不得为美化测试数据而关停冷却、消防探测或 BMS 冗余**。纸面 RTE 偏低是可以优化的工程问题，密闭舱内热失控则不是。请核实供应商能否提供**并网点实测验收方案**，以及所报配置对应的 **IEC 62619、UN38.3、GB/T 36276-2023、CE、IEC 60730** 认证文件。

## 用 SolarStoragePro 的边界对齐方案选型

SolarStoragePro 提供 **100–500 kWh [工商业储能柜](/products/ci-battery-cabinets)** 与 **1–5 MW [电网级储能集装箱](/products/energy-storage-system)**，PCS、BMS 与热管理按同一份损耗预算一体化设计。我们随方案交付标注计量边界的一次接线图、24 小时辅助负荷曲线与并网点验收测试计划，让效率保证和电费账单说得通。

**正在对比 90% 与 87% RTE 看似无差别的投标？** 把运行工况、站点温度范围与辅助供电方式发给我们，工程团队将把各家报价归一到同一计量边界，并推荐可落地的 [工商业储能柜](/products/ci-battery-cabinets) 或 [一体化储能系统](/products/energy-storage-system)。[联系 SolarStoragePro](/contact) 获取边界对齐的技术与报价方案。
""",
}
