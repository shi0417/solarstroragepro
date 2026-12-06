# -*- coding: utf-8 -*-
"""Content module: BESS grid interconnection queue guide (2026-12-06)."""

SLUG = "battery-storage-interconnection-queue-guide-2026"
DATE = "2026-12-06"
READ_TIME = 11
TAGS = ["BESS", "Interconnection", "Grid Connection", "FERC Order 2023", "Project Development", "Energy Storage"]

EN = {
    "category": "Project Development",
    "title": "Battery Storage Interconnection Queues: A 2026 Guide to Cutting Grid-Connection Wait Times",
    "description": "US queues hold 749 GW of storage and the median new plant waits more than five years for a connection. A practical 2026 guide to interconnection mechanics, cost exposure, FERC reform and proven strategies to compress BESS grid-connection timelines.",
    "body": """A 100 MW battery plant can be financed, permitted and built in 18 months — and still sit idle for three more years waiting for someone to switch it on. In 2026, **grid interconnection** is no longer a back-office task. It is the single largest schedule risk, and increasingly the variable that decides whether a project is bankable at all.

## Why the Queue Became the Critical Path

Hardware lead times have collapsed while connection times have exploded. A 4-hour containerised system can ship in months, but the transmission study, the **interconnection agreement** and the utility's construction of network upgrades follow a completely different clock. Developers now talk about "path to power" projects — assets designed primarily to get a site energised sooner — rather than optimising only the battery's revenue stack.

The root cause is structural. Most queues were designed for a handful of large thermal generators, not thousands of distributed, bidirectional resources. Batteries break the old assumptions: they charge and discharge, and a 200 MW/800 MWh plant is not electrically equivalent to a 200 MW gas turbine. Applying generator rules inflated both timelines and upgrade cost estimates for years.

## What the 2026 Queue Data Actually Shows

Lawrence Berkeley National Laboratory's *Queued Up: 2026 Edition* (data through end-2025) is the most cited count of what is actually waiting on the US transmission grid:

| Metric | End-2025 value | Year-on-year change |
|---|---|---|
| Active projects | ~8,200 | — |
| Total active capacity | 2,061 GW (1,312 GW generation + 749 GW storage) | down 10% from 2,290 GW |
| Storage in queue | 749 GW (~99% batteries) | down 16% |
| Solar / wind / gas in queue | 773 / 220 / 253 GW | -19% / -19% / +86% |
| Capacity reaching operation in 2025 | 53 GW (~2% of prior-year queue) | — |
| Median request-to-COD, 2025 cohort | 61 months | 36 months in 2015, 22 in 2008 |
| 2000-2020 requests reaching COD by end-2025 | 13% (75% withdrawn, 10% still active) | — |

Two details matter more than the headline. First, the queue **shrank** only because roughly 750 GW was withdrawn against about 600 GW of new requests — attrition, not throughput. Second, about **540 GW** already holds a draft or signed interconnection agreement (161 GW of it storage) but is not operating. A signed agreement is not a guarantee: about 41% of capacity that signed in 2000-2022 had been withdrawn by end-2025.

Size is the strongest predictor of delay. Median request-to-operation was 20 months below 5 MW, 34 months for 5-20 MW, 54 months for 100-200 MW and 59 months at 200 MW and above. The step change at 20 MW reflects the FERC dividing line between small and large generator procedures. Regionally, the West (non-ISO) held 567 GW, ERCOT 408 GW, MISO 382 GW, CAISO 191 GW, SPP 171 GW, PJM 144 GW, NYISO 29 GW and ISO-NE 15 GW.

## How the Study Process Works — and Where Projects Die

Under **FERC Order 2023**, most transmission operators have moved to cluster studies with **first-ready, first-served** ranking, higher deposits and stricter commercial-readiness milestones. The practical sequence is:

1. **Queue entry and readiness screening.** Deposit and site-control evidence are checked first; a deficiency here costs months because correction windows are short.
2. **Cluster study / System Impact Study.** Your project is studied together with peers at the same location. A single weak member can push the whole cluster into a restudy.
3. **Facilities Study and cost allocation.** Network upgrades are identified and the interconnection customer's share is quantified. This is where the business case is most often rewritten.
4. **Interconnection agreement.** The commercial and technical terms are locked, including milestones, security and curtailment obligations.
5. **Upgrade construction and energisation.** Often outside the operator's queue control — procurement, permitting and third-party build work dominate this leg (31 months median in 2025, up from 21 in 2008).

Withdrawals concentrate in the system-impact and cluster-study phases. For a BESS, the technical pitfalls are specific: an unrealistic charging profile, missing **PSAT/ASAT dynamic models**, no grid-forming or ride-through documentation, and a state-of-charge assumptions that cannot support the promised discharge duration. The IEEE 1547-2018 and local grid-code compliance pack should be procurement-ready before the request is filed, not assembled during the study.

## The Cost Question: Who Pays for Network Upgrades

Interconnection cost is highly location-dependent and can swing a project's IRR more than the battery price. At the 2026 US Solar & Storage Finance conference, Rev Renewables compared a 250 MW/4-hour BESS across markets:

- **CAISO:** about US$750,000 to enter Cluster 16 (window 1-15 October 2026). On a US$20 million total interconnection bill split evenly between network upgrades and customer facilities, California reimburses the ~US$10 million network-upgrade share once the project is built — funded through the state's ratepayer mechanism.
- **MISO:** a similar project can cost upwards of **US$1.5 million** just to enter, and a project can lose around US$1 million if it fails phase-one studies; network-upgrade reimbursement is largely unavailable.
- **PJM:** no equivalent reimbursement of network-upgrade costs.
- **ERCOT:** costs are largely socialised and mostly recovered, but there is no capacity market — so the revenue stack must stand on energy and ancillary services alone.

CAISO has also changed how it studies capacity: rather than studying every request, it sizes the study to available headroom at each location plus up to 150%. That rewards projects with credible commercial readiness and realistic interconnection points, and punishes speculative "paper" queues.

For buyers, the implication is blunt: **compare delivered, interconnectable cost ($/kW-year of firm capacity), not just $/kWh of cells.** A cheap container behind a 60-month upgrade path is more expensive than a premium system with a firm connection date.

## Five Strategies That Actually Compress the Timeline

1. **Reuse an existing interconnection.** Retired coal and nuclear sites already own the substation and high-voltage tie lines. Bear Peak Power's proposed 200 MW/4-hour system at the former Cayuga coal plant in New York reuses that connection on a 5.7-acre site; a 3 MW/6 MWh lithium system has run at the Mt. Tom site in Massachusetts since 2018. Budget for ash remediation, switchyard refurbishment and NRC/state timelines where relevant.
2. **Right-size the request.** In data-centre markets, converting an all-or-nothing 100 MW load request into, for example, 75 MW firm load plus 25 MW of dispatchable storage that can curtail during emergencies can be the difference between an immediate agreement and another multi-year study cycle.
3. **Target a fast track where it fits.** MISO and SPP run expedited resource-addition studies (29 GW and 15 GW in the tracks), PJM has a reliability resource initiative (~8 GW), with timelines advertised as short as three months. Gas dominates these tracks today, but storage that directly solves a reliability need can qualify — check the eligibility criteria before paying a full cluster deposit.
4. **Co-locate behind the meter.** The US distribution queue tells a different story: across 2.7 million applications to 188 utilities, storage and hybrid systems under 1 MW reached permission-to-operation in a median of 4-5 months, versus 26 months for 1-5 MW storage. Where the load is on-site, **behind-the-meter storage** can deliver value years before a transmission connection.
5. **Industrialise the study package.** Some developers now generate PSAT models and load-flow cases in-house with AI-assisted workflows, cutting a reported US$50,000-per-model consultant cost. Human review stays mandatory, but a complete submission on day one avoids the deficiency loop that kills queues.

## Data Centres and the "Path to Power" Shortcut

Three-to-seven-year interconnection delays in PJM, MISO and parts of ERCOT are colliding with 12-24-month data-centre build cycles. The result is **bridge storage**: Aligned Data Centers contracted a 31 MW/62 MWh BESS for a Pacific Northwest facility specifically to shorten the wait for full grid capacity. Once energised, the same asset earns its keep through peak shaving and demand-charge reduction — clipping a GPU cluster's sharp draw so the utility never sees the full nameplate request.

That dual-use logic is where a well-specified C&I platform pays for itself. Our [C&I battery cabinets](/products/ci-battery-cabinets) are engineered for this duty — modular 100-500 kWh blocks, liquid cooling and grid-code-ready PCS — while [utility-scale energy storage systems](/products/energy-storage-system) cover 1 MW to 5 MW BESS for firm capacity and grid services.

## A Pre-Commitment Checklist for BESS Buyers

1. Ask the developer for the **queue position, study cluster and milestone date**, not just a site address.
2. Obtain the operator's **study report and cost-allocation letter** — verify who pays the network upgrades and whether any reimbursement applies.
3. Require **UL 9540 / UL 9540A** and the applicable grid-code test evidence to be available before the interconnection request is filed.
4. Confirm the **substation headroom and deliverability** in writing; a system-level capacity figure is not local deliverability.
5. Model the **agreement-to-COD leg** (31 months median) separately from the queue: procurement, offtake, permits and third-party transmission work sit outside the operator's control.
6. Insist the supplier's **delivery schedule is contractually linked to the energisation window** — a battery arriving 12 months early or late both destroy value.
7. In the US, verify **domestic-content and FEOC** exposure at the time of order; in Europe and Australia, confirm the local connection agreement and grid-code variant (EN 50549, AS/NZS 4777.2).

## Plan the Connection Before You Buy the Battery

The cheapest battery in the world has no value until it is connected. Queue position, cost allocation and energisation date now deserve the same diligence as cell chemistry and warranty terms. If you are evaluating a BESS for a constrained node, talk to our engineering team with your single-line diagram and target COD — we will help you size the system around the connection you can actually secure. [Contact SolarStoragePro](/contact) to start the conversation.""",
}

