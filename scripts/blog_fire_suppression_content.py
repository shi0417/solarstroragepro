# -*- coding: utf-8 -*-
"""Content for the BESS fire suppression & detection system design article."""

SLUG = "bess-fire-suppression-detection-system-design"
DATE = "2026-12-20"
READ_TIME = 11
TAGS = ["BESS", "Fire Suppression", "UL 9540A", "NFPA 855", "Off-Gas Detection", "Energy Storage"]

EN = {
    "category": "Engineering Design",
    "title": "BESS Fire Suppression & Detection: A Design Guide from UL 9540A to Commissioning",
    "description": "An engineering guide to battery storage fire protection: how UL 9540A test data drives NFPA 855 design, off-gas detection, water-versus-clean-agent selection, worked water-supply sizing, deflagration venting, and a commissioning checklist.",
    "body": """Specifying a battery energy storage fire system is not a matter of bolting on a clean-agent cylinder. A lithium-ion BESS fire has three distinct hazards - propagating thermal runaway, explosive off-gas accumulation, and reignition hours or days later - and no single suppression agent addresses all three. This guide walks an EPC or system integrator through the performance-based design logic that NFPA 855 and UL 9540A now demand, with the arithmetic and a commissioning checklist you can take to the AHJ.

## Start With the Objective: Cooling, Not Extinguishing

Conventional fire protection aims to extinguish flame. BESS protection aims to **stop cell-to-cell propagation** and **prevent explosive gas buildup**. Water is the workhorse precisely because it removes heat - the one thing that matters, since thermal runaway is driven by heat the cell generates itself. A clean agent or inert gas knocks down visible flame without cooling the cells, so reignition frequently follows within minutes once the gas disperses. Treat water as a **coolant**, not an extinguishant, and size the supply for sustained application measured in hours, not a quick knockdown.

Three hazards need three separate measures:
1. **Thermal runaway propagation** - heat from one cell drives its neighbour past the runaway threshold; controlled by spacing, barriers and cooling.
2. **Flammable gas release** - gas vented before any flame creates an explosive atmosphere inside a sealed enclosure; controlled by detection and ventilation or venting.
3. **Prolonged reignition** - the unit can reignite days after appearing extinguished; controlled by sustained cooling and a monitoring plan.

## UL 9540A Is the Price of Admission

NFPA 855 is performance-based: the design rests on the manufacturer's **UL 9540A** large-scale fire test report, not on prescriptive tables alone. UL 9540A is a test *method*, not a pass/fail listing. It produces the evidence the AHJ and insurer need, across four tiers:
- **Cell level** - induces runaway by heating, overcharge or nail penetration; measures onset temperature, surface temperature, vent pressure and off-gas composition.
- **Module level** - does a failing cell cascade to neighbours? Outputs include heat flux (kW/m2) and peak casing temperature.
- **Unit level** - a fully populated rack, often with suppression disabled, to see the worst case: heat release rate, radiant flux to adjacent racks, total gas volume.
- **Installation level** - the real arrangement with active sprinklers, validating that the system prevents container breach and limits spread.

Each tier that demonstrates **non-propagation** can relax a requirement at the next tier up - tighter spacing, smaller barriers, less onerous suppression. The 2026 revision aligns the large-scale method with NFPA 855 guidance and leans harder on large-scale fire testing. Ask for the report on the *specific* product bid; the report on a similar product is not your report.

## Detection: Off-Gas Warning Before Smoke

Thermal runaway releases flammable gas before visible smoke or flame, so gas detection is the earliest actionable signal - commonly **10 minutes ahead** of smoke or thermal detectors. Design to gas behaviour, not device convenience:
- **Hydrogen (H2)** - electrolyte decomposition marker; alarm around **50 ppm**.
- **Carbon monoxide (CO)** - runaway precursor; alarm around **25 ppm**.
- **Aspirating smoke detection (ASD)** - catches particulate before visible smoke develops.
- **BMS telemetry** - cell-level voltage/temperature anomalies tie directly into the safety sequence.

Sensors sit at **high level** where light gases collect. The detector must drive a defined chain - stop charge/discharge, open the main DC contactor, switch HVAC to continuous exhaust, warn operators, and actuate cooling. Commissioning must prove the whole sequence fires, not just that each device works in isolation. Note that USFA guidance warns there may be no reliable visual, thermal or portable-meter indication confirming battery involvement in a room fire - which is why continuous remote monitoring to a control room beats a handheld reading taken at the scene.

| Detection layer | What it catches | Typical trigger | Where it mounts |
|---|---|---|---|
| H2 / CO gas | Earliest chemical precursor | ~50 ppm H2 / ~25 ppm CO | High level, gas collection zones |
| Aspirating smoke | Pre-visible particulate | Optical threshold | Ceiling, uniform coverage |
| Thermal / thermal imaging | Abnormal cell/rack heat | Cell >60 C, delta T | Cell surface, rack |
| BMS telemetry | Voltage/temperature anomaly | Cell-level thresholds | Integrated in BMS |

## Choosing the Suppression Agent

The agent decision is really a cooling-capability decision. The comparison below reflects the mechanism, governing standard and cooling efficacy of each option:

| Agent | Mechanism | Standard | Cooling efficacy | Reignition control |
|---|---|---|---|---|
| Pre-action water sprinkler / deluge | Convective cooling + saturation | NFPA 13 / 855 | Highest | Superior (continuous drench) |
| High-pressure water mist | Vaporisation, heat extraction, O2 displacement | NFPA 750 | Moderate-high | Moderate |
| Clean agent (FK-5-1-12, HFC-227ea) | Chemical flame inhibition | NFPA 2001 / ISO 14520 | Low - cannot penetrate sealed cells | Poor (gas disperses) |
| Condensed aerosol | Free-radical chain termination | NFPA 2010 | Very low | Poor (surface flames only) |

For utility-scale lithium installations, NFPA 855 effectively mandates a **dedicated water-based system** as the definitive measure; clean agents may knock down surface flame but cannot remove latent heat inside sealed cells, and reignition is common once they vent. In China, **perfluorohexanone (FK-5-1-12)** is the mainstream prepackaged in-cabinet agent - insulating, residue-free and effective on battery flame - but it is routinely paired with water cooling for deep-seated heat. Grouping into one protection zone per battery cluster keeps discharge controlled and avoids whole-cabinet false discharges.

## Worked Water-Supply Sizing

A design density of **12.2 L/min/m2 (0.3 gpm/ft2)** over the most vulnerable rack plus its perimeter is a common NFPA 855 starting point, subject to the project's test basis:
- Design area = 7.2 m2 rack footprint + 1.2 m perimeter buffer = **15.6 m2**
- Sprinkler flow = 15.6 x 12.2 = **190.3 L/min**
- Add 20% for hydraulic unbalance and friction = **228.4 L/min (~60 gpm)**
- Sustained for **120 minutes** = 228.4 x 120 = **27,400 L (~27.5 m3)** minimum on-site water supply

A jurisdictional example (Hydro One) specifies **0.3 gpm/ft2 over 2,500 ft2** - a substantial hose demand. Size for duration: cooling may be needed for hours. Water must actually reach the cells; water applied outside a sealed enclosure does not reach an internal cell. Plan containment berms, sealed drainage and controlled discharge, because suppression water picks up metals and electrolyte residue.

## Explosion Control: The Most-Omitted Section

Flammable gas accumulating in an enclosure deflagrates on meeting an ignition source. This is the largest source of structural damage and the most serious deficiency in BESS designs. Two approaches, usable together:
1. **Deflagration venting (NFPA 68)** - panels release pressure in a controlled direction, away from personnel and critical equipment. Vent area follows **Av = (C x As) / sqrt(Pred)**, where As is internal surface area, Pred the enclosure's withstand pressure and C a fuel-reactivity parameter.
2. **Explosion prevention** - mechanical ventilation keeping gas below the lower explosive limit, triggered by detection (typically at 25% LFL). NFPA 855 requires emergency exhaust of at least **0.3 m3/min/m2 (1 cfm/ft2)**, with negative-pressure ductwork and motors rated for explosive atmospheres.

Gaseous suppression discharge into a sealed room can generate over **1,200 Pa** in under 10 seconds, enough to rupture partitions - so bidirectional pressure-relief dampers calibrated to crack at **100-150 Pa** through outer walls are essential. Post-event ventilation must be separate from normal HVAC to avoid pumping toxic off-gas into occupied areas.

## China: GB/T 42288 and the 2026 Standard Stack

For domestic projects the compliance order is now explicit:
- **GB/T 42288-2022** (effective 2023-07) - safety code; thermal-runaway control, combustible-gas detection and emergency stop are mandatory red lines.
- **GB/T 51048-2025** (effective 2026-04-01) - design standard replacing the 2014 edition; covers fire compartments, water supply, automatic suppression, smoke exhaust and electrical interlocks. Design documents citing the 2014 edition are a common cause of drawing-review rejection.
- **GB 47370-2026** - aerosol suppression device product standard, effective 2027-04-01.
- **GB 50016 / GB 50116-2013** - general building fire and alarm standards remain the fallback.

GB/T 42288  fires detection design on **multi-parameter fusion**: H2 and CO combustible-gas detectors plus smoke/heat in lithium and sodium-ion rooms, with alarm signals interlocked to the BMS, access control, ventilation and air conditioning. A draft national standard (fire monitoring and early-warning, 2025) formalises the **BMS + surface temperature + CO + VOC + ambient temperature** graded early-warning strategy that leading projects already use.

## Commissioning Checklist Before Energisation

1. Obtain the UL 9540A report for the exact product; confirm the design uses its data.
2. Verify unit separation or rated barriers (commonly 3 ft / 0.9 m baseline, reducible only with test evidence) against the adopted NFPA 855 edition and AHJ ruling.
3. Calibrate H2/CO detectors and prove the full sequence: charge stop, contactor open, exhaust on, cooling actuated.
4. Confirm water density, coverage and duration; verify on-site supply volume and drainage containment.
5. Verify deflagration venting or prevention, vent orientation away from personnel, and pressure-relief dampers.
6. Check 2-hour fire-rated barriers between battery and PCS compartments (ASTM E119 / EN 1363-1).
7. Run a door-fan enclosure integrity test (NFPA 2001 Annex C) where clean agents are used.
8. Deliver a fire-service information set: chemistry, isolation points, gas hazard, safe approach, long-duration cooling strategy and a reignition-monitoring plan.

## Engineer It In, Don't Add It On

The cheapest fire safety is the safety you design in: siting a container away from buildings, compartmentalising racks, and liquid-cooling cells to hold them in a 15-30 C band with inter-cell delta under 3 C all reduce how often suppression is ever called on. When it is, the difference between a contained single-rack event and a room loss is almost always the detection sequence, the water supply and the venting - decided at the drawing stage, not on site.

Specifying a BESS for a fire-safe installation? Our [C&I battery cabinets](/products/ci-battery-cabinets) and [grid-scale energy storage systems](/products/energy-storage-system) are engineered around UL 9540A-tested configurations with compartmentalised racks, liquid cooling and integrated detection-to-suppression sequences. [Talk to our engineering team](/contact) for a project-specific fire-protection basis of design.""",
}

