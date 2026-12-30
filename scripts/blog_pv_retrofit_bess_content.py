# -*- coding: utf-8 -*-
"""Content for solar/PV plant BESS retrofit & shared interconnection (SIS / repowering) article."""

SLUG = "solar-pv-plant-bess-retrofit-surplus-interconnection-guide-2026"
DATE = "2026-12-30"
READ_TIME = 11
TAGS = [
    "BESS",
    "Solar Retrofit",
    "Surplus Interconnection",
    "Repowering",
    "PV Plus Storage",
    "C&I Energy Storage",
]

EN = {
    "category": "Solar & Storage Integration",
    "title": "Retrofitting BESS onto Existing Solar Plants: Shared Interconnection, AC Coupling and 2026 Economics",
    "description": "Interconnection queues now exceed 2,000 GW in the US while existing plant connections sit underused. Learn how to add battery storage to an operating PV plant via surplus interconnection or repowering, with topology selection, sizing math, 2026 US/EU/China rules and worked payback.",
    "body": """## Why 2026 Is the Year of Brownfield Storage

The fastest battery storage capacity to build in 2026 is not sitting in a greenfield interconnection queue. It is sitting behind a **point of interconnection (POI)** that has already been studied, permitted and built.

Berkeley Lab's *Queued Up 2026 Edition* recorded roughly **2,061 GW** of active US interconnection requests at the end of 2025 — down 10% year on year after a wave of withdrawals, but still with about **549 GW** stuck at the interconnection-agreement stage. Meanwhile, an October 2026 *PNAS* study of 3,890 US power plants found that existing fossil sites could host up to **597 GW** of economic solar and wind by 2030 without exceeding their existing POI capacity, and existing renewable sites another **260 GW**. The enabling mechanism is **surplus interconnection service (SIS)**: using the unused time-varying capacity of an existing grid connection under a Large Generator Interconnection Agreement.

The market has noticed. Consultancy Surplus Interconnection tracked **44 GW of historical SIS requests by mid-2026, roughly 80% of them battery additions to existing projects**: **14.8 GW** in MISO (138 active requests), **14.3 GW** in SPP (89), about **6 GW** in the West (51), and **1 GW** in the Southeast. MISO already has **44 SIS projects in commercial operation** and SPP **22**; average time to operation since 2024 has been roughly **one year in MISO and nearly two in SPP**, versus four-plus years for conventional queue entries. Adding a battery to a solar plant that is already generating is no longer a niche trick — it is a mainstream asset-extension strategy.

## The Physics of a Shared Connection Point

Why can a **10 MW / 40 MWh BESS** connect to a **50 MWac solar plant** without triggering transmission upgrades? Because POI capacity is a **power limit (MW)**, while a battery's economic value comes from **time-shifting energy (MWh)**.

A typical 50 MWac plant with a **DC/AC ratio of 1.4** carries about **70 MWp** of modules. On clear summer middays the array can produce ~60 MW of DC power, of which **10 MW is clipped** at the inverter or POI limit. During those hours, an AC-coupled BESS charging at 10 MW does not increase grid export at all — it absorbs energy that would otherwise be discarded. After sunset, PV output falls to zero and the same **50 MW POI is free again**, so the battery can discharge at up to 10 MW without exceeding the interconnection limit. This **temporal complementarity** is what SIS, Europe's **cable pooling**, and China's **source-storage co-location (源储一体化)** all exploit.

Three checks decide whether that theoretical headroom is real:

1. **Coincidence, not nameplate:** model 5- or 15-minute simultaneous PV, BESS and export profiles for a full year. Every hour of concurrent PV plus battery discharge above the POI cap is a curtailment or a network-upgrade trigger.
2. **Transformer thermal headroom:** a collector or main power transformer loaded near nameplate during midday still has thermal inertia, but repeated cycling changes hot-spot temperature. Check against **IEEE C57.91** or **IEC 60076-7** loading guides and verify the existing tap changer and cooling class.
3. **Protection and voltage re-study:** inverter-based BESS contributes **limited, controlled fault current** (typically 1.1–1.5 pu), which can blind legacy overcurrent relays; short-circuit, arc-flash, reactive-power and voltage-ride-through studies must be re-run on the modified single-line diagram.

## Four Retrofit Topologies and Where Each Wins

| Retrofit path | Coupling and metering | Solar-to-delivered RTE | Main advantage | Main constraint |
|---|---|---|---|---|
| **AC-coupled behind existing POI** | BESS PCS ties to existing AC bus; existing PV inverter and meter unchanged | **82–88%** (PV DC→AC→DC→AC) | Preserves PV inverter warranty; modular, staged outage | Clipped DC energy upstream of the old inverter stays lost |
| **AC-coupled with POC export limiting** | Revenue-grade POC meter commands PCS charge to hold export at cap | **82–88%** | Recovers clipped/curtailed PV; protects constrained transformer | Requires fast closed-loop control and failsafe interlocks |
| **DC-coupled at inverter repowering** | Shared DC bus / hybrid inverter replacing ageing PV inverters | **88–92%** | Recovers inverter clipping; lower BoP and higher capture | Inverter replacement, DC protection redesign, re-commissioning |
| **Standalone BESS on shared POI (SIS)** | Separate BESS meter and generation identity within site POI | **86–92%** (AC-coupled) | Charges from grid or PV; cleaner market identity in some ISOs | Market-participation and capacity-credit rules vary by ISO |

For an **operating** plant, AC coupling is usually the only low-risk starting point: it keeps the original PV inverter warranty and plant control system intact. DC coupling becomes compelling only when inverters are already at end of life — typically **year 10–15** — or when the site is being fully repowered. Astute Analytica's 2026 utility-scale solar repowering analysis reports storage-hybrid retrofits achieving **17.5–24.2% IRR in energy arbitrage** and shared BoP **LCOS of USD 0.049–0.061/kWh**, which is why repowering and BESS addition are increasingly engineered as one project.

## Sizing from Measured Data, Not Nameplate Ratios

Do not size a retrofit as "20% of PV MW" or copy a neighbour's ratio. Use this sequence:

1. **Collect at least 12 months of 15-minute or hourly data:** PV output, site load (for C&I), POI export, curtailment/negative-price hours and the settlement tariff or market price series.
2. **Quantify chargeable surplus:** calculate the overlap of PV surplus or clipping with hours when export is constrained or priced near zero. This ceiling — not PV nameplate — sets usable energy.
3. **Choose duration by the price or load shape:** 2–4 hours fits C&I peak shaving and midday-to-evening shifting; 4+ hours suits wholesale evening ramps and capacity accreditation. Longer duration adds cells, not just power.
4. **Size PCS power from coincidence and export limits:** the PCS must absorb peak surplus without breaching the POI cap, yet be large enough to earn capacity or ancillary revenue in the discharge window.
5. **Apply usable-energy and end-of-life margins:** divide required delivered energy by **RTE × usable DoD × EOL capacity retention** (commonly 0.86 × 0.95 × 0.80), then confirm the charge source is legal under local rules.
6. **Validate with a detailed dispatch simulation:** include auxiliary load, augmentation, degradation and charge/discharge temperature derating before signing a performance guarantee.

A **50 MWac / 70 MWp** plant with ~5,500 MWh/yr of clipped energy illustrates the trap: a **10 MW / 40 MWh** AC-coupled BESS at **86% RTE** recovers only about **4,730 MWh/yr** of clipped energy. At a USD 55/MWh captured spread that is roughly **USD 260,000/yr** — nowhere near enough to service a ~USD 8.8 million battery at USD 220/kWh. The retrofit only works when the battery **cycles daily across the whole spread**, not when it merely rescues clipped kilowatt-hours.

## The 2026 Regulatory Map for Shared Connections

| Market | 2026 rule or reform | Practical effect on PV+BESS retrofits |
|---|---|---|
| **United States** | FERC Order 2023 / 2023-A; PJM stakeholder process launched Nov 2026 targeting SIS reform and an April 2027 FERC filing | MISO/SPP already active; PJM had only 37 SIS requests since mid-2023, 18 cleared for study (~2.3 GW). LBNL estimates **24 GW** of PJM storage potential via SIS and **over USD 31 billion** in avoided interconnection and upgrade costs |
| **Spain** | Royal Decree-Law 7/2026 (20 Mar) Arts. 21.5, 22, 24; Royal Decrees 1062–1065/2026 (force 28 Nov) | Repowering up to **+25%** of original capacity gets simplified authorisation; shared-evacuation owners must sign a responsibility-sharing agreement within one year or face **pro-rata liability** and **joint and several liability** to the system; new **capacity reservation charge** applies to ≥1 kV absorption permits |
| **Germany** | Grid Package ("Netzpaket") adopted 29 Jul 2026 | TSOs may prioritise projects using **cable pooling** and efficient shared POIs; from 1 Jan 2027 new ground-mounted PV connections are capped at **70% of installed capacity** ("peak curtailment"), making on-site storage economically important |
| **Hungary** | 2025 Electricity Act / MAVIR code revision; joined European aFRR/mFRR platforms Oct 2026 | Storage may **share the connection point of existing PV plants**; first bilateral retrofit target 10–20 MW, expanding to 50–100 MW of legacy KAT-tariff solar |
| **China (Shandong)** | Notice on Co-located Storage for Renewable Stations, 27 Aug 2026, implementing 发改价格〔2025〕136号 | Existing PV stations may add storage up to **50% of installed power** (wind 30%); Li-ion additions must be grid-connected within **1 year**; charging must come from the paired PV/wind except under unified grid dispatch; PV and storage share one **outgoing line and unified metering/settlement**, with faster review for "add duration, not power" |

## Revenue Identity Is a Contract Question

The most expensive mistake in a brownfield retrofit is treating market identity as an afterthought. In PJM, a battery added as a **co-located resource** cannot obtain the **Capacity Interconnection Rights (CIR)** needed for capacity-market revenue, while registering the solar and battery as a **single hybrid resource** gives the site one market ID and complicates settlement of an existing offtake PPA. PJM's Market Implementation Committee began drafting a fix in November 2026 that would let a hybrid resource hold one capacity identity while participating separately in energy and ancillary markets; FERC approval is not expected before 2027.

China's approach is different but equally binding. Under Shandong's August 2026 notice, co-located storage and the PV station participate **as one integrated entity**, with metered output measured as the **sum of both powers** and assessed together under the grid's "two rules" (两个细则). Discharge from storage charged by the paired PV is treated as **renewable generation** for mechanism-price difference settlement. Conversely, a developer that wants merchant freedom can convert to **standalone storage**: state-owned SPIC Green Energy's announcement 2026-052 on its 450 MW Weifang PV project replaced paired storage with **139.5 MW / 279 MWh of new standalone BESS**, scaling to **350 MW / 700 MWh**, cutting total investment by **RMB 63.19 million** and signalling that revenue identity, not engineering feasibility, drove the decision.

Third-party ownership is also reshaping retrofits. Shandong explicitly supports **energy-performance-contracting (合同能源管理)** and third-party investment in co-located storage, allowing a plant owner to add MWh without putting new capital on its balance sheet. In Europe and the US, the equivalent structure is a **tolling agreement** or a shared-POI lease.

## Brownfield Engineering and Permitting Traps

Existing sites carry constraints greenfield layouts never face:

1. **Legacy switchgear and relays:** re-coordinate protection settings for BESS fault-current contribution and verify bus short-circuit ratings before ordering the PCS.
2. **Export-control latency:** the POC controller must command charge/discharge changes fast enough to respect the POI cap under passing clouds, with a hardwired failsafe that trips the BESS if telemetry is lost.
3. **Staged, low-outage construction:** tie-in, metering replacement and SAT often require brief planned PV outages; schedule outside high-price months and pre-commission containers off-site.
4. **Fire code on a live site:** **UL 9540 / UL 9540A** large-scale test data and **NFPA 855** spacing or approved hazard-mitigation analysis govern separation from existing inverters and transformers; in China, **GB/T 51048-2025** restricts lithium-ion and sodium-ion battery rooms and prefabricated cabins on rooftops and underground spaces, which rules out some industrial rooftop layouts.
5. **Revenue-grade metering:** install separate meters for PV, BESS and POI so settlement, performance guarantees and auxiliary consumption can be reconciled without disputes.

## Worked Economics: Shared Interconnection Saves Time, Not Cells

Take the **10 MW / 40 MWh** retrofit on the 50 MWac PV plant above, at **USD 220/kWh** turnkey (about **USD 8.8 million**), **86% RTE**, **330 full cycles/year** and **USD 65/MWh** evening discharge versus **USD 5/MWh** midday charge:

- Daily delivered energy: 40 MWh × 0.86 = **34.4 MWh**; daily arbitrage margin: 34.4 × USD 65 − 40 × USD 5 = **USD 2,036**.
- Annual arbitrage: 330 × USD 2,036 ≈ **USD 0.67 million**.
- Capacity revenue (illustrative): 10 MW × 0.70 ELCC × USD 30/kW-yr ≈ **USD 0.21 million**.
- Gross total ≈ **USD 0.88 million/year**, before O&M of roughly USD 15–25/kW-yr (USD 0.15–0.25 million), leaving a simple merchant payback in the **12–14 year** range.

That is intentionally unglamorous. **Shared interconnection saves 1–3 years of queue time and avoids new transmission upgrades; it does not discount the battery.** The project becomes bankable through a tolling contract, capacity revenue, ancillary services or an investment tax credit — not through a magical "free grid connection." At C&I scale the arithmetic is friendlier: a **2 MWp factory rooftop** with 500 kW / 1,000 kWh of AC-coupled storage at **RMB 0.70/kWh** peak-valley spread, **88% RTE** and 300 cycles earns about **RMB 185,000/year** from arbitrage alone before demand-charge reduction. In Weifang, a **7.83 MWh** retrofit on an operating PV station lifted self-consumption above **90%** and shortened static payback from **6.3 years to about 4 years**; a separate China Huaneng Shandong tender awarded 9.25 MW / 18 MWh of containerised retrofit storage across five operating PV sites for **RMB 14.15 million**, roughly **RMB 786/kWh** all-in EPC.

## Pre-Bid Checklist for Plant Owners

1. Obtain 12 months of POI, PV and curtailment data at 15-minute resolution.
2. Confirm the POI cap, transformer loading and protection settings with the utility or TSO in writing.
3. Decide the **market identity** (co-located vs hybrid vs standalone SIS) before choosing the topology.
4. Check charging-source restrictions, capacity caps and build deadlines in your jurisdiction.
5. Request **UL 9540 / UL 9540A** or **IEC 62619** test evidence and an AHJ-approved siting layout.
6. Specify revenue-grade metering at PV, BESS and POI, plus a failsafe export controller.
7. Model at least three dispatch cases: clipped-energy only, daily arbitrage, and arbitrage plus capacity/ancillary.
8. Require an EOL capacity and RTE guarantee measured at the **same metering boundary** as the business case.

**Planning a retrofit on an operating solar or industrial site?** SolarStoragePro manufactures **100–500 kWh [C&I battery cabinets](/products/ci-battery-cabinets)** for rooftop and factory AC-coupling and **1–5 MW [grid-scale BESS containers](/products/energy-storage-system)** for utility POI retrofits, with integrated PCS, BMS, liquid cooling and export-limit control. Send us your single-line diagram, 15-minute POI export data and settlement rules — our engineers will deliver a topology recommendation and dispatch model before you issue an RFP. [Contact SolarStoragePro](/contact) to request a brownfield retrofit assessment.
""",
}

