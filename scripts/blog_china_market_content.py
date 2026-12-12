# -*- coding: utf-8 -*-
"""Content module: China BESS market 2026 — post-Document 136/114 independent storage revenue.
Published 2026-12-12. Consumed by publish_blog_china_market.py.
"""

SLUG = "china-bess-market-guide-2026-independent-storage"
DATE = "2026-12-12"
READ_TIME = 11
TAGS = ["BESS", "China Market", "Independent Storage", "Capacity Payment", "Spot Market", "Market Analysis"]

CATEGORY_EN = "Market Analysis"
CATEGORY_ZH = "市场分析"

TITLE_EN = "China BESS Market 2026: Independent Storage Revenue After Documents 136 and 114"
TITLE_ZH = "中国独立储能收益指南 2026：136号文、114号文与省际收益分化"

DESC_EN = (
    "A data-driven B2B guide to China's battery storage market in 2026: how Document 136 ended mandatory "
    "allocation and Document 114 created capacity payments, the four revenue streams, why IRR swings 15+ points "
    "between provinces, and a 7-point due-diligence checklist for developers and equipment buyers."
)
DESC_ZH = (
    "面向国内项目开发商与设备采购方的 2026 中国储能市场指南：136号文取消强制配储、114号文建立容量电价后，"
    "独立储能的四大收益来源、省际IRR分化超15个百分点的成因、成本与费用挤压下的项目出清，以及七点实操尽调清单。"
)

