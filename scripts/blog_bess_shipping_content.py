# -*- coding: utf-8 -*-
"""Content for BESS dangerous goods shipping / UN 3536 IMDG 42-24 article."""

SLUG = "bess-dangerous-goods-shipping-un3536-imdg-2026"
DATE = "2026-12-22"
READ_TIME = 11
TAGS = ["BESS", "UN 3536", "IMDG Code", "Dangerous Goods", "Logistics", "Energy Storage"]

EN = {
    "category": "Logistics & Compliance",
    "title": "Shipping BESS Containers in 2026: UN 3536, IMDG 42-24 and Dangerous Goods Compliance",
    "description": "A practical 2026 guide to exporting and importing battery energy storage systems: UN number classification, IMDG Amendment 42-24 deck-only stowage, the SoC patchwork, transport-ready design, document packs, ADR 2027 changes and demurrage control.",
    "body": """Most battery storage projects do not fail at the factory gate. They fail at the booking desk, the packing yard or the discharge terminal - on a wrong UN number, an unrecorded state of charge, or lashing hardware that looked fine on a drawing. Since **1 January 2026**, the IMO **IMDG Code Amendment 42-24** has been mandatory and carriers have tightened acceptance. This guide gives EPCs, integrators and developers a working compliance map for BESS by sea, road and rail.

## Why Transport Became a Design Constraint

The regulatory shift follows hard evidence. In its final report published in **December 2025**, the US **NTSB** reconstructed the fires aboard the *Genius Star XI* on 25 and 28 December 2023. Of 192 UN 3536 units on board, **41 broke free** from improperly secured lashing belts in heavy weather; internal deformation triggered thermal runaway in three units and two hold fires, causing **USD 3.8 million** in damage. NTSB also found shelf-rail deformation in a unit that had not broken loose, showing that land-design structures can fail under maritime motion.

That is why **Special Provision 389** requires batteries to be securely attached within the cargo transport unit, protected against short circuit, accidental operation and significant movement, and guarded against overcharge and overdischarge. Transport readiness must be designed in before site commissioning.

## Start With the Correct UN Number

Classification depends on physical configuration, not sales description. An error invalidates the dangerous goods declaration and can strand a container at the terminal.

| Configuration | Typical UN entry | Key constraint |
|---|---|---|
| Lithium batteries built into a cargo transport unit (BESS container or skid supplying external power) | **UN 3536**, Class 9, SP 389 | CSC-approved CTU, on-deck stowage under IMDG 42-24 |
| Standalone lithium-ion batteries packed in boxes / on pallets | **UN 3480**, Class 9 | P903 / LP903, UN-specification packaging, DGD |
| Batteries packed with or installed in equipment | **UN 3481**, Class 9 | P903 / LP903; IATA air 30% SoC rule from 2026 |
| Sodium-ion cells and batteries (IMDG 42-24) | **UN 3551 / UN 3552** | New dedicated entries, not lithium exemptions |
| Sodium-ion / lithium-metal CTU-installed (ADR 2027) | **UN 3564 / UN 3563** | Split out of UN 3536 from 1 January 2027 |

A containerised [grid-scale BESS](/products/energy-storage-system) with racks, PCS and auxiliaries integrated is normally **UN 3536**. Loose modules are **UN 3480**; a [C&I battery cabinet](/products/ci-battery-cabinets) shipped intact with batteries installed is assessed against the CTU definition and carrier policy - confirm in writing before booking.

## What IMDG Amendment 42-24 Actually Changed

Three changes matter to storage shipments from 1 January 2026:

1. **UN 3536 stowage moved to Category D**, with codes **SW1 and SW2**: **on deck only on cargo ships**, barred from below-deck holds, away from heat sources and living quarters - a direct response to the *Genius Star XI* fires.
2. **LP903 large packings** now explicitly allow multiple large cells, batteries or equipment containing them in one packing for UN 3090/3091/3480/3481/3551/3552.
3. **Sodium-ion entries UN 3551 / UN 3552** were added, so sodium systems can no longer be documented as generic lithium cargo.

Passenger ships remain prohibited for UN 3536. With finite deck space and case-by-case carrier review, **book 2-3 weeks ahead** and secure written dangerous goods (DG) approval before fixing contract delivery windows.

## The SoC Patchwork: Treat 30% as a Contract Term

There is a widespread myth that IMDG imposes a universal **30% state of charge (SoC)** limit on UN 3536. It does not. IMDG sets no mandatory international SoC cap for UN 3536; limits come from air rules, port guidance, carrier policies and proposed national laws - which rarely agree.

- **Air (IATA DGR 67th edition, 1 Jan 2026):** UN 3480 remains cargo-aircraft only at SoC <=30%, and the cap now extends to **UN 3481 / PI 966** batteries packed with equipment above 2.7 Wh. Shipping demonstration units at 50-60% charge is no longer compliant.
- **China export ports:** the Xiamen Port BESS sea-transport guide specifies **initial SoC <=30%** plus four-sided Class 9 placards; Shanghai and Lianyungang guidance commonly cites **20-50%**; Shandong advises below 50%.
- **United States:** proposed legislation (H.R. 9588) would mandate <=30%, and some terminals and P&I clubs already apply it contractually.
- **Cross-border rule:** apply the strictest limit along the route - loading port, flag state, transshipment and discharge port - and write it into the purchase order and pre-shipment inspection record.

A 5 MWh container leaving the factory at 50% SoC carries 2.5 MWh versus 1.5 MWh at 30%. That extra 1 MWh is not a saving: it raises peak heat release and can trigger rejection at a terminal with no safe way to discharge a sealed unit. Specify the discharge procedure, record measured SoC on the packing list at seal time, and keep dwell short (many suppliers recommend under 60 days).

## Engineer the Unit for the Voyage

Transport readiness belongs in the design review, not in the shipping paperwork:

1. **Model-specific UN 38.3 test summary** for the exact assembly shipped. A cell report does not automatically cover the assembled system, and an SDS is not a substitute.
2. **Thermal propagation documentation**; the Xiamen guide also calls for **IP66 or higher** battery packs, **IP55 or higher** enclosure, salt-spray and insulation reports, pressure-relief venting, external-short and reverse-current protection.
3. **CSC approval plate and structural check** for freight containers, with verified gross mass and certified lifting and securing points. Electrical certification does not replace CSC or SOLAS verified gross mass (VGM).
4. **Transport electrical state:** physically open series and parallel loops, power down PCS and monitoring, insulate HV ports, and prevent automatic reconnect or remote wake-up in transit.
5. **Internal restraint for maritime acceleration**, not just road braking: rigid racks, rated tie-downs, low centre of gravity, desiccant and door seals, plus shock and tilt indicators.

For break-bulk or flat-rack shipments, verify that **lashing belt hooks fully seat on D-rings** and that CTU hardpoints match the carrier's gear - incompatible hardware drove the 41 breakaways.

## The Document Pack That Gets Booked

Most booking rejections are document mismatches rather than illegal cargo. Prepare this pack per model and per shipment:

1. Correct **UN number and proper shipping name** agreed with the carrier at quotation stage.
2. **UN 38.3 test summary** matching the shipped cell/battery model.
3. **16-section Safety Data Sheet (SDS)** in English, with Section 14 transport data complete.
4. **Dangerous Goods Transport Document / shipper's declaration**, signed by a qualified DG professional, plus the **container/vehicle packing certificate** where applicable.
5. **Transport condition identification report** and, for UN 3480 in China, the export dangerous-goods packaging certificate (危包证); UN 3536 under SP 389 is generally exempt from conventional packaging certification but still requires maritime DG declaration.
6. **CSC approval certificate / container inspection certificate** and packing photograph evidence of internal restraint.
7. **Model-specific thermal runaway risk assessment** - increasingly requested by European carriers alongside UN 38.3.
8. **Measured SoC record** on the packing list, emergency contact and 24-hour technical response details, plus destination approvals and HS code confirmation.

## Budget for Weight, Permits and Demurrage

A modern 5 MWh container can weigh 35-45 tonnes, exceeding standard road and terminal assumptions. Low-bed trailers, heavy-lift quay handling, oversize/overweight permits and verified gross mass declarations must be confirmed for both origin and destination before signing an Incoterm. Rail to Europe under **RID** typically adds **5-10 days** to DG approval versus sea.

Demurrage is the most avoidable cost. From **1 April 2026**, Hapag-Lloyd applies **GBP 150 per unit per day** at London Gateway if a UN 3536 unit is not collected within **24 hours of discharge** (or gated in more than 24 hours before arrival). Four delayed 5 MWh units cost **GBP 600 per day** - GBP 1,800 for a three-day customs hold - before any storage or return freight. Align customs brokerage, heavy-haul slots and site readiness before the vessel sails.

## Road Transport: ADR 2025 and the ADR 2027 Split

For European inland delivery, **ADR 2025** is currently mandatory; **ADR 2027** enters into force on **1 January 2027** and becomes mandatory on **1 July 2027** after the transitional period. The biggest change for storage is the split of the CTU-installed battery entry: **UN 3536** becomes specifically lithium-ion, while lithium-metal (**UN 3563**) and sodium-ion (**UN 3564**) installed in cargo transport units get dedicated entries. CTUs will need **orange plates** showing both the hazard identification number and the UN number; new provisions cover hybrid batteries (SP 410) and damaged/defective batteries (SP 680). Update transport management templates, driver training and consignor instructions before mid-2027.

## Make Compliance a Contract Milestone

Transport compliance and destination approval are separate gates. **UL 9540 / UL 9540A** (North America), **CE** and EU Battery Regulation obligations, **AS/NZS 5139** (Australia) and local fire codes govern installation, not freight. Conversely, **IEC 62619**, **UN 38.3**, **GB/T 36276-2023**, **CE** and **IEC 60730** certifications do not authorise sea transport.

Before releasing a purchase order, require the supplier to confirm in writing: the UN classification and SoC ceiling, carrier DG pre-approval for the named route, the complete document pack, CSC and internal-restraint design, and the responsible party for destination certification and demurrage. Our [C&I battery cabinets](/products/ci-battery-cabinets) and [grid-scale BESS containers](/products/energy-storage-system) are engineered with transport electrical isolation, restraint and documentation built in from the design stage. [Contact our logistics and compliance team](/contact) for a route-specific pre-shipment review before your next order.
""",
}