ZH = {
    "category": "项目开发",
    "title": "储能并网排队指南 2026：如何缩短电网接入等待时间",
    "description": "美国互联队列已积压 749GW 储能，新建项目从申请到投运中位超过 5 年。本文用 2026 年权威数据拆解并网排队机制、费用分摊与 FERC 改革，并给出 EPC 与业主可执行的缩短接入周期方案，兼顾中国涉网试验与送出工程瓶颈。",
    "body": """一座 100MW 储能电站，融资、手续、土建和设备安装可以在 18 个月内完成，但可能还要再等三年才能合闸送电。进入 2026 年，**电网接入**已经不再是储能开发的后台流程，而是决定项目能否融资、能否按期投产的第一风险因素。

## 为什么并网排队成了关键路径

过去两年设备交付周期大幅缩短，接入周期却持续拉长。一套 4 小时集装箱储能几个月就能发货，但接入研究、并网协议和电网侧升级工程的时钟完全不同步。行业里因此出现了「抢电通路（path to power）」项目——先解决通电，再优化收益。

根源在于机制。多数电网的互联队列原本是为少数大型火电机组设计的，如今却要接纳成千上万个分布式、双向潮流的资源。储能还打破了传统假设：既能充电也能放电，出力取决于荷电状态，200MW/800MWh 与 200MW 燃气机组在电网上并不等价。沿用火电规则做研究，既拉长了周期，也虚增了升级费用。

## 2026 年队列数据说明了什么

劳伦斯伯克利国家实验室《Queued Up: 2026 Edition》（数据截至 2025 年底）是美国电网等待接入项目最权威的统计：

| 指标 | 2025 年底数值 | 同比变化 |
|---|---|---|
| 活跃项目 | 约 8,200 个 | — |
| 活跃总容量 | 2,061GW（发电 1,312GW + 储能 749GW） | 较上年 2,290GW 下降 10% |
| 队列储能 | 749GW（约 99% 为电池） | 下降 16% |
| 光伏 / 风电 / 燃气 | 773 / 220 / 253GW | -19% / -19% / +86% |
| 2025 年实际投运 | 53GW（约为上年队列的 2%） | — |
| 2025 年投运项目申请至商运中位 | 61 个月 | 2015 年 36 个月，2008 年 22 个月 |
| 2000-2020 年申请至 2025 年底投运比例 | 13%（75% 撤回，10% 仍活跃） | — |

比总量更值得关注的有两点。第一，队列变短不是因为项目建成，而是约 750GW 撤回抵消了约 600GW 新申请，是「失血」而非「通量」。第二，约 **540GW** 已拿到草案或正式并网协议（其中储能 161GW）却仍未投运。签了协议也不等于落地：2000-2022 年签协议的项目到 2025 年底已有约 41% 撤回。

规模是最强的延误预测因子：5MW 以下项目申请到投运中位 20 个月，5-20MW 为 34 个月，100-200MW 为 54 个月，200MW 以上 59 个月。20MW 的跳变正是 FERC 小型/大型发电机流程的分界线。区域分布上，西部非 ISO 567GW、ERCOT 408GW、MISO 382GW、CAISO 191GW、SPP 171GW、PJM 144GW。

## 研究流程怎么走，项目在哪里死掉

在 **FERC Order 2023** 框架下，大多数电网运营商已转向集群研究（cluster study）和「准备就绪者优先（first-ready, first-served）」，保证金更高、商业就绪门槛更严。实际流程是：

1. **入队与就绪筛查**：先核保证金和场址控制权。这一环节出问题最亏，因为补正窗口很短。
2. **集群研究 / 系统影响研究**：与同一节点的项目一起研究，一个不合格成员就可能让整个集群重做。
3. **设施研究与费用分摊**：确定接入工程，量化接入用户承担份额——商业模型往往在这一步被重写。
4. **签署并网协议**：锁定里程碑、担保和限发义务等商务技术条款。
5. **升级施工与投运**：这部分多不在运营商队列掌控内。2025 年中位 31 个月（2008 年为 21 个月），主要被采购、许可和第三方工程占用。

撤回集中在系统影响研究和集群研究阶段。储能的技术坑很具体：充电曲线不现实、缺少 **PSAT/ASAT 动态模型**、没有构网和低电压穿越说明、荷电状态假设撑不住承诺的放电时长。IEEE 1547-2018 及当地电网规范测试材料应在递交申请前就备齐，而不是研究中现补。

## 费用问题：谁为接入升级买单

接入成本高度依赖节点位置，对 IRR 的影响常大于电芯价格。2026 年美国太阳能与储能金融会议上，Rev Renewables 对比了 250MW/4 小时储能在不同市场的差异：

- **CAISO**：进入 Cluster 16（2026 年 10 月 1-15 日窗口）约需 75 万美元。在总计 2,000 万美元接入成本中，网络升级部分（约 1,000 万美元）建成后由加州机制报销。
- **MISO**：同类项目入队费用可能超过 **150 万美元**，一期研究失败可能损失约 100 万美元，网络升级费用基本不报销。
- **PJM**：没有对应的网络升级报销机制。
- **ERCOT**：成本基本社会化、大多可收回，但没有容量市场，收益只能靠电能量和辅助服务。

CAISO 还改变了研究容量：不再研究每一个申请，而是按各节点可用空间最多 150% 来定研究规模。这对商业就绪度高、接入点真实的项目有利，对「纸面项目」是出清。

对采购方的结论很直接：要比**可交付、可接入的每千瓦年成本**，而不是只比电芯每千瓦时价格。一个便宜但排在 60 个月升级路径后的集装箱，比有确定送电日期的优质系统更贵。

## 五条真正有效的压缩周期策略

1. **复用现成接入点**。退役煤电和核电厂址已有变电站和高压出线。纽约州原 Cayuga 燃煤电厂拟建的 200MW/4 小时储能（Bear Peak Power）即复用原有接入，占地仅 5.7 英亩；马萨诸塞州 Mt. Tom 场址的 3MW/6MWh 锂电系统自 2018 年运行至今。需预留粉煤灰治理、开关站改造和相应监管时间。
2. **重新设计申请容量**。数据中心市场中，把「全有或全无」的 100MW 负荷申请拆成例如 75MW 刚性负荷 + 25MW 可调度储能（系统紧急时可降载），往往能换来即时协议，而不是再一轮多年研究。
3. **用快捷通道**。MISO、SPP 设有加快资源接入研究（分别 29GW、15GW），PJM 有可靠性资源计划（约 8GW），advertised 最快三个月。目前燃气占主导，但能直接解决可靠性问题的储能也可能符合条件——交全集群保证金前先查准入标准。
4. **转做用户侧**。美国配电侧队列是另一套逻辑：对 188 家公用事业 270 万份申请统计显示，1MW 以下储能和混合项目从中位 4-5 个月即可投运，而 1-5MW 储能要 26 个月。负荷在场内时，**用户侧储能**能比输电接入早数年产生价值。
5. **把研究包工业化**。已有开发商用 AI 辅助流程自制 PSAT 模型和潮流算例，把单项 5 万美元的咨询成本压到内部完成。人工复核仍不可省，但第一天就提交完整、可辩护的材料，能避开拖垮队列的补正循环。

## 数据中心与「抢电通路」

PJM、MISO 和 ERCOT 部分地区 3-7 年的接入延迟，正与数据中心 12-24 个月的建设周期迎头相撞。由此诞生了**桥接储能**新类别：Aligned Data Centers 为美国西北某设施签约 31MW/62MWh 储能，专门缩短满容量送电等待。通电后，同一套资产又通过削峰、需量电费管理和分时电价套利持续创造价值——把 GPU 集群的瞬时尖峰削平，让电网侧永远看不到满铭牌负荷。

这种「双重用途」正是规格合理的工商业平台能自我回本的地方。我们的 [C&I 电池储能柜](/products/ci-battery-cabinets) 面向此类工况设计——100-500kWh 模块化单元、液冷温控、电网友好型 PCS；[电网级储能系统](/products/energy-storage-system) 则覆盖 1MW-5MW 集装箱 BESS，用于可靠容量和电网服务。

## 中国项目：涉网试验与送出工程同样卡脖子

对国内业主，2026 年的瓶颈从「拿备案」转向「真并网」。国家能源局综合司 9 月 30 日发布的《电力并网运行管理规定》（征求意见稿）明确「无协议不得并网运行」，并把能响应调度指令的新型储能纳入管理。多省年底出现**涉网试验排队**：设备装完只等电网安排试验窗口，现场发现问题整改后还要重新申请。过去「先合闸、后补协议和试验」的抢节点做法正在失效。

136 号文（2025 年 2 月公布）取消强制配储作为核准、并网、上网前置条件后，储能开始独立申报。CNESA 统计显示，2026 年前三季度国内新型储能新增投运 35.30GW/102.31GWh，9 月单月电网侧独立储能占新增功率 85.3%。陕西 6 月下旬公示首批电网侧独立储能清单，15 个项目共 202 万千瓦/608 万千瓦时。

但清单不等于结算准入，更不等于上网。典型案例如永臻股份包头 300MW/1.8GWh 独立储能（总投资约 13.1 亿元，40 个 5MW/30MWh 单元、组串式磷酸铁锂 + 液冷 + 全氟己酮消防）：站内 GIS、主变、电池舱、PCS 全部到货安装，220kV 线路和园区 500kV 汇集站也已收尾，却因汇集站至卜尔汉图 500kV 变电站的**外网送出线路**由电网企业代建、进度滞后而二次延期。山东一个 10 亿元级储能 EPC 项目 10 月 8 日挂网、10 月 11 日即终止，原因同样是接入条件无法按期落实。河北 8 月集中处置 85 个项目（11.66GW/37.71GWh），69 个延期、16 个取消；此前 7 地市排查 100 个项目约 14.85GW，仅 4 个顺利并网，并网率 4%。山西第五轮在库 429 个项目、173.49GWh，实际落地率不足 15%。

## 采购前的七项核查清单

1. 向开发方索取**队列顺位、研究集群和里程碑日期**，而不只是场址。
2. 拿到运营商的**研究报告与费用分摊函**，核实谁承担网络升级、是否适用报销。
3. 要求 **UL 9540 / UL 9540A** 及对应电网规范测试证据在申请前备齐。
4. 书面确认**变电站间隔余量与可交付性**——系统层面的容量数据不等于本节点可接入。
5. 把「协议到投运」（中位 31 个月）单独建模：采购、购电协议、许可和第三方送出工程都不在运营商掌控内。
6. 在合同中把供应商**交付节点与投运窗口绑定**——早到 12 个月和晚到 12 个月同样损失价值。
7. 美国项目下单时核实**本土含量与 FEOC** 风险；欧洲、澳洲项目确认当地接入协议和电网规范版本（EN 50549、AS/NZS 4777.2）。

## 先定接入，再买电池

世界上便宜的电池，在接上电网之前没有任何价值。队列顺位、费用分摊和送电日期，如今应与电芯化学体系和质保条款接受同等尽调。如果您正在受限节点评估储能项目，欢迎带电单图和目标投运日期联系我们的工程团队——我们会围绕您真正能拿到的接入容量来配置系统。请联系 [SolarStoragePro](/contact) 开始讨论。""",
}
