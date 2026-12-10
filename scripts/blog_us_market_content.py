# -*- coding: utf-8 -*-
"""Content for the US battery storage market guide 2026 article."""

SLUG = "us-battery-storage-market-guide-2026"
DATE = "2026-12-10"
READ_TIME = 11
TAGS = ["BESS", "US Market", "ITC", "ERCOT", "CAISO", "Market Analysis"]

EN = {
    "category": "Market Analysis",
    "title": "US Battery Storage Market Guide 2026: ITC Rules, ISO Revenue and Procurement",
    "description": "The US passed 52 GW of operating battery storage in 2026, but OBBBA, FEOC sourcing rules, ERCOT's grid-forming mandate and collapsing CAISO spreads rewrote the playbook. A practical guide to 48E eligibility, revenue by market and procurement.",
    "body": """## A Record Year Wrapped in a Harder Rulebook

The United States is no longer an emerging storage market. It is the market everyone else prices against. According to the **US Energy Information Administration**, the country closed 2025 with **43.6 GW** of operating utility-scale battery storage, added **8.3 GW in the first half of 2026** to reach roughly **52 GW by June**, and has averaged **70% annual capacity growth over three years**. Operators have told EIA they intend to add another **54 GW through 2028**, which would put the fleet above **105 GW** before the decade ends.

Energy capacity is growing faster than power, because systems are getting longer. **Wood Mackenzie and the American Clean Power Association** recorded a quarterly record of **5.4 GW / 18.9 GWh in Q2 2026**, with energy up 17% year-on-year while megawatts fell 7%. Average national duration rose from **2.8 hours to 3.5 hours**, and utility-scale system prices slipped 2% to **$916/kW**. Their forecast: **207 GW / 715 GWh cumulative by 2031.**

Three things now decide whether a project gets financed — and none of them is cell price:

1. **Does the supply chain pass the Section 48E material-assistance test?**
2. **Which market design are you selling into, and does your duration match it?**
3. **Can you document both, in a form an independent engineer and a tax-equity investor will accept?**

## The ITC Survived OBBBA. The Supply Chain Test Did Not.

When the **One Big Beautiful Bill Act (OBBBA)** was signed on 4 July 2025, most of the industry expected storage to be collateral damage. It was not. OBBBA accelerated the termination of the credit for wind and solar — projects beginning construction after 4 July 2026 must be placed in service by 31 December 2027 — but **energy storage technology was carved out** and kept its own qualifying category under **Section 48E**.

The storage timeline is now: full credit value for projects beginning construction **through 2033**, then **75% in 2034, 50% in 2035, and zero after**. The base credit is **6%**, rising to **30%** if prevailing wage and apprenticeship rules are met (at least **15%** of construction labour hours by registered apprentices), with a **10% domestic content** adder and a **10% energy community** adder on top — a practical ceiling of **50%**. Standalone storage qualifies; no solar pairing is required. For tax-exempt buyers such as municipalities and universities, elective pay converts the credit into a cash payment.

What changed is the sourcing test. For storage beginning construction after 31 December 2025, eligibility depends on the **Clean Electricity Material Assistance Cost Ratio (MACR)** — the share of direct costs attributable to manufactured products and components *not* supplied by a **Prohibited Foreign Entity (PFE)**:

| Construction start year | Minimum MACR (storage) |
|---|---|
| 2026 | 55% |
| 2027 | 60% |
| 2028 | 65% |
| 2029 | 70% |
| 2030 and later | 75% |

Two practical warnings. First, **"made in the US" is not the test and neither is country of origin**. PFE status is an ownership and control question defined in Section 7701(a)(51): a specified foreign entity, or a foreign-influenced entity where a specified foreign entity can appoint a covered officer, holds at least **25%** alone or **40%** in aggregate, or holds at least **15%** of debt. Contract terms that hand effective control over operations, data access, component sourcing or exclusive O&M can also matter — which is why **IRS Notice 2026-15** interim guidance and the safe-harbour tables due by 31 December 2026 are now procurement documents, not tax footnotes.

Second, the credit carries a **10-year recapture window** if payments after commercial operation hand a prohibited entity effective control. A BESS built with Chinese cells is not automatically disqualified, and a system assembled in Texas is not automatically clean. The only defensible position is a documented cost build-up at the component level, agreed with your EPC and your tax counsel **before** you sign the supply contract.

## Three Market Designs, Three Different Batteries

The single most expensive mistake in US storage procurement is treating the country as one market. It is at least three, and they reward opposite hardware.

**ERCOT (Texas)** is an energy-only market with no capacity payment. It pays a battery for exactly what a battery does: buy low, sell high, hold reserves, and respond in milliseconds when real-time prices spike. Entering 2026 with 14 GW, ERCOT's fleet passed **20 GW by mid-2026** — the largest in the country — against a generation and storage queue of about 462 GW. Interconnection uses connect-and-manage, so projects reach the grid in roughly **3.5 years** versus six or more in PJM, with curtailment risk carried by the developer. Two design consequences: **two-hour systems remain economic** where ancillary services dominate, and **grid-forming is now a specification, not an option** — any storage with a standard interconnection agreement signed on or after **1 April 2026** must demonstrate advanced grid support through plant-level models and unit tests, with a **$1,500/MW** retrofit pool capped at $25 million for the roughly 50 GW of legacy capacity that is exempt.

**CAISO (California)** is the opposite. More than **half of revenue** for most batteries comes from **Resource Adequacy** contracts — the benchmark fleet reached **16.2 GW in August 2026** — but the price of that certainty is falling: **$2.55/kW-month in June 2026, down 17% year-on-year**, with the day-ahead four-hour spread at **$116/MW, down 14%**. Because RA measures capacity over four consecutive hours, **four-hour duration is the default** and average fleet duration is about **3.8 hours**. The **Extended Day-Ahead Market** went live on 1 May 2026 with PacifiCorp, pooling roughly 12 GW and lifting the modelled midday net-load floor from about 2 GW to 12.5 GW — flattening the curve and compressing pure arbitrage. With a queue pointing to 37 GW by the mid-2030s, CAISO rewards contracted RA revenue, not merchant spread speculation.

**PJM** is a capacity market that has been pinned at the cap for three consecutive auctions: **$329.17/MW-day** for 2026/27, **$333.44** for 2027/28 and **$325.00** for 2028/29, with the FERC-approved collar extended through 2029/30. Each auction cleared roughly **6,800 MW short** of the reliability target, producing a **14.4% reserve margin against a 20% target**, and the independent market monitor attributed **63%** of the 2025/26 price jump — about **$9.3 billion** — to data centre load. For storage, that is a durable, capacity-led revenue line, and it favours **four-hour** systems that can accredit at full nameplate.

| Market | Primary revenue | Duration that wins | Watch this |
|---|---|---|---|
| ERCOT | Energy arbitrage, ancillary services, 4CP avoidance | 2h ancillary / 4h arbitrage | Grid-forming spec; curtailment risk |
| CAISO | Resource Adequacy (>50%), energy, EDAM offtake | 4h (3.8h fleet average) | Spread compression; RA price trend |
| PJM | Capacity at cap, plus energy and regulation | 4h | Cap extension; data centre cost allocation |

## State Procurement Is Where Bankable Revenue Now Lives

Federal policy sets eligibility; states set cash flow. **New York** targets **6 GW by 2030** and runs the most structured bulk procurement in the country. NYSERDA's first solicitation contracted **eight projects totalling 950 MW**; the second, **ISCRFP26-1**, was issued on **12 November 2026** for about **1 GW**, with Step One eligibility applications due **15 December 2026**. Bulk storage means **5 MW or more**, paid through **Index Storage Credits**, one credit per MWh available and dischargeable on a given date. Projects under **8 hours** must use commercially deployed, interconnected technology; **8 hours or more** must demonstrate TRL 8 with an operating reference plant of at least 1 MW AC. NY Green Bank financing is available to bridge capital gaps.

**Massachusetts** targets **5 GW by July 2030** and launched a request for proposals for about **1 GW** of mid-duration storage plus **250-300 MW** of distribution-connected projects through Eversource, National Grid and Unitil. Proposals were due **9 September 2026**, selection is expected **27 January 2027**, and contracts by **28 April 2027**. The prior August 2025 solicitation selected **1.27 GW**.

Behind the meter, the **community, commercial and industrial (CCI)** segment is smaller but faster-moving: **48 MW in Q2 2026** after a record first quarter of **97.7 MW, up 193% year-on-year**, with Wood Mackenzie projecting **27% growth between 2026 and 2031** as deployment spreads beyond California into Maryland and Texas. Michigan and Georgia are the emerging utility-scale markets worth tracking.

## What This Means for C&I Buyers

For a commercial or industrial owner, the case rests on the two bill lines solar cannot reach. **Demand charges** of **$10-30/kW-month** are set by a single 15-minute interval, and **capacity tags** — PJM's PLC, ERCOT's 4CP, New York's ICAP — by a handful of system peak hours, which in Texas can drive **30-50% of the monthly bill**. A dispatchable battery attacks both; solar only helps if the sun is out at that exact moment. Solar plus storage made up **91%** of new US grid capacity in Q1 2026.

Two rules to discard: size from the **load profile** rather than a kW-per-square-foot heuristic, because the credit is taken on cost basis and oversizing destroys return; and do not assume a two-hour cabinet is enough outside Texas, since CAISO and PJM accredit capacity over four consecutive hours. Our [C&I battery cabinets](/products/ci-battery-cabinets) cover 100-500 kWh for exactly these duty cycles.

## Procurement Checklist for 2026-2027 US Projects

1. **MACR and PFE documentation at RFP stage** — component-level cost disclosure and supplier ownership declarations, not a marketing claim.
2. **Duration matched to the revenue model** — four hours for CAISO RA and PJM capacity, two hours for ERCOT ancillary-heavy duty.
3. **UL 9540, UL 9540A and NFPA 855 siting** — New York's state safety standards are contract conditions, not guidance.
4. **Grid-forming with an electromagnetic model** — in ERCOT this is now an interconnection condition, validated at full charge power.
5. **RA or ELCC accreditation evidence** — ask for the modelling basis, not the nameplate.
6. **Degradation and augmentation terms** — a warranty without an augmentation schedule has a known expiry date.
7. **Service footprint and spares** — a 250 MWh site with a 16-week module lead time is a reliability liability.
8. **Cybersecurity to IEC 62443** — increasingly a utility interconnection requirement, and always a data centre one.

Whether you are building a 5 MW distribution-connected system or a 500 MWh standalone plant, the compliance burden now sits as much in the documentation as in the container. Our [grid-scale energy storage systems](/products/energy-storage-system) ship with the UL 9540A test reports, grid-forming models and component cost breakdowns that US interconnection and tax-equity diligence demand.

## The Bottom Line

The US market did not slow in 2026 — it matured. Record quarterly energy installations and a five-year forecast above 200 GW coexist with a supply chain test that can remove 30% of a project's capital stack overnight. The winners over the next 24 months will treat **48E material-assistance documentation**, **duration-market matching** and **grid-forming validation** as design inputs rather than post-award paperwork.

If you are qualifying suppliers for a US project in 2027, talk to our engineering team early — the sourcing evidence has to exist before the purchase order, not after. [Contact us](/contact) with your project size, target market and construction-start date, and we will map your configuration against the current 48E and interconnection requirements.
""",
}