ZH = {
    "category": "光储改造与项目开发",
    "title": "存量光伏电站加装储能全指南：共享并网点、交流耦合与 2026 年收益测算",
    "description": "美国并网排队超 2,000 GW，而存量电站并网点长期闲置。本文系统拆解存量光伏加装储能的共享并网机制、交流/直流耦合选型、容量与收益测算，以及 2026 年中美欧最新政策与真实案例。",
    "body": """## 2026 年，最快的储能装机不在新建队列里

2026 年投产速度最快的电池储能，不是在新建并网排队里苦等的绿地项目，而是挂靠在**已核准、已建成、已投运并网点（POI）**上的存量电站加装项目。

美国劳伦斯伯克利实验室《Queued Up 2026》显示，2025 年底全美活跃并网申请约 **2,061 GW**，虽经一轮集中退出同比下降 10%，但仍有约 **549 GW** 卡在并网协议阶段。与之形成反差的是，2026 年 10 月发表于 *PNAS* 的研究对美国 3,890 座电厂进行测算：依托现有并网点剩余容量，到 2030 年存量火电址可经济承载最多 **597 GW** 风光，存量可再生能源场址还可承载 **260 GW**。这一机制在美国称为**剩余互联服务（Surplus Interconnection Service, SIS）**，欧洲称**电缆共享（cable pooling）**，中国则对应**源储一体化共用送出线路**。

市场已快速转向。咨询机构 Surplus Interconnection 统计，截至 2026 年年中全美历史 SIS 申请约 **44 GW，其中约 80% 是存量项目加装电池**：MISO 在审 14.8 GW（138 项）、SPP 14.3 GW（89 项）、西部约 6 GW（51 项）、东南部 1 GW。MISO 已有 **44 个** SIS 项目投运、SPP **22 个**；2024 年以来平均投运周期约为 MISO **1 年**、SPP **近 2 年**，远快于常规队列 4 年以上的等待。给已经在发电的光伏站加装储能，已从边缘玩法变成主流资产增值路径。

## 共享并网点的物理逻辑：为什么电池能塞进「满负荷」的并网点

一个 **50 MWac / 70 MWp** 的光伏电站，为何能再接一套 **10 MW / 40 MWh** 储能而不必扩容送出线路？关键在于：**并网容量约束的是功率（MW），而储能赚钱靠的是能量时移（MWh）**。

直流侧交流比 **1.4** 的电站，夏季正午阵列直流出力可达约 60 MW，其中约 10 MW 会被逆变器或并网点限发削顶（clipping）。此时交流耦合储能以 10 MW 充电，吸收的正是原本要被丢弃的电，**并网点外送功率不升反降**；日落后光伏出力归零，同一个 50 MW 并网点重新空出来，储能可满功率 10 MW 放电。这种**时间互补性**，正是 SIS、欧洲电缆共享与中国源储一体化共同的物理基础。

但理论余量能否落地，必须过三道校核：

1. **看同时率，不看铭牌：** 用全年 5 分钟或 15 分钟数据模拟光伏、储能与外送功率的同步曲线，任何「光伏＋储能同时放电超过并网点上限」的时段都会触发限电或电网升级改造。
2. **看变压器热余量：** 汇集或主变正午接近满载时仍有热惯性，但循环工况会改变绕组热点温度，需按 **IEEE C57.91** 或 **IEC 60076-7** 校核，并复核分接开关与冷却方式。
3. **重做保护与电压校核：** 构网/跟网型 PCS 的短路电流贡献通常仅 **1.1–1.5 pu**，可能让原有过流保护拒动；短路、弧闪、无功与电压穿越研究须基于修改后的单线图重做。

## 四种改造拓扑及适用场景

| 改造路径 | 耦合与计量 | 光伏到交付 RTE | 核心优势 | 主要约束 |
|---|---|---|---|---|
| **交流耦合接入原并网点** | PCS 并原有交流母线，原逆变器与计量不动 | **82%–88%**（DC→AC→DC→AC） | 保留原光伏逆变器质保，模块化分期施工 | 原逆变器前端被削顶的直流电量仍无法回收 |
| **交流耦合＋并网点限功率控制** | 关口表闭环指令 PCS 充电，锁死外送上限 | **82%–88%** | 回收弃光/削顶电量，保护受限变压器 | 需快速闭环控制与失联硬联锁 |
| **逆变器技改时转直流耦合** | 共用直流母线 / 混合逆变器替换老旧逆变器 | **88%–92%** | 回收逆变器削顶，系统平衡成本更低 | 需更换逆变器、重设直流保护与重新验收 |
| **共享并网点独立储能（SIS）** | 独立储能计量点，共用场址 POI | **86%–92%**（交流耦合） | 可独立参与市场，部分 ISO 身份更清晰 | 容量信用与市场参与规则因 ISO 而异 |

对**在运**电站，交流耦合通常是最低风险的起点：原逆变器质保与站控系统均不受影响；只有当逆变器已运行 **10–15 年**进入寿命末期、或整站做全面技改时，直流耦合才具备明显优势。Astute Analytica 2026 年公用事业级光伏技改报告指出，储能混合改造在能量套利情景下可实现 **17.5%–24.2% IRR**，共用系统平衡成本使 **LCOS 降至 0.049–0.061 美元/kWh**——这正是「技改＋加储」被合并为一个项目推进的原因。

## 按实测数据定容，别套「装机比例」

存量配储切忌简单按「光伏装机 20%」照抄，建议按以下步骤推进：

1. **采集至少 12 个月 15 分钟或小时级数据：** 光伏出力、厂区负荷（工商业项目）、并网点外送、限电/负电价时长，以及实际结算电价或市场价格序列。
2. **算清可充 surplus 上限：** 取「光伏余电/削顶电量」与「外送受限或低价时段」的重叠部分，这个天花板而非光伏铭牌决定可用电量。
3. **按时段形态选时长：** 2–4 小时适配工商业削峰与午间移峰；4 小时以上更匹配晚高峰爬坡与容量认证，增加的是电芯而非功率。
4. **用同时率与外送上限定 PCS 功率：** 既要吃下峰值余电、不突破并网点限额，也要满足放电窗口的容量或辅助服务申报要求。
5. **计入可用容量与寿命末期衰减：** 所需交付电量应除以 **RTE × 可用放电深度 × EOL 容量保持率**（常见 0.86 × 0.95 × 0.80），并核实充电电源是否符合当地规定。
6. **做全年调度仿真后再签性能保证：** 把辅助用电、电池增补、衰减和高低温降额一并纳入。

仍以上述 **50 MWac / 70 MWp** 电站为例，年削顶电量约 5,500 MWh。配 **10 MW / 40 MWh** 交流耦合储能、**86% RTE**，可回收的削顶电量仅约 **4,730 MWh/年**；按 55 美元/MWh 价差计算约 **26 万美元/年**，远不足以覆盖按 220 美元/kWh 计约 **880 万美元**的电池投资。**只靠「救回弃光」算不过账，必须让电池在全价差区间每日循环。**

## 2026 年共享并网政策地图

| 市场 | 2026 年关键规则 | 对存量光储改造的实质影响 |
|---|---|---|
| **美国** | FERC 2023 / 2023-A 号令；PJM 于 2026 年 11 月启动 SIS 规则改革，拟 2027 年 4 月报 FERC | MISO/SPP 已成熟；PJM 自 2023 年中仅收 37 份 SIS 申请、18 项进入研究（约 2.3 GW）。LBNL 估算 PJM 通过 SIS 可接 **24 GW** 储能、节省超 **310 亿美元**并网与升级成本 |
| **西班牙** | 2026 年 3 月 20 日第 7/2026 号皇家法令第 21.5、22、24 条；1062–1065/2026 号法令 11 月 28 日生效 | 技改增容不超过原装机 **+25%** 享简化审批；共用送出设施各方须在 1 年内签署责任分摊协议，否则按接入容量比例担责并对系统承担**连带责任**；≥1 kV 用电许可新增容量预留费 |
| **德国** | 2026 年 7 月 29 日内阁通过《电网一揽子方案》（Netzpaket） | 输电网运营商可优先接入采用**电缆共享**、高效利用并网点的项目；2027 年 1 月 1 日起新建地面光伏并网容量按装机 **70%** 封顶（peak curtailment），提升配储价值 |
| **匈牙利** | 2025 年修订《电力法》与 MAVIR 规程；2026 年 10 月接入欧洲 aFRR/mFRR 平台 | 明确储能可与存量光伏**共用并网点**；首批存量 KAT 电价电站加装目标 10–20 MW，后续扩展至 50–100 MW |
| **中国（山东）** | 2026 年 8 月 27 日《关于加快推动新能源场站配建储能高质量发展的通知》，承接发改价格〔2025〕136号文 | 在运光伏场站配储功率上限暂定装机 **50%**（风电 30%）；锂离子路线须纳入清单后 **1 年内**建成并网；充电来源原则上为配套新能源，除统一调度外不得从公共电网购电；**共用送出线路、统一计量结算**，「增时长、不增功率」简化办理 |

## 市场身份是合同问题，不是工程细节

存量改造中最昂贵的失误，是把「以什么身份参与市场」留到并网后再讨论。在 PJM，以**共址资源（co-located）**加装电池无法获得参与容量市场所需的**容量互联权（CIR）**；若把光伏与电池注册为**单一混合资源（hybrid）**，全站共用一个市场 ID，又会影响既有购电 PPA 的结算拆分。PJM 市场实施委员会已于 2026 年 11 月起草修正方案，拟允许混合资源在容量市场保持单一身份、在能量与辅助服务市场分别参与；最早也要 2027 年获 FERC 批准。

中国的规则不同但同样刚性：按山东 2026 年 8 月通知，配建储能与新能源场站**一体联合参与市场**，电站出力计量为两者功率之和，并一体参与「两个细则」考核；由配套光伏/风电充电的储能，其放电量**视为新能源发电量**参照机制电价差价结算。反之，若业主追求独立市场收益，可转为独立储能——国电投绿色能源 2026-052 号公告显示，其山东潍坊 450 MW 光伏项目将配套储能调整为独立储能，本期新建 **139.5 MW / 279 MWh**、全部建成达 **350 MW / 700 MWh**，总投资下调 **6,318.97 万元**。驱动决策的不是技术可行性，而是**收益身份**。

第三方投资也在改变改造模式：山东明确支持以**合同能源管理（EMC）**等模式由第三方建设运营配建储能，业主无需新增资本开支；欧美对应的结构则是 tolling 协议或共享并网点租赁。

## 存量场址特有的工程与审批暗坑

1. **老旧开关柜与继电保护：** 订购 PCS 前须按 BESS 短路电流贡献重新整定保护，并校核母线短路耐受。
2. **限功率控制延迟：** 关口控制器需在云遮等快速波动下及时调节充放电，并配置通信中断时的硬接线联锁跳闸。
3. **少停电分期施工：** 接入、计量改造与涉网试验通常需要短时停发，应避开高电价月份并尽可能厂内预调试。
4. **在运场址消防合规：** 欧美需提供 **UL 9540 / UL 9540A** 大规模燃烧测试数据并按 **NFPA 855** 校核与原有逆变器、变压器的间距或危害缓解分析；中国 **GB/T 51048-2025** 明确锂电池、钠电池室及预制舱**不应设置于地下、半地下及屋顶**，部分工商业屋顶改造方案因此需改选址。
5. **贸易级计量：** 光伏、储能、并网点分别装表，才能让结算、性能保证与站用电损耗对账无争议。

## 实操算账：共享并网点省的是时间，不是电芯

仍以 **50 MWac** 电站加装 **10 MW / 40 MWh** 储能测算，按全包单价 **220 美元/kWh**（约 **880 万美元**）、**86% RTE**、年 **330 次**满循环、晚间放电 **65 美元/MWh**、午间充电 **5 美元/MWh**：

- 日交付电量：40 × 0.86 = **34.4 MWh**；日套利毛利：34.4 × 65 − 40 × 5 = **2,036 美元**。
- 年套利收益：330 × 2,036 ≈ **67 万美元**。
- 容量收益（示意）：10 MW × 0.70 ELCC × 30 美元/kW·年 ≈ **21 万美元**。
- 合计毛利约 **88 万美元/年**，扣除约 15–25 美元/kW·年运维（15–25 万美元）后，纯市场化静态回收期约 **12–14 年**。

这个结果刻意不美化：**共享并网点省下的是 1–3 年排队时间与新建输电升级投资，并不让电芯打折。** 项目可融资性来自 tolling 长协、容量收益、辅助服务或投资税收抵免，而不是「免费并网」。工商业侧算账则更友好：一座 **2 MWp** 工厂屋顶光伏加装 **500 kW / 1,000 kWh** 交流耦合储能，按 **0.70 元/kWh** 峰谷价差、**88% RTE**、年 300 次循环，仅峰谷套利即约 **18.5 万元/年**（尚未计需量削减）。山东潍坊某在运光伏站加装 **7.83 MWh** 储能后消纳率提升至 **90% 以上**，静态回收期由 **6.3 年缩短至约 4 年**；华能山东 5 座在运光伏电站统一配建 **9.25 MW / 18 MWh** 集装箱储能 EPC 中标价 **1,415 万元**，折合约 **786 元/kWh** 全包。

## 招标前八项自查清单

1. 取得并网点、光伏与限电的 12 个月 15 分钟级数据。
2. 与电网/TSO 书面确认并网点上限、变压器负载率与保护定值。
3. 先定**市场身份**（共址、混合或独立 SIS），再定拓扑。
4. 核查所在地区的充电电源限制、配储比例上限与建成时限。
5. 索取 **UL 9540 / UL 9540A** 或 **IEC 62619** 测试证据及 AHJ 认可的布置图。
6. 明确光伏、储能、并网点三处贸易级计量与通信失联时的硬联锁限值控制器。
7. 至少模拟三种运行情景：仅回收弃光、每日套利、套利叠加容量/辅助服务。
8. 要求寿命末期容量与 RTE 保证，且与商业测算采用**同一计量边界**。

**正在为在运光伏或工业园区规划储能改造？** SolarStoragePro 提供 **100–500 kWh [工商业储能柜](/products/ci-battery-cabinets)**（屋顶与工厂交流耦合）及 **1–5 MW [电网级储能集装箱](/products/energy-storage-system)**（公用事业并网点改造），集成 PCS、BMS、液冷与并网点限功率控制。把单线图、15 分钟并网点外送数据和结算规则发给我们，工程团队将在发标前给出拓扑建议与全年调度收益模型。[联系 SolarStoragePro](/contact) 获取存量光储改造评估。
""",
}
