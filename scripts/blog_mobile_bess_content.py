# -*- coding: utf-8 -*-
"""Content for 2026-12-27 SEO article: Mobile & Towable BESS."""

SLUG = "mobile-towable-battery-energy-storage-guide-2026"
DATE = "2026-12-27"
READ_TIME = 11
TAGS = ["BESS", "Mobile Energy Storage", "Towable BESS", "Diesel Replacement", "Temporary Power", "Construction"]

EN = {
    "category": "Mobile & Temporary Power",
    "title": "Mobile & Towable BESS in 2026: Specifying Transportable Battery Storage to Replace Diesel Gensets",
    "description": "Mobile and towable battery energy storage has moved from emergency trucks to multi-megawatt utility and construction assets. Learn 2026 NFPA 855 / UL 9540A compliance, peak-first sizing, diesel-replacement TCO, and verified US, EU and China deployments.",
    "body": r"""For years, mobile battery storage meant a small towable trailer used for emergency repair or a weekend event. In 2026 that definition has broken down. **Transportable BESS is now a 1 MW / 2 MWh utility-grade asset that can be deployed in under an hour**, and Chinese state-owned buyers are tendering single battery cabins of **3 MWh or more**. What changed is not battery chemistry alone but a convergence of diesel costs, urban zero-emission site rules, grid interconnection delays, and a maturing certification chain.

This guide gives EPCs, utilities and industrial buyers an engineering and commercial framework for specifying **mobile / towable battery energy storage systems (MBESS)** - where they beat diesel, where they do not, and what approvals actually apply before the trailer reaches site.

## 1. Why 2026 Is the Inflection Point

Three independent signals confirm the shift from pilot to procurement:

- **China shipment scale:** GGII tracks mobile storage shipments of **0.6 GWh in 2024, 1.9 GWh in 2025 and an estimated 3.5 GWh in 2026 (+80%+)**, forecasting **15 GWh by 2030** at roughly 40% CAGR. By August 2026, Chinese vendors had publicly disclosed **over 6 GWh of mobile storage orders**, led by CNPC's **982 MWh** framework.
- **Application migration:** demand is moving from occasional grid repair (100-500 kWh) to **continuous supply lasting months or years** - construction sites, industrial park capacity bridges, temporary EV charging and remote diesel displacement (1.8-5 MWh). That shift raises both the required energy per unit and the reliability bar.
- **Regulatory push:** HDB in Singapore has required **BESS or synchronised generator systems on all new BTO construction sites since February 2025**; Shanghai's **Hu Fu Gui [2026] No. 7**, effective 17 August 2026, restricts high-emission non-road mobile machinery including mobile generators in designated zones.

Be careful with market numbers. Broad "mobile energy storage" reports that include EV traction batteries are not comparable: one widely cited 2026 figure of **USD 67.05 billion derives 95.38% of its value from transport batteries**, not grid or site storage. Compare GWh shipments and stationary/towable BESS definitions instead.

## 2. Mobile vs Fixed BESS: What the Premium Buys

A transportable unit is not a containerised BESS on wheels. Expect **all-in capex of USD 325-405/kWh (EUR 280-350/kWh) for IP65/IP67 mobile systems**, versus **USD 125-200/kWh for fixed utility-scale BESS** in 2026. The **USD 60-100/kWh premium** pays for marine-grade enclosures, reinforced frames and racks qualified for transport vibration, upgraded cooling across **-30 °C to +55 °C**, and transport/dangerous-goods documentation. Current best-in-class LFP specifications are **6,000-8,000 cycles** and **92-95% round-trip efficiency**, up from 4,000-6,000 cycles and 88-92% in 2024.

| Capacity class | Typical form factor | Primary applications | Key specification focus |
|---|---|---|---|
| **2-15 kWh** | Wheeled / portable cabinet | Site offices, lighting, tools | Runtime at <5 kW average load |
| **50-300 kWh** | Skid or trailer | Tower cranes, PSPS shelters, feeder maintenance | Peak inverter rating and surge current |
| **0.9-2 MWh** | Semi-trailer (500 kW-1 MW) | Utility peak shaving, mid-size construction shift | 1.1P peak, grid/recharge connection |
| **3-5 MWh** | Multi-cabin / heavy trailer | SOE service frameworks, remote mines, seasonal overload | Cabin ≥3 MWh, BMS data openness |

## 3. Peak-First Sizing: A Construction-Site Worked Example

**The single most expensive sizing mistake is selecting inverter power from average energy.** Crane and motor starts are seconds-long current events. Aggreko's 120 kWh mobile unit is specified with **544 A throughput specifically to start tower-crane motors**; CNPC's 2026 tender requires **instantaneous peak power ≥1.1P sustained for at least 5 minutes without derating**.

Use two separate equations:

1. **Inverter sizing:** P_inverter ≥ P_peak × 1.10 (and verify motor-start surge current and duration separately).
2. **Energy sizing:** E_usable ≥ (average load kW × shift hours) / (DoD × η_discharge × EOL capacity factor), then E_nameplate = E_usable / DoD.

The **Liebherr LPO 100 / STRABAG** project near Zurich in 2026 illustrates why this works. The unit has **94 kWh nominal / 85 kWh usable**, **110 kVA peak and 55 kVA continuous** output, and was charged from nothing more than a temporary **11 kW CEE 16 A** grid connection. It ran cranes and site equipment for **more than five months**, supporting up to **150 m³ of concrete pouring per day**, with no diesel generator. Compared with a conventional 70 kVA genset, STRABAG reported savings of roughly **10,000 litres of diesel, 27 tonnes of CO2 and CHF 17,700 in fuel**.

Cost arithmetic explains the appeal. With EU-27 diesel at **EUR 1.948/litre on 7 December 2026** (European Commission Weekly Oil Bulletin), generator power at realistic 50% load including hire and servicing lands at **EUR 0.65-0.85/kWh**, while grid-charged stored energy at ~90% round-trip efficiency lands near **EUR 0.20-0.31/kWh**. A modelled 500 kW site running 8 h/day, 250 days/year (1,000 MWh/year) shows a **500 kW / 2 MWh mobile BESS at USD 650,000-810,000 capex versus USD 175,000-250,000 for a 500 kW genset** - but **26-30% lower 10-year TCO (USD 1.88-2.49 M vs USD 2.52-3.37 M)**, with the fuel differential recovering the premium in **4-5 years**. The precondition is a charge source, even a weak one.

## 4. Compliance: UL 9540, NFPA 855 and the 30-Day Rule

Mobile storage sits at the intersection of electrical product certification, fire code and dangerous-goods transport. Three traps catch first-time buyers:

1. **Certification chain:** in North America, follow **UL 1642 (cells) → UL 1973 (battery system) → UL 9540 (complete ESS) → UL 9540A (thermal-runaway propagation test) → UL 1741 (PCS interconnection)**. UL 9540A's **sixth edition, published 13 March 2026**, makes installation-level large-scale fire testing mandatory; a 2023/2025 test report may trigger re-testing at Authority Having Jurisdiction (AHJ) review. **UL 2743 portable power stations are not a substitute for UL 9540** when connected to a distribution panel as a fixed or semi-fixed ESS.
2. **Stationary-state fire code:** NFPA 855 regulates mobile ESS **when parked and operating as a stationary installation**, with a **>20 kWh (72 MJ)** threshold for lithium batteries. Deployment requires three separate approvals: the charging/storage site, the transport leg (UN 38.3 test summary and IMDG/domestic dangerous-goods documentation), and **each individual deployment site** - there is no single federal US permit. NFPA 855-2026 adds **Annex G.11** on unit-to-unit fire propagation, and effectively requires a hazard mitigation analysis for every project.
3. **The 30-day deployment rule:** most US jurisdictions cap a single mobile deployment at **30 days**, beyond which the unit is treated as a permanent installation with full setback, fencing and alarm-transmission requirements. The **2025 Oregon Fire Code / IFC Section 1207.10** provides useful relief: wheeled and trailer-mounted units are **exempt from seismic and structural load requirements**, fire-suppression water connections may be **temporary**, and alarm transmission to an approved location is **not required for deployments of 30 days or less**. New York City is stricter: DOB temporary-use authorisation, electrical permit, FDNY approval and a deployment site plan are all required before operation.

For exports, also verify **CE / IEC 62933-5-2**, **UN 38.3**, and the EU Battery Regulation timeline: labelling and QR-code obligations phase in from **18 August 2026**, and the **digital battery passport becomes mandatory for industrial batteries >2 kWh from 18 February 2027**.

## 5. Where the Business Case Actually Closes

Not every mobile BESS displaces diesel. Classify the charge source first:

1. **Grid-charged (strongest):** a mains connection, even 11 kW, carries base load while the battery shaves crane peaks - **up to 90% of generator hours removed**. DSO Electric Cooperative in Kansas ran **two NOMAD Traveler units (1 MW / 2 MWh each)** for summer peak shaving in 2025, saving about **USD 150,000** in wholesale demand charges with **under one day of interconnection and no additional permit**; in July 2026 the cooperative converted the pilot into a **direct purchase**.
2. **Hybrid (weak or no mains):** battery plus a smaller Stage V genset. The genset runs at efficient load to recharge, delivering **20-40% fuel savings** - not diesel-free operation.
3. **Generator-only:** the genset charges the battery itself; sizing must account for charging losses and typically yields the same 20-40% saving.

Utility resilience is a separate, still-maturing market. California's **PG&E PSPS event on 14-17 October 2026 affected roughly 88,000 customers across 29 counties**, typically with 24-48 hours of advance warning that lets mobile units pre-charge. Yet public evidence still shows **fixed community microgrids** (such as the **USD 15.3 million Isla Vista MIP project** serving 150+ residents and critical facilities for up to 24 hours) and residential backup carrying PSPS, while the CEC **Intelli-Trailer (CEC-500-2026-019, July 2026)** is a state-funded prototype. **No published US utility procurement of MW-scale mobile BESS specifically for PSPS was identified** - underwrite that channel conservatively.

## 6. China's MWh-Class Service Model

China is following a different path: larger units sold as **multi-year energy services** rather than rented emergency trailers. The **CNPC 2026-2028 mobile storage power-service framework** (winner announcement June 2026) covers **8 lots, 76 sets and 982 MWh**, with **519.3 GWh of estimated service energy over three years** and a tax-inclusive value near **RMB 901 million** at an average **RMB 1.535/kWh**. Technical requirements are unusually explicit: **single cabin ≥3 MWh**, LFP cycle life **≥6,000 cycles**, system discharge conversion efficiency **≥90%**, **instantaneous peak ≥1.1P sustained ≥5 minutes without derating**, fully open BMS data, triple-redundant smoke/temperature/combustible-gas or aerosol fire linkage, and 24-hour uninterrupted supply.

Grid-side experimentation is equally concrete. **China Southern Power Grid** launched a January 2026 R&D tender for a **2 MW / 4 MWh quick-connect mobile BESS** (cap RMB 4.3 million, 12-month term) designed to sit in a fixed station during off-peak seasons and be trucked to seasonal overload nodes at peak. In **Nanning Hengzhou**, **two 60 kW / 140 kWh units** paired with 277 kW of PV and a diesel set formed a rural islanded microgrid able to carry load for **6-10 hours**, with a planned expansion to six 125 kW / 261 kWh units and 7-day black-start capability. State Grid Zhangpu used **11 × 67 kWh mobile units** plus PV for zero-outage 10 kV line maintenance.

Rental benchmarks show where buy beats rent: **500 kW / 1 MWh cabins around RMB 68,000/month** and **2 MW / 4 MWh vehicles around RMB 72,000/month** in China. As a working rule, **rent below 15-20 deployment days per year; purchase above that threshold**.

## 7. Buyer's Technical Specification Checklist

1. **Separate peak and continuous ratings** in writing, including surge amperage, duration and derating curve (reference 1.1P for ≥5 minutes).
2. **Specify IP65/IP67** and the operating temperature window (-30 °C to +55 °C) if the unit lives outdoors on dusty sites.
3. **Require transport-qualified racking and enclosure**, CSC plate where applicable, and verified lifting/tie-down points.
4. **Confirm UL 9540 plus UL 9540A sixth-edition reports** (or IEC 62933-5-2 / CB / CE for non-US markets), not UL 2743.
5. **Pre-review NFPA 855 / IFC 1207.10 with the local AHJ**, including the 30-day exit plan and whether fire-suppression water can be temporarily connected.
6. **Define islanding performance**: transfer time (<10 ms for critical loads), grid-forming capability and black start if required.
7. **Mandate open BMS telemetry** (SoC, SoH, cell temperature, alarms) via Modbus TCP or IEC 61850, plus remote 24/7 monitoring.
8. **Specify detection redundancy** - smoke, temperature and off-gas/combustible gas - and a recharge plan that cannot create a second site peak.
9. **Model duty-cycle economics** before choosing rent, lease or purchase, including fuel logistics and diesel price sensitivity.

## 8. From Temporary Power to a Repeatable Asset

Mobile BESS has crossed from demonstration into framework procurement on both sides of the Pacific. The winners will not be the cheapest kWh on a spec sheet: they will be suppliers who can prove **peak power under real motor-start conditions, AHJ-approved deployment documentation, and transport-rated mechanical design**. A unit that cannot be legally parked, permitted and recharged at three different sites in three different jurisdictions is a stranded asset, not flexible capacity.

**Planning a construction-site diesel replacement, utility peak-shaving trailer or seasonal grid-support deployment?** Send us your load profile, peak motor-start data and site connection capacity. Our engineering team will size the inverter and usable kWh, model the diesel-replacement TCO, and propose a certificated [C&I storage cabinet](/products/ci-battery-cabinets) or [1-5 MW grid-scale BESS](/products/energy-storage-system) configured for transportable service. [Contact SolarStoragePro](/contact) to start the technical review.
"""
}

