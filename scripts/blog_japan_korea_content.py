# -*- coding: utf-8 -*-
"""Content for japan-south-korea-bess-market-guide-2026 (EN + ZH)."""

SLUG = "japan-south-korea-bess-market-guide-2026"
DATE = "2026-12-14"
READ_TIME = 11
TAGS = ["BESS", "Japan", "South Korea", "Market Analysis", "Grid-Scale Storage", "Long Duration"]

EN = {
    "category": "Market Analysis",
    "title": "Japan & South Korea BESS Market Guide 2026: Auctions, Queues and the Grid-Scale Inflection",
    "description": (
        "Japan and South Korea both crossed into gigawatt-scale, 15-20 year contracted battery storage "
        "procurement in 2026. A practical guide to LTDA rounds, Korea's 6-hour central contracts, "
        "the 50/60 Hz constraint and the certification gates that decide who actually gets built."
    ),
    "body": """Japan and South Korea have quietly become the two most bankable grid-scale battery markets in Asia. Both spent 2023-2025 running small pilot procurements. In 2026 both crossed into gigawatt-scale, multi-decade contracted procurement, and both discovered that the binding constraint is no longer the auction. It is the substation.

If you are an EPC, an integrator or a developer sizing projects for either market, the numbers below are where your business case actually lives.

## Two very different roads to the same destination

Japan runs a technology-neutral capacity auction. Korea runs a centralised contract market with an explicit long-duration preference. The procurement designs could hardly be more different, yet the outcome for a battery supplier is the same: 15-20 years of revenue certainty in exchange for hard technical compliance and, increasingly, a domestic supply-chain story.

| Dimension | Japan (LTDA) | South Korea (ESS Central Contract) |
|---|---|---|
| Policy owner / administrator | METI sets policy, OCCTO administers | MCEE plus KPX |
| Contract length | 20 years, fixed revenue | 15 years standard, 25-year option on Jeju |
| Round 1 | ~1.1 GW (FY2023) | 540 MW offered, 563 MW awarded (2025) |
| Round 2 | 1.4 GW (FY2024) | 565 MW awarded (Feb 2026) |
| Round 3 | 1.25 GW across 19 projects (FY2025) | 1,194 MW / 7.16 GWh across 14 projects (Nov 2026) |
| Dominant duration | 4-hour shifting to 6-hour and beyond | 6-hour in practice |
| Allocation rule | Price-competitive, technology-neutral | Scored: price, safety, local content, grid benefit, duration |

## Japan: the auction works, the queue does not

The headline is easy to misread. Three LTDA rounds have now awarded roughly **3.75 GW** of storage, more than the entire installed base Japan had accumulated before 2023. In the third round alone storage took **two-thirds of the 10.9 GW** bid in, and the storage category was **over-allocated to 1,705 MW against an original 800 MW target**. That is a deliberate policy signal, not a rounding error. Delivery on those 20-year contracts starts in fiscal 2027.

The problem is what happens after award. As of late 2026, roughly **1.28 GW** of grid-scale battery is actually connected, while about **211 GW sits under connection study** and **41 GW has reached connection-contract application**. Japan's interconnection rule was first-come-first-served, so speculative applications that will never build have been clogging the queue for years. The regulator is tightening the process, but the effect on your schedule risk is severe: **winning an auction no longer implies you can energise on time.**

Two practical consequences for a supplier:

1. **Substation capacity, not auction volume, is the real market size.** Tokyo is the extreme case: 80-90 GW of load, almost no available interconnection capacity, the strictest permitting in the country and the highest revenue per MW. A project that wins there is worth several elsewhere.
2. **Award-to-COD discipline is now a financing issue.** Lenders diligence your queue position and your utility's study timeline as hard as your cell supply contract.

## Japan's 50/60 Hz split is an engineering constraint, not trivia

Japan's grid is split into **50 Hz east and 60 Hz west**, joined by only about **1.2 GW** of back-to-back converter capacity, against a national peak load near **160 GW**. The two halves are functionally separate islands. Ten utility areas operate on top of that, each clearing its own frequency-regulation price on a shared platform.

This changes the specification, not just the marketing:

- **PCS and transformer ratings must be fixed at the point of order.** A 50 Hz unit cannot be redeployed west, and vice versa. Standardising on one frequency across a multi-site portfolio is a procurement mistake you cannot reverse.
- **Frequency-response revenue is area-specific and it is compressing.** Frequency control has historically supplied around **70% of Japanese storage revenue**, cleared through the EPRX platform since 2024. Regulators cut the transitional FCAS price to **15 JPY/kW** effective March 2026, and FY2026 balancing revenue is expected to fall materially. Long-horizon owners now underwrite roughly **7.21 JPY per 30 minutes**, a number that only works on a ten-year view.
- **Grid-forming capability is becoming the differentiator.** With ten weakly connected areas and falling inertia, inverters that can deliver synthetic inertia and fast frequency response are being priced above plain grid-following units.

For a 20-year asset earning most of its early revenue from frequency response, this is the single most important decision in the business plan.

## Japan's real barrier is certification

Price is not the gate. Certification is. Three layers stack:

- **PSE** is mandatory, with expanded lithium-battery rules from April 2026. There is no self-declaration route for overseas manufacturers; a Japanese importer or designated agent must file.
- **JET** is the conventional equipment certification most utility interconnection studies expect.
- **JC-STAR** is Japan's own cybersecurity labelling scheme, required for storage equipment from FY2025. As of mid-2026, major Chinese PCS and EMS vendors were **not** on the certified list.

That last point is decisive. A technically excellent, cheap system without a JC-STAR label and a domestic filing path simply cannot enter the LTDA flow. Budget nine to twelve months and a Japanese partner for the certification track before you budget the cells. On the DC and thermal side of the build, our [C&I battery cabinets](/products/ci-battery-cabinets) ship with the IEC 62619 and UN38.3 documentation that most of a Japanese dossier is built on.

## South Korea: pilots became specification documents

Korea moved faster and more mechanically. Three central contract rounds:

- **Round 1 (2025):** 540 MW offered, 563 MW awarded. Samsung SDI took 76%, LG Energy Solution 24%, SK On nothing.
- **Round 2 (Feb 2026):** 565 MW awarded. SK On jumped to 284 MW (50.3%), Samsung SDI 202 MW, LG ES 79 MW.
- **Round 3 (Nov 2026):** 1,194 MW and **7.16 GWh** across 14 projects, **every one of them 6-hour**. That single round exceeded the previous two combined at 1,128 MW. Samsung SDI took 751 MW (62.9%), SK On 443 MW (37.1%). LG ES did not bid at all.

Cumulatively: **Samsung SDI 1,380 MW (60%), SK On 727 MW (31%), LG ES 215 MW (9%)**.

The LG Energy Solution exit is the most instructive data point in the whole market. Average winning prices fell from roughly **KRW 30/kWh in round 1 to KRW 20/kWh in round 2**, below what the same suppliers charge for utility-scale systems in the United States. LG chose margin discipline over market share. If your cost model assumes Korean tender prices converge on Chinese domestic pricing, it does not.

## Korea's tender rules are effectively a datasheet

The 2026 round is no longer a price auction with technical pass or fail. It is a scored procurement where the specification is published and the technical minimums are unusually explicit:

| Requirement | 2026 value |
|---|---|
| Project size band | 10 MW / 60 MWh to 100 MW / 600 MWh |
| Duration | 6-hour, so 50% more capacity than a 4-hour block at equal MW |
| Cycle commitment | At least 383 charge-discharge cycles per year for 15 years |
| Efficiency floor | 65% round-trip efficiency maintained for 15 years |
| Grid support | Grid-forming or frequency-response function required |
| Completion deadline | February 2029 |
| Contract term | 15 years, or 25 years on Jeju for 25-year-life, twice-daily equipment |

Two details matter more than they look. First, **65% efficiency sustained for 15 years** is a degradation clause written as an efficiency number. It forces you to model auxiliary load and thermal management across the whole life, not just at beginning of life. Second, the **Jeju 25-year option** exists because Jeju's wind share is high enough that it needs to charge overnight. Long-duration, high-cycle assets are being pulled forward deliberately.

Korea's target under the 11th Basic Plan for Electricity Supply and Demand (2024-2038) is **23 GW of long-duration storage by 2038**, split 22.5 GW mainland and 0.5 GW Jeju. That is roughly 138 GWh against a programme worth KRW 20-30 trillion. For a grid-scale container supplier this is the largest contracted pipeline in Asia outside China. Our [grid-scale BESS containers](/products/energy-storage-system) are specified for exactly this 6-hour, 383-cycle, grid-forming profile.

## Where the two markets converge

Despite opposite mechanisms, four requirements now apply in both:

1. **Long duration is the default.** Korea mandates 6-hour in practice; Japan's third round explicitly admitted 6-hour-plus storage. A 2-hour product is now a niche product in Asia.
2. **Lifecycle economics beat capex.** Both score safety, degradation and O&M over headline price. Cheapest-first-bid is over.
3. **Local content is a scoring line, not a wall.** Korea scores supply-chain contribution; Japan scores component-replacement speed and supply-chain-disruption risk. Neither bans imports outright, but both make them expensive to ignore.
4. **Grid-forming is a requirement, not an upgrade.** Weak grids plus high inverter penetration have moved it from tender bonus to baseline.

## A specification checklist for either market

1. Lock frequency and grid code at purchase order, not at commissioning. Japan's 50/60 Hz split is hard.
2. Model 15-20 years of auxiliary load rather than nameplate efficiency. Korea's 65% floor will catch you out.
3. Design for 6-hour at your chosen MW and confirm the C-rate still holds at end of life.
4. Verify grid-forming certification against the specific national code, not a vendor datasheet claim.
5. Start the certification dossier before the commercial bid. PSE, JET and JC-STAR in Japan form a nine to twelve month critical path.
6. Diligence the substation, not the auction. Japan's 211 GW queue is where schedules die.
7. Underwrite frequency-response revenue at the low end. Japan's FCAS price compression is a trend, not a dip.
8. Confirm fire safety and transport documentation to IEC 62619, UN38.3 and the local building and fire code before shipping.

## The takeaway

Japan and Korea are no longer emerging storage markets. They are contracted, specification-driven, compliance-gated markets with gigawatt pipelines and 15-20 year revenue visibility. That combination gives the best risk-adjusted return in Asia and the most expensive market entry in Asia. The suppliers who win here in 2027 to 2029 will not be the cheapest. They will be the ones who treated certification, grid-forming and lifecycle efficiency as product requirements rather than paperwork.

If you are qualifying a supplier or sizing a first project in either market, [talk to our engineering team](/contact). We can review your specification against the LTDA and Korean central-contract requirements and confirm the documentation package before you commit.""",
}

