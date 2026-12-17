# -*- coding: utf-8 -*-
"""Content module: water & wastewater treatment plant battery storage guide."""

SLUG = "water-wastewater-treatment-battery-storage-guide"
DATE = "2026-12-17"
READ_TIME = 11
TAGS = ["BESS", "Water & Wastewater", "Demand Charges", "C&I Storage", "Peak Shaving", "Resilience"]

EN = {
    "category": "C&I Energy Storage",
    "title": "Battery Storage for Water & Wastewater Plants: Demand Charges, Sizing and Backup Power",
    "description": (
        "A practical 2026 guide to sizing battery energy storage for water and wastewater treatment "
        "plants: flat load profiles, motor-start demand spikes, demand-charge management, peak-valley "
        "arbitrage, backup-power compliance, and two real projects with opposite results."
    ),
    "body": """Water and wastewater treatment is one of the last large C&I load verticals where battery storage is still often specified by analogy — a standard commercial container dropped next to a treatment train and sized from a monthly bill instead of 15-minute interval data. That shortcut is exactly why some of the best-funded water-sector BESS pilots have raised, not lowered, operating costs. This guide explains how to size and specify storage for a plant whose load looks nothing like an office building.

## Why Water Utilities Are a Serious Storage Market

US drinking water and wastewater together consume roughly 3–4% of national electricity — about 56 billion kWh and USD 4 billion a year, with around 45 million tonnes of greenhouse gas (EPA). For a municipality the treatment plant is often the single largest electricity user, accounting for 25–40% of the municipal power bill. Energy represents 25–40% of a typical wastewater utility's operating budget (EPA; Bluefield Research 2025).

Two load facts matter far more than the totals. In a wastewater plant, **aeration** — blowers and fine-bubble diffusers — consumes **50–70% of site energy**, at roughly 0.3–0.6 kWh per cubic metre treated. In drinking water, **pumping** accounts for **90–99% of system energy** across intake, high-lift transfer and distribution. Both loads are physically flexible within limits: you can move aeration and pumping in time, but you cannot remove them. That makes them excellent **load-shifting** candidates — and also means the wrong control logic can push your peak higher.

## The Load-Shape Problem: Flat Curves and Motor-Starting Spikes

The single biggest difference versus a factory or shopping mall is that a treatment plant runs **24/7 with a relatively flat load**. In the California Energy Commission's Irvine Ranch pilot, engineers found exactly this: flat profiles left little headroom to recharge batteries without setting a new site peak.

At the same time the **spikes are short and violent**: sequential pump starts, filter backwash and large blower inrush (3–5× running current) can all land inside a single 15-minute demand interval. North American tariffs bill the highest 15-minute interval of the month, typically at **USD 10–25/kW-month**, and a **ratchet clause** may bill 60–80% of that peak for the next 11 months. One missed interval can erase a whole year of savings. The practical consequence: **power rating (kW) is usually the binding constraint, not energy (kWh)**. Buyers who size from "peak kW × one hour" overestimate energy by roughly an order of magnitude while under-specifying discharge power.

## Where the Value Comes From

Four value streams, ranked by how reliably they pay:

1. **Demand-charge management** — the highest-value stream in North America where ratchets apply. Discharge during motor starts and process peaks to clip the billed interval.
2. **Peak–valley (time-of-use) arbitrage** — the dominant revenue in China and increasingly Europe. Charge at valley price, discharge at peak.
3. **Demand response and VPP participation** — plants can earn capacity payments; Shanghai Zhuyuan answered its first MW-scale virtual power plant call in August 2025.
4. **Resilience** — bridging the transfer to a generator and holding permit-critical loads (influent lift, disinfectant dosing, SCADA) through an outage. Usually a design constraint rather than a standalone ROI line.

## Sizing a BESS for a Treatment Plant

Use interval data, never a monthly bill. The method:

1. Collect **at least 12 months of 15-minute metered data**, net of any existing PV, plus the real tariff: demand interval, on-peak window, ratchet, kW-versus-kVA billing, and transformer headroom.
2. Set a **site import cap T** in kW. For each interval compute P_batt,i = max(0, L_i − T); required discharge power is the maximum of that series.
3. Sum delivered energy E_delivered = Σ(P_batt,i × Δt), then size nameplate capacity: **E_nameplate = E_delivered ÷ (η_discharge × usable fraction × end-of-life retention)**.
4. Verify the **recharge window** — can the battery refill overnight without setting a new peak? Flat plants often cannot, so the fix is two-cycle operation (two charges and two discharges per day) or a lower import cap.
5. Reserve an **untouchable energy block** for permit-critical loads and confirm the PCS can support motor starting and voltage-sag ride-through.

Worked example: a 900 kW peak plant targeting an 800 kW cap, with three half-hour intervals at 900, 1,100 and 1,000 kW, needs 300 kW discharge for 300 kWh delivered. With an 80% usable window, 95% discharge efficiency and 80% end-of-life retention, that is roughly **493 kWh nameplate** — and a 300 kW PCS, not a 1 MW unit.

For C&I plants in the 100–500 kWh band, a liquid-cooled [C&I battery cabinet](/products/ci-battery-cabinets) with 0.5C–1C PCS is usually the right form factor; larger municipal plants move to [containerized grid-scale systems](/products/energy-storage-system).

## Two Real Projects, Opposite Outcomes

| Project | Configuration | Strategy | Verified result |
|---|---|---|---|
| Easterly WWTP, Vacaville CA (Nov 2025) | 5 MWdc PV + 1 MW / 2,146 kWh, 2-hour BESS; 20-year PPA | Discharge on large-motor demand spikes | ~8.1 GWh/yr generation; >USD 25M saved over 20 years; ~4,500 t CO2 avoided annually |
| Irvine Ranch Water District, CA (CEC pilot, closed 2024) | 6 sites, 6.5 MW / 35 MWh; demand-charge + demand-response | Flat loads, constrained charge windows | On-peak energy fell at all sites, but only 3 of 6 cut bills (0.4–4%); the other 3 rose 1.6–3.4%; GHG rose at all sites |

The lesson is not that storage fails in water — it is that **flat load profiles and demand-response baseline methods punish generic dispatch logic**. Where the spike is real (Vacaville), storage pays; where the load is flat and recharging creates a new peak (Irvine Ranch), it can lose money. The 408 kW / 1,632 kWh four-hour Eos Z3 system proposed at Goleta Sanitary District in 2026, paired with 807 kW of PV covering about 36% of plant demand, shows the "smaller and smarter" pattern.

## China: A Different Equation

Chinese wastewater plants operate under different tariff logic. Under 发改价格规〔2018〕943号, utilities on two-part tariffs were exempt from demand/capacity charges through end-2025 — extended along the Yangtze under 发改价格〔2020〕561号 and confirmed again in Anhui in 2026. Value therefore comes from **valley–peak arbitrage and demand response**, not demand-charge clipping. The same 5 MWh system can differ by an order of magnitude in IRR between the two regimes.

- **Shanghai Zhuyuan No.1 WWTP**: 7.5 MW / 20.64 MWh — six 3.44 MWh LFP containers plus three 2.5 MW PCS/transformer skids, accepted August 2025. It runs "two charge, two discharge" with grid export disabled and holds transformer loading near 80% while charging. By October 2025 it had charged 11.72 GWh, discharged 10.21 GWh and generated about RMB 5 million in revenue; in August 2025 it delivered six VPP responses (32,873 kWh, RMB 71,088 in subsidy).
- **Hefei Wangxiaoying WWTP**: 1 MW / 2 MWh storage paired with rooftop PV, saving close to RMB 700,000 a year on electricity.

## Backup-Power Compliance: BESS as a Layer, Not a Replacement

Regulators write **functional** requirements, not equipment lists. New Jersey's NJPDES rules require continuous operation through an outage and continued permit-limit compliance; New Hampshire Env-Wq 708.14 lists the loads that must stay energised (influent lift, primary and secondary treatment, disinfection, effluent lift, SCADA); North Carolina 15A NCAC 02H .0124 requires dual critical components plus on-site standby power.

The bankable design is therefore **two-layer**: the battery handles second-level transfer, rides through voltage sags and holds control, dosing and SCADA loads, while a generator or second utility feed carries multi-hour to 96-hour endurance. Specification boilerplate should call for UL 9540 / UL 9540A test reports, NFPA 855 layout and setbacks, and cells certified to **IEC 62619, UN38.3, GB/T 36276-2023, CE and IEC 60730**.

## Buyer's Specification Checklist

1. Require the bidder to size from **at least 12 months of 15-minute interval data**, not a monthly bill.
2. Demand separate **kW and kWh guarantees** at the point of common coupling, with stated round-trip efficiency and end-of-life retention.
3. Prove the **recharge strategy** against the flat night load — specify two-cycle logic if needed.
4. State the PCS **motor-start and voltage-sag capability**, identifying the largest single motor.
5. Define the **reserve block** for permit-critical loads and document ATS / generator coordination.
6. Require **wet-site engineering**: flood elevation, H2S-resistant C4/C5 coating and 316L fasteners, ventilation and service access.
7. Verify the **certification pack**, factory acceptance test data, and a performance warranty tied to delivered kWh.

Water utilities will keep buying storage — the economics are real when the spike is real. The differentiator is an integrator willing to model the load before quoting a container. Explore our [C&I battery cabinets](/products/ci-battery-cabinets) and [grid-scale systems](/products/energy-storage-system), or [contact our engineering team](/contact) to scope a project.""",
}

