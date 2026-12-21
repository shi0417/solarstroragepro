# -*- coding: utf-8 -*-
"""Content for the BESS bankability / lender technical due diligence article."""

SLUG = "bess-bankability-lender-technical-due-diligence"
DATE = "2026-12-21"
READ_TIME = 11
TAGS = ["BESS", "Bankability", "Technical Due Diligence", "Project Finance", "Tier 1", "LTSA"]

EN = {
    "category": "Project Finance",
    "title": "BESS Bankability: What Lenders' Technical Due Diligence Actually Checks",
    "description": "A practical guide to making a battery storage project financeable: how BNEF Tier 1 really works, the six pillars lenders underwrite, what an independent technical advisor audits, warranty and LTSA traps, insurability, and a procurement checklist.",
    "body": """A battery storage project does not get financed because a vendor calls itself bankable. It gets financed when an independent advisor can trace every value claim - capacity, efficiency, availability, safety, revenue - back to a signed contract and a model-specific test report. Bankability is not a certificate you buy; it is an evidence trail you build. This guide explains what lenders and their technical advisors actually examine, and how an EPC, integrator or developer should prepare.

## Bankability Is Two Questions, Not One

When a lender reviews a BESS, it is underwriting two separate risks at once:
1. **Technical risk** - can the asset physically deliver the contracted megawatts and megawatt-hours, at the promised efficiency, for a 15-20 year life?
2. **Commercial risk** - is the revenue contractible, diversified and auditable enough to service debt through that life?

A project can fail on either leg. A technically excellent plant with a single merchant revenue stream is as unfinanceable as a well-contracted plant whose warranty text quietly caps throughput below the dispatch model. The due diligence file has to answer both, with documents that match the exact equipment being supplied.

## Tier 1 Is an Entry Ticket, Not a Guarantee

BloombergNEF's Tier 1 Energy Storage list is the most-cited shorthand in tenders, and the most misunderstood. The methodology counts projects of at least 10 MW or 10 MWh supplied over a rolling two-year window. To qualify, a manufacturer must have supplied own-brand products to at least **six different projects including three independent, unaffiliated buyers**, and - under stricter criteria introduced in **August 2026** - must have equipment in a project financed with **non-recourse debt from at least two different commercial banks**. BNEF's financing database held more than 800 storage financings as of that change, and the list is republished quarterly (Q4 2026 landed on 4 November 2026).

What Tier 1 does **not** do matters just as much. It does not certify cell chemistry, does not verify a UL 9540A fire-test pass, does not confirm IEC 62619 compliance, and says nothing about round-trip efficiency, LCOS or grid-forming capability. In practice more than 90% of utility-scale tenders treat Tier 1 as a **minimum gate**: no designation means the bid is screened out at the term-sheet stage; having it earns no extra points. Lenders still commission independent technical diligence from firms such as DNV, UL or CEA, and still require a **parent-company guarantee** so the warranty is not stranded in a thinly capitalised local project LLC.

| What Tier 1 evidence supports | What it does not confirm |
|---|---|
| Supplier has recently delivered utility-scale projects | Cell chemistry, UL 9540A pass, IEC 62619 status |
| Multiple independent buyers and bank financing exist | Warranty enforceability or subsidiary credit |
| Broad lender familiarity, better resale value | RTE, degradation curve, grid-forming / black start |

For C&I projects - especially behind-the-meter, self-financed deals in Asia - SMM's Utility-Scale & C&I ESS cell list often drives the shortlist alongside BNEF. Its 2026 H1 list names 14 suppliers, including CATL, BYD, EVE, Gotion and Sunwoda. Match the list to the market and product line.

## The Six Pillars Lenders Underwrite

Legal counsel Linklaters, in its 2025 European and UK BESS trends report, distilled bankability into six recurring factors. Treat these as the skeleton of your diligence file.

1. **Predictable, diversified revenue** - no single stream is enough; part of the income should be contracted through a capacity market, PPA or tolling agreement.
2. **Sound regulation and market framework** - transparent, irrevocable permits and stable market rules. Belgium's ten-year grid-fee exemption and the UK capacity market are cited as bankability-enhancing.
3. **Proven technology with warranty cover** - Tier 1 supply, a 10-15 year manufacturer warranty, a performance guarantee and a full O&M agreement.
4. **Permitting and interconnection certainty** - grid access and land rights that survive the debt tenor.
5. **Sponsor and contracting strength** - an EPC contract that cleanly assigns BESS integration responsibility, with liquidated damages that cover debt-service loss.
6. **Financial structure and risk allocation** - sensitivity-tested IRR, reserve accounts and clear allocation of every interface risk.

The IFC's USD 571.4 million debt package for Egypt's 1 GW / 600 MWh Abydos II solar-plus-storage project makes the point: the breakthrough was converting storage into a contractually quantifiable service inside the loan model, with the DFI engaged early and interface liability wrapped into the EPC contract. Cheapest capex did not win.

## What the Technical Advisor Audits

An independent technical advisor works from a document room, not a brochure. Ask your supplier for the following before financial close:

1. **Model-specific certificates and test reports** - UL 1973 / IEC 62619 at cell and pack level, UL 9540 system certification, and a UL 9540A report evaluated for the *exact* configuration and installation proposed.
2. **Electrical design pack** - single-line diagrams, protection coordination and relay settings, grounding and lightning-study outputs.
3. **Thermal and fire strategy** - liquid-cooling design, cell-to-cell propagation evidence, off-gas detection thresholds, suppression logic and an alarm matrix.
4. **Controls and data rights** - EMS/SCADA architecture, supported protocols, and contractual access to interval data and event logs. If a third party cannot audit the asset, an insurer will treat it as opaque.
5. **Warranty and LTSA text** - the signed wording, not the marketing summary, including exclusions and throughput caps.
6. **Degradation evidence** - the SoH methodology and the test curve, with a defined measurement boundary.
7. **FAT and SAT protocols and completed results**, not just a factory photo.
8. **O&M, spares and remote-diagnostics plan**, with named response times and a long-term parts commitment.
9. **Cybersecurity posture** - IEC 62443-aligned access control, patch policy and immutable logs.
10. **Parent guarantee and credit support**, so obligations survive the project SPV.

## Warranty and LTSA: Where Paper Meets the Model

This is where most projects lose months. The headline warranty term and the economic model are written by different teams and often meet for the first time in diligence.

| Term | Typical market position (DNV 2026) | Lender preference |
|---|---|---|
| LTSA duration | 10-15 years | 15-20 years, matching asset life |
| Availability guarantee | High-90s %, with exclusions | Peak-window availability, exclusions removed |
| Capacity guarantee | 60-80% of nameplate at year 10 | Defined test method and measurement point |
| Throughput allowance | 1-2 equivalent full cycles/day | Matched to the dispatch model |
| RTE | 85-92% at beginning of life | Long-term degradation language included |
| Augmentation | Clause present, timing at OEM discretion | Lender-approved schedule and reserve |
| SLA | 4-24 h response, 30-180+ h repair | Enforced remedies |

Consider a worked example. A 5 MWh plant with 92% initial usable capacity delivers 4.60 MWh at the start. A year-10 warranty floor of 70% takes that to 3.22 MWh. If the offtake or capacity obligation requires 4.0 MWh in the peak window, the plant is still contractually compliant - and still 0.78 MWh short. The gap appears in the model, not in a claim. Repeat the exercise for C-rate and test boundary: a 5 MWh pack discharged at 1C is a 5 MW, one-hour event; the same pack at 0.25C is a four-hour event. Insist the contract fixes initial and final SoC, C-rate, ambient temperature, rest time, auxiliary loads and whether the reading is taken at cell terminals, PCS output or the point of coupling.

Developers increasingly want shorter 5-10 year service deals to preserve later O&M flexibility; lenders want 15-20 year coverage. Hybrid structures - OEM warranty plus a shorter LTSA, stepped service agreements and a dedicated augmentation reserve - are emerging as the compromise. It is cheaper to negotiate this at term sheet than after financial close.

## Insurability Is Part of Bankability

Insurers and lenders now read the same evidence. Under the VdS 3103-driven approach used for European C&I storage, a staged gate review checks the evidence chain, detection and suppression granularity, thermal management and SoH trending, siting and segregation, cybersecurity and maintenance, and finally a pre-placement audit with the broker. Two red flags recur: a BESS placed beside the site's only transformer, creating a single point of catastrophic loss, and a black-box EMS with no cell-level thermal telemetry or auditable event log. Both translate into higher deductibles, narrower business-interruption cover or a refusal to write. Data ownership, API/export access and a documented SoH method are now procurement requirements, not IT nice-to-haves.

## Revenue Certainty, Accreditation and Policy

The commercial leg of diligence has grown stricter. Capacity accreditation methods such as ELCC now determine how much nameplate MW counts toward resource adequacy; a two-hour and a four-hour plant can qualify differently in PJM, SPP, Italy or Poland, which changes revenue, debt sizing and the right duration. For US projects starting construction after 31 December 2025, IRS Notice 2026-15 requires 55% non-Prohibited-Foreign-Entity material cost for storage; because cells are roughly half of safe-harbour cost, importing PFE cells can leave non-PFE hardware near 48% and forfeit the entire 30-40% investment tax credit. And because 5 MWh containers ship in 20-36 weeks but large generators step-up transformers run 120-160+ weeks, the transformer - not the battery - often sets the commercial operation date.

## A Procurement Checklist Before You Sign

1. Confirm the exact SKU is on the relevant Tier 1 or SMM list, and obtain a parent guarantee.
2. Match UL 9540A, UL 9540, IEC 62619 and UN 38.3 evidence to the quoted configuration.
3. Model capacity and availability guarantees at year 10 using the contract's test method.
4. Reconcile throughput allowance and augmentation timing with the dispatch model.
5. Secure data rights, API access and a documented SoH method in the contract.
6. Place the BESS away from the single critical transformer and document segregation.
7. Pre-clear fire strategy with the insurer before design freeze, not after.
8. For US projects, run the MACR math and lock non-PFE supply chains early.
9. Long-lead items - especially GSU transformers - into the COD schedule.
10. Stress-test IRR and DSCR under policy and accreditation changes.

## Build the Evidence Trail Early

Bankability is won at specification, not at signature. A supplier that hands over model-specific test reports, auditable data, an enforceable warranty and a parent guarantee gives the advisor a file it can approve - and gives the lender a asset it can fund. Retrofitting that evidence after design freeze costs redrafted capex, schedule slip and conservative terms.

Planning a financeable storage project? Our [C&I battery cabinets](/products/ci-battery-cabinets) and [grid-scale energy storage systems](/products/energy-storage-system) are supplied with model-specific certification packs, auditable EMS data and clear performance guarantees. [Contact our engineering team](/contact) to build a diligence-ready documentation package for your project.""",
}

