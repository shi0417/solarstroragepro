# -*- coding: utf-8 -*-
"""Content for bess-harmonics-power-quality-ieee-519-guide (2026-12-23)."""

SLUG = "bess-harmonics-power-quality-ieee-519-guide"
DATE = "2026-12-23"
READ_TIME = 11
TAGS = ["BESS", "Power Quality", "IEEE 519", "Harmonics", "Voltage Sag", "Energy Storage"]

EN = {
    "category": "Engineering Design",
    "title": "BESS Harmonics and Power Quality: IEEE 519 Compliance, Voltage Sag Ride-Through and Transformer Sizing",
    "description": "A practical 2026 engineering guide for EPCs and grid operators on IEEE 519-2022 harmonic limits, PCS harmonic spectra, transformer K-factor derating, resonance studies, voltage sag protection and acceptance testing.",
    "body": """A battery energy storage system is now specified as more than a kWh container. Grid operators, EPCs and industrial buyers expect the PCS to inject low harmonics, control reactive power and respond to voltage disturbances in milliseconds. Yet power quality remains the most common late-stage commissioning surprise: a plant can meet every availability and capacity guarantee and still fail acceptance because voltage THD at the **point of common coupling (PCC)** exceeded 5%, or a step-up transformer overheated under non-sinusoidal current.

This guide covers limits, physics, a worked sizing example and acceptance evidence, complementing our [energy storage system](/products/energy-storage-system) and [C&I battery cabinets](/products/ci-battery-cabinets) notes.

## Why Power Quality Is Now a Specification Gate

Inverter-based resources dominate interconnection queues, so utilities can no longer rely on rotating machines to absorb distortion; industrial drives and PLCs are far less tolerant of short voltage dips than older electromechanical gear. Regulators now link connection approval to operational compliance: China's National Energy Administration Power Quality Management Measures (effective 1 April 2024) require new renewable stations, distributed generation above 10 kV and new-type storage to complete a **power quality assessment** at feasibility, install **online monitoring**, and build and accept mitigation equipment together with the main plant.

Non-compliance is not a software patch: it can force an LCL filter redesign, active filter retrofit or transformer replacement with month-long lead times. Engineering it pre-bid is far cheaper than fixing it on the punch list.

## The Compliance Map: IEEE 519-2022, IEC and Chinese Rules

**IEEE Std 519-2022** dominates North America, the Gulf and international EPC specs. Its principle is **shared responsibility at one point**: the utility controls voltage distortion, the customer controls current injection, and both are judged at the **PCC** - not at PCS terminals. The 2022 edition kept 2014 voltage limits but relaxed orders 2, 4 and 6 to 50% of the table value, acknowledging small even harmonics from active front-end converters.

| IEEE 519-2022 voltage limits at PCC | Individual harmonic (h <= 50) | Voltage THD |
|---|---|---|
| V <= 1 kV | 5.0% | 8.0% |
| 1 kV < V <= 69 kV (most utility BESS) | 3.0% | 5.0% |
| 69 kV < V <= 161 kV | 1.5% | 2.5% |
| V > 161 kV | 1.0% | 1.5% |

Current limits use **TDD (total demand distortion)**, not current THD: harmonic current is divided by IL, the maximum demand load current, so light load is not penalised for a high instantaneous percentage. For 120 V-69 kV, TDD runs from **5% at Isc/IL < 20** to **20% at Isc/IL > 1,000**. Critical footnote: **generation facilities use the < 20 row regardless of short-circuit ratio**, so an exporting BESS faces a stricter limit than a same-size factory. Hybrid IBR installations may instead follow IEEE 1547 or IEEE 2800.

**IEC 61000-3-6 / -3-7** allocate emission limits, **EN 50160** defines voltage quality, and **IEC 61000-4-7 / -4-30 Class A** govern measurement. In China, **GB/T 36547-2024 Section 10** requires storage stations to meet GB/T 14549 (harmonics), GB/T 24337 (interharmonics), GB/T 12325 (voltage deviation), GB/T 12326 (flicker) and GB/T 15543 (unbalance), with a **GB/T 19862-compliant monitor** and mitigation when exceeded. GB/T 14549 caps voltage THD at 5% (0.38 kV), 4% (6 kV), 3% (10 kV) and 2% (35 kV).

## Where BESS Harmonics Come From - and Why Datasheet THD Misleads

An IGBT or SiC PCS switches at 2-8 kHz (central) up to 16 kHz (modular SiC). The **LCL output filter** attenuates carrier sidebands, but low-order residues - typically **5th, 7th, 11th and 13th**, plus triplens in delta windings - survive from dead-time compensation, grid unbalance and finite attenuation. A healthy PCS stays below **3-5% current THD at rated power**, rising steeply below 20-30% load.

That load dependence is the trap: a 3% full-load figure says little about a container cycling at 15% output, while high light-load THD does not automatically breach IEEE 519 because the limit is TDD against maximum demand current. An interconnection study needs the **harmonic current spectrum per order** across charge, discharge and transitions - not one aggregate number.

## Worked Example: 5 MW / 20 MWh Site, TDD and Transformer K-Factor

Take a 5 MW / 20 MWh container, 690 V bus, 0.95 power factor: 5 / 0.95 = **5.26 MVA**, or ~**4,400 A** fundamental. With 2-5% auxiliary load, harmonic RMS heating and overload margin, a 10-25% design margin leads to a **6.3 MVA 0.69/33 kV step-up transformer** (or two 3.15 MVA units).

At 3% full-load THD, harmonic current is ~132 A. At 20% output, THD may reach 8-9% of ~880 A, or ~75 A - fewer amps, but low orders that heat windings. With IL = 1,500 A and Isc = 50 kA at the 33 kV PCC (ratio 33.3), a load customer uses the 20-50 row (8% TDD), while a **generating facility** uses the < 20 row: **5% TDD of IL = 75 A**, with 4% individual limits for h < 11 (half for orders 2, 4 and 6).

Under **IEEE C57.110**, winding eddy loss scales with Ih^2 x h^2. A standard transformer at 5% PCS THD needs **5-10% derating**; at 8% THD, **10-15%** - a 20 MVA unit effectively runs as 17 MVA. The alternative is a **K-factor rated transformer** (typically K-9 to K-13) with subdivided windings and a grounded **electrostatic shield** against PWM common-mode noise. K-factor units cost ~10-20% more, so sizing should follow the project spectrum, not a rule of thumb.

## Resonance: The Failure Mode a Harmonic Study Must Catch

Expensive failures come from **resonance**, not one static number. MV collector cable, LCL capacitors, transformer inductance and capacitor banks form an RLC network with resonant peaks. If a peak lands near the 5th or 7th harmonic (250/300 Hz on 50 Hz, 300/360 Hz on 60 Hz) or a PWM sideband, harmonic voltage can be amplified several times even when every converter is compliant.

The peak shifts as the utility reconfigures the network or containers switch in and out. A credible study runs **frequency-scan impedance sweeps across grid contingencies and plant states**, then specifies detuned reactors, PCS active damping or tuned filters. A single vendor snapshot is a false economy.

## Voltage Sags: Separating Ride-Through from Support

Harmonics are steady-state pollution; **voltage sags** are the acute events that stop production lines. A sag is an RMS drop to 10-90% of nominal lasting half a cycle to about a minute, usually from a distribution fault, motor start or arc load. A VFD trips on DC-bus undervoltage within milliseconds, and the weakest contactor coil or PLC supply defines whole-line ride-through; restart and scrap costs dwarf the energy involved.

A BESS helps because its PCS injects active and reactive power within milliseconds, far faster than any generator start. Buyers must separate **low-voltage ride-through (LVRT)**, staying connected through a fault, from **dynamic voltage support / sag mitigation**, actively holding a sensitive bus steady. These are verified differently (GB/T 36547, IEEE 1547-2018 and local codes for ride-through; disturbance recording for sag support). Ultra-sensitive controls may still need a downstream online UPS.

## Measurement and Acceptance: How to Prove Compliance

1. **Agree the PCC and Isc with the utility in writing** before signing the interconnection agreement; meter location decides pass or fail.
2. **Establish IL from 12 months of demand history**, not one commissioning day, then identify the applicable IEEE 519 or utility table.
3. **Request the PCS spectrum per order** (to the 50th, including interharmonics) at rated, partial and transition load, plus the C57.110 derating or K-factor calculation.
4. **Complete the resonance frequency scan** across grid contingencies and dispatch states, and freeze mitigation hardware before transformer procurement.
5. **Monitor at the PCC with an IEC 61000-4-30 Class A analyser** for at least one week (China requires online monitoring plus a 6-month trial review). IEEE 519-2022 judges the **weekly 95th percentile of 10-minute values** against Table 1, with daily 99th percentile 3-second values up to 1.5x.
6. **Log baseline and post-connection disturbances** for sensitive loads to quantify power-quality value alongside arbitrage.

## Procurement Checklist for EPCs, Integrators and Grid Operators

1. Name the governing standard and edition (IEEE 519-2022, IEC 61000-3-6, GB/T 14549 + GB/T 36547-2024 or utility rule) and confirm which is stricter at the PCC.
2. Put PCC, Isc, IL and short-circuit ratio in the tender pack, and state whether the BESS is a generation facility.
3. Require per-order spectra at 100%, 50%, 20% and transition load - not a single THD figure.
4. Require a harmonic and resonance study covering N-1 grid configurations and all dispatch combinations.
5. Specify transformer K-factor or written C57.110 derating, electrostatic shielding and subdivided windings; verify overload rating (110% grid-following, 120-150% grid-forming).
6. Specify full P-Q capability, dynamic voltage support response time and fault-current limits.
7. Include a Class A meter, one week of commissioning logs, and remedies for weekly 95th percentile breaches.
8. Verify IEC 62619, UN38.3, GB/T 36276-2023, CE and IEC 60730 alongside power-quality reports; a clean waveform cannot compensate for a non-compliant battery system.

## Turn Power Quality into Tender Value

Power quality is cheapest to engineer at specification and most expensive to fix after energisation. SolarStoragePro supplies grid-scale [energy storage systems](/products/energy-storage-system) and modular [C&I battery cabinets](/products/ci-battery-cabinets) with LFP cells, certified safety architecture and PCS configurations built for weak grids, harmonic limits and fast voltage support. Share your single-line diagram, PCC short-circuit data and load profile, and our engineers will return a preliminary harmonic and transformer sizing review before you freeze the tender. [Contact our engineers](/contact) to start.""",
}