ZH = {
    "category": "物流与合规",
    "title": "2026 储能集装箱海运与危险品运输合规指南：UN 3536 与 IMDG 42-24 修正案",
    "description": "面向储能项目开发商与 EPC 的出口运输实务指南：UN 编号判定、IMDG 42-24 甲板积载新规、SOC 碎片化要求、运输状态设计、单证清单、ADR 2027 变化及滞港成本控制。",
    "body": """储能项目出货，最常见的卡点不在产线，而在订舱、装箱和目的港提货：UN 编号填错、SOC 没记录、绑扎件与船方 D 型环不匹配，都可能让整柜货压在码头。自 **2026 年 1 月 1 日**起，国际海事组织 **《国际海运危险货物规则》第 42-24 修正案**强制实施，船公司对集装箱式储能（BESS）的预审明显收紧。本文按实操顺序拆解海运、公路与铁路的合规要点。

## 为什么运输已成为产品设计约束

新规背后是真实事故。美国国家运输安全委员会（NTSB）于 **2025 年 12 月**发布 *Genius Star XI* 轮火灾最终调查报告：2023 年 12 月 25 日与 28 日，该轮在北太平洋恶劣海况下，192 台 UN 3536 储能单元中有 **41 台**因绑扎带固定不当挣脱，箱体内部变形引发其中 3 台电池热失控，两次货舱火灾造成约 **380 万美元**损失。调查还发现，一台未挣脱的单元也出现货架导轨变形，说明按固定式地面应用设计的结构未必能承受海运颠簸。

因此，联合国**特殊规定 SP 389** 要求：电池必须牢固固定在货物运输组件内，防止短路、意外启动和显著位移，并具备过充、过放保护。储能柜应在设计阶段就按"可运输"验证，而不是出厂后再补单证。

## 先定 UN 编号，再谈报价

分类由物理形态决定，不由销售名称决定。编号错误会导致危险品申报作废、码头拒收。

| 货物形态 | 常用 UN 编号 | 核心约束 |
|---|---|---|
| 锂电池安装在货物运输组件中、对外供电（储能集装箱/集成撬块） | **UN 3536**，第 9 类，SP 389 | 需 CSC 合格牌照；IMDG 42-24 仅限甲板积载 |
| 单独运输的锂离子电池（纸箱/托盘） | **UN 3480**，第 9 类 | P903 / LP903，UN 规格包装，危包证 |
| 与设备同包或装在设备内的锂电池 | **UN 3481**，第 9 类 | 空运 PI 966 自 2026 年起须 SOC ≤30% |
| 钠离子电池及电芯（IMDG 42-24 新增） | **UN 3551 / UN 3552** | 独立条目，不得按锂电池笼统申报 |
| 安装在货运单元中的锂金属/钠离子电池（ADR 2027） | **UN 3563 / UN 3564** | 2027 年起从 UN 3536 拆分 |

内置电池簇、PCS 与辅助系统的整柜**[电网级储能系统](/products/energy-storage-system)**一般按 **UN 3536** 出运；散发电池模组给当地集成商则为 **UN 3480**；整柜出货的**[工商业储能柜](/products/ci-battery-cabinets)**须按货物运输组件定义与船司分类政策逐案确认，并在订舱前取得书面答复。

## IMDG 42-24 修正案改了什么

1. **UN 3536 积载类别由 A 改为 D**，并增加积载代码 **SW1、SW2**：2026 年 1 月 1 日起，储能集装箱**仅限货船甲板积载**，不得装入舱内，须远离热源与生活居住处所。这是对 *Genius Star XI* 事故的直接回应，过去可放舱内的灵活性已取消。
2. **LP903 大型包装**明确允许 UN 3090/3091/3480/3481/3551/3552 的多个大型电池或含大型电池的设备装入同一大宗包装，为重型电池组件提供了清晰合规路径。
3. 新增钠离子电池 **UN 3551 / UN 3552** 条目，钠电系统不能再按普通锂电池模糊申报。

UN 3536 仍禁止客船运输。由于甲板舱位有限且船司逐票审核，建议在合同交期确定前 **提前 2-3 周**提交 DG 预审材料并取得书面批准。

## SOC 是"拼图"：把 30% 写进合同条款

一个流传很广的误解是"IMDG 统一要求 UN 3536 荷电状态 ≤30%"。事实是：**IMDG 对 UN 3536 没有全球强制性 SOC 上限**，限制来自空运规则、港口指导意见、船司政策和各国拟议立法，且口径不一：

- **空运（IATA DGR 第 67 版，2026 年 1 月 1 日生效）**：UN 3480 仅限全货机且 SOC ≤30%；30% 上限新扩展至 **UN 3481 / PI 966** 中大于 2.7 Wh 的与设备同包电池，过去调试样机充到 50%-60% 再空运的做法已不合规。
- **国内港口**：厦门港《集装箱式锂电池储能系统海上安全运输指南》要求**起运电量 ≤30%**，箱体四面张贴第 9 类标牌及 UN 编号；上海海事建议 20%-50%，连云港指南建议 20%-50%，山东海事建议低于 50%。
- **美国**：《热失控减少法案》（H.R. 9588）拟强制运输 SOC ≤30%，部分码头与保赔协会已在合同层面执行 30%。
- **实操原则**：跨法域订单取**全程最严口径**（装货港、船旗国、中转港、卸货港），并把具体 SOC 上限写入采购合同与装船前检验记录。

账很好算：一台 5 MWh 储能柜以 50% SOC 出厂，船上携带 2.5 MWh；降到 30% 则为 1.5 MWh。少带的 1 MWh 不是损失，而是降低热失控峰值放热与拒收风险——密封柜到港后若被要求降 SOC，现场几乎没有安全处置手段。封箱时实测 SOC 并写入装箱单，同时尽量压缩港到港与堆场滞留时间（业内多建议不超过 60 天）。

## 按海运工况设计"可运输"的储能柜

1. **与实发型号一致的 UN 38.3 测试概要**：电芯报告不能自动覆盖电池系统总成，SDS 也不能替代测试概要。
2. **热失控阻隔与防护证据**：厦门港指南要求电池组 **IP66 及以上**、箱体 **IP55 及以上**，并提供盐雾、绝缘、热失控蔓延阻断检测报告；每个电池/电池组需有安全排气或防破裂设计、防外部短路装置，并联电池组需防反向电流装置（二极管/熔断器）。
3. **CSC 安全合格牌照与结构校核**：符合 CSC 公约的箱体需有有效检验合格证书、最大总质量标识及经核定的吊装与系固点；电气认证不能替代 CSC 或 SOLAS 载货Verified Gross Mass（VGM）申报。
4. **运输电气状态**：串并联回路物理断开，PCS 与监控设备完全断电，高压端口绝缘防护，并确认运输途中不会因远程唤醒或自动重连上电。
5. **内部绑扎按海运加速度校核**：刚性支架、额定紧固件、低重心、干燥剂与门封盐雾防护，配冲击/倾斜指示标签作为到货验收依据。

NTSB 的绑扎教训同样适用于出口商做散杂货或框架箱运输：必须确认**绑扎带挂钩完全卡入 D 型环**，且柜体受力点与船方索具兼容——硬件不匹配正是 41 台单元挣脱的关键原因。

## 船公司真正认的单证包

多数拒收是单证不一致，而非货物违法。按型号、按航次准备：

1. 报价阶段与船司书面确认的 **UN 编号与运输专用名称**。
2. 与实发电芯/电池型号匹配的 **UN 38.3 测试概要**。
3. 英文 **16 项完整 SDS（MSDS）**，第 14 部分运输信息齐全。
4. 由合格危险品人员签署的**危险品运输声明（DGD）**，以及适用时的**集装箱装箱证明书**。
5. **货物运输条件鉴定书**；UN 3480 单独电池出口还需**危包证**（出境危险货物运输包装使用鉴定结果单），UN 3536 按 SP 389 通常免办常规危包证，但仍须海事危申。
6. **CSC 箱体检验证书**与内部固定、配重均衡的实物照片。
7. **针对具体型号的热失控风险评估报告**——欧洲船司在 2026 年越来越常与 UN 38.3 一并索要，通用模板不予接受。
8. 装箱单上**实测 SOC 记录**、24 小时应急联络方式、目的港清关与 HS 编码确认。

## 重量、超限许可与滞港费要算进成本

一台 5 MWh 储能集装箱自重常达 35-45 吨，超出普通常规箱与底盘的假设。低平板车、码头重吊、超限超重许可与 VGM 申报，必须按贸易术语在起运地和目的地双向确认；中欧铁路运输适用 **RID**，DG 审批通常比海运再增加 **5-10 天**。

滞港费是最容易避免的支出。赫伯罗特自 **2026 年 4 月 1 日**起在伦敦 gateway 码头对 UN 3536 执行：卸船后 **24 小时内**未提离，或抵港前超过 24 小时进闸，按**每台每天 150 英镑**计收。若 4 台 5 MWh 集装箱因清关延误压港 3 天，仅此项即 **1,800 英镑**，尚不含堆存与回运费用。开船前把清关代理、重型拖车档期与现场吊装条件全部锁定。

## 欧洲内陆运输：ADR 2025 与 ADR 2027 拆分

欧洲公路段目前执行 **ADR 2025**；**ADR 2027** 于 **2027 年 1 月 1 日**生效，过渡期至 **2027 年 6 月 30 日**后强制。与储能最相关的变化是货运单元内置电池条目拆分：**UN 3536** 专指锂离子电池，锂金属（**UN 3563**）与钠离子（**UN 3564**）各自独立编号；运输单元须悬挂含危险识别编号与 UN 编号的**橙色标牌**，并新增混合电池（SP 410）与损坏/缺陷电池（SP 680）条款。建议在 2027 年中之前完成 TMS 模板、驾驶员培训与托运人作业指导书更新。

## 把合规写进采购里程碑

**运输合规与目的国准入是两道独立的门**。UL 9540 / UL 9540A（北美）、CE 与欧盟电池法规、AS/NZS 5139（澳大利亚）及当地消防规范属于安装准入，一份干净的海运单证并不能替代；反过来，**IEC 62619、UN 38.3、GB/T 36276-2023、CE、IEC 60730** 等产品认证也不自动授予海运资格。

下达采购订单前，要求供应商书面确认五项：UN 分类与 SOC 上限、指定航线的船司 DG 预审、完整单证包、CSC 与内部固定设计，以及目的国认证与滞港费用的责任划分。我们的**[工商业储能柜](/products/ci-battery-cabinets)**与**[电网级储能集装箱](/products/energy-storage-system)**在设计阶段即内置运输电气隔离、结构约束与合规文档包。[联系我们的物流与合规团队](/contact)，在下一批订单发运前完成航线专项预审。
""",
}
