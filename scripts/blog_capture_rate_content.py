# -*- coding: utf-8 -*-
"""Content for bess-revenue-cannibalization-capture-rate-2026."""

SLUG = "bess-revenue-cannibalization-capture-rate-2026"
DATE = "2026-12-25"
READ_TIME = 11
TAGS = ["BESS", "Capture Rate", "Merchant Revenue", "Negative Power Prices", "Energy Arbitrage", "Energy Storage"]

EN = {
    "category": "Market Economics",
    "title": "BESS Revenue Cannibalization in 2026: Why Negative Prices No Longer Mean High Profits, and How to Underwrite Capture Rate",
    "description": "Negative-price hours hit records across Europe in 2026 while median battery storage revenue fell 60%+ in Australia and CAISO spreads halved. Learn the two-sided cannibalization loop, how to calculate capture rate, worked 100 MW / 400 MWh economics, and the contracting and engineering choices that protect bankability.",
    "body": """Every BESS investment memo written in 2023 used the same logic: renewable penetration rises, midday prices turn negative, batteries buy cheap and sell dear. In 2026 that logic broke in a measurable way. **Negative-price hours are setting records while revenue per megawatt of storage is collapsing.** Spain logged **596 negative-price hours in Q2 2026** and Germany's intraday price hit **EUR -323.96/MWh** on 6 April, yet median utility-scale BESS revenue in Australia's NEM fell **61-68% year on year** in the 12 months to August 2026, and CAISO merchant revenue dropped **56% year on year** in February 2026. Volatility has not weakened; **too many batteries are chasing the same spread**, compressing the very price difference they depend on.

This guide is written for grid operators, EPCs, IPPs and C&I developers underwriting storage on 2026 evidence rather than 2022 price curves. It explains **revenue cannibalization**, why **capture rate** now decides bankability, what a 4-hour project actually clears after costs, and how to design and contract around a lower-spread decade.

## 1. The 2026 Paradox: Record Volatility, Falling Revenue

- **Europe:** ACER reported at RE-Source 2026 that hours with very low prices rose from **1-2% in 2021 to about 10% in 2026**. Montel EnAppSys counted **842 zero-or-negative hours in Spain in H1 2026 (+39% YoY)**, **705 in Portugal**, **571 in France** and **317 in Greece (sevenfold growth)**. On 1 May, French day-ahead prices swung from **EUR -498/MWh to EUR +104/MWh** in one market day.
- **Australia:** Over **10 GW** of utility BESS was registered in the NEM by August 2026, six times the 2023 fleet, with average duration rising from **1.3 h (2017) to 2.5 h (2026)**. Energy Synapse's median revenue for 20 full-period assets fell from **AUD 195k to 63.4k/MW-year in Queensland (-67%)**, **172k to 57.7k in South Australia (-66%)**, **135k to 52.1k in NSW (-61%)** and **83.4k to 26.5k in Victoria (-68%)**.
- **United States:** CAISO's benchmarked fleet reached **16.2 GW in August 2026**. Merchant revenue hit a record **USD 1.20/kW-month in December 2025** and recovered only to **USD 2.55/kW-month in June 2026 (-17% YoY)**; full-year 2025 landed near **USD 40/kW**, down from **USD 51/kW (2024)** and **USD 80/kW (2023)** (Modo Energy).

| Region (2026) | Price / volatility signal | BESS revenue signal | Source |
|---|---|---|---|
| Spain | 596 negative hours in Q2; daily spreads near EUR 300/MWh | <100 MW new BESS in 9 months; EUR 9bn/10yr capacity market approved, first auction pending | Montel, Red Electrica |
| Germany | ~5 GW grid BESS; intraday low EUR -323.96/MWh (6 Apr) | 15 GW / 60 GWh by 2030 seen displacing 9 GW gas, eroding evening peaks | Frontier Economics |
| Australia NEM | >10 GW registered; 2.5 h average duration | Median revenue -61% to -68% YoY; Q2 fleet revenue -41% QoQ | Energy Synapse, NEMPulse |
| CAISO | 16.2 GW; 66 negative day-ahead hours in June (3x YoY) | Feb revenue -56% YoY; TB4 spread USD 5.9k -> 2.6k/MW | Modo Energy |
| China | H1 spot spreads 0.15-0.45 RMB/kWh; West Inner Mongolia 0.26 (-42% YoY) | System operating fees on charging nearly doubled | CNESA 2026 Report |

**For buyers:** a volatile price chart is no longer proof of a bankable project. Underwriting must start from the spread that survives *after* the competing fleet is built.

## 2. The Two-Sided Cannibalization Loop

Arbitrage gross margin is discharged MWh times the difference between discharge and charge prices, divided by round-trip efficiency. **When batteries scale faster than the renewable surplus they harvest, they squeeze that difference from both ends at once.** CAISO in February 2026 (Modo Energy) is a clean measurement:

1. The BESS fleet grew **42% YoY, 11.4 GW to 16.1 GW**, while solar capacity grew only **6.5%, 22.5 to 23.9 GW** - batteries expanded **6.4 times faster** than the solar base feeding them.
2. Competition for midday surplus pushed average midday (HE 10-14) prices **up 168%, from USD 4.79 to USD 12.86/MWh**, and cut negative-price hours **65%, from 72 to 25**. Charging got dearer.
3. Cheap gas and higher imports cut average evening (HE 17-20) prices **37%, from USD 54.85 to USD 34.57/MWh**. Discharging earned less.
4. The four-hour top-bottom (**TB4**) spread fell **55%, from USD 5,900 to USD 2,600/MW**, and monthly battery revenue fell from **USD 4.28 to USD 1.89/kW-month**.

This is **reflexivity**, not a dip. Every new 100 MW / 400 MWh battery adds 100 MW of midday demand and 400 MWh of evening supply. Frontier Economics estimates **15 GW of German grid-scale batteries by 2030 would displace 9 GW of gas (25%)** - a system win that removes the high-marginal-cost gas price funding evening discharge. **Storage succeeds by eliminating the scarcity rent it monetises.** China shows the same pattern: CNESA records H1 2026 national spreads of just **0.15-0.45 RMB/kWh** and West Inner Mongolia down **42% YoY**, while charging-side system operating fees nearly doubled.

## 3. Capture Rate: The Metric Lenders Actually Use

**Capture rate** is the share of a theoretical maximum an asset earns: either the share of average market price (solar PPA convention) or the share of **perfect-foresight dispatch revenue** (the honest BESS benchmark). LevelTen Energy reports solar capture rates **roughly halved in Spain and Germany since 2022**; Pexapark puts standalone solar PPA volumes **down 43% in 2026**, with nearly **one-quarter of Spanish solar output during negative-price hours**. NEMPulse's AEMO-based BESS benchmarks are more direct:

1. In **Q2 2026**, 54 NEM batteries earned **AUD 57.71M** (**-41% QoQ**, **AUD 83/MW/day, -53%** after normalising for fleet growth). **Optimal capture** fell from **57% to 47%**, leaving **AUD 56.66M** uncaptured versus perfect foresight.
2. In **H2 2026 (to 16 December)**, 63 batteries earned **AUD 193.18M** at **AUD 122/MW/day (-3% vs H1)** and **50% optimal capture (down from 55%)**. Re-solving on AEMO's published PREDISPATCH forecasts reached **58%**, against **48% realised** - a measure of what public price information alone is worth.
3. Concentration is extreme: **five of 169 days delivered 11% of all H2 revenue**. A peak month is not an underwriting basis.

Duration is the clearest structural divider: in H2 2026, **4-hour+ systems earned AUD 39,000/MW versus AUD 13,000/MW for 1-hour systems**. In Q2, 3-hour assets led at **AUD 9,124/MW** ahead of 2-hour (**7,947**) and 4-hour+ (**7,781**) - optimal duration tracks the local net-load peak, not a universal rule.

## 4. Worked Example: 100 MW / 400 MWh at Different Spreads

Take an illustrative **100 MW / 400 MWh (4-hour)** LFP BESS with **88% round-trip efficiency**, **350 equivalent full cycles/year** and one cycle per day: **140,000 MWh** delivered, **159,091 MWh** charged, **19,091 MWh** of loss. Assumptions: degradation provision **EUR 10/MWh delivered**, O&M **EUR 10,000/MW-year**, and grid/connection charges of **EUR 30,000/MW-year** (co-located behind an existing interconnection) or **EUR 50,000/MW-year** (standalone). Axpo's indicative French 2029-2038 tolling figures explain that gap: standalone grid fees of about **EUR 50,000/MW-year** can exceed the annualised battery cost of about **EUR 35,000/MW-year**.

| Captured spread (EUR/MWh) | Gross arbitrage (EUR M/yr) | Opex: degradation + O&M + grid (co-located / standalone) | Net energy margin (co-located / standalone, EUR M/yr) |
|---|---|---|---|
| 120 | 16.80 | 5.40 / 7.40 | +11.40 / +9.40 |
| 80 | 11.20 | 5.40 / 7.40 | +5.80 / +3.80 |
| 53 | 7.42 | 5.40 / 7.40 | +2.02 / +0.02 (standalone break-even) |
| 39 | 5.46 | 5.40 / 7.40 | +0.06 / -1.94 (co-located break-even) |
| 30 | 4.20 | 5.40 / 7.40 | -1.20 / -3.20 (loss even at full capture) |

**Break-even captured spread is roughly EUR 39/MWh co-located and EUR 53/MWh standalone**, before debt service and capacity revenue. A **EUR 30/MWh spread decline erases EUR 4.2M/year**, over half the annualised battery hardware cost. A **EUR 40,000/MW-year** capacity payment (EUR 4.0M) cuts the required co-located energy spread to about **EUR 10/MWh**. In China, capacity compensation covers only about **30% of fixed costs**, leaving spread risk as the decisive variable.

## 5. Negative Prices: Cheap Charging Until SOC Gets Trapped

A few hours below zero are a gift: the battery is **paid to charge**. **Consecutive multi-day negative prices are a different risk.** During the northern heating season, renewable output coincides with rigid coal generation; Liaoning recorded **nine consecutive negative-price days** during the 2026 Spring Festival. With no profitable discharge window, **state of charge saturates at 100%, the cycle cannot close**, arbitrage stops, and degradation and auxiliary loads continue. The reverse risk is that negative hours disappear: **Germany and the Nordics saw fewer zero/negative hours in H1 2026** as generators bid more intelligently and voluntarily curtailed, while Italy's GME applies a **EUR 0/MWh floor**. **Counting negative hours is a fragile business model in both directions** - underwrite the distribution of daily spreads and surplus duration instead.

## 6. Engineering the Asset for a Lower-Spread Decade

When every MWh of spread is contested, efficiency and availability convert directly into cash:

1. **Duration matched to the accreditation window.** China's Document 114 discounts reliable capacity by *full-power discharge hours divided by the province's longest net-load peak duration*. Over-building adds capex without capacity revenue; under-building forfeits the contracted floor.
2. **AC-to-AC round-trip efficiency.** At 140,000 MWh/year delivered, **each 1 point of RTE lost means ~1,600 MWh/year of extra charged energy** plus 1% less spread capture. Specify PCC-measured RTE at rated and 30-50% part load, not cell-level figures.
3. **Availability and guaranteed output.** Capacity payments settle against *delivered* MW in declared peak windows. Require **availability guarantees, augmentation plans and throughput-based warranties** aligned with the revenue model.
4. **Four-quadrant PCS and grid-forming.** Pexapark estimates **half to two-thirds of European battery value still comes from ancillary services**. Verify IEC 61850 / DNP3 interfaces and grid-code certification before award.
5. **Interconnection topology.** Co-locating behind an existing renewable connection cuts duplicate grid fees and queue time; Axpo's French tolling quotes show a **EUR 15,000/MW-year** advantage over standalone units.

| Design lever | Effect under spread compression | What to specify |
|---|---|---|
| Duration (2 h vs 4 h) | 4h+ earned AUD 39k/MW vs 13k for 1h in NEM H2 2026, but capex scales linearly | Provincial peak-duration window, capacity discount factor |
| AC-AC RTE | +1 pt ~= 1,600 MWh/yr less charging at 140 GWh/yr | BoL and EOL RTE at PCC, auxiliary load included |
| Availability / augmentation | Converts contracted capacity into settled cash | >=99% availability SLA, augmentation schedule, annual capacity test |
| PCS & ancillary services | Can supply 50-65% of European BESS value | Four-quadrant, grid-forming, LVRT/HVRT, IEC 61850 |
| Interconnection | Grid fees can exceed annualised hardware cost | Shared POI, MLF/basis risk, network charge rules |

C&I buyers face the same shift: nine Chinese provinces had abolished fixed time-of-use prices by 2026, and **25 regions saw peak-valley spreads fall month on month in March 2026**, with Liaoning down **0.1321 RMB/kWh (-40.75%)**. A [C&I battery cabinet](/products/ci-battery-cabinets) sized only to yesterday's fixed tariff needs **modular expandability and an EMS with price-forecast and demand optimisation**.

## 7. The Contract Stack That Survives Cannibalization

**Contracted revenue is the shock absorber; merchant spread is the upside.** In CAISO, Resource Adequacy supplies **over 50% of revenue for most batteries (~80% for contracted assets)** and anchors debt sizing. The **European Commission approved Spain's EUR 9bn / 10-year capacity market in May 2026** (in force 18 September; first auction pending), while **profile swaps** and **tolling** are becoming standard: Axpo's indicative French 2029-2038 fees were **EUR 80,000/MW-year standalone**, **65,000 co-located grid-charging** and **45,000 solar-only charging**.

1. **Fix the contracted floor first** - RA, capacity market, tolling or a creditworthy PPA.
2. **Underwrite merchant spread to a trailing 12-month average**, stress-testing a **30-50% decline** and consecutive negative-price days.
3. **Model nodal basis and marginal loss factors**: CAISO's SP15 premium over NP15 fell from **USD 36/MW to USD 20/MW** in a year; Chinese provincial capacity standards span **165-330 RMB/kW-year**.
4. **Separate energy, capacity and ancillary revenue**, including the opportunity cost of reserving capacity for grid services.
5. **Define measurement and verification** - revenue-meter boundaries, availability exclusions, degradation schedules.
6. **Audit charging-side charges** - system operating fees and network charges can flip a positive gross spread negative.

## 8. Buyer and Developer Checklist Before Signing

1. **Obtain 24 months of hourly (or 5-minute) prices** for the exact nodal/provincial zone plus the competing BESS pipeline, not a national average.
2. **Request capture-rate benchmarks** against perfect foresight and published day-ahead forecasts, split by season.
3. **Stress-test 24, 72 and 168 hours of consecutive negative prices** with an SOC-constrained dispatch model.
4. **Confirm the capacity accreditation formula in writing**, including peak-window definition and availability penalties.
5. **Specify BoL and EOL AC-to-AC RTE**, auxiliary consumption and throughput-based degradation guarantees.
6. **Verify four-quadrant PCS operation and local grid-code reports** (grid-forming, LVRT/HVRT, IEC 61850/DNP3).
7. **Compare standalone versus co-located interconnection** on annual grid fees and queue lead time.
8. **Align warranty, augmentation and O&M with the revenue stack** so no one is paid on nameplate MWh that never cleared.

## Bottom Line

The era of easy spread arbitrage is closing in the world's most advanced storage markets. **More batteries do not merely compete for the spread - they compress it from both sides**, raising charging prices and lowering discharge prices until only well-sited, efficient, well-contracted assets clear their cost of capital. Whether you are bidding a [grid-scale BESS container](/products/energy-storage-system) into an ISO or a [C&I storage cabinet](/products/ci-battery-cabinets) into a provincial spot market, the winning specification is measured delivered MWh at high availability, low loss and with a contracted floor underneath.

**Want to stress-test your project against 2026 spread and capture-rate data?** Send us your hourly price series, tariff rules and target discharge duration - our engineers will build a dispatch and revenue-sensitivity model and propose a bankable configuration. [Contact SolarStoragePro](/contact) to start the review.
""",
}