ZH = {
    "category": "市场分析",
    "title": "日韩储能市场 2026 指南：LTDA 拍卖、并网排队与吉瓦级拐点",
    "description": (
        "2026 年，日本和韩国同时进入吉瓦级、15-20 年长约集中采购阶段。本文拆解日本 LTDA 三轮拍卖数据、"
        "韩国 6 小时长时中央合同的技术下限、50/60Hz 电网分裂带来的选型约束，以及决定项目能否真正落地的认证门槛。"
    ),
    "body": """日本和韩国在 2023 至 2025 年都还停留在小规模试点招标阶段。2026 年，两国同时迈入吉瓦级、15-20 年长约的集中采购，也同时发现：真正的瓶颈已经不是拍卖，而是变电站。

对打算进入这两个市场的 EPC、集成商和开发商来说，下面这些数字才是商业模型的落脚点。

## 两条完全不同的路，同一个终点

日本走的是技术中立的容量拍卖。韩国走的是明确偏好长时储能的集中合同市场。采购机制几乎相反，但对电池供应商的结果是一致的：用 15-20 年的收益确定性，换取硬性技术合规和越来越重要的本土供应链叙事。

| 维度 | 日本（LTDA） | 韩国（ESS 中央合同市场） |
|---|---|---|
| 政策主体 / 执行机构 | 经产省定政策，OCCTO 执行 | 气候能源环境部 + 电力交易所 |
| 合同期限 | 20 年固定收益 | 标准 15 年，济州可选 25 年 |
| 第一轮 | 约 1.1GW（FY2023） | 挂 540MW，授 563MW（2025） |
| 第二轮 | 1.4GW（FY2024） | 授 565MW（2026 年 2 月） |
| 第三轮 | 1.25GW / 19 个项目（FY2025） | 1,194MW / 7.16GWh / 14 个项目（2026 年 11 月） |
| 主流时长 | 4 小时向 6 小时以上迁移 | 事实上要求 6 小时 |
| 分配规则 | 价格竞争、技术中立 | 打分制：价格、安全、本土含量、电网效益、时长 |

## 日本：拍卖在用，并网在堵

标题数字很容易被误读。三轮 LTDA 已累计授出约 **3.75GW** 储能，超过日本 2023 年以前全部历史装机。仅第三轮，储能就占了 10.9GW 投标容量的**三分之二**，储能类别实际**超额分配至 1,705MW**，而原目标只有 800MW。这是明确的政策信号，不是统计误差。这 20 年长约从 FY2027 开始交付。

问题出在中标之后。截至 2026 年底，真正并网的电网级电池约 **1.28GW**，而约 **211GW 还在并网研究中**、**41GW 才走到并网合同申请**。日本原来的并网规则是「先到先得」，大量永远不会开工的投机申请把队列堵了多年。监管正在收紧流程，但对你项目进度的影响是实打实的：**中标不等于能按时并网。**

两个直接后果：

1. **真正的市场规模是变电站容量，不是拍卖容量。** 东京是最极端的例子：负荷 80-90GW、可用并网容量几乎为零、审批全国最严，但单体收益最高。在东京中一个标，价值抵得上别处好几个。
2. **中标到 COD 的执行力已经是融资问题。** 现在贷款方会把你的队列位置和电网公司的研究排期，看得和电芯供应合同一样重。

## 日本的 50/60Hz 分裂是工程约束，不是冷知识

日本电网东部 **50Hz**、西部 **60Hz**，中间只靠约 **1.2GW** 的背靠背换流站连接，而全国高峰负荷接近 **160GW**。两侧实际上是两个孤岛，再叠加十个各自出清的电力区域，共用同一个交易平台但分别定价。

这直接改变规格书：

- **PCS 和变压器频率必须在订单阶段锁定。** 50Hz 机组没法调到西日本用，反之亦然。多站点组合统一频率，是事后无法挽回的采购错误。
- **调频收益按区域定价，而且正在压缩。** 调频历史上贡献日本储能约 **70%** 的收入，2024 年起通过 EPRX 平台统一交易。监管把过渡期 FCAS 价格下调至 **15 日元/kW**（2026 年 3 月生效），FY2026 调频收益预计明显下降。长周期业主现在按每 30 分钟约 **7.21 日元**来做测算，这个数字只有在十年视角下才算得过来。
- **构网能力正在成为分水岭。** 十个弱连接区域加上惯量持续下降，能提供虚拟惯量和快速频率响应的逆变器，报价已经明显高于普通跟网机型。

对一个 20 年资产、早期收入主要来自调频的项目，这是商业计划里最重要的一个选型决策。

## 日本真正的门槛是认证

价格不是门槛，认证才是。三层叠加：

- **PSE** 强制，2026 年 4 月起锂电池新规全面实施。海外制造商不能自行备案，必须由日本本地进口商或指定代理完成。
- **JET** 是常规设备认证，多数并网研究都会要求。
- **JC-STAR** 是日本自有的网络安全标识制度，2025 财年起储能设备需要。截至 2026 年 7 月，中国头部 PCS 和 EMS 厂商均未进入获标名单。

最后这条是决定性的。技术再好、价格再低的系统，没有 JC-STAR 标识和本地备案路径，就进不了 LTDA 的流程。在算电芯成本之前，先给认证路径留 9-12 个月和一家日本合作方。直流侧和热管理部分，我们的[工商业储能柜](/products/ci-battery-cabinets)自带 IEC 62619 与 UN38.3 文件包，是日本申报材料的主要基础。

## 韩国：试点变成了规格书

韩国走得更快、更机械。三轮中央合同：

- **第一轮（2025）**：挂 540MW，授 563MW。三星 SDI 拿 76%，LG 新能源 24%，SK On 颗粒无收。
- **第二轮（2026 年 2 月）**：授 565MW。SK On 跃升至 284MW（50.3%），三星 SDI 202MW，LG 新能源 79MW。
- **第三轮（2026 年 11 月）**：14 个项目、**1,194MW / 7.16GWh**，**全部为 6 小时长时**。单轮规模超过前两轮合计的 1,128MW。三星 SDI 751MW（62.9%），SK On 443MW（37.1%）。LG 新能源完全缺席。

三轮累计：**三星 SDI 1,380MW（60%）、SK On 727MW（31%）、LG 新能源 215MW（9%）**。

LG 的退出是整份数据里最值得读的一条。中标均价从第一轮约 **30 韩元/kWh** 降到第二轮约 **20 韩元/kWh**，已经低于同一批供应商在美国卖电网级系统的价格。LG 选择守住利润而不是守住份额。如果你的成本模型假设韩国招标价会向中国国内价格收敛，它不会。

## 韩国的招标规则实质上就是一份产品规格书

2026 这一轮已经不是「价格竞标 + 技术合格/不合格」，而是公开打分、技术下限写得异常具体的采购：

| 要求 | 2026 年取值 |
|---|---|
| 单体项目规模 | 10MW/60MWh 至 100MW/600MWh |
| 时长 | 6 小时，同功率下容量比 4 小时方案大 50% |
| 循环承诺 | 15 年内每年 ≥383 次充放 |
| 系统效率下限 | 15 年内保持 ≥65% 往返效率 |
| 电网支撑功能 | 必须具备构网或频率响应功能 |
| 建成期限 | 2029 年 2 月 |
| 合同期 | 15 年；济州可选 25 年（适配 25 年寿命、每日 2 充放设备）|

两个细节比看起来更重要。第一，「15 年 ≥65% 效率」这条，是把衰减条款写成了效率数字——它逼你把辅助功耗和热管理按全生命周期建模，而不是只看初始值。第二，济州 25 年长约的存在，是因为济州风电占比高、夜间也要充电，长时高循环资产被有意提前锁定。

韩国《第 11 次电力供需基本计划（2024-2038）》目标是 2038 年长时储能 **23GW**（本土 22.5GW + 济州 0.5GW），约 138GWh，项目盘子 20-30 万亿韩元。对电网级集装箱供应商来说，这是中国以外亚洲最大的确定性管道。我们的[电网级 BESS 集装箱](/products/energy-storage-system)就是按 6 小时、383 次循环、构网这个画像来配置的。

## 两个市场的共同点

机制相反，但这四条要求已经同时成立：

1. **长时是默认项。** 韩国事实上要求 6 小时，日本第三轮明确纳入 6 小时以上。2 小时产品在亚洲已经变成细分产品。
2. **全生命周期经济学压过初始投资。** 两边都在给安全性、衰减和运维打分，「最低价中标」已经结束。
3. **本土含量是加分项，不是墙。** 韩国给供应链贡献打分；日本看「备件供应速度」和「供应链中断风险」。两边都没有明令禁止进口，但都让纯粹进口变得很贵。
4. **构网是要求，不是选配。** 弱电网加上高逆变器渗透，已经把它从招标加分项变成了基线。

## 选型清单

1. 频率和电网代码在采购订单阶段锁定，不要留到调试。日本 50/60Hz 是硬分裂。
2. 按 15-20 年建模辅助功耗，不要只看铭牌效率。韩国 65% 的下限会把你筛出来。
3. 按目标 MW 设计 6 小时，并确认寿命末期的充放倍率仍然成立。
4. 核实构网认证对应哪一国具体标准，不要只信厂商数据表的宣称。
5. 认证材料要在商务投标之前启动。日本 PSE、JET、JC-STAR 是 9-12 个月的关键路径。
6. 尽调变电站，不要只尽调拍卖。日本 211GW 的队列才是进度死掉的地方。
7. 调频收益按低端测算。日本 FCAS 价格压缩是趋势，不是波动。
8. 出货前确认 IEC 62619、UN38.3 以及当地建筑与消防规范的文件包。

## 结论

日本和韩国已经不是「新兴」储能市场。它们是有吉瓦级管道、15-20 年收益可见度，但被认证和规格严格把关的**合同化市场**：亚洲风险调整后收益最好，同时进入成本也最高。2027-2029 年在这里胜出的供应商不是最便宜的，而是把认证、构网和全周期效率当作产品要求而不是纸面工作的那些。

如果你正在为这两个市场做供应商筛选或首个项目选型，[联系我们的工程团队](/contact)。我们可以按 LTDA 和韩国中央合同的要求帮你过一遍规格书，并在承诺之前确认文件包是否齐备。""",
}