ZH = {
    "category": "工商业储能",
    "title": "污水厂与自来水厂储能选型指南：需量尖峰、峰谷套利与备电合规",
    "description": (
        "面向水务企业与项目开发商的2026实战指南：曝气与泵送负荷特性、15分钟需量尖峰、两充两放策略、"
        "上海竹园等真实项目数据，以及备用电源合规与采购规格要点。"
    ),
    "body": """在水务行业，储能系统至今仍常被"照搬"通用工商业方案——把一个标准柜体往生化池边一放，容量按月度电费单估算。这正是一些投入最大的水务储能示范项目反而推高了运行成本的原因。污水厂和自来水厂的负荷形态与普通工厂、商场截然不同，本文系统讲清楚这类场景该如何选型与定规格。

## 水务为什么是值得认真做的储能场景

美国饮用水与污水处理合计约占全国用电量的 3–4%，约 560 亿 kWh/年、40 亿美元/年，排放约 4,500 万吨温室气体（EPA 数据）；对地方政府而言，污水厂往往是用电第一大户，占市政电费 25–40%。能源成本通常占污水企业运营预算的 25–40%（EPA、Bluefield Research 2025）。

比总量更关键的是两个负荷事实：污水厂里**曝气**（鼓风机+微孔曝气）占全厂能耗 **50–70%**，单耗约 0.3–0.6 kWh/m³；自来水系统里**泵送**（取水、提升、输配）占系统能耗 **90–99%**。这两类负荷在一定范围内都可"移峰"——能挪时间，但挪不掉。这既是优质的**负荷转移**对象，也意味着控制逻辑一旦做错，反而会抬高全厂峰值。

## 负荷曲线的坑：平坦曲线叠加电机启动尖峰

与工厂、商场最大的不同在于，处理厂是 **24/7 连续运行、负荷曲线相对平坦**。加州能源委员会的 Irvine Ranch 试点就踩了这个坑：平坦曲线意味着留给电池充电的余量很小，一充就容易创出新的全厂峰值。

与此同时，**尖峰又短又猛**：泵组顺序启动、滤池反冲洗、大功率鼓风机启动电流可达运行电流的 3–5 倍，全部可能落在同一个 15 分钟需量计量区间内。北美电价按当月最高 15 分钟区间计费，需量电价普遍 **10–25 美元/kW·月**，且常带**棘轮条款**——未来 11 个月按该峰值的 60–80% 计费。一次区间失手，就能吃掉一整年的节省。结论很直接：**约束通常是功率（kW）而不是电量（kWh）**。按"峰值 kW×1 小时"估容量的人，往往把电量高估近一个数量级，又把放电功率选小了。

## 收益从哪来：中美两套逻辑

四类收益，按兑现可靠度排序：

1. **需量电费管理**——北美有棘轮机制时价值最高，在电机启动和工艺尖峰放电，削掉计费区间。
2. **峰谷价差套利**——中国最主要的收益来源，欧洲也日益重要，谷时充、峰时放。
3. **需求响应 / 虚拟电厂**——处理厂可拿容量补贴，上海竹园 2025 年 8 月就参与了上海首次百万千瓦级 VPP 调用。
4. **韧性与备电**——为柴发切换做桥接、保住许可关键负荷（进水泵、消毒加药、SCADA），通常作为设计约束而非独立收益。

## 如何给处理厂算容量

用区间数据，别用月账单。方法：

1. 收集**至少 12 个月的 15 分钟计量数据**（扣除已有光伏），并拿到真实费率：需量计量区间、峰段窗口、棘轮条款、按 kW 还是 kVA 计费、变压器余量。
2. 设定**进线功率上限 T**（kW），逐区间计算 P_batt,i = max(0, L_i − T)，所需放电功率取该序列最大值。
3. 累计放电量 E_delivered = Σ(P_batt,i × Δt)，再算铭牌容量：**E_nameplate = E_delivered ÷（放电效率 × 可用系数 × 寿命末期保有率）**。
4. 校核**充电窗口**——夜间能否在不创新peak的前提下充满？平坦负荷往往做不到，解决办法是"两充两放"或降低进线上限。
5. 为许可关键负荷预留**不可动用电量**，并确认 PCS 具备电机启动支撑与电压暂降穿越能力。

算例：某处理厂峰值 900 kW，目标压到 800 kW，其中三个半小时区间分别为 900、1,100、1,000 kW，则需放电 300 kW、交付 300 kWh。按可用系数 80%、放电效率 95%、寿命末期保有率 80% 折算，铭牌约 **493 kWh**——配 300 kW PCS 即可，而不是 1 MW。

对 100–500 kWh 区间的工商业水厂，液冷 **[C&I 储能柜](/products/ci-battery-cabinets)** 配 0.5C–1C PCS 通常是最合适的形态；大型市政水厂则转向 **[集装箱式电网级系统](/products/energy-storage-system)**。

## 两个真实项目，两种相反结果

| 项目 | 配置 | 策略 | 实测结果 |
|---|---|---|---|
| 美国 Vacaville Easterly 污水厂（2025年11月投运） | 5 MW 光伏 + 1 MW / 2,146 kWh 储能（2 小时），20 年 PPA | 大电机启动时放电削需量 | 年发电约 810 万 kWh；20 年省电费超 2,500 万美元；年减碳约 4,500 吨 |
| 美国 Irvine Ranch 水务区（CEC 试点，2024 结项） | 6 个站点共 6.5 MW / 35 MWh，需量管理+需求响应 | 负荷平坦、充电窗口受限 | 各站点峰段电量均下降，但仅 3/6 账单下降（0.4–4%），另 3 站上升 1.6–3.4%；各站碳排放均上升 |

教训不是"储能不适合水务"，而是**平坦负荷曲线与需求响应基线方法会惩罚通用调度逻辑**：尖峰真实存在时（Vacaville）储能赚钱；负荷平坦、充电又创新峰值时（Irvine Ranch）反而亏钱。2026 年报批的 Goleta 污水厂项目配 408 kW / 1,632 kWh 四小时 Eos Z3 电池 + 807 kW 光伏（覆盖约 36% 用电），体现了"小而精"的思路。

## 中国的主战场：峰谷套利 + 虚拟电厂

国内污水厂适用的是另一套电价逻辑。根据发改价格规〔2018〕943号，执行两部制电价的污水处理企业 2025 年底前免收需量（容量）电费，长江沿线依发改价格〔2020〕561号继续免收，安徽 2026 年也明确延续。因此收益主要来自**峰谷套利与需求响应**，而非需量削减——同一套 5 MWh 系统，在两种费率机制下 IRR 可能相差一个数量级。

- **上海竹园第一污水厂**：7.5 MW / 20.64 MWh，由 6 台 3.44 MWh 磷酸铁锂集装箱 + 3 台 2.5 MW 变流升压一体机组成，2025 年 8 月竣工验收。采用"两充两放"、"并网不上网"，充电时把变压器负载率控制在约 80%。截至 2025 年 10 月底累计充电 1,172 万 kWh、放电 1,021 万 kWh，实现收益约 500 万元；2025 年 8 月参与上海首次百万千瓦级 VPP 调用，响应 6 次、认定电量 32,873 kWh、获补贴 71,088 元。
- **合肥王小郢污水厂**：1 MW / 2 MWh 储能配套屋顶光伏，年省电费近 70 万元。

## 备电合规：电池是"一层"，不是"替代品"

监管写的是**功能性要求**，而不是指定设备。新泽西 NJPDES 规则要求停电期间持续运行并满足许可限值；新罕布什尔 Env-Wq 708.14 列出必须持续供电的负荷（进水提升、一级/二级处理、消毒、出水提升、SCADA）；北卡 15A NCAC 02H .0124 要求关键设备双重配置并配备现场备用电源。

因此可融资的设计是**两层结构**：电池负责秒级切换、电压暂降穿越，以及保住控制、加药与 SCADA 负荷；柴油机或第二路市电承担数小时至 96 小时的长时续航。规格书应明确要求 UL 9540 / UL 9540A 测试报告、NFPA 855 布置与防火间距，以及通过 **IEC 62619、UN38.3、GB/T 36276-2023、CE、IEC 60730** 认证的电芯。

## 采购规格清单

1. 要求投标方基于**至少 12 个月的 15 分钟区间数据**选型，而非月度账单。
2. 分别约定并网点 **kW 与 kWh 指标**，注明往返效率与寿命末期保有率。
3. 结合夜间平坦负荷论证**充电策略**，必要时明确"两充两放"。
4. 明确 PCS 的**电机启动与电压暂降能力**，并列出最大单台电机。
5. 定义许可关键负荷的**备用电量池**，说明与 ATS / 柴发的协同逻辑。
6. 要求**湿站环境设计**：防洪标高、抗 H2S 的 C4/C5 防腐涂层与 316L 紧固件、通风与检修通道。
7. 核验**认证资料**、出厂验收（FAT）数据，以及与交付电量挂钩的性能质保。

水务行业会持续采购储能——只要尖峰真实存在，经济性就成立。真正的分水岭，是集成商愿不愿意在报价柜体之前先把负荷算清楚。欢迎了解我们的 **[C&I 储能柜](/products/ci-battery-cabinets)** 与 **[电网级储能系统](/products/energy-storage-system)**，或 **[联系工程团队](/contact)** 探讨具体项目。""",
}