ZH = {
    "category": "市场分析",
    "title": "2026 美国储能市场指南：ITC 新规、各区域收益模型与采购要点",
    "description": "2026 年美国在运电池储能突破 52GW，但 OBBBA 与 FEOC 供应链新规、ERCOT 构网型强制要求、CAISO 收益压缩，已经彻底改写了游戏规则。本文拆解 48E 税收抵免资格、三大区域市场收益结构与采购清单。",
    "body": """## 创纪录的装机，更严苛的规则

美国已经不再是"新兴"储能市场，而是全球定价的参照系。美国能源信息署（EIA）数据显示，2025 年底美国在运公用事业级电池储能达 **43.6GW**，2026 年上半年新增 **8.3GW**，6 月达到约 **52GW**，近三年年均增速高达 **70%**。开发商向 EIA 报告的计划是到 2028 年再新增 **54GW**（2026 年下半年 14GW、2027 年 26GW、2028 年 14GW），届时总规模将突破 **105GW**。

能量规模的增长快于功率规模，因为系统越做越长。Wood Mackenzie 与美国清洁能源协会（ACP）统计，2026 年第二季度新增 **5.4GW/18.9GWh**，创单季历史纪录——能量同比 **+17%**，功率却同比 **-7%**；全美平均时长从 **2.8 小时升至 3.5 小时**，公用事业级系统价格小幅下降 2% 至 **916 美元/kW**。其预测到 2031 年累计装机将达 **207GW/715GWh**。

但对国内出海企业和项目开发商来说，真正决定项目能否落地的已经不是电芯价格，而是三件事：

1. **供应链能否通过 48E 的"实质性辅助"（MACR）测试？**
2. **卖进哪个市场？配置的时长是否匹配该市场的收益机制？**
3. **上述两点能否以独立工程师和税收权益投资人认可的方式完成书面举证？**

## ITC 保住了，供应链测试没有

2025 年 7 月 4 日《One Big Beautiful Bill Act》（OBBBA）签署时，多数人预期储能会被殃及。结果并非如此：OBBBA 加速了风电、光伏的退坡——2026 年 7 月 4 日之后开工的项目须在 2027 年 12 月 31 日前投运——但**储能技术被单独豁免**，在 **48E 条款**下保留了自己的合格类别。

储能的时间表是：**2033 年前开工**可享全额抵免，**2034 年降至 75%、2035 年 50%、之后归零**。基础抵免为 **6%**，满足"现行工资+学徒"要求（注册学徒工时占比不低于 **15%**）可升至 **30%**，再叠加 **10% 本土含量**和 **10% 能源社区**两项加成，实际上限为 **50%**。独立储能即可申请，不必与光伏配套。对市政、高校等免税主体，可通过"选择性支付"（elective pay）把抵免变成现金。

真正改变的是采购端。2025 年 12 月 31 日之后开工的储能项目，资格取决于**清洁电力实质性辅助成本比（MACR）**——即不由"受禁外国实体"（PFE）提供的制造产品及部件直接成本占比：

| 开工年份 | 储能最低 MACR |
|---|---|
| 2026 年 | 55% |
| 2027 年 | 60% |
| 2028 年 | 65% |
| 2029 年 | 70% |
| 2030 年及以后 | 75% |

两个实务提醒。第一，**"美国制造"不是判定标准，原产地也不是**。PFE 本质是所有权与控制权问题（IRC 7701(a)(51)）：既包括"特定外国实体"（SFE），也包括"受外国影响实体"（FIE）——单一 SFE 持股达 **25%**、SFE 合计持股达 **40%**、或 SFE 持有 **15%** 以上债务，或可任命受覆盖高管。合同安排若让外方对运营、数据访问、部件采购或独家运维拥有"有效控制"，同样可能触发。正因如此，**IRS Notice 2026-15** 的过渡指引和 2026 年 12 月 31 日前发布的安全港表格，现在属于采购文件，而不是税务附注。

第二，抵免带有**10 年追回窗口**：投运后若因付款安排使受禁实体获得有效控制，抵免可被追缴。用中国电芯不等于自动出局，在德州组装也不等于自动合规。唯一稳妥的做法，是在签署供货合同**之前**，与 EPC 和税务顾问一起把部件级成本结构做实、留痕。

## 三种市场设计，三种不同的电池

美国储能采购最常见的昂贵错误，是把这个国家当成一个市场。实际上至少有三个，而且它们奖励的硬件方向相反。

**ERCOT（德州）**是纯能量市场，没有容量补偿，只为电池真正做的事付钱：低买高卖、持有备用、在实时电价冲高时毫秒级响应。2026 年初约 14GW，年中已突破 **20GW**，成为全美最大机队，而发电与储能排队规模约 **462GW**。并网采用"connect-and-manage"模式，项目约 **3.5 年**即可并网，而 PJM 需 6 年以上，代价是弃电风险由开发商承担。据此有两个设计结论：调频为主的场景下 **2 小时系统仍具经济性**；**构网型（grid-forming）已从选配变成规范**——2026 年 **4 月 1 日**及之后签署标准并网协议的储能必须通过整站级模型与机组试验证明"高级电网支撑"能力，对约 50GW 存量豁免机组提供 **1500 美元/MW** 的改造补贴（总额上限 2500 万美元）。

**CAISO（加州）**恰恰相反。多数电池**超过一半的收益**来自**资源充裕度（RA）**合同——基准机队 2026 年 8 月达 **16.2GW**——但这份确定性的价格在下行：2026 年 6 月为 **2.55 美元/kW·月，同比下降 17%**，日前四小时价差 **116 美元/MW，同比下降 14%**。由于 RA 按连续四小时考核容量，**四小时成为默认配置**，机队平均时长约 **3.8 小时**。**扩展日前市场（EDAM）**已于 2026 年 5 月 1 日上线（PacifiCorp 为首家参与方），纳入约 12GW 机组，模型显示午间净负荷地板从约 2GW 抬升至 12.5GW，日内曲线被压平、纯套利空间收窄，但可签约的负荷服务实体扩展到 50 家以上。排队项目指向 2030 年代中期 37GW——这是一个靠 RA 合同吃饭的市场，不是赌现货价差的市场。

**PJM**则是连续三次触顶的容量市场：2026/27 交付年 **329.17 美元/MW·日**、2027/28 年 **333.44**、2028/29 年 **325.00**，FERC 已批准把价格上下限延伸至 2029/30 交付年。每次拍卖都低于可靠性目标约 **6800MW**，备用率仅 **14.4%**（目标 20%）；独立市场监测机构认为 2025/26 年度价格跳涨中 **63%**（约 **93 亿美元**）由数据中心负荷推动。对储能而言，这是一条稳定且以容量为主的收益线，且更有利于可按铭牌全额认证的**四小时系统**。

| 市场 | 主要收益来源 | 最优时长 | 关键风险点 |
|---|---|---|---|
| ERCOT | 能量套利、辅助服务、4CP 输配电费规避 | 2 小时辅助 / 4 小时套利 | 构网型强制；弃电风险 |
| CAISO | 资源充裕度（占比 >50%）、能量、EDAM 签约 | 4 小时（机队均值 3.8 小时） | 价差压缩；RA 价格下行 |
| PJM | 容量（持续触顶）+ 能量与调频 | 4 小时 | 限价延期；数据中心成本分摊 |

## 州级招标才是"可融资收益"的来源

联邦政策决定资格，州政策决定现金流。**纽约州**目标 **2030 年 6GW**，拥有全美最结构化的批量采购机制：NYSERDA 首轮签约 **8 个项目共 950MW**；第二轮 **ISCRFP26-1** 于 **2026 年 11 月 12 日**发布，规模约 **1GW**，第一步资格申请截止 **2026 年 12 月 15 日**。批量储能指 **5MW 及以上**，通过**指数储能积分（ISC）**支付——每个积分对应 1MWh 在特定日期处于可运行、可放电状态。**8 小时以下**项目须采用已商业化、已并网的技术；**8 小时及以上**须证明 TRL 8，并提供至少 1MW 交流侧的运行参考电站。纽约绿色银行提供融资以填补资金缺口，也侧面说明开发商仍面临实际资本门槛。

**马萨诸塞州**目标 **2030 年 7 月前 5GW**，已就约 **1GW** 中时长储能及 **250-300MW** 配电网侧项目发起招标，由 Eversource、National Grid、Unitil 执行长约。投标截止 **2026 年 9 月 9 日**，预计 **2027 年 1 月 27 日**公布中标，**2027 年 4 月 28 日**前签署合同，**2027 年 5 月 26 日**提交 DPU 审批。上一轮（2025 年 8 月）已选中 **1.27GW**。

表后侧工商业（CCI）体量小但增速快：2026 年第二季度 **48MW**，第一季度创下 **97.7MW、同比增长 193%** 的纪录；Wood Mackenzie 预计 2026-2031 年增长 **27%**，并从加州向马里兰、德州扩散。密歇根与佐治亚是值得关注的公用事业级新兴市场。

## 对工商业业主意味着什么

对工商业业主，储能的价值不在批发套利，而在光伏触及不到的两条账单。**需量电费**通常为 **10-30 美元/kW·月**，由单月最高的一个 15 分钟区间决定；**容量标签**（PJM 的 PLC、ERCOT 的 4CP、纽约的 ICAP）由全年少数几个系统尖峰小时决定，在德州可占月度电费的 **30-50%**。可调度的电池能同时削掉这两项，光伏只有在那一刻正好发电才有用。2026 年第一季度，光伏+储能占美国新增电网容量的 **91%**。

两条经验法则应当抛弃：按**负荷曲线**定容而非按每平方英尺瓦数估算，因为抵免按系统成本基数计算，超配直接摧毁回报；也别默认两小时柜体在德州之外够用，CAISO 与 PJM 按连续四小时考核容量。我们的[工商业储能柜](/products/ci-battery-cabinets)覆盖 100-500kWh，正对应这类需量管理与削峰工况。

## 2026-2027 美国项目采购清单

1. **招标阶段即要求举证 MACR 与 PFE** —— 部件级成本披露与供应商所有权声明，不接受营销话术。
2. **时长匹配收益模型** —— CAISO 的 RA 与 PJM 的容量对应四小时；ERCOT 辅助服务为主的工况对应两小时。
3. **UL 9540、UL 9540A 与 NFPA 855 选址** —— 纽约州安全规范是合同条款，不只是建议。
4. **构网型须附电磁暂态模型** —— 在 ERCOT 这已是并网条件，需满充功率下完成验证。
5. **RA 或 ELCC 认证依据** —— 要建模基础，不要铭牌数字。
6. **衰减与增容条款** —— 没有增容计划的质保，等于写明失效日期。
7. **服务网络与备件** —— 250MWh 站点若模组交期 16 周，就是可靠性隐患。
8. **网络安全符合 IEC 62443** —— 正成为并网要求，对数据中心则始终是硬要求。

无论你建的是 5MW 配电侧项目，还是 500MWh 独立电站，合规负担已有一半落在文件上而非集装箱里。我们的[电网级储能系统](/products/energy-storage-system)随货提供 UL 9540A 试验报告、构网型模型与部件成本拆分——正是美国并网与税收权益尽调必须索取的材料。

## 结论

2026 年的美国储能市场没有减速，而是成熟了：创纪录的单季能量装机与 2031 年超过 200GW 的预测，与"一夜抹掉三成资本结构"的供应链测试同时存在。未来 24 个月能胜出的开发商，会把 **48E 实质性辅助举证**、**时长与市场匹配**、**构网型验证**当作设计输入，而不是中标后的文书。

如果你正在为 2027 年的美国项目筛选供应商，建议尽早与我们的工程团队沟通——采购证据必须在订单之前就存在。欢迎[联系我们](/contact)，提供项目规模、目标市场与开工时间，我们会把您的配置对照现行 48E 与并网要求逐项核对。
""",
}
