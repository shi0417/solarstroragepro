# -*- coding: utf-8 -*-
"""C&I BESS fire-code permitting & siting article (EN + ZH)."""

SLUG = "ci-bess-fire-code-permitting-indoor-rooftop-siting-2026"
DATE = "2026-12-28"
READ_TIME = 11
TAGS = ["BESS", "C&I Energy Storage", "Fire Code", "NFPA 855", "IFC 1207", "Permitting"]

EN = {
    "category": "Fire Safety & Compliance",
    "title": "C&I BESS Fire Code & Permitting in 2026: Indoor, Rooftop and Outdoor Siting Under IFC 1207, NFPA 855-2026 and GB/T 51048-2025",
    "description": "Product certification does not equal an installation permit. A 2026 B2B guide to IFC 1207 maximum allowable quantities, NFPA 855-2026 HMA and UL 9540A Edition 6, rooftop and parking-garage rules, and China's GB/T 51048-2025 siting ban.",
    "body": """A commercial battery cabinet can be fully listed, CE-marked and IEC 62619 certified and still be refused a permit at plan review. In 2026, the binding constraint on most **C&I battery energy storage** projects is not cell chemistry or $/kWh - it is **where the cabinet can legally be placed** and what fire evidence the local authority having jurisdiction (**AHJ**) demands for that location.

This guide helps EPCs, developers and industrial buyers specifying **100-500 kWh C&I storage cabinets** separate product certification from installation approval, understand the 2026 code shift, and choose a permittable layout in North America or China.

## 1. Product Listing Is Not an Installation Permit

Two regulatory layers govern every stationary BESS:

- **Product safety:** IEC 62619, UN38.3, IEC 60730, CE and, in North America, UL 1973 and UL 9540 - whether the equipment itself is safely engineered.
- **Installation:** IFC Chapter 12 (Section 1207), NFPA 855, NEC Article 706 and local codes - whether *that equipment, in that room, at that spacing, with those suppression systems*, may operate.

AHJs - fire marshals and building departments, or both FDNY and DOB in New York - administer the second layer. A UL 9540 listing does not waive **maximum allowable quantities (MAQ)**, separation, hazard mitigation analysis or annual permits; conversely, no fire design can rescue an unlisted cabinet. Ignoring the approval path is the most common cause of a three-to-nine-month schedule slip.

## 2. The 2026 Code Shift: 600 kWh Today, 20 kWh on the Horizon

Under **2024 IFC 1207.5 / Table 1207.5**, the prescriptive MAQ for lithium-ion ESS is **600 kWh per fire area**; flow batteries share that figure, capacitors and other electrochemical ESS are capped at **20 kWh**, and unnamed technologies at **200 kWh**. Section 1207.5.1 further requires **groups <= 50 kWh** with **3 ft (914 mm)** clearance between groups and from room walls, unless the fire code official approves alternatives based on large-scale fire testing.

Exceeding 600 kWh is possible, but **IFC 1207.5.2 Exception 1 requires both an approved hazard mitigation analysis (HMA) and large-scale fire testing** - the "and" is deliberate. Mayfield Renewables' July 2026 analysis projects that the **2027 IFC** could align with NFPA 855-2026 and cut lithium-ion MAQ to **20 kWh per fire area**, a thirty-fold reduction. Treat that as a forecast, not adopted code: only your jurisdiction's enacted edition is enforceable, and local amendments diverge (Virginia deletes Table 1207.5).

**NFPA 855-2026** (published 20 August 2025, effective 9 September 2025) shows the direction: it removed the threshold that triggered HMA only for large sites, making a **project-specific HMA** the default; moved fire and explosion testing into Section 9.2 with **Annex G.11 large-scale fire test (LSFT)** guidance including active ignition and open-door tests; and elevated **NFPA 69 explosion prevention / combustible concentration reduction (CCR)** over NFPA 68 venting. HMA is site-specific engineering - typically **a few thousand to tens of thousands of USD** even for a small project - not a generic template.

## 3. Placement Decision Matrix

| Placement | Code trigger (2024 IFC / NFPA 855-2026) | Detection & suppression | Practical consequence for C&I buyers |
|---|---|---|---|
| **Outdoor ground-mounted cabinet** | 600 kWh MAQ per fire area; 10 ft (3 m) vegetation clearance (1207.5.7) and 10 ft from means of egress (1207.5.8) | Smoke/thermal/off-gas detection inside cabinet; water cooling and approved suppression per listing | Lowest approval risk and fastest route for 100-500 kWh; needs land, flood and vehicle-impact protection |
| **Indoor dedicated battery room** | 50 kWh groups / 3 ft spacing prescriptively; 600 kWh per fire area; occupied-building limits apply | Automatic smoke or radiant-energy detection (1207.5.4), transmission to central/proprietary station, rated suppression and exhaust | Space-hungry; a 233 kWh cabinet needs HMA or tested separation; fire-rated walls and egress upgrades common |
| **Open parking garage** | Radiant energy-sensing fire detection required (1207.5.4); location and elevation restrictions (1207.5.3) | Radiant-energy detection plus sprinkler / enclosure protection; no exhaust into occupied levels | Attractive for EV-charging sites but among the strictest AHJ reviews |
| **Rooftop** | Radiant energy-sensing detection (1207.5.4); roof access, structural load and firefighter access rules | Same as open garage plus wind-driven exhaust and fall/access safety | Legal in many IFC jurisdictions, but rooftop placement is **explicitly prohibited** for Li-ion station rooms and prefab cabins in China |

## 4. Worked Example: Three 233 kWh Cabinets and the 600 kWh Wall

A Mayfield Renewables San Diego project shows the arithmetic: three **233 kWh** cabinets total **699 kWh**, 99 kWh over the 600 kWh fire-area MAQ. To avoid an HMA, the design was split into **two fire areas** - one cabinet (233 kWh) indoors, two (466 kWh) outdoors. Each stayed under 600 kWh, but the indoor unit triggered its own room-level spacing, detection and egress requirements.

For the same 699 kWh, three cleaner routes exist:

1. **Right-size to two cabinets** (2 x 233 = 466 kWh or 2 x 250 = 500 kWh) in one outdoor fire area, within SolarStoragePro's [C&I battery storage cabinet](/products/ci-battery-cabinets) range.
2. **Keep three cabinets outdoors** and fund an HMA backed by a configuration-matched UL 9540A LSFT report to justify reduced separation.
3. **Split into two rated fire areas** with a fire barrier and independent egress where rated construction is cheaper than an HMA.

Ordering cabinets before fire-area boundaries, cable penetrations and crane access are fixed is the fastest way to invalidate a permit application.

## 5. UL 9540A Edition 6: What the Report Must Actually Prove

**ANSI/CAN/UL 9540A:2026 (Edition 6), issued 13 March 2026**, rewrote Section 10 to add a standardized **installation-level large-scale fire test** aligned with NFPA 855 Annex G.11, and removed the unit-level test requirement for non-residential BESS. Tests run at **100% SoC with real modules in the final installed configuration**, igniting vent gas along its flow path. Termination requires all flames out, internal temperature below **100 °C for three consecutive hours**, cooling target units, **12 hours of post-water-shutoff monitoring** where water suppression is used, and **24 extra hours** for stacked arrangements.

Two buyer cautions matter more than a "passed" headline:

- **Scope beats logo.** Two "UL 9540A reports" may differ radically: one holds only cell/module data, another installation-level LSFT. Compare cell capacity, rack layout, spacing, cooling, venting, deflagration relief, detection and suppression assumptions line by line against the quoted configuration.
- **Mitigation assumptions travel with the report.** Active-suppression results do not prove a passive design; standalone-cabinet tests do not prove back-to-back placement. With LSFT estimated at **USD 0.5-2 million** and months of lead time, older reports will circulate - ask for a documented gap analysis, not a blanket rejection.

UL 9540A is a **test method, not product certification or site approval**: it supplies the data behind the HMA and the AHJ's separation decision.

## 6. Detection, Ventilation and Explosion Control Are Location-Specific

Indoor and semi-enclosed placements change the failure physics. A single smoke detector is no longer sufficient: AHJs expect **layered detection** combining smoke, rack-level temperature and **off-gas / combustible gas (H2, CO, VOC)** sensing, since off-gas typically precedes visible smoke by minutes. Alarms must transmit to a central, proprietary or remote station per NFPA 72 and interlock with emergency stop, ventilation and suppression.

Under NFPA 855-2026, **mechanical exhaust must keep combustible gas below 25% LFL** in normal and alarm modes, discharging outdoors away from intakes, exits and ignition sources; ducts must not cross unrelated fire compartments. **NFPA 69 CCR** or performance-based explosion control takes priority over venting alone, and fire-rated barriers plus controlled burn-out ("deflagration, not propagation") are accepted for outdoor cabinets when spacing is supported by test data.

**Open parking garages and rooftops** additionally require **radiant energy-sensing fire detection** under IFC 1207.5.4. In New York City, approval is a two-agency process: **FDNY Certificate of Approval** under Fire Code §608 / 3 RCNY §608-01, **DOB construction permit** with full plan review (no self-certification), and an **FDNY permit** for indoor systems or outdoor systems above **20 kWh**, renewed annually after commissioning inspection including emergency-stop testing. A Certificate of Fitness holder must supervise installation and commissioning; Local Law 55 of 2024 adds EV-charging mandates to garages.

## 7. China's Different Answer: GB/T 51048-2025 and the 2026 Construction Code

Chinese buyers cannot copy a US rooftop or basement layout. **GB/T 51048-2025** (approved 10 December 2025, effective **1 April 2026**, replacing GB 51048-2014) states that Li-ion and Na-ion **battery rooms and prefab cabins shall not be located underground, semi-underground or on rooftops** ("不应设置于地下、半地下及屋顶"). It also sets indoor cabinet height **<= 2,400 mm**, maintenance aisle **>= 800 mm**, front-to-front **2,000 mm**, front-to-wall **1,600 mm**, outdoor cabin spacing **>= 3 m** and 5 m from oil-containing equipment; adjacent (zero-gap) prefab layouts are capped at **50 m²** single-layer or **25 m²** two-layer.

The new **Specification for Construction and Operation of Electrical Energy Storage Systems** (published 27 May 2026, effective **1 September 2026**) tightens Class A/B (甲/乙) layout: single device **<= 5 MWh**, indoor fire compartment **<= 250 m²**, storage unit **<= 10 MWh**, **4.00 h fire walls**, **2.00 h floors** and **>= 2 exits**. Outdoor grouped layouts (<= 50 MWh or <= 1,500 m²) require **>= 12 m** between groups and **>= 4 m** between cabins, or a 4.00 h firewall extending 1 m beyond the equipment outline. Acceptance runs in four stages: **construction, grid connection, trial operation, final completion**.

| Dimension | North America (IFC 1207 / NFPA 855-2026) | China (GB/T 51048-2025 + 2026 construction spec) |
|---|---|---|
| Prescriptive indoor quantity | 600 kWh/fire area (2024 IFC); 20 kWh projected for 2027 IFC | Fire compartment <= 250 m²; storage unit <= 10 MWh; single device <= 5 MWh (Class A/B) |
| Basement / rooftop | Restricted by elevation and AHJ review; rooftop and open garage permitted with radiant detection | **Underground, semi-underground and rooftop prohibited** for Li-ion/Na-ion battery rooms and prefab cabins |
| Separation | 3 ft / 914 mm between 50 kWh groups; reducible with LSFT data | >= 3 m outdoor cabins; >= 4 m in grouped layout; 4.00 h walls / 2.00 h floors |
| Approval evidence | UL 9540 listing + UL 9540A LSFT + project HMA + AHJ permits | Fire design review + construction / grid-connection / trial / completion acceptance |

## 8. The AHJ Permit Package: Nine Documents That Control Your Schedule

1. **Adopted code edition confirmation** - written confirmation of the IFC/NFPA 855 edition and local amendments in force at the site.
2. **System listing and nameplate data** - UL 9540 (or IEC/CE/GB equivalents for the market), plus rated **nameplate** rather than usable kWh.
3. **UL 9540A report** - edition, test levels, full configuration sheet and mitigation assumptions, with a gap analysis if not Edition 6.
4. **Project-specific HMA** - single-failure thermal runaway, off-gas and deflagration consequences, signed by a qualified fire protection engineer.
5. **Fire-area and separation drawings** - walls, ratings, penetrations, egress, vegetation and egress clearances.
6. **Detection, suppression, exhaust and CCR design** - sensor types, alarm transmission, water supply duration and exhaust discharge path.
7. **Electrical safety package** - NEC 706 / local equivalent disconnecting means, emergency stop, grounding and signage.
8. **Emergency response plan** - site map, firefighter access, hazard labels and owner/operator 24/7 contact.
9. **Commissioning and inspection record** - emergency-stop test, detector proof test, as-built drawings and insurer (e.g. FM Global) alignment.

## 9. Specify a Permittable Cabinet, Not Just a Cheap kWh

The 2026 market rewards suppliers who can hand an EPC a **coherent approval package**, not just a cell spec. Verify that the cabinet's certified configuration matches the exact rack count, cooling layout, PCS placement and spacing you intend to build, and that the supplier can supply **IEC 62619, UN38.3, GB/T 36276-2023, CE and IEC 60730** documentation alongside market-specific fire-test evidence.

**Planning a 100-500 kWh C&I storage project in a building, parking garage or tight industrial yard?** Send us your site layout, available fire areas and target jurisdiction. Our engineering team will check the placement against the locally adopted fire code, flag HMA or separation triggers early, and propose a permit-ready [C&I battery cabinet](/products/ci-battery-cabinets) or [integrated energy storage system](/products/energy-storage-system). [Contact SolarStoragePro](/contact) to start the code review before you place the order.
""",
}

