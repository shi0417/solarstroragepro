# -*- coding: utf-8 -*-
"""Content for weak-grid BESS interconnection (SCR/ESCR, GFM control, SSCI, EMT compliance) article."""

SLUG = "weak-grid-bess-interconnection-scr-gfm-emt-guide-2026"
DATE = "2026-12-31"
READ_TIME = 11
TAGS = [
    "BESS",
    "Weak Grid",
    "Grid-Forming",
    "Short Circuit Ratio",
    "EMT Simulation",
    "Grid Integration",
]

EN = {
    "category": "Grid Integration & Engineering",
    "title": "Weak-Grid BESS Interconnection: SCR, Grid-Forming Control, SSCI and EMT Compliance in 2026",
    "description": "Short-circuit ratio alone no longer predicts whether a battery storage project can connect safely. A 2026 engineering and procurement guide to SCR/ESCR, grid-forming vs grid-following control, sub-synchronous interactions, EMT model obligations and protection coordination across ERCOT, China, Australia and the UK.",
    "body": """## Why Short-Circuit Ratio Alone Is No Longer Enough

For decades, **short-circuit ratio (SCR)** was the single screening number for connecting new generation. Defined as **SCR = S_sc / S_rated** — the grid's fault power at the point of interconnection (POI) divided by the plant rating — the classic IEEE 1204 bands still appear in every preliminary interconnection study: **SCR > 3 strong**, **2–3 weak**, **below 2 very weak**. A battery energy storage system (BESS) with a grid-following (GFL) inverter is comfortable above 3 and progressively harder to stabilise below 2.

In 2026, that single number is no longer a reliable pass/fail gate. **Effective short-circuit ratio (ESCR)** subtracts shunt compensation from fault power (originally an HVDC metric), while newer grid-forming-specific ESCR definitions count only the short-circuit power supplied by grid-forming units against the grid-following capacity at the same bus. Chinese and international studies have added **MRSCR (multi-renewable short-circuit ratio)** for multi-infeed nodes and **ECSCR** to credit the storage plant's own contribution to node strength. AEMO and ARENA's weak-grid work explicitly concludes that SCR, X/R and RoCoF are **insufficient for inverter-dominated networks**, favouring weighted SCR, voltage sensitivity and multi-frequency impedance measures instead.

The April 2025 Iberian blackout — whose **ENTSO-E expert panel final report was published on 20 March 2026** — showed why. It was the first European collapse driven by **overvoltage rather than a power or frequency deficit**: 0.63 Hz forced and 0.2 Hz inter-area oscillations, countermeasures that pushed voltage higher, **more than 2.5 GW of renewable generation tripping on overvoltage protection**, and separation from the continental grid at 12:33. Renewables operating in **fixed power-factor mode** could not respond to voltage excursions, and protection settings had too little margin against Spain's 435 kV operating ceiling. The 21 system-wide recommendations target voltage control, oscillation damping, protection coordination and black-start readiness — not just nameplate SCR.

## Grid-Following vs Grid-Forming in Weak Networks

A **grid-following (GFL)** PCS behaves as a controlled **current source**, synchronising through a phase-locked loop (PLL). In a weak grid, the PLL and grid impedance couple: the lower the SCR, the higher the risk of control-loop instability. A **grid-forming (GFM)** PCS behaves as a **voltage source**, building its own internal voltage magnitude and frequency, and providing virtual inertia and damping through droop or virtual synchronous machine control.

| Engineering dimension | Grid-following (GFL) | Grid-forming (GFM) |
|---|---|---|
| Control reference | Current source, PLL tracks grid phase | Voltage source, self-established EMF |
| Weak-grid behaviour | PLL–impedance coupling; SSO risk below SCR 2–3 | Stable down to roughly SCR 1.1–1.5 |
| Inertia and damping | None inherently | Virtual inertia/damping via droop or VSM |
| Fault current contribution | Typically **1.1–1.5 pu**, current-limited | Typically **1.1–1.5 pu**; 3 pu / 10 s in new Chinese draft rules |
| Very strong grid | Stable | Low-frequency modal instability possible |
| Indicative cost premium | Baseline | Roughly **10–20%** in Chinese projects; 15–50% reported internationally |

The critical nuance buyers miss: **GFM is not universally better than GFL**. It stabilises weak pockets but can introduce **low-frequency oscillation modes in very strong grids** and when many GFM units operate in parallel. ESIG's 2025 GFM BESS study found that in a weak pocket already holding 780 MW of GFL solar and 225 MW of GFL BESS, upgrading that BESS to GFM unlocked roughly **125 MW of additional solar** without crossing the stability limit — a strong argument for specifying GFM at the interconnection that needs it, and for optimising the **GFM share by frequency band** rather than by blanket capacity percentage.

## Sub-Synchronous Control Interactions Move Into Compliance

**Sub-synchronous control interaction (SSCI)** — instability below twice system frequency caused by converter control dynamics rather than mechanical resonance — is now a named compliance topic. **IEC TR 63401-2:2022** (adopted as GSO IEC TR 63401-2:2025 in 2025) documents mechanisms, benchmark models and real events including **ERCOT, Guyuan and Hami**. A 2024 ~4 Hz oscillation at Korea's Anzhao Island solar plant showed this is no longer confined to gigawatt-scale desert bases.

The usual mechanism is cross-coupling between the GFL outer active/reactive power loops and the PLL, where overlapping control bandwidths add phase lag at sub-synchronous frequencies. Mitigations include impedance reshaping, notch filtering, decoupled virtual voltage sampling and — where the grid is genuinely weak — a GFM control layer. In practice this means **electromagnetic transient (EMT) simulation is no longer optional**: ERCOT's PGRR121 model quality tests require **system-strength and phase-angle-jump tests**, with phase-angle jump mandatory **in PSCAD only, not PSS/e or TSAT**. Great Britain's NESO likewise maintains dedicated oscillation guidance within its Grid Code documentation.

## 2026 Regulatory Gates: Capability Labels Become Test Evidence

The defining shift of 2026 is that grid operators stopped asking whether a datasheet says "grid-forming" and started demanding **validated models and test results**.

| Market | 2026 instrument and status | What buyers must prove |
|---|---|---|
| **China** | **GB/T 48211-2026** (electrochemical storage GFM PCS, published 28 Sep 2026, effective **1 Jan 2027**), 34 technical indicators incl. 16 PCS-specific; **GB/T 47968-2026** effective **1 Nov 2026** | Voltage-source behaviour, inertia/damping, weak-grid ride-through, 3 pu / 10 s overcurrent, phase-jump response, electromechanical + EMT models |
| **ERCOT (US)** | **NOGRR272 / PGRR121** effective **1 Dec 2025**; **AGS mandatory for ESRs with SGIA executed on/after 1 Apr 2026** | Seven model quality tests in PSS/e and PSCAD (incl. AGS inertia, system strength, loss of synchronous machine; phase jump in PSCAD) |
| **Australia (NEM / SWIS)** | AEMO **NEM Connection Standards Package 2** finalised **12 Nov 2026**; SWIS review information paper **20 Aug 2026** first defines GFM in rule language | Site-specific GPS studies; note GFM fault-current contribution is **not yet formally credited** for system strength |
| **Great Britain** | **Grid Code GC0137** (minimum GBGF specification, non-mandatory) + **Stability Mid-Term Market**; GFM Guidance Issue 4 (**18 May 2026**) | Compliance demonstrated through stability service procurement and phase-angle-jump guidance |

Two China caveats deserve emphasis in any tender. The much-quoted figures — **±60° phase-jump ride-through, 2–20 s inertia constant, stable operation at SCR 1.1–10.0, 300% current for 10 s** — originate from the **August 2025 consultation draft**, not the published standard text; confirm clause-by-clause against GB/T 48211-2026 before writing them as contractual guarantees. In ERCOT, **NPRR1333** proposes a one-off **USD 1,500/MW** incentive capped at **USD 25 million** to retrofit existing resources with AGS, but was deferred to the Working Management Session on 10 June 2026 and remains pending — do not bank on it.

## EMT Models and the Contract Clause Most Buyers Forget

**IEEE 2800-2022** sets uniform minimum transmission interconnection requirements for inverter-based resources, and **IEEE 2800.2-2026** (approved 12 February 2026, published **30 June 2026**) defines the associated test and verification procedures. In North America, **NERC Order 901 Milestone 3** (approved by the NERC Board 31 October 2025) and FERC's **19 February 2026** approval of **MOD-026-2, MOD-032-2, MOD-033-3, IRO-010-6 and TOP-003-8** turn dynamic and **EMT model submission, validation and data sharing into reliability-standard obligations**.

That changes procurement. AEMO project reviews identified **opaque OEM models** as the single biggest friction point for GFM BESS connections; ERCOT's PSS/e v35-to-v36 transition (v36-compatible models requested before **1 June 2026**) creates a further risk that a user-defined model and the eventual generic model disagree. Your PCS contract should therefore require, as deliverables:

1. **PSS/e and PSCAD/EMT models** with documented parameter sets, validated against OEM type-test and site test data.
2. **A named model-change obligation** covering firmware or control updates, with re-validation timelines and liability for study delays.
3. **Full plant-control representation**, including the PPC, AGC/AVR loops, current limits and DC-side limits — ERCOT explicitly requires all controls that affect POI performance to be in the site-specific model.
4. **HIL or controller-in-the-loop evidence** for weak-grid and multi-unit parallel scenarios.
5. **A published test plan** covering flat start, small and large voltage disturbances, frequency/inertia response, system strength and phase-angle jump.

## Overcurrent, Protection Coordination and the Synchronous Condenser Question

GFM's strength is also its hardware constraint. Delivering voltage-source behaviour during faults requires **short-time overcurrent** — the Chinese draft calls for **300% for 10 s** and **300% active-power overload for 2 s** — which forces larger IGBT modules, DC-link capacitors, busbars and cooling, and raises thermal stress in high-capacity cells. Yet in most markets the steady **fault-current contribution remains only 1.1–1.5 pu**, well below a synchronous machine's **3–5.5 pu**. Consequently, legacy overcurrent relays may not see a fault clearly, and protection settings must be re-studied alongside the collector network. A CEPRI/CRRC field test on a 100 MWh-class GFM station in China reached **3.3 pu reactive current** during an artificial three-phase short circuit, held through a **400 ms fault** with bus voltage dipping to 22% Un, and recovered to 90% Un within **40 ms** — evidence of what properly specified hardware can achieve.

This is why **synchronous condensers have not been retired**. A 2015–2026 systematic review concludes they remain complementary to GFM BESS and STATCOM: they provide inherent inertia, sub-transient fault current and voltage stiffness, and converting a retiring thermal or hydro unit costs roughly **one-fifth to two-thirds of a new build**. ERCOT is deploying **2 × 150 MVA** condensers already installed plus **6 × 350 MVA** planned through 2027 alongside its AGS mandate; AEMO's NSW system-strength plan accelerates **synchronous condensers with flywheels** for 2027–28 because GFM fault current is not yet credited; Spain has capped rotating condenser deployment over excessive short-circuit levels and **sub-synchronous torsional interaction (SSTI)** risk. The right answer is site-specific: use GFM BESS for fast voltage/frequency support and energy, and keep a condenser in the option set where system strength or protection still demands rotating fault current.

## A Practical Weak-Grid Interconnection Workflow

1. **Obtain the POI short-circuit capacity in writing** from the transmission planner or TNSP — not from an equipment vendor's estimate — and compute SCR.
2. **Upgrade the strength screen:** for multi-infeed nodes calculate weighted SCR or MRSCR, and recalculate ECSCR with the BESS's own contribution.
3. **Screen the frequency bands:** run load-flow, modal analysis and EMT studies for PLL/outer-loop interactions, phase-angle jump, unbalanced faults and multiple GFM units in parallel.
4. **Set the GFM share by study, not by slogan:** specify which PCS blocks operate in GFM mode under which grid conditions, including very-strong-grid low-frequency stability.
5. **Coordinate protection early:** re-check relay pickup, arc-flash, breaker interrupting duty and collector-network settings against 1.1–1.5 pu converter fault current.
6. **Negotiate OEM model deliverables in the contract** before signing, aligned to IEEE 2800.2, NERC MOD-026-2 and the local TSO's approved model format.
7. **Size the energy buffer for grid support:** GFM inertia, AGC headroom and contingency reserve consume SoC and can reduce arbitrage throughput; model this in the revenue case.
8. **Plan FAT and SAT around the exact test matrix** the TSO/ISO will enforce, including PSCAD-only tests, and leave commissioning margin for controller tuning.

## Specify the Converter and the Plant Together

Weak-grid compliance is not a software switch bolted onto a standard container. It is a joint design of **PCS overcurrent hardware, control bandwidth, BMS response, transformer impedance and protection setting**. SolarStoragePro supplies **1–5 MW grid-scale [BESS containers](/products/energy-storage-system)** and **100–500 kWh [C&I battery cabinets](/products/ci-battery-cabinets)** with PCS, BMS, liquid cooling and plant-level control engineered as one package, and can provide the single-line diagram, SCR data and short-circuit study inputs needed for your interconnection application. **[Contact SolarStoragePro](/contact)** for a weak-grid suitability review and a GFM specification aligned to your TSO's 2026 requirements.
""",
}