BODY_EN = """China is no longer just the factory floor of the global battery storage industry — it is the largest storage market on earth, and in 2026 it is running a policy experiment that every grid operator, EPC and integrator should watch. By the end of June 2026 China had **168.3 GW / 448.7 GWh** of new-type energy storage installed, up **59% / 71% year on year**, according to CNESA DataLink. Chinese suppliers accounted for roughly **82% of global storage system shipments** in Q1 2026. But the structural number matters more: **independent storage made up 69.3% of new capacity in H1 2026**, up 13.9 percentage points. Storage in China has stopped being an accessory to a solar farm and become a standalone merchant asset — with a revenue model being rewritten in real time.

## Two Documents That Changed Everything

**Document 136** (2025) removed the administrative requirement that renewable projects install or lease storage as a condition of approval and grid connection, ending nearly eight years of **mandatory storage allocation**. **Document 114** (January 2026) then did something more consequential: it established, for the first time at national level, a **capacity payment mechanism for grid-side independent storage**.

The design is not a simple subsidy per kilowatt. Under the principle of **"equal pay for equal work"** (同工同酬), a station's capacity payment is anchored to the local **coal capacity price** and then converted by its **peak capability** — full-power discharge duration divided by the longest net-load peak window of the year. A two-hour system cannot present itself as a four-hour system. Payment is also administered through **provincial lists**: only admitted projects qualify, and receipts are reduced when availability or call-rate tests are missed.

## Nominal Price Is Not Money Received

By October 2026, **14 provinces** had issued capacity-payment or compensation rules. Headline rates run from **RMB 100/kW-year in Hebei** (later raised to 150) to **RMB 330/kW-year in Gansu**, with a Liaoning draft at 370 and Hubei at 165. Guangdong set **RMB 200/kW-year** — above its local coal benchmark of 165 — but requires an annual **call rate of at least 80%**, deducting 1% of the capacity fee for each percentage point of shortfall.

The trap for buyers is that **nominal is not realised**. Because of duration conversion, capacity supply-demand coefficients and call-rate assessment, a two-hour station typically receives only about **one third of the headline figure**. For a mainstream four-hour plant, industry estimates suggest capacity compensation covers roughly **20% of the revenue needed to break even**.

| Market snapshot (CNESA DataLink) | Figure |
|---|---|
| Cumulative new-type storage, end-June 2026 | 168.3 GW / 448.7 GWh (+59% / +71% y/y) |
| New additions H1 2026 | 21.81 GW / 58.60 GWh (−18% / −16% y/y) |
| Independent storage share of H1 additions | 15.1 GW = 69.3% (+13.9 pct) |
| Average duration of new projects | 2.69 h; 4h+ share +4.8 pct y/y |
| Q1 2026 Chinese share of global system shipments | ~82% |
| 2030 cumulative forecast (CNESA) | 371–451 GW |

## Four Revenue Streams, One Fading

A well-structured independent station now stacks up to four cash flows:

1. **Spot arbitrage.** Charge at low prices, discharge at high prices. Published estimates put the net spread in Hebei South at about **RMB 0.30/kWh**.
2. **Capacity payment.** The new "base salary" from Document 114, conditional on list entry and availability.
3. **Ancillary services.** Frequency regulation and voltage support. In Hebei South this was still in trial settlement in H1 2026; analysts expect **RMB 4–6 million a year** once live.
4. **Capacity leasing.** Selling capacity to legacy renewable projects. This is the fading leg: lease prices collapsed from **RMB 200–300/kW-year to 50–150**, and new renewable projects are no longer required to lease at all.

A worked example from Hebei shows the stack. A **100 MW / 400 MWh** station cycling once a day for 350 days at a RMB 0.25–0.30/kWh net spread produces roughly **RMB 35–42 million** of arbitrage revenue a year, while a compliant 100 MW station is quoted a notional **RMB 10 million** in capacity fees. One published case put **post-tax project IRR at about 7%** over a 20-year life — bankable, but only just.

## Same Plant, 3% or 20% — Location Is the Design Variable

Here is the finding that should reshape how developers underwrite projects: the **same 200 MW / 400 MWh station can differ by more than 15 percentage points in IRR** depending on province. In western Inner Mongolia, discharge subsidies (**RMB 0.28/kWh for ten years**, down from 0.35 in 2025) plus spot spreads can push comprehensive returns above 20%, though full-capacity calls are capped at 1.5 cycles a day. In Jiangsu and Zhejiang, where lease prices fell and spreads compressed, IRRs have slipped below the **6% break-even line**.

Provincial mechanisms fall into three families:

| Mechanism | Representative provinces | How it pays | Main watch-out |
|---|---|---|---|
| **Coal-benchmark** | Gansu (330), Hubei (165), Hebei (100→150) | Fixed RMB/kW-year | List entry + availability penalty; hard ceiling |
| **Energy-incentive** | Inner Mongolia (0.28/kWh × 10 yr), Xinjiang (step-down) | Paid per kWh discharged | Call-rate caps, e.g. 1.5 full cycles/day |
| **Market-composite** | Shandong | Blend of spot, capacity and ancillary | Highest trading-skill requirement |

## The Squeeze Nobody Budgeted For

Three pressures are converging. First, **spreads are narrowing**: Anhui averaged about RMB 0.23/kWh and Guangdong RMB 0.2037/kWh in H1 2026. Second, **new charges** are appearing — in six regions the system-operation fee allocated to storage charging exceeded RMB 0.10/kWh, reaching RMB 0.1632/kWh in Hunan. Third, **costs are rising again**: after months of price cuts, 21 cell and system makers announced increases from July 2026, with Sungrow raising selected products **5–15%** from 20 September.

The result is a market clearing out. In Hunan, 33 stations reportedly lost more than **RMB 21 million in a single month**. A RMB 140 million project in Henan was shelved because returns missed thresholds. In September, an 800 MWh EPC tender in Ruoqiang, Xinjiang was cancelled on bidding day; in August, Hebei placed 85 projects into a disposal list — 69 for delay, 16 for cancellation. Industry commentary suggests many stations earn only **3–4%**, with more than half potentially loss-making. Meanwhile the market is opening up: the southern region removed the "spot or frequency regulation" exclusivity rule in October, and Zhejiang now lets independent storage choose daily between energy and regulation markets.

## What Overseas Buyers Should Take From This

China's experiment is a preview of what happens when storage loses its subsidy crutch. Three lessons travel well. **Duration is becoming a bankability metric**: 4-hour-plus projects took **27.6% of H1 additions** and 100 MW-plus stations 72%. **Grid-forming capability has moved from pilot to commercial specification**, with domestic validation now feeding export projects. And **large cells are the new normal** — 500 Ah+ penetration was forecast to pass **15% in 2026**, with 587/588 Ah the main scaling path. If you are procuring a grid-scale system, specify against these curves, not last year's catalogue.

For buyers who want hardware proven in this environment, our [grid-scale BESS containers](/products/energy-storage-system) and [C&I battery cabinets](/products/ci-battery-cabinets) are built to **IEC 62619, UN38.3, GB/T 36276-2023, CE and IEC 60730**, designed for the availability discipline these markets now demand.

## A Seven-Point Due-Diligence Checklist

1. **Policy family first.** Identify the mechanism — coal-benchmark, energy-incentive or market-composite — before modelling anything.
2. **List eligibility.** Confirm provincial list admission; without it, capacity payment does not exist.
3. **Peak-capability math.** Recalculate the duration-to-net-peak conversion; a two-hour system will not be paid as a four-hour system.
4. **Call-rate penalties.** Model the deduction curve, not the headline RMB/kW-year.
5. **Net spread, not gross.** Subtract system-operation fees and charging losses from the quoted arbitrage spread.
6. **Settlement status.** Check whether ancillary services actually settle in that market, or remain in trial.
7. **Supplier bankability.** Verify cell traceability, degradation warranty, augmentation plan and certification stack.

China will keep growing — CNESA forecasts **371–451 GW by 2030** — but the era of guaranteed returns is over. Projects will be made or lost on location, trading skill and equipment that stays available. To discuss a storage configuration for your market, [talk to our engineering team](/contact)."""