ZH = {
    "category": "工程设计",
    "title": "储能电站电能质量与谐波治理：IEEE 519 合规、电压暂降穿越与变压器降容设计",
    "description": "面向 EPC、集成商与电网侧的 2026 工程指南：解析 IEEE 519-2022 谐波限值、PCS 谐波频谱、变压器 K 系数降容、谐振扫描、电压暂降防护及并网验收实测方法。",
    "body": """如今采购储能系统，业主关注的已不只是多少个 kWh。电网公司、EPC 总包和工商业用户越来越要求 PCS 表现得像一个合格的电力电子公民：**低谐波注入、可控无功、毫秒级电压扰动响应**。但在实际并网验收中，电能质量仍是最后一公里最常爆雷的环节：一座电站可以完全满足可用率、往返效率和容量保证，却因为并网点电压总谐波畸变率超过 5%，或升压变压器在非正弦电流下过热而被要求整改。

本文从合规限值、设备机理、算例、谐振风险到验收实测，给出一套可直接写进技术协议的设计框架，并与本站的[电网级储能系统](/products/energy-storage-system)和[工商业储能电池柜](/products/ci-battery-cabinets)技术说明配套使用。

## 一、为什么电能质量已成为投标门槛

三股力量把谐波与电压质量从附录推到了标书首页。第一，新增并网容量中逆变器型资源（IBR）占绝对多数，电网不再能依赖少量同步机自然吸收谐波。第二，工厂里的变频器、PLC、数控机床、开关电源对短时电压跌落的耐受度远低于上一代机电设备。第三，监管把"并网许可"和"运行合规"打通了：国家能源局《电能质量管理办法（暂行）》自 2024 年 4 月 1 日施行，第十四条明确要求新建新能源场站、10 千伏及以上并网的分布式电源和**新型储能**在接入系统规划可研阶段开展**电能质量评估**，配置**电能质量在线监测装置**，治理设备与监测装置须与主体工程同时设计、同时施工、同时验收、同时投运，并在 6 个月试运行期内持续监测、超标主动治理。

经济账很清楚：电能质量不达标不是改几行代码能解决的，往往意味着 LCL 滤波器重设计、有源滤波器加装或变压器更换，交付周期以月计。把评估前移到投标阶段，成本远低于并网后的整改清单。

## 二、合规地图：IEEE 519-2022、IEC 与国内标准

**IEEE Std 519-2022** 是北美、海湾地区及多数国际 EPC 规范的主引用标准。核心原则是**在唯一测点划分共同责任**：系统业主负责电压畸变，用户负责注入电流畸变，测点统一为**公共连接点（PCC）**，既不是 PCS 出线端，也不是厂内单台变频器。2022 版沿用 2014 版电压限值，但将 2、4、6 次偶次谐波放宽至表值的 50%（6 次以上为 100%），承认有源前端变流器与逆变器资源会产生少量无害偶次谐波。

| IEEE 519-2022 PCC 电压限值 | 单次谐波（h <= 50） | 电压 THD |
|---|---|---|
| V <= 1 kV | 5.0% | 8.0% |
| 1 kV < V <= 69 kV（多数电网侧储能） | 3.0% | 5.0% |
| 69 kV < V <= 161 kV | 1.5% | 2.5% |
| V > 161 kV | 1.0% | 1.5% |

电流限值是**总需求畸变 TDD**，而非电流 THD。TDD 以最大需量电流 IL 为分母，避免轻载时瞬时百分比虚高。120 V–69 kV 系统中，TDD 随短路比 Isc/IL 从 < 20 时的 **5%** 放宽到 > 1,000 时的 **20%**；但有一个极易踩坑的注释：**发电设施无论实际短路比多少，一律按 Isc/IL < 20 那一档考核**，因此以送出为主的储能电站往往比同容量工厂面临更严的限值。对逆变器混合接入场景，IEEE 519-2022 还给出决策树，可能转引 IEEE 1547（配电）或 IEEE 2800（输电）。

国内与欧洲体系不同，工程量纲一致：**IEC 61000-3-6 / -3-7** 做发射限值分配，**EN 50160** 规定供电电压质量，**IEC 61000-4-7 / -4-30 Class A** 规范谐波分析与仪器精度。国内方面，**GB/T 36547-2024 第 10 章**要求电化学储能电站在并网点满足 GB/T 14549（谐波）、GB/T 24337（间谐波）、GB/T 12325（电压偏差）、GB/T 12326（电压波动与闪变）、GB/T 15543（三相不平衡），并装设满足 **GB/T 19862** 的电能质量监测装置，超标时加装治理设备。GB/T 14549 按电压等级规定电压 THD 上限（0.38 kV 为 5%、6 kV 为 4%、10 kV 为 3%、35 kV 为 2%）。

## 三、储能谐波从哪来，为什么样本 THD 会误导人

主流 IGBT 或 SiC PCS 开关频率约 2–8 kHz，模块化 SiC 方案可达 16 kHz。**LCL 输出滤波器**负责衰减载波边带，但由死区补偿、电网不平衡与滤波器有限衰减造成的低次残波——典型为 **5、7、11、13 次**，以及三角绕组内环流的 3、9 次倍频——仍会注入电网。健康的电网级 PCS 在额定功率下电流 THD 通常低于 **3–5%**，但在 20–30% 以下负载时会明显攀升。

这正是样本参数的陷阱：厂家标注的满载 3% THD，几乎无法说明一台每天有 4 小时在 15% 功率运行的集装箱表现如何。反过来说，轻载时电流 THD 高也不等于违反 IEEE 519，因为标准限的是相对最大需量电流的 TDD。并网谐波研究真正需要的是**按次数给出的谐波电流频谱**，覆盖充电、放电、待机与工况切换，而不是一个总畸变百分比。

## 四、算例：5 MW / 20 MWh 项目的 TDD 与变压器 K 系数

以 5 MW / 20 MWh 集装箱、690 V 交流母线、功率因数 0.95 为例：视在功率 5 / 0.95 = **5.26 MVA**，690 V 侧基波电流约 **4,400 A**。液冷与空调等厂用电通常占变流器容量的 2–5%，再计入谐波有效值发热与短时过载裕量，按 10–25% 设计裕量向上取整，应选 **6.3 MVA、0.69/33 kV 升压变压器**（或 2 台 3.15 MVA）。

满载 3% 电流 THD 对应约 132 A 谐波电流；20% 出力时 THD 可能升至约 8–9%（基波约 880 A），绝对谐波电流约 75 A，虽绝对值下降，却集中在低次谐波，对绕组温升贡献更大。设 33 kV PCC 处 IL = 1,500 A、Isc = 50 kA，短路比 33.3：若按负荷用户取 20–50 档，TDD 限值 8%；若按**发电设施**取 < 20 档，则设计目标为 **IL 的 5% = 75 A**，且 h < 11 单次谐波限值 4%（2、4、6 次再取一半）。

变压器热校核是另一半工作。按 **IEEE C57.110**，绕组涡流损耗与 I_h² × h² 成正比，结构杂散损耗大致按 h^0.8 增长。普通变压器接 THD 5% 的 PCS 通常需**降容 5–10%**；THD 达 8% 时降容 **10–15%**——20 MVA 变压器实际只能当 17 MVA 用。替代方案是选用 **K 系数变压器**（K-4 / K-9 / K-13 / K-20，现代 PWM 储能常见 K-9 至 K-13），配换位或分裂导线，并在高低压绕组间加接地**静电屏蔽**抑制 PWM 共模干扰。K 系数变压器溢价约 10–20%，最终应按项目实测谐波频谱计算选型，而非拍脑袋定档。

## 五、谐振：谐波研究必须抓出的隐形杀手

项目很少被一个静态谐波数字直接击垮，真正昂贵的失败来自**谐振**。中压集电线路电缆、PCS 的 LCL 电容、变压器电感以及功率因数补偿电容共同构成 RLC 网络，存在一个或多个谐振点。一旦谐振峰落在 5 次或 7 次附近（50 Hz 系统为 250/300 Hz，60 Hz 系统为 300/360 Hz），或靠近 PWM 载波边带，即便每台变流器单独合规，谐波电压也可能被放大数倍。

更麻烦的是谐振点会随电网运行方式调整、集装箱投切、电容组投退而漂移。因此可靠的谐波研究必须做**多电网工况、多储能调度状态下的频率扫描阻抗分析**，再据此确定失谐电抗率、PCS 有源阻尼或调谐无源/有源滤波器。只让厂家提供一张最恶劣工况截图，是典型的假省钱。

## 六、电压暂降：区分"穿越"与"支撑"

谐波是稳态污染，**电压暂降**才是真正让产线停机的急性事件。暂降指有效值跌至额定值的 10–90%、持续半个周期至约 1 分钟，多由配电线路故障、大功率电机启动或焊机/电弧炉冲击引起。变频器直流母线欠压保护在毫秒级动作，整条产线的耐受能力由最脆弱的接触器线圈、PLC 电源或安全回路决定；重启工时、报废品与热处理恢复成本远高于事件本身的电量损失。

储能的价值在于 PCS 可在毫秒级同时注入有功与无功，远快于任何柴油机启动。但采购方必须区分两种能力：**低电压穿越（LVRT）**是故障期间不脱网；**动态电压支撑 / 暂降治理**是主动稳住敏感母线。二者对应不同试验（如 GB/T 36547、IEEE 1547-2018 及地方并网规程考核穿越；暂降治理需依靠现场扰动录波验证）。若母线含极敏感负荷，仍可在控制级配置在线 UPS，由储能保护主工艺负荷并提供数小时能量支撑。

## 七、测量与验收：如何拿出合规证据

1. **在签署并网协议前与电网书面确认 PCC 位置与 Isc**；测点不同，同一座电站可能一处合格、一处超标。
2. **用 12 个月历史负荷确定 IL**，而非验收当天的瞬时值，据此计算 Isc/IL 并锁定适用的 IEEE 519 或当地电网表格。
3. **要求 PCS 提供分次谐波电流频谱**（通常至 50 次，含间谐波），覆盖满载、部分负载与切换工况，并附变压器 C57.110 降容或 K 系数计算书。
4. **完成多工况谐振频率扫描**，覆盖 N-1 电网方式与集装箱全部投切组合，在变压器与开关柜采购前冻结治理硬件方案。
5. **采用 IEC 61000-4-30 Class A 分析仪在 PCC 连续监测至少一周**（国内按 2024 年办法还需在线监测与 6 个月试运行复评）。IEEE 519-2022 以**10 分钟值的周 95 百分位**对照表 1，日 99 百分位 3 秒值允许不超过限值的 1.5 倍。
6. **留存敏感负荷治理前后的录波对比**，把电能质量服务的价值与套利、削峰收益一并量化，便于后续扩展 VPP 或辅助服务收益。

## 八、给 EPC、集成商与电网方的采购清单

1. 在标书中写清所执行标准名称与版本（IEEE 519-2022、IEC 61000-3-6、GB/T 14549 + GB/T 36547-2024 或电网专用规定），并确认 PCC 处哪一套更严。
2. 在招标数据包中给出 PCC、Isc、IL 与短路比，明确储能按发电设施还是负荷用户考核。
3. 要求提供 100%、50%、20% 及切换工况的**分次谐波频谱**，不接受单一 THD 数值。
4. 要求提交覆盖 N-1 电网方式与全部集装箱组合的谐波与谐振研究报告。
5. 明确变压器 K 系数或书面 IEEE C57.110 降容说明、静电屏蔽与分裂绕组；同步核对过载能力（跟网型 110%，构网型 120–150%）。
6. 明确 PCS 全 P-Q 曲线范围内的电压/无功能力，以及动态电压支撑响应时间与短路电流贡献限制。
7. 配置 Class A 电能质量表计、至少 1 周并网调试录波，并约定周 95 百分位超标时的合同整改责任。
8. 将电池本体认证（IEC 62619、UN38.3、GB/T 36276-2023、CE、IEC 60730）与电能质量测试报告一并核验——波形再干净，也无法弥补电芯与系统安全不合规。

## 九、把电能质量变成投标竞争力

电能质量在设计阶段最容易解决，送电之后整改成本最高。SolarStoragePro 提供[电网级储能系统](/products/energy-storage-system)与模块化[工商业储能电池柜](/products/ci-battery-cabinets)，采用 LFP 电芯与认证安全架构，PCS 针对弱电网、谐波限值与快速电压支撑进行工程配置。欢迎提供一次系统图、PCC 短路容量与典型负荷曲线，我们的工程团队将在标书冻结前返回初步谐波与变压器选型评估。[联系工程师](/contact)启动评估。""",
}