ZH = {
    "category": "工程设计",
    "title": "储能电站消防抑制与探测系统设计：从 UL 9540A 到调试验收",
    "description": "面向 EPC 与系统集成商的储能消防工程指南：UL 9540A 测试数据如何驱动 NFPA 855 设计、可燃气体探测、水消防与洁净气体选型、消防水量计算实例、泄爆设计与调试验收清单。",
    "body": """给电池储能系统配置消防,绝不是往舱里挂一个洁净气体钢瓶那么简单。锂电储能火灾有三种截然不同的危险——热失控蔓延、可燃气体积聚爆炸、以及数小时甚至数天后复燃——没有任何单一灭火剂能同时应对。本文按 NFPA 855 与 UL 9540A 要求的性能化设计逻辑,带 EPC 与集成商走一遍,附上可直接拿到消防审查会上用的计算与调试清单。

## 先定目标:是降温,不是灭火

传统消防的目标是扑灭火焰,而储能消防的目标是**阻断电芯间热蔓延**并**防止可燃气积聚爆炸**。水之所以是主力,正因为它能带走热量——这是唯一真正要紧的事,因为热失控由电芯自身产热驱动。洁净气体或惰性气体能压灭可见火焰却不给电芯降温,气体一散,复燃往往在几分钟内发生。要把水当作**冷却剂**而非灭火剂,按小时级的持续供水来设计,而不是追求快速扑灭。

三类危险需要三种措施:
1. **热失控蔓延**——一只电芯的热量把相邻电芯推过失控阈值;靠间距、防火分隔与冷却控制。
2. **可燃气体释放**——起火前泄出的气体在密闭舱内形成爆炸性气氛;靠探测与通风或泄爆控制。
3. **长期复燃**——系统看似扑灭后数天仍可能复燃;靠持续冷却与监测方案控制。

## UL 9540A 是准入门槛

NFPA 855 是性能化标准:设计依据厂商的 **UL 9540A** 大规模火灾试验报告,而非仅靠规定性表格。UL 9540A 是试验*方法*,不是合格认证。它分四级产出 AHJ 与保险方需要的证据:
- **电芯级**——通过加热、过充或针刺诱发失控,测量起始温度、表面温度、泄压压力与气体成分。
- **模组级**——失效电芯是否会蔓延至相邻电芯?输出热流密度(kW/m²)与外壳峰值温度。
- **单元级**——满配电池簇,常关闭灭火以观察最坏情况:热释放速率、对相邻簇的辐射热流、总气量。
- **安装级**——真实布置加主动喷淋,验证系统能否阻止舱体破裂、限制蔓延。

每一级证明"不蔓延",就能放宽上一级的某项要求——更小间距、更薄屏障、更简灭火。2026 版修订让大规模试验方法与 NFPA 855 对齐,并对复杂场景更强调大规模试验。务必索取本次投标**特定产品**的报告;相似产品的报告不是你的报告。

## 探测:早于烟雾的可燃气预警

热失控在可见烟雾或火焰之前就释放可燃气,因此气体探测是最早可操作的信号——通常比烟感、温感**提前约 10 分钟**。探测器要按气体行为布置,而非图安装方便:
- **氢气(H₂)**——电解液分解标志物,报警值约 **50 ppm**。
- **一氧化碳(CO)**——失控前兆,报警值约 **25 ppm**。
- **吸气式感烟(ASD)**——在可见烟前捕捉微粒。
- **BMS 遥测**——电芯级电压/温度异常直接接入安全联动链。

探测器装在**高位**,即轻气体聚集处。探测必须驱动一条明确联动链:停止充放电、断开主直流接触器、空调切至持续排风、告警、启动冷却。调试必须验证整条链动作,而不只是每个器件单独好用。注意 USFA 指引提醒:房间火灾中可能没有可靠的可视、温度或便携仪表迹象能确认电池参与——这正是为何连续远程监控到控制室,胜过现场手持读数。

| 探测层 | 捕捉对象 | 典型触发 | 安装位置 |
|---|---|---|---|
| H₂ / CO 气体 | 最早化学前兆 | 约 50 ppm H₂ / 25 ppm CO | 高位、气体聚集区 |
| 吸气式感烟 | 可见烟前微粒 | 光学阈值 | 顶部均匀布置 |
| 温度 / 热成像 | 电芯/簇异常热 | 电芯 >60℃、温差 | 电芯表面、电池簇 |
| BMS 遥测 | 电压/温度异常 | 电芯级阈值 | 集成于 BMS |

## 灭火剂选型:本质是冷却能力

灭火剂的选择,本质是冷却能力的选择。下表反映各方案的机理、适用标准与冷却效果:

| 灭火剂 | 机理 | 标准 | 冷却效果 | 复燃控制 |
|---|---|---|---|---|
| 预作用水喷淋 / 水幕 | 对流冷却 + 浸润 | NFPA 13 / 855 | 最高 | 优(持续喷淋) |
| 高压细水雾 | 汽化吸热、置换氧气 | NFPA 750 | 中高 | 中 |
| 洁净气体(FK-5-1-12、HFC-227ea) | 化学抑制火焰 | NFPA 2001 / ISO 14520 | 低——无法穿透密封电芯 | 差(气体散去) |
| 气溶胶 | 自由基链反应终止 | NFPA 2010 | 极低 | 差(仅表面火焰) |

对电网级锂电项目,NFPA 855 实际上要求配置**专用水消防系统**作为决定性措施;洁净气体能压灭表面火焰却无法带走密封电芯内部潜热,气体散去后复燃常见。国内则以**全氟己酮**为主流预制式柜内灭火剂——绝缘、无残留、灭电池火效果好——但深位热通常仍需与水消防配合。按每个电池簇划分一个保护区,可让喷放范围可控,避免整舱误喷。

## 消防水量计算实例

以最脆弱电池簇及其周边、**12.2 L/min/m²(0.3 gpm/ft²)** 的设计密度为例(具体以项目试验依据为准):
- 设计面积 = 7.2 m² 簇投影 + 1.2 m 周边缓冲 = **15.6 m²**
- 喷淋流量 = 15.6 × 12.2 = **190.3 L/min**
- 加 20% 水力不平衡与沿程损失 = **228.4 L/min(约 60 gpm)**
- 持续 **120 分钟** = 228.4 × 120 = **27,400 L(约 27.5 m³)** 最低现场消防水量

某司法辖区实例(Hydro One)规定 **0.3 gpm/ft² 覆盖 2,500 ft²**——水带需求相当可观。要按持续时间设计:冷却可能需数小时。水必须真正到达电芯;从密封舱外喷洒到不了内部电芯。还要规划围堰、密封排水与受控排放,因为消防水会裹挟金属与电解液残留。

## 防爆:最常被漏掉的一节

可燃气在舱内积聚,遇点火源即爆燃。这是结构破坏的最大来源,也是储能设计最严重的缺陷。两种方案,可叠加使用:
1. **泄爆(NFPA 68)**——泄压板把压力按可控方向释放,避开人员与关键设备。泄压面积按 **Av = (C × As) / √Pred** 计算,As 为内表面积,Pred 为舱体可承受压力,C 为燃料反应性参数。
2. **爆炸预防**——探测触发机械通风,使气体浓度低于爆炸下限(通常在 25% LFL 触发)。NFPA 855 要求应急排风至少 **0.3 m³/min/m²(1 cfm/ft²)**,采用负压风管与防爆等级电机。

气体灭火剂喷入密闭舱,10 秒内可产生超 **1,200 Pa** 压力,足以撕裂隔墙——因此必须在外墙装标定为 **100-150 Pa** 开启的双向泄压风阀。事故后排风必须与普通空调分离,避免把有毒气体送进人员区。

## 国内:GB/T 42288 与 2026 标准体系

国内项目的合规顺序现已明确:
- **GB/T 42288-2022**(2023-07 实施)——安全规程,热失控防控、可燃气体探测报警、紧急启停为强制红线。
- **GB/T 51048-2025**(2026-04-01 实施)——设计标准,替代 2014 版,覆盖防火分区、消防给水、自动灭火、通风排烟与电气联动。设计文件仍引用 2014 版条文,是施工图审查退回的高发原因。
- **GB 47370-2026**——热气溶胶灭火装置产品标准,2027-04-01 实施。
- **GB 50016 / GB 50116-2013**——建筑防火与火灾自动报警通用标准,兜底适用。

GB/T 42288 将探测设计建立在**多参数融合**上:锂/钠离子电池室选 H₂、CO 可燃气体探测器叠加烟感/温感,报警信号与 BMS、门禁、通风空调联动。2025 年《电化学储能电站火灾监测预警系统通用技术要求》报批稿,正把业内领先项目已在用的 **BMS + 表面温度 + CO + VOC + 环境温度**分级预警策略固化为标准。

## 并网前的调试验收清单

1. 取得本次特定产品的 UL 9540A 报告,确认设计引用其数据。
2. 按所采用的 NFPA 855 版次与 AHJ 裁定,核对单元间距或耐火屏障(通常 0.9 m / 3 ft 基准,仅有试验证据方可缩小)。
3. 校准 H₂/CO 探测器,验证整条联动链:停止充电、断开接触器、启动排风、启动冷却。
4. 确认水密度、覆盖与持续时间,核实现场水量与排水围堰。
5. 核对泄爆或防爆方案、泄压口避开人员、泄压风阀就位。
6. 检查电池舱与 PCS 舱之间 2 小时耐火屏障(ASTM E119 / EN 1363-1)。
7. 采用洁净气体时,做门扇风机舱体完整性测试(NFPA 2001 附录 C)。
8. 交付消防队资料包:化学体系、隔离点、气体危险、安全接近方向、长时间冷却策略与复燃监测方案。

## 把安全设计进去,而不是事后加上去

最经济的消防安全,是设计阶段就做进去的安全:把舱体布置在远离建筑处、对电池簇做分隔、用液冷把电芯维持在 15-30℃ 且簇间温差小于 3℃——这些都能降低消防系统真正被调用的频率。而一旦被调用,单簇事件与整舱损失的区别,几乎总是取决于探测联动、消防水量与泄爆——这些都在图纸阶段决定,而非现场决定。

正在规划消防安全的储能项目?我们的[工商业电池储能柜](/products/ci-battery-cabinets)与[电网级储能系统](/products/energy-storage-system)均基于 UL 9540A 验证配置设计,采用簇级分隔、液冷与探测—抑制一体化联动。[联系工程团队](/contact),获取项目专用的消防设计依据。""",
}