BODY_ZH = """中国已不再只是全球储能产业的工厂，它本身就是世界上最大的储能市场。而真正值得关注的并非规模，而是收益逻辑正在被重写。据 CNESA DataLink 统计，截至 2026 年 6 月底，中国新型储能累计装机达 **168.3 GW / 448.7 GWh**，同比增长 59% / 71%；2026 年上半年新增 21.81 GW / 58.60 GWh，功率规模同比反而下降 18%。更关键的结构变化是：**独立储能占上半年新增装机的 69.3%**，同比提高 13.9 个百分点。储能已从新能源项目的"配套成本项"，转变为可独立计量、独立交易的市场主体。

## 两份文件，重写了游戏规则

**136 号文**（2025 年）取消了新能源项目核准、并网必须配储的行政前置条件，持续近八年的强制配储就此退出。**114 号文**（发改价格〔2026〕114 号，2026 年 1 月）则首次在国家层面建立电网侧独立新型储能容量电价机制。

这套机制并非简单的按千瓦补贴。按**"同工同酬"**原则，容量电价以当地煤电容量电价为基础，再按**顶峰能力折算**——即满功率连续放电时长除以全年最长净负荷高峰持续时长。2 小时系统无法按 4 小时系统拿钱。同时实行**清单制管理**，只有纳入省级清单的项目才有资格；调用率、可用率不达标还要按比例扣减。

## 名义价格不等于到手价格

截至 2026 年 10 月，全国已有 **14 个省份**出台容量电价或补偿细则。名义标准从河北 100 元/kW·年（后上调至 150）到甘肃 330 元/kW·年，辽宁征求意见稿为 370 元、湖北 165 元。广东定为 **200 元/kW·年**，高于当地煤电的 165 元，但要求**全年调用率不低于 80%**，每降低 1 个百分点扣减 1% 容量电费。

真正的坑在折算环节。受净负荷高峰时长折算、容量供需系数与调用率考核影响，**2 小时储能通常只能拿到名义补偿的三分之一左右**；对主流 4 小时电站，业内测算容量补偿大约只覆盖回本所需收益的 20%。

| 市场关键数据（CNESA DataLink） | 数值 |
|---|---|
| 新型储能累计装机（截至 2026 年 6 月底） | 168.3 GW / 448.7 GWh（同比 +59% / +71%） |
| 上半年新增 | 21.81 GW / 58.60 GWh（同比 −18% / −16%） |
| 独立储能占上半年新增 | 15.1 GW，占 69.3%（+13.9 个百分点） |
| 新增项目平均时长 | 2.69 小时；4 小时以上占比 +4.8 个百分点 |
| 2026 年前三季度新增 | 35.30 GW / 102.31 GWh |
| 2030 年累计装机预测 | 371–451 GW |

## 四条收益线，一条正在消失

1. **现货套利**：低价充电、高价放电。河北南网公开测算的度电净价差约 0.3 元/kWh。
2. **容量补偿**：114 号文带来的"底薪"，但以进入清单和可用性达标为前提。
3. **辅助服务**：调频、调压。河北南网上半年仍处试运行结算阶段，业内预计正式结算后年收益可达 400–600 万元。
4. **容量租赁**：向存量新能源项目出租容量。这条腿正在快速萎缩——租赁价格从 200–300 元/kW·年跌至 50–150 元，且新增新能源项目已不再强制租赁。

以河北一座 **100 MW / 400 MWh** 电站为例：每天一循环、年运行 350 天，按 0.25–0.30 元/kWh 净价差测算，年套利收入约 3500–4200 万元；符合可用性要求的 100 MW 电站，名义容量电费约 1000 万元/年。公开案例中，有项目在多重收益叠加下全投资税后收益率约 **7%**——足以进入主流资本的配置池，但安全垫并不厚。

## 同一座电站，收益率可以差 15 个百分点

最值得开发者警觉的结论是：**同一座 200 MW / 400 MWh 独立储能电站，放在不同省份，收益率差异可超过 15 个百分点，接近 20%**。在蒙西，放电量补贴（由 2025 年的 0.35 元/kWh 退至 **0.28 元/kWh**，连续补 10 年）叠加现货价差，运行好的项目综合收益率可超 20%，但日内全容量调用被限制在 1.5 次；而在江浙，容量租赁价格一路下探、价差收窄，不少项目 IRR 已跌破 **6% 盈亏线**。

各省机制大致分三类：

| 机制类型 | 代表省份 | 计价方式 | 主要风险 |
|---|---|---|---|
| 煤电基准型 | 甘肃 330、湖北 165、河北 100→150 | 固定元/kW·年 | 清单制 + 可用率考核，天花板固定 |
| 电量激励型 | 内蒙古 0.28 元/kWh×10 年、新疆退坡 | 按放电量补贴 | 调用次数上限（如 1.5 次/日） |
| 市场化复合型 | 山东 | 现货 + 容量 + 辅助服务组合 | 对交易能力要求最高 |

## 被忽略的三重挤压

一是**价差收窄**：安徽上半年约 0.23 元/kWh，广东约 0.2037 元/kWh。二是**费用上升**：湖南等 6 个地区储能充电需分摊的系统运行费已突破 0.1 元/kWh，湖南最高 0.1632 元/kWh。三是**成本回升**：7 月以来 21 家企业密集调价，阳光电源自 9 月 20 日起对部分产品上调 5%–15%。

市场出清已经开始：湖南 33 座电站单月亏损超 **2100 万元**；河南 1.4 亿元项目因回报率不达标搁浅；9 月新疆若羌 800 MWh 项目 EPC 招标当日作废；8 月河北 85 个项目进入处置清单（69 个拟延期、16 个拟取消）。业内普遍反映，大量电站实际收益率仅 3%–4%，过半项目可能亏损。与此同时市场也在松绑：南方区域 10 月取消了储能"现货、调频二选一"的互斥机制，浙江允许独立储能每日自主选择参与电能量或调频市场。

## 对开发者的七点实操建议

1. **先看机制类型**：煤电基准型、电量激励型还是市场化复合型，决定整个收益模型。
2. **确认清单资格**：没进省级清单，容量补偿为零。
3. **重算顶峰折算**：按满功率放电时长与净负荷高峰时长重新核算，别拿名义值做可研。
4. **建模调用率扣减**：把扣减曲线做进去，而不是按名义元/kW·年计算。
5. **算净价差**：从套利价差中扣除系统运行费与充放电损耗。
6. **核实结算状态**：调频等辅助服务是否真正结算，还是仍在试运行。
7. **锁定设备可融资性**：核验电芯溯源、衰减质保、扩容方案与认证清单（IEC 62619、UN38.3、GB/T 36276-2023、CE、IEC 60730）。

## 设备选型：长时化与构网型成为硬指标

2026 年上半年，4 小时及以上项目占新增装机的 27.6%，10 万千瓦及以上项目占 72%，锂电占比 94.06%；构网型储能已从示范走向商业化应用；500Ah+ 大电芯渗透率预计突破 15%，587/588Ah 是主要扩产方向。正在做设备选型的业主，建议按这些曲线而非去年的样本书来设定规格。需要与工程团队沟通 [电网级 BESS 集装箱](/products/energy-storage-system) 与 [工商业储能柜](/products/ci-battery-cabinets) 的配置方案，欢迎联系我们。

中国储能仍会增长——CNESA 预测 2030 年累计装机达 371–451 GW——但"躺赚"的时代结束了。项目成败取决于区位判断、交易能力与设备在全生命周期内的可用率。若需讨论适合您所在市场的储能配置，请[联系我们的工程团队](/contact)。"""