ZH = {
    "category": "移动储能与临时供电",
    "title": "移动与拖车式储能 2026 实战指南：用可迁移 BESS 替代柴油发电机的选型、合规与 TCO",
    "description": "移动储能正从应急抢修车演进为兆瓦级配网与工地电源。本文拆解 2026 年 NFPA 855/UL 9540A 合规边界、峰值优先定容法、替柴 10 年 TCO 模型，以及中石油 982 MWh、NOMAD、Liebherr 等真实案例。",
    "body": r"""过去几年，移动储能留给人的印象还是「应急抢修拖车」或「活动临时电源」。到 2026 年，这个定义已经失效：**1 MW / 2 MWh 的电网级可迁移储能可在 1 小时内完成部署**，国内央企招标更把**单个电池仓容量门槛抬高到 3 MWh 以上**。推动变化的不只是电芯涨价或降价，而是柴油成本、城市零排放工地规则、并网排期与认证体系四股力量同时收紧。

本文面向 EPC、电网公司与工商业项目业主，系统梳理**移动/拖车式电池储能系统（MBESS）**在工程定容、合规审批与全生命周期成本上的真实边界：什么时候替柴成立，什么时候不成立，以及设备进场前到底要过哪些关。

## 一、2026 年为何是拐点

三组相互独立的数据可以交叉验证这一趋势：

- **中国出货量**：高工产研（GGII）统计，中国移动储能出货量从 2024 年 **0.6 GWh** 增至 2025 年 **1.9 GWh**，2026 年预计 **3.5 GWh（同比 +80% 以上）**，2030 年有望达 **15 GWh**，2026-2030 年复合增速约 40%。截至 2026 年 8 月，国内厂商公开披露订单已超 **6 GWh**，其中中石油框架采购占 **982 MWh**。
- **场景迁移**：需求正从偶发的电网抢修（100-500 kWh）转向**连续运行数月甚至数年**的工地临电、园区扩产过渡保供、临时充电与偏远替柴（1.8-5 MWh），单机容量与可靠性要求同步抬升。
- **政策强制**：新加坡 HDB 自 **2025 年 2 月**起要求所有新招标 BTO 工地必须配置 BESS 或同步发电机组；上海**沪府规〔2026〕7 号**自 **2026 年 8 月 17 日**起在划定区域限制含移动发电机在内的高排放非道路移动机械。

引用市场规模时要格外注意口径。部分「移动储能」宽口径报告把车用动力电池一并计入：某份 2026 年 670.5 亿美元的预测中，**95.38% 来自交通运输电池**，与电网/工地临时电源并非同一类资产。建议以 GWh 出货量与固定式/拖车式储能口径做对比。

## 二、移动式与固定式差在哪：溢价买了什么

可迁移设备不是「装轮子的集装箱」。2026 年 **IP65/IP67 移动式 BESS 全包投资约 325-405 美元/kWh（280-350 欧元/kWh）**，而**固定式电网级 BESS 仅 125-200 美元/kWh**。**60-100 美元/kWh 的溢价**对应的是船用级外壳、抗运输振动的加固框架与电池架、覆盖 **-30 ℃ 至 +55 ℃** 的强化热管理，以及危险品运输文件。当前一线 LFP 规格已升至 **6,000-8,000 次循环**、**92-95% 往返效率**（2024 年典型为 4,000-6,000 次、88-92%）。

| 容量档位 | 典型形态 | 主要场景 | 关键选型指标 |
|---|---|---|---|
| **2-15 kWh** | 轮式/便携箱 | 工地办公室、照明、手持工具 | 平均 <5 kW 时的续航 |
| **50-300 kWh** | 撬装/拖车 | 塔吊、PSPS 避护所、线路检修 | 逆变器峰值与浪涌电流 |
| **0.9-2 MWh** | 半挂车（500 kW-1 MW） | 配网削峰、中型工地整班供电 | 1.1P 峰值、补电接口 |
| **3-5 MWh** | 多舱/重型半挂 | 央企服务框架、矿区离网、季节性重过载 | 单舱 ≥3 MWh、BMS 数据开放 |

## 三、峰值优先定容：一个工地算例

**最常见的预算失误，是用平均负荷去选逆变器功率。** 塔吊与电机启动是秒级大电流事件：Aggreko 的 120 kWh 移动机型专门配置 **544 A 通流能力**以启动塔吊电机；中石油 2026 年招标则直接要求**瞬时峰值功率 ≥1.1P，且 1.1P 持续输出不少于 5 分钟不降容**。

建议拆成两条公式分别核算：

1. **功率定容**：P_逆变器 ≥ P_峰值 × 1.10，并单独校核电机启动浪涌电流及持续时间。
2. **电量定容**：E_可用 ≥（平均负荷 kW × 班次小时数）÷（DoD × 放电效率 × 寿命末期容量系数），再反推 E_标称 = E_可用 ÷ DoD。

2026 年苏黎世近郊 **Liebherr LPO 100 / STRABAG** 项目是极佳验证：设备**标称 94 kWh、可用 85 kWh**，**峰值 110 kVA、连续 55 kVA**，现场却只有一路 **11 kW（CEE 16 A）**临时电网接入。它靠这一路弱电持续补电，稳定驱动塔吊与施工设备**超过 5 个月**，支撑单日最高 **150 m³ 混凝土浇筑**，全程未使用柴油发电机。相比常规 70 kVA 柴油机，STRABAG 披露节约约 **10,000 升柴油、27 吨 CO₂ 与 1.77 万瑞郎燃料费**。

成本账同样清楚。按欧盟委员会 2026 年 12 月 7 日周报，欧盟 27 国柴油均价 **1.948 欧元/升**；按工地常见 50% 负载计（含租赁与维保），柴油发电成本约 **0.65-0.85 欧元/kWh**，而电网补电+电池按约 90% 往返效率折算约 **0.20-0.31 欧元/kWh**。对一座 500 kW、每天运行 8 小时、每年 250 天（年用电 1,000 MWh）的工地，建模测算显示 **500 kW / 2 MWh 移动储能投资 65-81 万美元，500 kW 柴油机仅 17.5-25 万美元**；但**10 年 TCO 反而低 26-30%（187.5-249 万美元 vs 252-337 万美元）**，燃料差在 **4-5 年**内收回设备溢价。前提是具备补电条件——哪怕只有 11 kW。

## 四、合规迷宫：UL 9540、NFPA 855 与「30 天门槛」

移动储能同时受电气产品认证、消防规范与危险品运输三套体系约束，首次出海的买家最容易踩三个坑：

1. **认证链条**：北美需沿 **UL 1642（电芯）→ UL 1973（电池系统）→ UL 9540（储能整机）→ UL 9540A（热失控蔓延测试）→ UL 1741（PCS 并网）** 逐级验证。**UL 9540A 第六版于 2026 年 3 月 13 日发布，将安装级大规模火烧测试设为强制项**；仅有 2023/2025 版报告，在当地消防主管部门（AHJ）复核时可能被要求重测。**UL 2743 便携电源不能替代 UL 9540** 作为接入配电板的固定/半固定储能认证。
2. **「静止状态」触发消防规范**：NFPA 855 管辖的是**停放并运行、处于固定安装状态的移动储能**，锂电池阈值 **>20 kWh（72 MJ）**。一次部署通常要过三道审批：充电/存放地、运输环节（UN 38.3 测试摘要与 IMDG/国内危险品文件）、**每一个使用地**——美国没有统一的联邦许可。NFPA 855-2026 新增 **Annex G.11**，明确舱与舱之间火灾蔓延的大规模测试预期，并实质要求每个项目完成危害缓解分析。
3. **30 天部署上限**：多数美国辖区规定单次移动部署不超过 **30 天**，超期即按永久装置管理，需满足完整间距、围栏与报警上传要求。**2025 版俄勒冈消防规范 / IFC 第 1207.10 条**给出了实用减让：轮式与拖车式设备**豁免抗震与结构荷载要求**，消防供水允许**临时接驳**，**部署 ≤30 天时无须向受理地点上传报警信号**。纽约市则更严格：投运前须取得 DOB 临时使用授权、电气许可、FDNY 批准证书与部署总平面图。

出口还需核对 **CE / IEC 62933-5-2**、**UN 38.3**，以及欧盟电池法规时间表：标签与二维码义务自 **2026 年 8 月 18 日**分阶段实施，**>2 kWh 工业电池的数字电池护照自 2027 年 2 月 18 日**强制生效。

## 五、哪类场景的账算得过来

先按补电方式分类，再谈替柴比例：

1. **有电网补电（经济性最强）**：哪怕只有 11 kW 弱电，也可由电网带基础负荷、电池削塔吊峰值，**最多削减 90% 的柴油机运行小时**。堪萨斯州 DSO Electric Cooperative 于 2025 年夏季部署**两台 NOMAD Traveler（各 1 MW / 2 MWh）**削峰，单季节省约 **15 万美元**批发需量电费，**接入不到 1 天、无须额外许可**；2026 年 7 月合作社将该试点转为**直接采购**。
2. **弱电/无电网混合方案**：电池 + 小型 Stage V 柴油机，柴油机在高效负载下补电，可实现**节油 20-40%**，但并非零柴油。
3. **纯柴油机给电池充电**：需计入充电损耗，通常同样只能节油 20-40%。

公用事业抗灾是另一个仍在成熟的市场。加州 **PG&E 于 2026 年 10 月 14-17 日**对 29 个县约 **8.8 万用户**实施 PSPS，通常提前 24-48 小时预警，便于移动储能预先充满。但公开证据显示，PSPS 备电目前仍以**固定式社区微网**（如 **1,530 万美元的 Isla Vista MIP 项目**，为 150 余户居民及关键设施提供最长 24 小时备电）与户用电池为主，移动式仅有州资助原型 **CEC Intelli-Trailer（CEC-500-2026-019，2026 年 7 月）**；**尚未检索到美国公用事业专门针对 PSPS 采购 MW 级移动 BESS 的公开案例**，该收益渠道应保守测算。

## 六、中国的「MWh 级服务化」路径

国内走的是另一条路线：更大的单机容量，以**多年期能源服务**而非临时租赁成交。**中石油 2026-2028 年度移动储能动力服务项目**（2026 年 6 月中标候选人公示）覆盖 **8 个标包、76 套、982 MWh**，三年预估服务电量 **5.193 亿 kWh**，含税总额约 **9.01 亿元**，均价约 **1.535 元/kWh**。技术门槛非常明确：**单舱 ≥3 MWh**、LFP 循环 **≥6,000 次**、系统放电转换效率 **≥90%**、**瞬时峰值 ≥1.1P 持续 ≥5 分钟不降容**、BMS 数据全开放、烟感+温感+可燃气体/气溶胶三冗余联动消防、24 小时不间断供电。

电网侧探索同样具体：**南方电网储能** 2026 年 1 月发布**2 MW / 4 MWh 快接型移动储能装置**研发招标（限价 430 万元、工期 12 个月），设计为淡季并入固定储能电站参与调节、旺季由重卡拖至季节性重过载节点，实现「一机两用」。**南宁横州镇龙乡**以 **2 台 60 kW / 140 kWh** 移动储能配 277 kW 光伏与柴油机组成山区孤网，离网可独立带载 **6-10 小时**，终期规划 6 台 125 kW / 261 kWh、孤网稳定运行 7 天并具备黑启动能力；国网漳浦则用 **11 台 67 kWh** 移动储能配光伏实现 10 kV 线路检修「零感知」不停电。

租赁价格给出了租与买的经验分界：国内 **500 kW / 1 MWh 方舱约 6.8 万元/月**、**2 MW / 4 MWh 移动储能车约 7.2 万元/月**；按年使用频次看，**低于 15-20 次/年宜租，高于该阈值宜买**。

## 七、采购技术规格核对清单

1. **书面区分峰值功率与持续功率**，注明浪涌电流、持续时间与降容曲线（建议对标 1.1P ≥5 分钟）。
2. **户外粉尘工地明确 IP65/IP67** 与 -30 ℃ 至 +55 ℃ 工作温区。
3. **要求运输级加固框架/电池架**、CSC 铭牌（适用时）及经验证的吊装与系固点。
4. **核对 UL 9540 及 UL 9540A 第六版报告**（非美市场核对 IEC 62933-5-2 / CB / CE），不接受 UL 2743 替代。
5. **提前与当地 AHJ 预审 NFPA 855 / IFC 1207.10**，明确 30 天期满后的退出或转永久安装方案、消防用水能否临时接驳。
6. **明确孤网性能**：切换时间（关键负荷 <10 ms）、构网能力与黑启动要求。
7. **要求 BMS 数据开放**（SoC、SoH、电芯温度、告警），支持 Modbus TCP 或 IEC 61850 及 24/7 远程监控。
8. **配置多参数冗余消防**（烟感、温感、可燃气体/离气检测），并设计不会制造第二个负荷峰值的补电策略。
9. **先做工况经济性建模**再决定租、融租或购买，并做柴油价格敏感性分析。

## 八、从临时电源到可复用资产

移动储能在太平洋两岸都已从示范走向框架采购。真正拉开差距的不是规格书上的每 kWh 报价，而是能否证明**真实电机启动工况下的峰值输出、可跨辖区复用的审批文件，以及通过运输验证的机械结构**。一台在不同州、不同工地无法合法停放、报批并补电的设备，是搁浅资产，而不是灵活容量。

**正在规划工地替柴、配网削峰拖车或季节性保供项目？** 欢迎提供负荷曲线、电机启动峰值与现场接入容量，我们的工程团队将分别核算逆变器功率与可用电量、建模替柴 TCO，并给出适配运输场景的认证[工商业储能柜](/products/ci-battery-cabinets)或[1-5 MW 电网级 BESS](/products/energy-storage-system)方案。[联系 SolarStoragePro](/contact) 启动技术评估。
"""
}