ZH = {
    "category": "消防安全与合规",
    "title": "2026 工商业储能消防与报建指南：室内、屋顶与户外布置如何满足 IFC 1207、NFPA 855-2026 与 GB/T 51048-2025",
    "description": "产品认证不等于安装许可。面向 EPC 与项目开发商的 2026 合规实务：600 kWh / 20 kWh 容量门槛、HMA 与 UL 9540A 第六版证据、屋顶与车库布置差异，以及国标对地下与屋顶的明确禁令。",
    "body": """一台工商业储能柜可以完成 IEC 62619、UN38.3、CE 等全部产品认证，却依然在消防图审环节被退回。到 2026 年，决定大多数**工商业储能项目**能否落地的约束，往往不是电芯化学体系或每千瓦时报价，而是**设备究竟能放在哪里**，以及当地消防主管机构（**AHJ**）针对该位置要求提交哪些证据。

本文面向 EPC、项目开发商与工商业业主，围绕 **100-500 kWh 工商业储能柜**，把产品认证与安装审批两条线拆开，给出北美与中国两套布置决策框架。

## 1. 产品认证 ≠ 安装许可

固定式储能同时受两层监管约束：

- **产品安全层**：IEC 62619、UN38.3、IEC 60730、CE，北美市场还需要 UL 1973、UL 9540。回答的是"设备本身是否安全"。
- **安装审批层**：IFC 第 12 章（1207 节）、NFPA 855、NEC 706 以及各州、各市地方消防与建筑规范。回答的是"**这台设备放在这个房间、按这个间距、配这套消防系统，是否允许运行**"。

审批权在消防局、建委等 AHJ 手中，纽约等地甚至需要 FDNY 与 DOB 双线审批。UL 9540 认证并不能豁免**最大允许储量（MAQ）**、防火间距、危害缓解分析（HMA）或年度许可；反过来，再漂亮的消防设计也救不了一台缺乏有效系统认证的设备。只算设备预算、不算报建路径，是工期延误三到九个月最常见的原因。

## 2. 2026 规范拐点：当下 600 kWh，未来或降至 20 kWh

按 **2024 版 IFC 1207.5 及表 1207.5**，锂离子储能每个**防火分区**的预设最大允许量为 **600 kWh**；液流电池同为此值，电容器及其他电化学储能为 **20 kWh**，未列明电池技术为 **200 kWh**。1207.5.1 还要求电化学储能按**不超过 50 kWh 分组**，组间以及组与房间墙体之间保持 **3 英尺（914 mm）** 间距，除非消防官员依据大规模火灾测试数据批准替代方案。

超过 600 kWh 并非绝对不可行，但 **IFC 1207.5.2 例外 1 要求同时提供经批准的危害缓解分析（HMA）与大规模火灾测试**，这里的"和"是硬性并列条件。Mayfield Renewables 于 2026 年 7 月的分析预计，**2027 版 IFC** 可能向 NFPA 855-2026 靠拢，把锂离子 MAQ 从 600 kWh 大幅下调至 **20 kWh/防火分区**——这是行业分析预测，而非已生效条文，务必以项目属地正式采纳的版本为准（例如弗吉尼亚州直接删除了表 1207.5）。

**NFPA 855-2026** 于 2025 年 8 月 20 日发布、9 月 9 日生效，代表了明确方向：取消了原先仅对大容量项目触发 HMA 的门槛，使**项目专属 HMA** 成为绝大多数储能安装项目的默认前置文件；将火灾与爆炸测试移入第 9.2 节，并新增附录 **G.11 大规模火灾测试（LSFT）** 指引，包含主动点火与开门测试；防爆策略从依赖 NFPA 68 泄压，转向以 **NFPA 69 可燃浓度降低（CCR）** 与主动预防为主。HMA 是按项目现场条件编制的专项工程文件，即便小项目也通常需**数千至数万美元**，不能套用通用模板。

## 3. 布置方式决策矩阵

| 布置方式 | 规范触发条件（2024 IFC / NFPA 855-2026） | 探测与灭火 | 对工商业买方的实际影响 |
|---|---|---|---|
| **户外地面柜** | 每防火分区 600 kWh；可燃植被 10 ft（3 m）净距（1207.5.7），距安全出口 10 ft（1207.5.8） | 柜内烟感/温感/可燃气体探测，按认证配置水冷却与灭火 | 审批风险最低、周期最短，适合 100-500 kWh；需考虑用地、防洪与防撞 |
| **室内专用电池间** | 按 50 kWh 分组、3 ft 间距预设；每防火分区 600 kWh；有人建筑另有限制 | 自动烟感或辐射能探测（1207.5.4），信号上传消防控制/集中站，配灭火与排风 | 占地大，单台 233 kWh 柜即可能触发 HMA 或测试化间距；常需防火隔墙与疏散改造 |
| **敞开式停车库** | 要求辐射能火灾探测（1207.5.4）；受位置与标高限制（1207.5.3） | 辐射能探测 + 喷淋/柜体灭火，废气不得排入人员区域 | 与充电桩场景契合，但属于 AHJ 审查最严的布置之一 |
| **屋顶** | 辐射能探测（1207.5.4）、屋面通道及消防救援要求 | 同敞开式车库，另加排风与屋面作业安全 | 多数 IFC 辖区可依法审批，但中国对锂电储能站房与预制舱**明确禁止屋顶布置** |

## 4. 算例：三台 233 kWh 柜与 600 kWh 红线

Mayfield Renewables 在圣迭戈的一个项目很说明问题：三台 **233 kWh** 柜合计 **699 kWh**，超出 600 kWh 防火分区上限 99 kWh。业主希望避免 HMA 成本，最终把系统拆成**两个防火分区**：一台（233 kWh）放室内、两台（466 kWh）放室外，每个分区均低于 600 kWh，但室内那一台又额外引出房间间距、探测与疏散要求。

对国内或欧洲买家，同样 699 kWh 通常有三条更清爽的路径：

1. **优化为两台柜**（2 × 233 kWh = 466 kWh，或 2 × 250 kWh = 500 kWh），集中在单个户外防火分区，落在 SolarStoragePro [工商业储能柜](/products/ci-battery-cabinets) 的典型容量区间内。
2. **三台全户外布置**，投入 HMA 并配齐与实物配置一致的 UL 9540A 大规模火灾测试报告，以论证缩小间距。
3. **用耐火隔墙拆成两个防火分区**，各自独立疏散；在用地受限、但土建分隔比 HMA 更划算时适用。

最不可取的做法是先下单三台柜，再让消防工程师"想办法把许可办下来"。防火分区边界、电缆防火封堵与吊装通道都属于土建前置条件，设备进场后再改代价极高。

## 5. UL 9540A 第六版：报告究竟要证明什么

**ANSI/CAN/UL 9540A:2026（第 6 版）于 2026 年 3 月 13 日发布**，改写第 10 节，纳入与 NFPA 855 附录 G.11 衔接的**安装级大规模火灾测试**，并取消非住宅 BESS 的单元级测试强制要求。测试采用 **100% SOC、真实模组、最终安装配置**，点火源沿热失控产气流动路径布置。终止条件包括：明火全部熄灭、触发区域内部温度连续 **3 小时低于 100 ℃**、目标单元温度持续下降，采用水灭火时需**停水后再监测 12 小时**，堆叠布置还需**额外观察 24 小时**。

买方要盯住两点，比"是否通过"更重要：

- **测试范围比机构 Logo 更关键。** 两家供应商都可能递给你一份名为"UL 9540A 报告"的文件，但一份只有电芯与模组级数据，另一份包含安装级 LSFT。务必逐行核对电芯容量、模组与机架排布、柜间距、冷却、泄压、探测与灭火假设，并与报价配置完全对齐。
- **缓解措施假设随报告生效。** 开启主动灭火取得的结论，不能证明被动方案；单柜测试不能证明背靠背或贴墙布置。业界估算 LSFT 单次成本约 **50 万-200 万美元**、周期数月，因此旧版报告仍会长期流通——应要求书面差距分析，而非一刀切拒收。

UL 9540A 是**测试方法**，既不是产品认证，也不是现场审批结论；它为消防工程师编制 HMA、为 AHJ 确定间距提供数据支撑。

## 6. 探测、通风与防爆必须按位置定制

室内与半封闭空间会改变失效演化逻辑。单一烟感已远远不够，主流 AHJ 要求**多层探测**：烟感、机架级温感，以及**热失控产气 / 可燃气体（H2、CO、VOC）** 探测——产气通常比可见烟雾早数分钟出现。报警须按 NFPA 72 上传集中或远端监控站，并与紧急停机、排风、灭火联动。

NFPA 855-2026 下，**机械排风需在正常与报警工况下将可燃气体维持在 25% LFL 以下**，排风口引向远离新风口、出入口与点火源的室外安全区，排风管道不得穿越无关防火分区；**NFPA 69 CCR** 或性能化防爆方案优先于单纯泄压。对户外柜，在测试数据支持间距的前提下，"受控燃尽、不跨单元蔓延"也是可接受的工程策略。

对于**敞开式停车库与屋顶安装**，IFC 1207.5.4 明确要求增设**辐射能火灾探测**。纽约市则实行双部门审批：设备须取得 **FDNY 批准证书（Certificate of Approval，Fire Code §608 / 3 RCNY §608-01）**，安装须取得 **DOB 施工许可**（完整图审，不接受专业人员自认证），室内系统及总容量超过 **20 kWh** 的户外系统还须办理 **FDNY 场地许可**、通过含紧急停机测试的调试检查并每年续期，安装与调试现场须有持 **Certificate of Fitness** 人员负责。Local Law 55 of 2024 又对车库充电桩提出配建比例要求，使"光储充"更具吸引力，也更依赖报建能力。

## 7. 中国的另一套答案：GB/T 51048-2025 与 2026 建设运行规范

国内项目不能照搬美国屋顶或地下室方案。**GB/T 51048-2025《电化学储能电站设计标准》** 于 2025 年 12 月 10 日批准发布、**2026 年 4 月 1 日实施**（替代 GB 51048-2014），明确规定锂离子、钠离子电池**储能电池室与电池预制舱不应设置于地下、半地下及屋顶**。同时规定室内电池柜（架）高度不宜超过 **2400 mm**，维护通道净宽不小于 **800 mm**，柜正面至柜正面 **2000 mm**、柜正面至墙 **1600 mm**；室外预制舱间距不宜小于 **3 m**，含油设备与锂电预制舱间距不小于 **5 m**；毗邻（零间距）布置时单层区域总占地不超过 **50 m²**、双层不超过 **25 m²**。

新发布的**《电力储能系统建设运行规范》**（2026 年 5 月 27 日发布、**9 月 1 日实施**）对甲、乙类储能进一步细化：单个储能装置额定能量不宜超过 **5 MWh**，户内甲乙类防火分区不大于 **250 m²**，储能单元不超过 **10 MWh**，防火墙不低于 **4.00 h**、楼板不低于 **2.00 h**，每个防火分区安全出口不少于 2 个。户外成组布置（总能量不超过 50 MWh 或占地不超过 1500 m²）时，组间距不小于 **12 m**、组内集装箱间距不小于 **4 m**，或采用超出设备外轮廓 1 m 的 4.00 h 防火墙分隔。验收按**建设工程验收 → 并网验收 → 试运行验收 → 竣工验收**分阶段推进。

| 维度 | 北美（IFC 1207 / NFPA 855-2026） | 中国（GB/T 51048-2025 + 2026 建设运行规范） |
|---|---|---|
| 室内预设容量 | 600 kWh/防火分区（2024 IFC）；2027 版或降至 20 kWh | 甲乙类防火分区 <= 250 m²；储能单元 <= 10 MWh；单装置 <= 5 MWh |
| 地下室 / 屋顶 | 受标高与 AHJ 审查约束，屋顶与敞开车库经论证可用 | **锂电/钠电电池室与预制舱禁止地下、半地下及屋顶布置** |
| 防火间距 | 50 kWh 分组间 3 ft / 914 mm，可用 LSFT 数据缩减 | 室外舱 >= 3 m，成组 >= 4 m；防火墙 4.00 h / 楼板 2.00 h |
| 审批证据 | UL 9540 + UL 9540A LSFT + 项目 HMA + AHJ 许可 | 消防设计审查 + 建设/并网/试运行/竣工四阶段验收 |

## 8. 报建资料清单：决定工期的九份文件

1. **属地规范版本确认**——书面确认项目所在地已采纳的 IFC / NFPA 855 版本及地方修订。
2. **系统认证与铭牌参数**——对应市场的 UL 9540 或 IEC/CE/GB 证书，按**额定（铭牌）能量**而非可用能量核算。
3. **UL 9540A 报告**——版本、测试层级、完整配置清单与缓解假设；非第 6 版须附差距分析。
4. **项目专属 HMA**——覆盖单单元热失控、产气与爆燃后果，由具备资质的消防工程师签署。
5. **防火分区与间距图纸**——墙体耐火极限、管线封堵、疏散出口、植被与出口净距。
6. **探测、灭火、排风与 CCR 设计**——探测器类型、报警上传、消防供水时长与排风排放路径。
7. **电气安全资料**——NEC 706 或当地等效的断开装置、急停、接地与警示标识。
8. **应急响应预案**——现场平面图、消防救援通道、危险标识与 24 小时运维联系人。
9. **调试与验收记录**——急停测试、探测器联动测试、竣工图及保险公司（如 FM Global）要求对齐。

## 9. 选"可报建"的柜子，而不只是便宜的 kWh

2026 年的市场奖励的是能向 EPC 交付**完整合规证据包**的供应商，而不只是漂亮的电芯参数。请核实认证覆盖的柜体配置是否与实际排布、冷却方案、PCS 位置及间距完全一致，并确认供应商可同步提供 **IEC 62619、UN38.3、GB/T 36276-2023、CE、IEC 60730** 文件与目标市场的消防测试数据。

**正在为厂房、停车库或紧凑工业园区规划 100-500 kWh 工商业储能？** 把总平面图、可用防火分区与目标审批属地发给我们，工程团队将在下单前完成布置合规预判，提前识别 HMA 与间距触发条件，并给出可直接报建的 [工商业储能柜](/products/ci-battery-cabinets) 或 [一体化储能系统](/products/energy-storage-system) 方案。[联系 SolarStoragePro](/contact) 启动消防与报建评审。
""",
}