ZH = {
    "category": "市场与收益分析",
    "title": "2026年储能收益「自我蚕食」：负电价创新高为何不等于赚钱，捕获率如何决定可融资性",
    "description": "2026年欧洲负电价时段屡创新高，澳大利亚储能中位收益却同比下滑61%-68%，美国CAISO价差腰斩。本文拆解储能装机扩张对充放电价差的双向压缩、捕获率测算、100MW/400MWh算例，以及容量托底与设备选型方案。",
    "body": """2023年的储能投资测算几乎都基于同一条逻辑：新能源渗透率上升→午间负电价增多→低价充电、高价放电。到2026年，这条逻辑出现了可量化的断裂：**负电价小时数不断刷新纪录，单位储能收益却在快速缩水**。西班牙2026年二季度录得**596小时负电价**，德国4月6日日内电价跌至**-323.96欧元/兆瓦时**；同期澳大利亚NEM电网级储能中位收益在截至2026年8月的12个月内**同比下降61%-68%**，美国CAISO现货套利收益2月**同比下滑56%**。原因不是波动减弱，而是**储能增速超过了它所要收割的新能源过剩量，共同把赖以生存的价差压平了**——即「收益自我蚕食」（revenue cannibalization）。

本文面向电网侧投资方、EPC总包与工商业项目开发商，用2026年可核验的公开数据讲清价差双向压缩机制、捕获率（capture rate）为何成为融资核心指标、4小时项目的真实净收益，以及设备与合同该如何调整。

## 一、2026年的悖论：波动越剧烈，单位收益越低

- **欧洲**：ACER在RE-Source 2026披露，极低电价时段占比从**2021年1%-2%升至2026年约10%**。Montel EnAppSys统计上半年西班牙零/负电价**842小时（+39%）**、葡萄牙705小时、法国571小时、希腊317小时（约7倍）；法国5月1日日前电价单日从**-498欧元/兆瓦时**反弹至**+104欧元/兆瓦时**。
- **澳大利亚**：截至2026年8月NEM注册电网级储能超**10GW**（2023年的6倍），平均时长由2017年1.3小时升至**2.5小时**。Energy Synapse对20座全周期电站的统计显示，中位收益12个月内由**19.5万降至6.34万澳元/MW·年（昆士兰，-67%）**、南澳17.2万→5.77万（-66%）、新州13.5万→5.21万（-61%）、维州8.34万→2.65万（-68%）。
- **美国**：CAISO基准机队2026年8月达**16.2GW**，现货收益2025年12月创**1.20美元/kW·月**低点，2026年6月仅回升至**2.55美元/kW·月（-17%）**；2025全年约**40美元/kW**，低于2024年51美元、2023年80美元（Modo Energy）。
- **中国**：《中国新型储能发展报告2026》显示上半年全国现货价差均值仅**0.15-0.45元/千瓦时**，蒙西**0.26元、同比-42%**；充电侧系统运行费平均涨幅近翻倍，6-7省超0.1元/千瓦时。

| 市场（2026） | 价格波动信号 | 储能收益信号 | 来源 |
|---|---|---|---|
| 西班牙 | 二季度596小时负电价，日价差近300欧元/兆瓦时 | 前9个月新增储能不足100MW；90亿欧元/10年容量市场获批、首拍未落地 | Montel、Red Electrica |
| 德国 | 约5GW电网储能；日内低点-323.96欧元/兆瓦时 | 2030年15GW/60GWh可替代9GW气电，同步削薄晚间高价 | Frontier Economics |
| 澳大利亚NEM | 超10GW，平均时长2.5小时 | 中位收益同比-61%~-68%；二季度机队收入环比-41% | Energy Synapse、NEMPulse |
| 美国CAISO | 16.2GW；6月负电价66小时（3倍） | 2月收益同比-56%；TB4价差5900→2600美元/MW | Modo Energy |
| 中国 | 上半年现货价差0.15-0.45元/千瓦时 | 系统运行费近翻倍，抬高充电成本 | CNESA 2026报告 |

**对采购方的启示**：价格波动大不再等于项目可融资，测算起点应是「竞争机队建成后还剩下的价差」。

## 二、价差为什么被两端同时压缩

套利毛利 = 放电量 ×（放电电价 − 充电电价 ÷ 往返效率）。**当储能增速快于其收割的新能源过剩量，充电端与放电端会同时向不利方向移动。** CAISO 2026年2月给出了完整实测链条（Modo Energy）：

1. 储能机队**同比扩增42%（11.4→16.1GW）**，光伏装机仅增**6.5%（22.5→23.9GW）**——储能增速是光伏的**6.4倍**。
2. 抢夺同一份午间盈余使午间（HE 10-14）均价**上涨168%（4.79→12.86美元/兆瓦时）**，负电价小时**减少65%（72→25小时）**，充电变贵。
3. 低价天然气与跨区外送把晚间（HE 17-20）均价**压低37%（54.85→34.57美元/兆瓦时）**，放电卖价更低。
4. 四小时峰谷价差（TB4）**收窄55%（5900→2600美元/MW）**，月度收益由**4.28降至1.89美元/kW·月**。

这是**反身性**而非短期回调：每新增100MW/400MWh，午间多100MW充电需求、晚间多400MWh供给。Frontier Economics测算德国2030年15GW电网储能将替代**9GW（25%）气电**，系统受益的同时却拆掉了支付晚间高价的高边际成本机组。**储能的成功方式，恰恰是消灭自己赖以收费的稀缺租金。**

## 三、捕获率：比负电价小时数更值得盯的指标

**捕获率**衡量实际收益占理论最大收益的比例，融资中常用两个口径：相对市场均价（光伏PPA惯例）与相对**完美预见调度收益**（对储能更诚实）。LevelTen数据显示西班牙、德国光伏捕获率自2022年以来**近乎腰斩**；Pexapark称2026年独立光伏PPA签约量**降43%**，西班牙近**1/4光伏出力落在负电价时段**。NEMPulse基于AEMO的储能追踪更直接：

1. **2026年二季度**：54座电池收益**5771万澳元（环比-41%）**，剔除机队扩张后**83澳元/MW·日（-53%）**；最优捕获率由**57%降至47%**，较完美预见少赚**5666万澳元**。
2. **下半年（截至12月16日）**：63座电池收益**1.9318亿澳元**，**122澳元/MW·日（较上半年-3%）**，最优捕获率**50%（上半年55%）**。改用AEMO公开PREDISPATCH预测重算可达**58%**，实际仅**48%**——大致量化了公开价格信息本身的价值。
3. 收益高度集中：**169天中5天贡献下半年11%收入**，用单月高峰外推风险极高。

时长是最清晰的结构分化：下半年**4小时及以上系统收益3.9万澳元/MW，1小时仅1.3万澳元/MW**；二季度3小时（9124澳元/MW）领先2小时（7947）与4小时以上（7781）。**最优时长取决于本地净负荷高峰形态，而非「4小时万能」。**

## 四、算例：100MW/400MWh在不同价差下能落袋多少

以**100MW/400MWh（4小时）**LFP储能为例：**交流侧往返效率88%**、年等效满充放**350次**、日均1循环，年放电**14万MWh**、充电**15.91万MWh**、损耗**1.91万MWh**。假设衰减计提**10欧元/MWh放电量**、运维**1万欧元/MW·年**、并网及网络费**3万欧元/MW·年（共址复用并网点）**或**5万欧元/MW·年（独立并网）**。Axpo法国2029-2038指示性数据可解释差异：独立储能年网络费约**5万欧元/MW**，甚至高于电池本体年化成本约**3.5万欧元/MW**。

| 捕获价差（欧元/MWh） | 毛利（万欧元/年） | 总成本：共址 / 独立（万欧元/年） | 净能量收益：共址 / 独立（万欧元/年） |
|---|---|---|---|
| 120 | 1680 | 540 / 740 | +1140 / +940 |
| 80 | 1120 | 540 / 740 | +580 / +380 |
| 53 | 742 | 540 / 740 | +202 / +2（独立口径盈亏平衡） |
| 39 | 546 | 540 / 740 | +6 / -194（共址口径盈亏平衡） |
| 30 | 420 | 540 / 740 | -120 / -320（满捕获仍亏损） |

**盈亏平衡捕获价差约为共址39欧元/MWh、独立53欧元/MWh**（未计融资与容量收入）。**价差每收窄30欧元/MWh，年利润减少420万欧元**，超过电池硬件年化成本一半；若拿到**4万欧元/MW·年**容量收入（400万欧元/年），共址口径所需能量价差降至约**10欧元/MWh**。国内容量补偿约覆盖固定成本**30%**，剩余价差风险仍是成败关键。

## 五、负电价：短时是充电红包，连续多日则是「SOC陷阱」

几小时负电价确实是礼物：**充电还能拿钱**。但**跨日连续负电价风险截然不同**：北方供暖季新能源大发叠加煤电刚性出力，辽宁2026年春节出现**连续9天负电价**。没有可盈利放电窗口时，**SOC顶到100%、循环无法闭环**，套利归零而衰减与站用电持续。反向风险是负电价消失：**德国与北欧2026年上半年零/负电价反而少于上年**（报价更理性、主动限电增多），意大利GME设**0欧元/兆瓦时下限**，压力表现为零价持续。**靠数负电价小时做商业模式，两个方向都脆弱**，应针对价差分布与过剩持续时长做压力测试。

## 六、低电价差时代的设备与工程选型

当每兆瓦时价差都要靠竞争争取，效率与可用率直接折算成现金：

1. **时长匹配容量核定窗口**：114号文（发改价格〔2026〕114号）按「满功率连续放电时长÷全年最长净负荷高峰持续时长」折算可靠容量。时长不足削减容量收入，盲目加长抬高投资，须以本省核定高峰时长反推。
2. **交流侧往返效率**：按年放电14万MWh测算，**RTE每低1个百分点，每年多购约1600MWh**并少捕获1%价差。应规定并网点实测额定与30%-50%低负载效率，而非电芯级数据。
3. **可用率与出力保证**：容量补偿按申报高峰窗口**实际交付MW**结算，须要求可用率承诺、扩容计划与吞吐量质保，并与收益模型对齐。
4. **四象限PCS与构网能力**：Pexapark估计欧洲储能价值仍有**一半至三分之二来自辅助服务**，授标前须核验IEC 61850/DNP3点表与并网测试报告。
5. **站址与接入拓扑**：复用既有新能源并网点可省重复网络费并缩短排队，Axpo法国指示性报价显示共址较独立有**1.5万欧元/MW·年**优势。

| 设计抓手 | 价差压缩下的作用 | 建议条款 |
|---|---|---|
| 时长（2h vs 4h） | NEM下半年4h+收益3.9万澳元/MW，1h仅1.3万，投资却线性上升 | 本省高峰时长、容量折算系数 |
| 交直流全链路RTE | 每+1个百分点≈年省1600MWh购电（14万MWh/年口径） | BoL与EOL并网点RTE，计入站用电 |
| 可用率与扩容 | 把合同容量变成实际结算现金 | ≥99%可用率SLA、扩容计划、年度容量测试 |
| PCS与辅助服务 | 可贡献欧洲储能50%-65%价值 | 四象限、构网、LVRT/HVRT、IEC 61850 |
| 并网方式 | 网络费可能高于电池年化成本 | 共享并网点、节点价差/线损、费用减免口径 |

工商业侧同理：截至2026年已有**9省取消固定分时电价**，**2026年3月25个地区峰谷价差环比下降**，辽宁单月收窄**0.1321元/千瓦时（-40.75%）**。只按昨天固定峰谷差配置的[工商业电池储能柜](/products/ci-battery-cabinets)，需要**模块化扩容能力与具备电价预测、需量优化的EMS**。

## 七、能穿越价差收缩周期的合同组合

**合同收入是减震器，现货价差是上行弹性。** CAISO的资源充裕度（RA）为多数电池提供**超50%收入（签约资产约80%）**，是银行确定债务规模的依据；欧盟委员会2026年5月批准西班牙**90亿欧元/10年容量市场**（9月18日生效，首拍待出），**剖面互换与tolling协议**成为标配：Axpo法国2029-2038指示性年费为独立**8万欧元/MW**、共址电网充电**6.5万**、仅站内光伏充电**4.5万**。

1. **先锁定合同底仓**：RA、容量市场、tolling或高信用主体PPA。
2. **现货价差按滚动12个月均值建模**，压力测试**价差下降30%-50%**及连续负电价。
3. **单列节点价差与线损**：CAISO SP15相对NP15溢价一年内由**36降至20美元/MW**，国内各省容量补偿**165-330元/kW·年**。
4. **能量、容量、辅助服务分账**，并计入为辅助服务预留容量的机会成本。
5. **写入计量与验证条款**：结算表边界、可用率免责与衰减曲线。
6. **核查充电侧附加费**：系统运行费与过网费可把正毛价差变成负净价差。

## 八、签约前核查清单

1. **索取目标节点/省份24个月逐小时（或5分钟）电价**及竞争机队与排队清单，勿用全国均价替代。
2. **要求捕获率基准**：分别对照完美预见与公开日前预测，并按季节拆分。
3. **做24、72、168小时连续负电价压力测试**，调度模型须带SOC约束与闭环校验。
4. **书面确认容量核定公式**，含净负荷高峰窗口与可用率罚则。
5. **明确BoL/EOL并网点全链路RTE**、站用电与吞吐量衰减保证。
6. **核验PCS四象限能力与并网报告**（构网、LVRT/HVRT、IEC 61850/DNP3）。
7. **对比独立并网与共址复用的全周期成本**，含年网络费与接入周期。
8. **让质保、扩容与运维范围对齐收益结构**，避免按从未出清的名义MWh付费。

## 结语

在储能最成熟的市场，靠价差轻松套利的阶段正在收尾。**新增装机不只是分享价差，而是同时抬高充电价、压低放电价，把价差从两端压薄**，最终只有站址好、损耗低、可用率高且有合同托底的资产能覆盖资金成本。无论您是把[电网级BESS集装箱](/products/energy-storage-system)投运到现货市场，还是为工业园区配置[工商业储能柜](/products/ci-battery-cabinets)，决定竞争力的已不是最低电芯报价，而是「实测可交付电量 × 高可用率 × 低损耗 × 合同底仓」的组合能力。

**想用2026年真实价差与捕获率数据给项目做压力测试？** 欢迎提供逐小时电价序列、现行电价政策与目标放电时长，我们的工程团队将输出调度与收益敏感性模型，并给出可融资的设备配置建议。[联系 SolarStoragePro](/contact) 启动评估。
""",
}