ZH = {
    "category": "项目融资",
    "title": "储能项目可融资性：贷款方技术尽调到底在查什么",
    "description": "一份面向开发商与 EPC 的储能可融资性实操指南：BNEF Tier 1 的真实作用、贷款方评估的六大支柱、独立技术尽调的文档清单、质保与长期运维协议的隐藏陷阱、保险可保性，以及采购前核对清单。",
    "body": """一个储能项目之所以能拿到融资，不是因为供应商自称“可融资”，而是因为独立顾问能把每一项价值主张——容量、效率、可用率、安全、收益——都追溯到已签署的合同和针对具体型号的检测报告。可融资性不是买来的证书，而是逐步搭建的证据链。本文说明贷款方及其技术顾问真正审查什么，以及开发商、EPC 和集成商应如何提前准备。

## 可融资性是两个问题，不是一个是

贷款方审查 BESS 时，同时对冲两类风险：
1. **技术风险**——资产能否在 15-20 年生命周期内，按承诺的效率实际交付约定的兆瓦与兆瓦时？
2. **商业风险**——收益是否可合同化、足够多元且可审计，足以在整个周期内偿还债务？

任何一条腿断了，项目都可能失败。技术再优秀，若只依赖单一现货套利收益，照样无法融资；合同结构再好，若质保文本中的吞吐量上限低于调度模型，同样过不了尽调。尽调文件必须对这两点都给出答案，且文件要与本次供货的具体设备一致。

## Tier 1 是入场券，不是保证书

彭博新能源财经（BNEF）的储能一级供应商（Tier 1）榜单是招标中被引用最多、也被误解最多的速记符号。其方法统计滚动两年内供货的 10 MW 或 10 MWh 以上项目。要上榜，厂商须向至少 **6 个不同项目**供货，其中包含 **3 家独立的非关联买方**；并且自 **2026 年 8 月**起新增银行标准——设备须用于由 **至少两家不同商业银行提供无追索权融资**的项目。截至该调整时，BNEF 融资数据库已收录 800 多笔储能融资，榜单按季度更新（2026 年第四季度榜单于 11 月 4 日发布）。

Tier 1 不做什么，同样重要。它不认证电芯化学体系，不核验 UL 9540A 火灾测试是否通过，不确认 IEC 62619 合规，也不说明往返效率、LCOS 或构网能力。实操中，超过 90% 的公用事业级招标把 Tier 1 当作**最低准入门槛**：没有资质在条款清单阶段就被淘汰；有了资质也不加分。贷款方仍会委托 DNV、UL、CEA 等机构做独立技术尽调，并要求**母公司担保**，以免质保责任落空在资本薄弱的本地项目 SPV 上。

| Tier 1 能证明什么 | 不能证明什么 |
|---|---|
| 供应商近期交付过公用事业级项目 | 电芯体系、UL 9540A 通过情况、IEC 62619 状态 |
| 存在多家独立买方与银行融资 | 质保可执行性或子公司信用 |
| 贷款方认知度高、二手残值较好 | RTE、衰减曲线、构网/黑启动能力 |

对工商业项目——尤其是亚洲地区背后计量、业主自筹的项目——SMM 的“电力级与工商业储能电芯榜单”往往与 BNEF 共同决定短名单。其 2026 上半年榜单列出 14 家电芯供应商，包括宁德时代、比亚迪、亿纬、国轩、海辰、瑞浦兰钧、欣旺达等。榜单要匹配市场与产品线：户用资质不应拿公用事业级榜单来套用。

## 贷款方评估的六大支柱

英国年利达（Linklaters）律师事务所在 2025 年欧洲及英国 BESS 趋势报告中，把可融资性归纳为六个反复出现的要素，可作为尽调文件的骨架：

1. **可预测、多元化收益**——单一来源不够，部分收入应通过容量市场、PPA 或过路费协议锁定。
2. **健全的监管与市场框架**——透明、不可撤销的许可与稳定的市场规则；比利时十年输配电费豁免、英国容量市场被视为提升可融资性。
3. **经验证的技术与质保覆盖**——一级供应商、10-15 年厂商质保、性能保证与完整运维协议。
4. **许可与并网确定性**——土地与接入权利能覆盖债务期限。
5. **业主与合同实力**——EPC 合同清晰划分储能集成责任，性能违约金足以覆盖还本付息损失。
6. **财务结构与风险分配**——经过压力测试的 IRR、储备账户，以及每个接口风险的明确归属。

IFC 为埃及 1 GW/600 MWh 的 Abydos II 光储项目提供 5.714 亿美元债务包的案例说明了一切：突破点在于把储能转化为贷款模型中可量化的系统服务，DFI 早期介入，并把接口责任整体包进 EPC 合同。最低造价并非获胜公式。

## 技术顾问到底审什么

独立技术顾问依据的是文档室，不是宣传册。签约前应向供应商索取：

1. **针对具体型号的检测报告与证书**——电芯/模组 UL 1973 或 IEC 62619、系统 UL 9540，以及针对所报配置与安装方式评估过的 UL 9540A 报告。
2. **电气设计包**——单线图、保护配合与继保定值、接地与防雷计算。
3. **热管理与消防策略**——液冷设计、热失控蔓延证据、可燃气体探测阈值、抑制逻辑与报警矩阵。
4. **控制与数据权利**——EMS/SCADA 架构、协议支持，以及对间隔数据与事件日志的合同化访问权。第三方无法审计资产，保险人就会视其为“黑箱”。
5. **质保与长期运维协议（LTSA）正文**——签署文本而非摘要，含排除条款与吞吐量上限。
6. **衰减证据**——SoH 方法与测试曲线，并明确测量边界。
7. **FAT 与 SAT 的完整规程和已完成记录**，而非工厂照片。
8. **运维、备件与远程诊断方案**，含响应时间与长期备件承诺。
9. **网络安全态势**——对标 IEC 62443 的访问控制、补丁策略与不可篡改日志。
10. **母公司担保与信用支持**，确保义务不因项目 SPV 而落空。

## 质保与 LTSA：纸面与模型的交界

这里最容易被拖垮。质保标题期限和财务模型由不同团队撰写，往往在尽调时首次碰面。

| 条款 | 市场常见做法（DNV 2026） | 贷款方偏好 |
|---|---|---|
| LTSA 期限 | 10-15 年 | 15-20 年，匹配资产寿命 |
| 可用率保证 | 高 90% 区间，附带排除项 | 峰时窗口可用率，剔除排除项 |
| 容量保证 | 第 10 年铭牌的 60-80% | 明确测试方法和测量点 |
| 吞吐量额度 | 每日 1-2 个等效满循环 | 与调度模型一致 |
| RTE | 初始 85-92% | 含长期衰减说明 |
| 扩容条款 | 有条款，时点由 OEM 决定 | 贷款方认可的计划与储备金 |
| SLA | 4-24 小时响应，30-180+ 小时修复 | 有可执行的补救措施 |

看一个算例：一座 5 MWh 电站，初始可用容量 92%，交付 4.60 MWh；第 10 年质保下限 70% 后只剩 3.22 MWh。若购电或容量义务要求在峰时窗口交付 4.0 MWh，电站依然完全合规——却仍有 0.78 MWh 的缺口。缺口出现在模型里，而不是索赔里。对 C 倍率和测试边界也要如法炮制：5 MWh 电池以 1C 放电是 5 MW、1 小时的事件；同样电量以 0.25C 放电则是 4 小时事件。务必在合同中锁定初始/终止 SOC、C 倍率、环境温度、静置时间、辅助负载，以及读数是取自电芯端子、PCS 输出端还是并网点。

开发商越来越想要 5-10 年的较短运维协议以保留后期灵活性；贷款方则要求 15-20 年覆盖。混合结构——OEM 质保加较短 LTSA、阶梯式服务协议、专项扩容储备金——正在成为折中方案。在条款清单阶段谈，远比融资完成后再谈便宜。

## 可保性是可融资性的一部分

保险人与贷款方如今看的是同一套证据。在欧洲工商业储能常用的 VdS 3103 路径下，分阶段审查依次核对证据链、探测与抑制的颗粒度、热管理与 SoH 趋势、选址与隔离、网络安全与维护，最后是承保前的预审计。两个红旗反复出现：把 BESS 放在现场唯一的主变压器旁，形成单点灾难性损失；以及没有电芯级热遥测、没有可审计事件日志的黑箱 EMS。两者都会导致免赔额上升、营业中断保障收窄，甚至拒保。数据所有权、API/导出访问和成文的 SoH 方法，如今是采购硬性要求，而非 IT 附加项。

## 收益确定性、容量认证与政策

商业这条腿的尽调也趋严。ELCC 等容量认证方法决定多少铭牌 MW 可计入资源充裕度；两小时与四小时电站在 PJM、SPP、意大利、波兰可能适用不同系数，进而改变收益、债务规模与时长选择。对 2025 年 12 月 31 日之后开工的美国项目，IRS 2026-15 号通知要求储能非禁限外国实体（non-PFE）材料成本占比达 55%；由于电芯约占安全港成本的一半，使用 PFE 电芯会使非 PFE 硬件降到约 48%，从而丧失全部 30-40% 的投资税收抵免。此外，5 MWh 电池舱 20-36 周即可到货，而大型发电机升压变压器需要 120-160 周以上——决定投运日期（COD）的往往是变压器，不是电池。

## 签约前的采购核对清单

1. 确认具体型号在相应 Tier 1 或 SMM 榜单内，并取得母公司担保。
2. 使 UL 9540A、UL 9540、IEC 62619、UN 38.3 证据与所报配置一致。
3. 按合同测试方法推演第 10 年的容量与可用率保证。
4. 核对吞吐量额度与扩容时点是否与调度模型匹配。
5. 在合同中写入数据权利、API 访问与成文的 SoH 方法。
6. 将 BESS 远离唯一关键变压器，并记录隔离措施。
7. 在设计冻结前而非之后，让保险人预审消防方案。
8. 美国项目提前核算 MACR，尽早锁定非 PFE 供应链。
9. 把长周期设备——尤其是升压变压器——纳入 COD 排期。
10. 对政策与认证变化做 IRR 与 DSCR 压力测试。

## 在早期就把证据链搭起来

可融资性赢在规格阶段，而非签字阶段。能交出针对具体型号的检测报告、可审计数据、可执行质保与母公司担保的供应商，会给顾问一份可以批准的文档，也给贷款方一项可以放款的资产。设计冻结后再补这些证据，代价是返工的资本开支、工期延误和更保守的条款。

正在规划可融资的储能项目？我们的[工商业电池储能柜](/products/ci-battery-cabinets)与[电网级储能系统](/products/energy-storage-system)均随附针对具体型号的认证资料包、可审计的 EMS 数据和清晰的性能保证。[联系工程团队](/contact)，获取为您的项目定制的尽调文档清单。""",
}
