# -*- coding: utf-8 -*-
"""Content module for the BESS communication protocols / SCADA-EMS integration article."""

SLUG = "bess-communication-protocols-scada-ems-integration-guide"
DATE = "2026-12-13"
READ_TIME = 11
TAGS = ["BESS", "SCADA", "EMS", "IEC 61850", "Grid Integration", "DNP3"]

CATEGORY_EN = "Engineering & Integration"
TITLE_EN = "BESS Communication Protocols: The SCADA/EMS Integration Guide for Grid Operators"
DESC_EN = (
    "A practical 2026 guide to BESS communication architecture: IEC 61850, Modbus, DNP3, "
    "IEC 60870-5-104 and ICCP. Covers the four-layer stack, data-point models, AGC latency "
    "budgets, time synchronisation, cybersecurity and a commissioning checklist for EPCs."
)

BODY_EN = """A battery energy storage system is judged as much by the data it exchanges as by the cells it contains. A 100 MW / 400 MWh plant can hold **8,000–15,000 SCADA tags**, and a single missed AGC setpoint or a mis-scaled SoC register can turn a bankable asset into a penalised one. Yet communication is still the most commonly under-specified layer of a BESS tender — usually treated as an afterthought until interconnection testing begins. This guide walks through the protocol stack that actually connects a battery to a grid operator, with the concrete numbers engineers need to specify it correctly the first time.

## The four-layer BESS communication architecture

Every grid-scale BESS resolves into four logical networks, each with its own protocols and its own failure modes. Understanding the boundaries is the key to clean integration.

| Layer | Typical devices | Protocols | Primary job |
|---|---|---|---|
| Field / device | BMS, PCS, meters, protection relays | CAN, Modbus TCP/RTU, DMLS, IEC 61850 GOOSE | Raw data capture and command execution |
| Plant control | RTAC / PPC | Modbus TCP, DNP3, IEC 61850 MMS | Protocol aggregation, dispatch logic, grid-code enforcement |
| Plant SCADA / EMS | Historian, HMI, ICCP gateway | IEC 60870-5-104, DNP3, ICCP | Supervision, optimisation, operator interface |
| External / DMZ | ISO/RTO, utility master, aggregator | ICCP, DNP3, IEC 60870-5-104 | Market and reliability data exchange |

The **communications gateway / RTAC** is the hinge of the whole design. Proprietary BMS and PCS protocols are translated here into the standard protocols the utility expects. Without this layer, an EMS simply cannot talk to the battery — a fact that catches EPCs who treat second systems as a post-construction accessory. Our [grid-scale energy storage systems](/products/energy-storage-system) are specified with this gateway layer documented from day one.

## Field devices: why Modbus still rules the plant floor

Inside the container, **Modbus TCP (port 502)** remains the universal language, while **Modbus RTU** survives on RS-485 links at 9600/19200 bps, 8N1, on legacy inverters and string monitors. Its simplicity is also its weakness: Modbus has no native timestamps, no quality flags and no security.

A typical register map is predictable enough that integrators standardise on it:

| Register range | Content | Data type |
|---|---|---|
| 400001–400020 | Inverter status, mode, alarms | Coil / holding |
| 400021–400060 | DC voltage, DC current, SoC | Int32, big-endian |
| 400061–400100 | AC voltage, current, frequency, MW, MVAR | Float32, word-swapped |
| 400101–400140 | Temperatures, fan status | Int16 |
| 300001–300050 | Metered energy (MWh in/out) | Int32 / Float32 |

**Endianness and word-swapping** are the two classic commissioning traps — an Int32 read big-endian when the vendor writes little-endian will show SoC as a nonsensical number. Revenue meters add another wrinkle: SEL-734/735 devices speak DMLS (a serial ASCII protocol with 16-bit CRC) that is notoriously inconsistent across firmware versions. The robust pattern is to parse DMLS at the RTAC boundary and convert immediately to DNP3 or IEC 61850.

## Substation layer: IEC 61850 MMS and GOOSE

Where Modbus carries data, **IEC 61850** carries meaning. Its object-oriented data model, defined in **IEC 61850-6 SCL** and transported by **MMS (ISO 9506) over TCP port 102**, means a utility can read a standardised point model instead of a vendor-specific register list.

For BESS interconnection, the logical nodes that matter are **MMXU** (measurements: TotW, TotVAr, Hz), **MMTR** (energy), **XCBR** (breaker position), **ZBAT** (battery: BatV, BatA, SoC, BatT), **DPF** (DER plant controller) and **DRCT** (droop characteristics). These DER nodes were introduced in IEC 61850-7-420 and must be exposed in the RTAC's ICD file, configured via .icd/.iid/.scd files.

For protection, **GOOSE** messaging operates at Layer 2 multicast with a sub-4 ms latency budget. In a BESS, GOOSE typically carries DC over/under-voltage trip permissives, insulation-monitor trips and anti-islanding confirmation. The end-to-end chain from a BMS contactor trip to inverter STOP via GOOSE should stay **below 8 ms** to satisfy ride-through requirements such as PRC-024-3. This is why GOOSE, not DNP3, handles peer-to-peer tripping: DNP3 is application-layer only and was never designed for multicast.

## Plant to grid: DNP3, IEC 60870-5-104 and ICCP

The uplink to the system operator is where regional conventions diverge sharply.

- **DNP3 (IEEE 1815)** dominates North American IPP-to-ISO links. It runs over TCP port 20000, uses FT3 frames with CRC-16, and a max fragment of 2048 bytes. The RTAC acts as outstation; the ISO is master. Dead-bands are standardised: **0.1 MW (or 0.5% of nameplate), 0.1 MVAR, 1% SoC, 0.01 Hz frequency, 0.05 kV voltage**.
- **IEC 60870-5-104** is the IEC-world equivalent, using TCP port 2404 with k/w flow-control parameters (typically k=12, w=8). ASDU type IDs map cleanly to BESS data: Type 13/36 for floating-point analogs, Type 45 for AGC setpoints, Type 100 for general interrogation, Type 103 for clock sync.
- **ICCP / TASE.2 (IEC 60870-6)** handles control-centre-to-control-centre exchange — ISO EMS to IPP or aggregator. A typical BESS bilateral table holds **200–400 points** (e.g. Plant/Unit1/MW_Setpoint, /SoC_Pct, /AGC_Enable), secured with X.509 certificates over TLS 1.2 minimum.

Specifying the wrong uplink protocol is an expensive error: it means rework at the DMZ gateway and a re-run of interoperability tests with the utility.

## Data points, tag counts and time synchronisation

Scale is easy to underestimate. A 100 MW / 400 MWh site with 40 PCS and 40 racks generates 8,000–15,000 tags in the plant SCADA database. Resist the urge to send everything to the ISO — the operator cares about a disciplined subset: MW/MVAR at the point of interconnection, SoC, available capacity, frequency, breaker status and AGC enable.

**Time stamping** is non-negotiable. DNP3 event buffers need at least 1 ms resolution, and many ISOs require IEEE C37.118 synchrophasor precision. A single GPS/GNSS grandmaster distributing time via PTP (IEEE 1588 v2) or IRIG-B to the RTAC keeps every event aligned. When timestamps drift, sequence-of-event records become useless for post-disturbance analysis — and the operator will notice.

## Latency budgets and AGC/AVC performance

Commercial terms are written in seconds. Under typical CAISO and PJM contracts, a plant must reach **full dispatch within four seconds** of receiving an AGC setpoint; ERCOT and most European TSOs allow 2–30 seconds depending on the service. Ramp rates are commonly limited to 2–10 MW/min by the interconnection agreement.

The latency budget decomposes roughly as: ISO → RTAC ~500 ms, RTAC → PPC ~500 ms, PPC → PCS output stabilisation 2–3 s. **Telemetry availability** targets are typically 99.5% over a rolling 12 months, and primary frequency response follows IEEE 1547-2018 Category III Freq-Watt curves. If a plant misses three consecutive commands, many ISOs are entitled to open the breaker at the point of interconnection — a stark reminder that the PPC, though often not SIL-rated, must be treated as safety-grade.

## Cybersecurity and network segmentation

Interconnection agreements increasingly impose NERC-CIP-style segmentation even on non-jurisdictional IPP assets. Segment BMS, PCS, substation IEDs, SCADA/EMS and corporate networks into separate VLANs with ACLs blocking inter-VLAN routing. Place a stateful firewall at the DMZ with an explicit allow-list for the ISO source IPs and ports 20000, 2404 and 102. Run IDS rules for DNP3/IEC 104/ICCP, and log all protocol transactions to a SIEM with **90 days online and three years archived** retention. Our [C&I battery cabinets](/products/ci-battery-cabinets) ship with documented network topology so segmentation can be designed in rather than retrofitted.

## Commissioning checklist: prove the integration, not just the hardware

1. **Loop-back / FAT** with a simulated ISO master — verify point list, dead-bands and sequence-of-events before the container ships.
2. **Point-by-point test** with PCS/BMS offline — confirm every Modbus register maps to the correct SCADA tag; record all endian/scaling exceptions.
3. **Time-sync validation** — inject a 1 PPS pulse and confirm RTAC timestamp skew is below 1 ms.
4. **UPS ride-through** — RTAC and ICCP gateway must hold ≥30 minutes on battery.
5. **AGC end-to-end test** — verify dispatch tracking and that actual MW telemetry returns inside the latency budget.
6. **Loss-of-comms test** — simulate ISO link failure and confirm the last-resort mode (e.g. 0 MW or ride-through).
7. **Cyber penetration test** — attempt, under authorisation, to bypass the firewall or spoof a DNP3 source.
8. **30-day reliability run** — demonstrate ≥99.5% telemetry availability; spurious alarms should stay below five per day and failed commands below 0.1%.

## Specifying your next BESS for clean integration

Put the communication architecture in the tender, not in the change orders. Require a protocol matrix by network layer, an ICD/SCL file for the IEC 61850 model, a dead-band and point-list schedule, a measured AGC latency guarantee, and a documented DMZ/security design. Ask the vendor to demonstrate interoperability with an ISO simulator during FAT.

Communication is not a commodity accessory — it is the asset's interface to revenue. If you are planning a grid-side or C&I storage project and want an integration-first design, [contact our engineering team](/contact) for a protocol and point-list review tailored to your grid code.

*SolarStoragePro manufactures grid-scale BESS containers and C&I battery cabinets with IEC 62619, UN38.3, GB/T 36276-2023, CE and IEC 60730 certification.*"""