ZH = {
    "category": "电网接入与工程设计",
    "title": "弱电网储能并网工程指南：SCR/ESCR、构网控制、次同步振荡与 EMT 模型合规（2026）",
    "description": "短路比已不足以判断储能项目能否安全并网。本文面向国内开发商与 EPC，拆解弱电网下的 SCR/ESCR 与多馈入强度评估、跟网与构网控制边界、次同步振荡、3 倍过流硬件约束、保护定值协同及 EMT 模型交付条款。",
    "body": """## 为什么单看短路比已经不够

过去评估新能源与储能接入，第一张表几乎都是**短路比 SCR**：并网点短路容量除以接入设备额定容量（**SCR = S_sc / S_rated**）。沿用 IEEE 1204 的工程分档，**SCR 大于 3 属强网，2–3 偏弱，低于 2 为极弱网**；跟网型（GFL）储能变流器在强网稳定，SCR 降到 2 以下后控制稳定裕度迅速收窄。

但到 2026 年，单一 SCR 已不能作为并网与否的判据。**有效短路比 ESCR** 在短路容量中扣除并联补偿（源自 HVDC 口径），而近两年针对构网型设备提出的 ESCR 定义，只统计并网点上构网机组提供的短路功率、再对比同节点的跟网装机；国内外的多馈入场景还衍生出 **MRSCR（多可再生能源短路比）** 与计入储能短路贡献的 **ECSCR**。澳大利亚 AEMO 与 ARENA 的弱网研究明确指出，SCR、X/R 与 RoCoF 对高电力电子渗透电网**均不充分**，需要加权短路比、电压灵敏度与多频段阻抗联合评估。

2025 年 4 月伊比利亚大停电给出了最直观的注脚，**ENTSO-E 专家组最终报告于 2026 年 3 月 20 日发布**：这是欧洲近二十年首次由**过电压而非功率或频率缺额**引发的全网崩溃——事前出现 0.63 Hz 强迫振荡与 0.2 Hz 区间振荡，调度抑制振荡的举措反而推高电压，随后**超过 250 万千瓦新能源因过电压保护脱网**，12:33 与欧洲主网解列。新能源长期以**固定功率因数**运行、无法响应电压波动，机组保护定值与西班牙 400 kV 电网 435 kV 运行上限之间裕度不足。报告提出的 21 项系统性建议聚焦电压控制、振荡阻尼、保护定值协同与黑启动，而非简单加装机容量。

## 跟网与构网：不是谁替代谁

**跟网型（GFL）PCS** 是受控**电流源**，靠锁相环（PLL）跟随电网相位；电网越弱，PLL 与电网阻抗的耦合越强。**构网型（GFM）PCS** 是**电压源**，自主建立内电势幅值与频率，通过下垂或虚拟同步机控制提供虚拟惯量与阻尼。

| 工程维度 | 跟网型 GFL | 构网型 GFM |
|---|---|---|
| 控制基准 | 电流源，PLL 跟踪相角 | 电压源，自主建压建频 |
| 弱网适应 | SCR 低于 2–3 易与电网阻抗耦合 | 可在 **SCR 约 1.1–1.5** 稳定运行 |
| 惯量与阻尼 | 不主动提供 | 虚拟惯量、阻尼可调 |
| 故障电流贡献 | 通常 **1.1–1.5 倍额定电流** | 通常 1.1–1.5 倍；中国新标草案要求 **3 倍 / 10 s** |
| 极强电网 | 稳定 | 可能出现低频模态失稳 |
| 造价参考 | 基准 | 国内工程经验约上浮 **10%–20%**，海外报道 15%–50% |

最容易被采购方忽略的结论是：**构网并非在任何场景都优于跟网**。它解决弱网 pocket 的稳定问题，却在极强电网或多台构网变流器并联时可能引入低频振荡模态。ESIG 2025 年构网储能研究显示，在一个已接入 780 MW 跟网光伏与 225 MW 跟网储能的弱网区域，将这 225 MW 储能升级为构网后，可在不突破稳定极限的前提下**多消纳约 125 MW 光伏**。因此应按频段与接入点优化**构网占比**，而不是把「全站构网」当成万能标签。

## 次同步控制相互作用进入合规清单

**次同步控制相互作用（SSCI）** 指低于两倍系统频率、由变流器控制环而非机械共振引发的失稳，如今已是明确的并网审查项。**IEC TR 63401-2:2022**（2025 年被采标为 GSO IEC TR 63401-2:2025）系统梳理了机理、基准模型及 **ERCOT、沽源、哈密** 等真实事件；2024 年韩国安佐岛光伏约 4 Hz 的振荡也说明这类风险并非大基地专有。

典型机理是跟网外环（有功/无功或直流电压环）与 PLL 交叉耦合，控制带宽重叠后在次同步频段叠加相角滞后。抑制手段包括阻抗重塑、陷波器、解耦虚拟电压采样，以及在真正弱网中引入构网控制层。这意味着**电磁暂态（EMT）仿真从可选项变为必需项**：ERCOT 的 PGRR121 模型质量测试把系统强度与**相角跳变**列为必测，其中相角跳变明确**只在 PSCAD（EMT）中考核**，PSS/e 与 TSAT 不替代；英国 NESO 同样在 Grid Code 体系下设振荡专项指导。

## 2026 年监管门槛：从能力描述转向测试举证

2026 年的分水岭在于，电网公司不再采信数据手册上的「支持构网」字样，而是要求**可验证的模型与试验报告**。

| 市场 | 2026 年规则与状态 | 业主要提交的证据 |
|---|---|---|
| **中国** | **GB/T 48211-2026《电化学储能构网型变流器技术规范》** 2026-09-28 发布、**2027-01-01 实施**，含 34 项技术指标（16 项 PCS 专属）；**GB/T 47968-2026** 于 **2026-11-01 实施** | 电压源特性、惯量阻尼、弱网适应、3 倍/10 s 过流、相角跳变响及机电/EMT 仿真模型 |
| **美国 ERCOT** | **NOGRR272 / PGRR121** 2025-12-01 生效；**SGIA 于 2026-04-01 及以后签署的储能必须提供 AGS（构网）** | PSS/e + PSCAD 共七类模型质量测试（含惯量、系统强度、同步机丢失；相角跳变仅在 PSCAD） |
| **澳大利亚 NEM / SWIS** | AEMO **NEM 接入标准 Package 2** 于 **2026-11-12 终裁**；SWIS 2026-08-20 信息文件首次以规则语言定义构网能力 | 场址特定 GPS 研究；注意 **GFM 故障电流贡献尚未被正式计入系统强度** |
| **英国** | **Grid Code GC0137**（GBGF 最小规范，非强制）+ **Stability Mid-Term Market**；构网指导文件 Issue 4（**2026-05-18**） | 通过稳定性服务采购与相角跳变指导文件举证 |

国内招标有两点必须写清：业内广为引用的 **±60° 相角跳变穿越、2–20 s 惯量常数、SCR 1.1–10.0 稳定运行、300% 电流 10 s** 出自 **2025 年 8 月征求意见稿**，并非已发布标准原文，写入合同保证值前须逐条核对 GB/T 48211-2026 正式文本。美国 ERCOT 的 **NPRR1333** 拟对存量资源构网改造提供一次性 **1,500 美元/MW**、总额 **2,500 万美元**激励，但 2026-06-10 被暂缓转工作组，仍属待定，不宜计入项目收益模型。

## EMT 模型交付：最容易漏签的合同附件

**IEEE 2800-2022** 确立了输电级并网电力电子设备的最低要求，**IEEE 2800.2-2026**（2026-02-12 批准、**2026-06-30 发布**）给出配套测试与验证程序。北美 **NERC Order 901 里程碑 3**（2025-10-31 通过）及 FERC **2026-02-19** 批准 **MOD-026-2、MOD-032-2、MOD-033-3、IRO-010-6、TOP-003-8**，把动态与 **EMT 模型提交、验证和数据共享变成可靠性标准义务**。

采购条款必须同步升级。AEMO 项目复盘把**厂商模型不透明**列为构网储能接入的头号痛点；ERCOT 从 PSS/e v35 向 v36 过渡（要求 **2026-06-01 前**提交 v36 兼容模型）又带来用户自定义模型与未来通用模型不一致的风险。建议将以下五项直接写入 PCS 合同：

1. 提交 **PSS/e 与 PSCAD/EMT 模型**及完整参数表，并用型式试验与现场试验数据校准。
2. 约定**固件/控制策略变更后的模型重提交与重验证义务**，明确周期与延误责任。
3. 模型须包含**全站控制**（PPC、AGC/AVR、限流与直流侧限制），ERCOT 明确要求影响并网点性能的控制全部入模。
4. 弱网及多机并联工况提供 **HIL 或控制器在环**验证证据。
5. 附件化 **FAT/SAT 试验大纲**，覆盖平启动、大小电压扰动、惯量响应、系统强度与相角跳变。

## 过流能力、保护定性与调相机的位置

构网的能力边界同时是硬件成本所在：故障期间要表现为电压源，就需要**短时过流能力**（中国新标草案为 **300% / 10 s**、300% 有功过载 2 s），意味着 IGBT 模块、直流电容、母排与散热都要放大，大容量电芯的绝对电流与热应力尤为突出。但在多数市场，变流器稳态**故障电流仍仅 1.1–1.5 倍**，远低于同步机 **3–5.5 倍**，传统过流继电器可能「看不清」故障，必须将保护定值与汇集网一并重算。中车株洲所在某百兆瓦时级构网储能电站的人工三相短路试验中，短路点无功电流达额定 **3.3 倍**，母线电压最低跌至 **22% Un**，**400 ms 短路全程不脱网**，故障清除后 **40 ms 恢复至 90% Un**——这正是按标准选型硬件可验证的水平。

这也解释了为什么**同步调相机并未退场**。2015–2026 年 258 篇文献的系统综述结论是：调相机与构网储能、STATCOM 属互补关系，其固有惯量、次暂态故障电流与电压刚度只能被部分复现；退役火电/水电机组改造为调相机的成本约为新建的 **1/5–2/3**。ERCOT 在推进 AGS 储能的同时已装 **2×150 MVA** 调相机并规划到 2027 年新增 **6×350 MVA**；AEMO 因尚未承认构网短路贡献，在 NSW 2027–28 系统强度方案中加速采购**带飞轮的同步调相机**；西班牙则因短路电流上限与**次同步扭振相互作用（SSTI）**风险限制旋转调相机。正确做法是分场址选型：构网储能负责快速电压频率支撑与能量时移，在系统强度或保护仍依赖旋转故障电流的地方保留调相机选项。

## 弱网项目八步自查清单

1. 向电网调度或 TNSP **书面取得并网点短路容量**，不要采信设备商估算，据此计算 SCR。
2. 多馈入节点升级为加权 SCR 或 MRSCR，并计入储能自身短路贡献重算 ECSCR。
3. 用潮流、模态分析与 EMT 仿真扫描次同步频段、相角跳变、不对称故障及多台构网并联工况。
4. **按仿真结果确定构网占比**与投入条件，同时校核极强电网下的低频稳定。
5. 提前开展保护协同：按 1.1–1.5 倍变流器故障电流复核继电器启动值、弧闪与断路器开断容量。
6. 签约前谈妥 **OEM 模型交付条款**，对齐 IEEE 2800.2、NERC MOD-026-2 及当地 TSO 模型格式。
7. 在收益模型中扣除构网惯量、AGC 备用与事故备用的 **SoC 与可用电量占用**。
8. 按 TSO/ISO 最终试验矩阵编制 FAT/SAT 计划，为控制器整定预留调试窗口。

## 变流器与整站必须一起选型

弱网合规不是在标准储能舱上「开一个构网开关」，而是 **PCS 过流硬件、控制带宽、BMS 响应、变压器阻抗与保护定值**的联合设计。SolarStoragePro 提供 **1–5 MW [电网级储能集装箱](/products/energy-storage-system)** 与 **100–500 kWh [工商业储能柜](/products/ci-battery-cabinets)**，PCS、BMS、液冷与站控按整体方案集成交付，并可配合提供并网点单线图与短路计算输入。[联系 SolarStoragePro](/contact) 获取弱网适用性评估与匹配当地电网公司 2026 要求的构网型规格建议。
""",
}