CATEGORY_ZH = "工程与系统集成"
TITLE_ZH = "储能通信协议全指南：SCADA、EMS 与调度对接（2026）"
DESC_ZH = (
    "面向电网运营商、EPC 与集成商的 2026 储能通信架构实战指南：IEC 61850、Modbus、DNP3、"
    "IEC 60870-5-104 与 ICCP 协议选型，四层架构、数据点表、AGC 时延预算、时间同步、"
    "网络安全与调试验收清单，助你一次把通信接口规格写对。"
)

BODY_ZH = """评价一套电池储能系统（BESS），不仅看它装了什么电芯，更看它交换了什么数据。一座 100 MW / 400 MWh 电站的 SCADA 数据库可容纳 **8,000–15,000 个测点**，一个遗漏的 AGC 指令或一个缩放错误的 SoC 寄存器，就足以把一项可融资的资产变成被考核的对象。然而通信仍是 BESS 招标中最常被低估的一层——往往被当作事后配套，直到并网测试时才暴露问题。本文梳理电池真正接入电网所依赖的协议栈，并给出工程选型所需的具体数字。

## 储能通信的四层架构

每一座并网储能电站都可拆解为四个逻辑网络，各有协议、各有失效模式。理清边界是做好集成的关键。

| 层级 | 典型设备 | 协议 | 主要职责 |
|---|---|---|---|
| 现场设备层 | BMS、PCS、电表、保护装置 | CAN、Modbus TCP/RTU、DMLS、IEC 61850 GOOSE | 原始数据采集与指令执行 |
| 电站控制层 | RTAC / PPC | Modbus TCP、DNP3、IEC 61850 MMS | 协议汇聚、调度逻辑、电网规范执行 |
| 站级 SCADA/EMS | 历史库、HMI、ICCP 网关 | IEC 60870-5-104、DNP3、ICCP | 监控、优化、人机交互 |
| 外部 / DMZ 区 | 调度主站、电网主站、聚合商 | ICCP、DNP3、IEC 60870-5-104 | 市场与可靠性数据交换 |

**通信网关 / RTAC** 是整个设计的枢纽。BMS 与 PCS 的私有协议在此转换为调度方要求的标准协议。没有这一层，EMS 根本无法与电池对话——这也是把二次系统当成"土建完成后再配套"的 EPC 最容易踩的坑。我们的[电网级储能系统](/products/energy-storage-system)从设计之初就把网关层写进规格书。

## 现场设备：为何 Modbus 仍是主流

在集装箱内部，**Modbus TCP（502 端口）**仍是通用语言，而 **Modbus RTU** 以 RS-485、9600/19200 bps、8N1 存在于老旧逆变器和组串监测仪上。它简单，但也先天缺少时间戳、质量标志和安全机制。

典型的寄存器映射相当固定，集成商往往直接标准化：

| 寄存器区间 | 内容 | 数据类型 |
|---|---|---|
| 400001–400020 | 逆变器状态、模式、告警 | 线圈 / 保持寄存器 |
| 400021–400060 | 直流电压、直流电流、SoC | Int32，大端序 |
| 400061–400100 | 交流电压、电流、频率、MW、MVAR | Float32，字交换 |
| 400101–400140 | 温度、风扇状态 | Int16 |
| 300001–300050 | 计量电能（进出 MWh） | Int32 / Float32 |

**字节序与字交换**是调试阶段的两大经典陷阱——厂商写小端、你按大端读，SoC 就会显示成毫无意义的数字。关口电表又添一层复杂性：SEL-734/735 使用 DMLS（带 16 位 CRC 的串行 ASCII 协议），且不同固件版本间 notoriously 不一致。稳妥做法是在 RTAC 边界解析 DMLS，并立即转换为 DNP3 或 IEC 61850。

## 变电站层：IEC 61850 MMS 与 GOOSE

Modbus 传送的是数据，**IEC 61850** 传送的是含义。其面向对象的数据模型定义在 **IEC 61850-6 SCL**，通过 **MMS（ISO 9506）基于 TCP 102 端口**传输，调度方可以直接读取标准化点模型，而非厂商专用寄存器表。

对储能并网而言，关键逻辑节点包括 **MMXU**（测量：TotW、TotVAr、Hz）、**MMTR**（电能）、**XCBR**（断路器位置）、**ZBAT**（电池：BatV、BatA、SoC、BatT）、**DPF**（DER 电站控制器）和 **DRCT**（下垂特性）。这些 DER 节点由 IEC 61850-7-420 引入，必须在 RTAC 的 ICD 文件中开放，通过 .icd/.iid/.scd 文件配置。

保护方面，**GOOSE** 报文工作在 Layer 2 组播，时延预算低于 4 ms。在储能中，GOOSE 通常承载直流过/欠压跳闸许可、绝缘监测跳闸和防孤岛确认。从 BMS 接触器跳闸到经 GOOSE 停机逆变器的端到端链路应**低于 8 ms**，以满足 PRC-024-3 等穿越要求。这正是保护用 GOOSE 而非 DNP3 的原因：DNP3 仅在应用层，天生不支持组播。

## 电站到电网：DNP3、IEC 60870-5-104 与 ICCP

上行至系统运营商的链路，各地区差异显著。

- **DNP3（IEEE 1815）**主导北美 IPP 到 ISO 的链路，运行于 TCP 20000 端口，使用带 CRC-16 的 FT3 帧，最大分片 2048 字节。RTAC 作 outstation，ISO 作 master。死区标准化为：**0.1 MW（或铭牌的 0.5%）、0.1 MVAR、1% SoC、0.01 Hz 频率、0.05 kV 电压**。
- **IEC 60870-5-104** 是 IEC 体系的对应协议，使用 TCP 2404 端口与 k/w 流控参数（典型 k=12、w=8）。ASDU 类型 ID 与储能数据清晰对应：类型 13/36 为浮点模拟量，类型 45 为 AGC 设定值，类型 100 为总召唤，类型 103 为时钟同步。
- **ICCP / TASE.2（IEC 60870-6）**处理控制中心之间的交换——ISO EMS 到 IPP 或聚合商。典型储能双边表含 **200–400 个点**（如 Plant/Unit1/MW_Setpoint、/SoC_Pct、/AGC_Enable），以 X.509 证书、最低 TLS 1.2 加密。

上行协议选错代价高昂：意味着 DMZ 网关返工，并与电网方重跑互操作测试。

## 数据点、测点规模与时间同步

规模容易被低估。一座配备 40 台 PCS、40 个电池簇的 100 MW / 400 MWh 电站，站级 SCADA 数据库可生成 8,000–15,000 个测点。切勿把所有点都发给调度——运营商关心的是一套克制的子集：并网点 MW/MVAR、SoC、可用容量、频率、断路器状态与 AGC 使能。

**时间标定**不可妥协。DNP3 事件缓冲至少需要 1 ms 分辨率，许多 ISO 要求 IEEE C37.118 同步相量精度。以单一 GPS/GNSS 主钟通过 PTP（IEEE 1588 v2）或 IRIG-B 向 RTAC 授时，可保证每起事件时间对齐。时间戳一旦漂移，SOE 顺序记录对故障后分析就失去价值——而调度方一定会发现。

## 时延预算与 AGC/AVC 性能

商务条款以秒计。按典型 CAISO 与 PJM 合同，电站须在收到 AGC 设定值后 **4 秒内**达到全功率调度；ERCOT 与多数欧洲 TSO 视服务类型允许 2–30 秒。爬坡率常被并网协议限制在 2–10 MW/min。

时延预算大致分解为：ISO → RTAC 约 500 ms，RTAC → PPC 约 500 ms，PPC → PCS 输出稳定 2–3 s。**遥测可用率**目标通常是滚动 12 个月 99.5%，一次调频遵循 IEEE 1547-2018 Category III 的 Freq-Watt 曲线。若电站连续三次未响应指令，许多 ISO 有权在并网点断开断路器——这提醒我们：PPC 虽常非 SIL 认证，却必须按安全级设备对待。

## 网络安全与网络分段

并网协议正越来越多地对非管辖 IPP 资产也施加 NERC-CIP 风格的分段。应将 BMS、PCS、变电站 IED、SCADA/EMS 与企业网络划入不同 VLAN，并以 ACL 阻断跨 VLAN 路由。在 DMZ 部署状态检测防火墙，对 ISO 源 IP 与 20000、2404、102 端口设置显式白名单。对 DNP3/IEC 104/ICCP 启用 IDS 规则，并将所有协议交易记录到 SIEM，**在线保留 90 天、归档三年**。我们的[工商业储能柜](/products/ci-battery-cabinets)随附网络拓扑文档，使分段设计得以内置而非事后补救。

## 调试验收清单：验证集成，而非只验硬件

1. **环回 / FAT**：用模拟 ISO 主站，在发货前验证点表、死区与 SOE。
2. **逐点测试**：PCS/BMS 离线状态下，确认每个 Modbus 寄存器映射到正确 SCADA 测点，记录所有字节序/缩放例外。
3. **时间同步验证**：注入 1 PPS 脉冲，确认 RTAC 时间偏差低于 1 ms。
4. **UPS 穿越**：RTAC 与 ICCP 网关电池供电须维持 ≥30 分钟。
5. **AGC 端到端测试**：验证调度跟踪，并确认实际 MW 遥测在时延预算内返回。
6. **通信中断测试**：模拟 ISO 链路故障，确认兜底模式（如 0 MW 或穿越保持）。
7. **网络安全渗透测试**：在授权下尝试绕过防火墙或伪造 DNP3 源。
8. **30 天可靠性运行**：证明遥测可用率 ≥99.5%，误告警每天少于 5 次、失败命令率低于 0.1%。

## 为下一次储能招标写好通信规格

把通信架构写进招标文件，而不是留到变更单里。要求按网络层提供协议矩阵、IEC 61850 模型的 ICD/SCL 文件、死区与点表清单、可测量的 AGC 时延保证，以及成文的 DMZ/安全设计。并要求厂商在 FAT 阶段用 ISO 模拟器演示互操作性。

通信不是标准配套件——它是资产通往收益的接口。若你正规划电网侧或工商业储能项目，希望采用"集成优先"的设计，[联系我们的工程团队](/contact)，我们将针对你的电网规范提供协议与点表评审。

*SolarStoragePro 制造电网级 BESS 集装箱与工商业储能柜，具备 IEC 62619、UN38.3、GB/T 36276-2023、CE 与 IEC 60730 认证。*"""
