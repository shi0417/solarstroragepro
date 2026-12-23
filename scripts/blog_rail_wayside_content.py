# -*- coding: utf-8 -*-
"""Article: wayside battery energy storage for rail & metro regenerative braking."""

SLUG = "railway-wayside-battery-storage-regenerative-braking-guide"
DATE = "2026-12-24"
READ_TIME = 11
TAGS = [
    "BESS",
    "Railway Energy Storage",
    "Regenerative Braking",
    "Wayside Storage",
    "Traction Power",
    "C&I Storage",
]

EN = {
    "category": "Rail & Transit Energy Storage",
    "title": "Wayside Battery Energy Storage for Rail & Metro: Regenerative Braking, Peak Shaving and Sizing Guide",
    "description": "A practical B2B engineering guide to wayside BESS for DC and AC traction: why braking energy is wasted, how to size from 1-second load data, LFP vs LTO/flywheel duty cycles, IEC 62924 and GB/T 36287.1-2025, and verified 2025-2026 project results.",
    "body": """Electric rail is one of the most energy-intensive assets an operator owns, and one of the most wasteful. During braking, traction motors become generators: **regenerative braking energy** typically equals 20-40% of traction energy consumption. Yet on most DC networks with non-reversible diode rectifiers, that electricity has nowhere to go unless another train accelerates at the same instant. The surplus raises catenary voltage or is burned as heat in braking resistors - inside tunnels, where ventilation must then remove it.

**Wayside energy storage** (WESS), installed at a traction substation or sectioning post, captures braking pulses in milliseconds and returns them to the next accelerating train while clamping line voltage, shaving substation peaks and providing emergency haulage power. This guide separates verified project results from vendor claims and explains where a battery-based BESS fits - and where it does not.

## 1. Why Regenerative Braking Energy Is Wasted

On a 750 V, 1.5 kV or 3 kV DC railway, the traction rectifier only permits power flow from the AC grid to the DC bus. When a train brakes into a station, DC bus voltage rises rapidly; IEC 62924 notes that with no receptive load, regeneration becomes "ineffective, either in part or in whole". Operators historically relied on three outlets:

1. **Adjacent train absorption** - free, but coincident; only a fraction of braking events have a train accelerating nearby.
2. **Braking resistors** - dissipates surplus as heat, raising tunnel cooling load and resistor maintenance.
3. **Reversible substations** - returns surplus to the medium-voltage AC grid, but requires export metering and approval and can inject harmonics into a weak upstream network.

The scale is not marginal. China's urban rail network consumed **29.008 billion kWh** in 2025, of which **15.147 billion kWh** was traction energy (+7.05% year on year), across more than 13,000 km of lines. Beijing's municipal science and technology authorities report that regenerative braking accounts for **30-40% of traction energy**, and that ground storage also reduces brake-pad wear, resistor heat and substation expansion cost.

Three distinct percentages must not be conflated in a business case: the **regenerative share of traction energy** (20-40%, some studies 40-60%); the **single-substation saving** from a wayside unit (typically 10-18%, with site reports of 13%, 18.6% and 23%); and the **line-level saving**, necessarily lower than the best individual station.

## 2. Choosing the Right Technology: Power Layer vs Energy Layer

Metro braking is a high-power, ultra-high-cycle duty, not a conventional two-cycle-per-day shift application. A busy station can see **400-600 partial charge-discharge cycles per day**. A standard 6,000-cycle LFP pack would be exhausted in roughly three years, whereas lithium titanate oxide (LTO), supercapacitors and flywheels tolerate hundreds of thousands to millions of shallow cycles.

| Option | Best fit | Response / cycle capability | Main limitation |
|---|---|---|---|
| Braking resistor | Legacy retrofit, low capex | Instant / unlimited | Energy destroyed; tunnel heat |
| Reversible substation (IGBT inverter) | Dense urban DC lines with export tariff | ~100 ms / grid-bound | Harmonic and metering/export constraints |
| Flywheel / supercapacitor / LTO | Direct DC-bus pulse capture, 400-600 cycles/day | <50-100 ms / 10^5-10^6 cycles | Low energy density; higher $/kWh |
| **LFP / NMC BESS** | Multi-minute energy shift, 25 kV AC peak shaving, PV+storage, emergency haulage | <100 ms / 4,000-8,000 cycles | Wrong economics for sub-second pulse duty alone |
| **Hybrid (power + energy layer)** | Heavy-haul and mixed-traffic corridors | Power layer catches pulses; battery shifts energy | Requires coordinated EMS and DC/DC or shared bus |

Hence the 2025-2026 Chinese metro mainstream is **hybrid or layered**, not pure lithium: Qingdao Metro Line 6 Phase 1 combined flywheels at 4 stations with medium-voltage inverters at 11, while Shuohuang heavy-haul railway paired flywheels with LTO batteries and a cross-substation power router. Where the job is **energy time-shifting, grid-side peak management, PV integration and emergency traction resilience**, a containerised LFP BESS is the economically correct asset.

## 3. Standards You Must Design To

Railways are conservative buyers; a generic grid BESS datasheet will not pass traction review.

| Standard | Scope | Why it matters for a wayside BESS |
|---|---|---|
| **IEC 62924:2017** (EN 62924) | Stationary ESS for DC traction, load classes I-IX | Defines requirements and test methods; explicitly covers batteries, capacitors and flywheels, plus voltage compensation and rectifier-rating reduction |
| **IEEE Std 2657-2021** | Guide for energy feedback in DC traction | North American reference; cites IEC 62924 |
| **GB/T 36287.1-2025** | China rail fixed installations - DC traction energy storage | Published 2025-01-24, effective 2025-08-01; MOD IEC 62924, adds flywheel systems, pre-installation survey, auxiliary systems, IP30 enclosure baseline |
| **GB/T 36287.2-2026** | China - DC traction energy feedback systems | Published 2026-10-30, effective 2027-05-01; replaces GB/T 36287-2018 |
| **IEC 62236 / EN 50121** | Railway EMC | Emissions and immunity next to signalling and traction control |
| **IEC 62619, UN38.3, GB/T 36276-2023, CE, IEC 60730** | Battery and control safety | Baseline certification for B2B tender qualification |

Fire and tunnel rules still apply: **NFPA 855 / UL 9540A** in North America plus local fire authorities for underground stations. SolarStoragePro's C&I cabinets and grid-scale platforms follow the IEC 62619, UN38.3, GB/T 36276-2023, CE and IEC 60730 stack, with cell-level traceability for rail tenders.

## 4. Sizing a Wayside BESS: A Worked Method

Rule-of-thumb MW/MWh quotes fail on rail because braking pulses are short and timetable-dependent. A defensible sizing study follows six steps:

1. **Log the DC bus at <=1 s resolution for >=24 hours** across peak, off-peak and weekend timetables. Chongqing's DBJ50/T-534-2025 Appendix B explicitly requires >=24 h of measured or simulated traction load at <=1 s intervals before calculating energy-scheduling capacity.
2. **Separate coincident train absorption from surplus.** Model which braking events have an accelerating train on the same feeding section; only unabsorbed surplus is available to the ESS.
3. **Set power rating from the peak surplus pulse**, not average energy, including converter efficiency and voltage-window margin. For a 1.5 kV DC substation with a 1.2 MW average braking pulse over 45 s, a bidirectional **1.5 MW PCS with <100 ms step response** is a reasonable starting point.
4. **Set energy rating from cumulative surplus over the operating window.** In our example, 20 events/h over 4 peak hours = 1,200 kWh/h x 4 h = 4,800 kWh gross; with 40% absorbed by adjacent trains, **2,880 kWh** must be shifted. Applying 0.90 usable DoD, 0.90 round-trip efficiency and 0.90 end-of-life capacity gives 2,880 / 0.729 = **3,950 kWh nameplate** for a pure energy-shift design.
5. **Add mission energy if emergency haulage is required.** Hauling a passenger train at 600 kW for 10 minutes to the nearest station needs 100 kWh delivered, plus reserve for tunnel ventilation and signalling as a separate protected load tier.
6. **Validate duty-cycle economics.** Divide daily equivalent full cycles by cell cycle life; if replacement falls inside the contract term, move the high-frequency pulse layer to LTO, supercapacitor or flywheel and use the LFP BESS for the slower energy layer.

Control strategy matters as much as capacity. Field installations use staged DC voltage thresholds (e.g. 1,740 V no-load with 10-50 V step increments) or model-predictive control; a 2026 Beijing Jiaotong University study found APSO-MPC raised indirect regenerative utilisation by 16.91 kWh per simulated run while cutting switching by 28 cycles.

## 5. What Verified 2025-2026 Projects Actually Deliver

| Project | Technology / scale | Reported result |
|---|---|---|
| **Beijing Metro Batong Line** (line-wide, disclosed Aug 2026) | Multi-medium ground storage + AI energy management | >3.9 million kWh/yr saved, >RMB 3.276 million/yr, >2,355.6 t CO2/yr |
| **Qingdao Metro Line 6 Phase 1** | 4 stations flywheel (2 x 1 MW) + 11 stations MV inverter | ~2.8 million kWh/yr from flywheels; RMB 58.8 million over 30 years |
| **Qingdao Metro Line 11 retrofit** | 6 MW-class flywheels + 12 energy feedback units | >12,000 kWh/day; ~4.3 million net kWh/yr; ~RMB 3.1 million/yr; ~RMB 91.5 million 30-yr net benefit |
| **Zhengzhou Metro South China City** | 1 MW containerised flywheel, 19 h/day online | 600 kWh/day, 219,000 kWh/yr, traction voltage fluctuation -25% (journal measurement) |
| **Shuohuang heavy-haul railway** (accepted May 2026) | Flywheel + LTO hybrid + cross-substation power router, 3 substations / 2 sections | ~42,000 kWh/day, >RMB 10 million/yr electricity savings, >9,500 t CO2/yr |
| **Baoshen Railway** (Sept 2025, 303 km) | 6.02 MW PV + **4 MWh BESS**, 6 traction substations + 1 sectioning post | 27.5 kV traction integration, regenerative reuse, traction peak shaving, emergency supply; 7.4 million kWh/yr green power |
| **Kolkata Metro Blue Line** (Feb 2026) | **4 MW / 6.4 MWh LFP BESS**, Delta Electronics India, INR 20 crore | India's first large underground metro BESS; emergency haulage to nearest station, peak management, power-factor improvement; 13-15 yr payback |
| **Athens Metro Line 1** (trial July 2026) | Siemens Mobility reversible substation, EUR 4.1 million | ~4,500 MWh/yr recovered = 12.5% of line electricity consumption |

Two commercial nuances emerge. Many metro operators face **one-way, direct-supply tariffs** with little payment for exported energy, so bankable value comes mainly from avoided substation upgrades, peak reduction, brake maintenance and resilience rather than arbitrage. Also, line-wide results cannot be inferred from one flagship substation: Batong's 3.9 million kWh/yr is an entire-line optimisation.

## 6. Where a Battery BESS Wins - and Where It Does Not

For **high-frequency DC pulse capture** on a dense metro with 2-minute headways, specify LTO, supercapacitor or flywheel; do not force an LFP-only design into a 500-cycle/day duty. For four other use cases, a containerised LFP BESS is the stronger commercial answer:

1. **Heavy-haul and mainline 25 kV AC corridors** - long downhill braking and unstable traction loads need multi-minute to hourly shifting, where LFP's energy density and cost per kWh win.
2. **Grid-side or common-MV-bus peak shaving** - cutting substation demand and deferring transformer upgrades is a classic 1-2 cycle/day BESS duty.
3. **PV + storage integrated traction supply** - the Baoshen "grid-source-storage-train" model pairs renewables with a 4 MWh battery for firming and peak shaving.
4. **Emergency traction and station resilience** - the Kolkata 4 MW / 6.4 MWh LFP benchmark shows why underground operators buy batteries: hauling a passenger train to the next station during an outage is a safety requirement, not an energy trade.

The most bankable designs combine both layers. Explore SolarStoragePro's [C&I battery energy storage cabinets](/products/ci-battery-cabinets) for substation-scale 100-500 kWh building blocks and [grid-scale BESS containers](/products/energy-storage-system) for 1-5 MW traction and peak-shaving installations.

## 7. Procurement Checklist for Rail Operators and EPCs

Put these eight items into the tender rather than discovering them at factory acceptance:

1. **Raw load data** - >=24 h of <=1 s DC bus logging; lock the baseline before any savings share.
2. **Duty-cycle guarantee** - equivalent full cycles/day, DoD, ambient temperature and end-of-life capacity, aligned with the warranty.
3. **Response and voltage window** - <100 ms power step, allowable catenary voltage band and staged thresholds.
4. **Hybrid arbitration** - which medium takes sub-second pulses, which shifts energy, and the EMS logic.
5. **Emergency proof test** - loaded train haulage to the nearest station and tunnel ventilation backup during SAT.
6. **EMC and site qualification** - IEC 62236 / EN 50121, vibration, IP30+ enclosure, NFPA 855 / UL 9540A where applicable.
7. **SCADA and cyber interface** - IEC 61850 or Modbus mapping to traction SCADA, time sync and role-based access.
8. **Measurement and verification** - revenue-meter boundaries, one-way vs bidirectional tariffs and baseline adjustment.

Rail storage is no longer a novelty: verified projects now span Beijing, Qingdao, Zhengzhou, Shuohuang, Baoshen, Kolkata and Athens. The differentiator is matching the medium to the actual timetable and tariff, not to a generic datasheet.

**Planning a wayside storage or traction peak-shaving project?** Send us your 24-hour substation load profile and tariff structure - our engineers will model capacity, hybrid topology and payback, and prepare a tender-ready specification. [Contact SolarStoragePro](/contact) to start the feasibility review.""",
}

ZH = {
    "category": "轨道交通储能",
    "title": "铁路与地铁轨旁储能系统指南：再生制动能量回收、牵引削峰与容量配置",
    "description": "面向铁路局、地铁业主与EPC的轨旁储能工程指南：再生制动能量为何被浪费、如何基于1秒级负荷数据定容、LFP与钛酸锂/飞轮的工况分工、IEC 62924与GB/T 36287.1-2025合规要点，以及2025-2026年实测项目数据。",
    "body": """电气化铁路是典型的用电大户，同时也是能耗浪费最严重的场景之一。列车制动时牵引电机转为发电机，**再生制动能量**通常占牵引能耗的20%-40%。但在采用不可逆二极管整流器的直流牵引供电系统中，只有当同一供电臂上恰好有另一列车加速时，这部分电能才能被直接吸收；否则只能推高接触网电压，最终在制动电阻上以热量形式耗散——在地下隧道里，这些热量还得再消耗通风空调能耗去搬走。

**轨旁储能系统**（WESS）正在改变这一格局：安装于牵引变电所或分区所，毫秒级吸收制动脉冲并在下一次牵引时释放，同时兼稳压、削峰与应急牵引功能。本文结合2025-2026年公开可核验的工程数据，厘清不同介质的真实适用边界，并给出可落地的容量测算与招标条款。

## 一、再生制动能量为何被浪费，代价有多大

在750V、1500V或3kV直流制式下，牵引整流器只允许电能从交流电网单向流向直流母线。IEC 62924明确指出：当没有可接收负荷时，再生制动会"部分或全部失效"。传统上只有三条出路：

1. **邻车吸收**：零成本，但完全取决于行车密度与时刻表偶合，只有部分制动事件能匹配到同时加速的列车。
2. **制动电阻**：把多余电能变成热量，增加隧道通风负荷与电阻器维护量。
3. **可逆牵引变电所（能量回馈装置）**：将多余电能逆变为中压交流电返送电网，但涉及双向计量与上网结算，且可能对薄弱上游电网造成谐波污染。

规模并不小。中国城市轨道交通协会统计显示，截至2025年底全国城轨运营里程突破1.3万公里，2025年总电能耗**290.08亿千瓦时**，其中牵引能耗**151.47亿千瓦时**（同比增长7.05%）。北京市科委成果转化案例披露，再生制动能量约占牵引能耗的**30%-40%**，地面储能还可减少闸瓦/刹车片磨耗、降低制动电阻发热与变电所增容费用。

做投资测算时必须区分三个容易混淆的百分比：**再生能量占牵引能耗比例**（20%-40%，部分研究给出40%-60%）；**单座地面储能站节电率**（常见10%-18%，个案报道13%、18.6%、23%）；以及**全线综合节能率**（必然低于最优单站）。把三者混用，是项目收益被高估最常见的原因。

## 二、技术路线选型：功率型与能量型分层

地铁制动属于**高功率、超高频次**工况，而非一天两充两放的常规储能。繁忙车站每天可发生**400-600次浅充浅放**；按6,000次循环设计的常规LFP电池，在此工况下约3年即达到寿命终点，而钛酸锂（LTO）、超级电容与飞轮可承受数十万至上百万次浅循环。

| 方案 | 最佳适配 | 响应与循环能力 | 主要短板 |
|---|---|---|---|
| 制动电阻 | 存量改造、低初投资 | 瞬时/不限 | 能量白白耗散，隧道积热 |
| 可逆变电所（IGBT能馈） | 行车密集、具备上网结算条件的直流线路 | 约100ms/受电网约束 | 谐波与双向计量/上网审批 |
| 飞轮/超级电容/LTO | 直流母线直接吸收制动脉冲，400-600次/日 | <50-100ms/10^5-10^6次 | 能量密度低、单位kWh成本高 |
| **LFP/NMC 电池储能** | 多分钟能量转移、25kV交流削峰、光储融合、应急牵引 | <100ms/4,000-8,000次 | 不适合单独承担亚秒级脉冲 duty |
| **混合储能（功率层+能量层）** | 重载铁路与多制式混跑走廊 | 功率层吃脉冲，电池层移能量 | 需协调EMS与DC/DC或共母线设计 |

这正是2025-2026年国内城轨主流转向**混合/分层配置**的原因：青岛地铁6号线一期4站配飞轮、11站配中压逆变；朔黄重载铁路采用"飞轮+钛酸锂电池+功率路由器"。反之，当需求是**能量时移、网侧需量管理、光伏消纳与应急牵引保障**时，集装箱式LFP电池储能才是经济性正确的选择。

## 三、必须对齐的标准体系

铁路客户审核严格，通用电网侧储能规格书通常过不了牵引供电评审。

| 标准 | 适用范围 | 对轨旁储能的关键意义 |
|---|---|---|
| **IEC 62924:2017**（EN 62924） | 直流牵引固定式储能系统，I-IX级负载循环 | 规定要求与试验方法，覆盖电池、电容、飞轮，并明确线路电压补偿、峰值功率与整流器容量削减 |
| **IEEE Std 2657-2021** | 直流牵引能量回馈指南 | 北美参考依据，引用IEC 62924 |
| **GB/T 36287.1-2025** | 轨道交通地面装置 直流牵引供电能量利用 第1部分：储存系统 | 2025-01-24发布、2025-08-01实施；修改采用IEC 62924，新增飞轮系统构成、安装前调研、辅助系统要求与IP30防护等级 |
| **GB/T 36287.2-2026** | 第2部分：回馈系统 | 2026-10-30发布、2027-05-01实施，替代GB/T 36287-2018 |
| **IEC 62236 / EN 50121** | 铁路电磁兼容 | 与信号、牵引控制共址时的发射与抗扰要求 |
| **IEC 62619、UN38.3、GB/T 36276-2023、CE、IEC 60730** | 电池与控制系统安全 | B2B投标资格的基础认证栈 |

地下站与隧道场景还须叠加消防与疏散要求（北美NFPA 855/UL 9540A及当地消防审查）。SolarStoragePro工商业储能柜与电网级BESS集装箱已按IEC 62619、UN38.3、GB/T 36276-2023、CE、IEC 60730认证体系设计，并可提供电芯级溯源资料支撑铁路投标技术文件。

## 四、容量怎么算：从1秒级负荷数据到MW/MWh

直接报"多少MW配多少MWh"在轨交项目上几乎必然失真，因为制动脉冲短促且强依赖时刻表。可辩护的测算流程分六步：

1. **以不大于1秒的间隔采集至少24小时直流母线数据**，覆盖高峰、平峰与周末工况。重庆地方标准DBJ50/T-534-2025附录B明确要求：以时长不小于24小时、间隔不大于1秒的实测或仿真牵引负荷数据计算能量调度装置容量。
2. **剔除邻车直接吸收部分**，只把未被吸收的盈余计入储能可捕获能量；需按供电臂分区建模。
3. **用峰值盈余脉冲定功率**，而非平均能量，并计入变流效率与电压窗口裕度。例如某1500V直流变电所峰值制动脉冲平均1.2MW、持续45秒，可选**1.5MW双向PCS、阶跃响应<100ms**作为起点。
4. **用运营时段累计盈余定能量**。上述工况若高峰每小时20次、持续4小时，毛盈余为1,200kWh/h×4h=4,800kWh；按40%被邻车吸收，需转移**2,880kWh**。取0.90可用DoD、0.90往返效率、0.90寿命末期容量系数，2,880/0.729≈**3,950kWh标称容量**。
5. **叠加应急牵引能量**。若要求断电时将载客列车牵引至最近车站，按600kW×10分钟计需交付100kWh，并另设隧道通风与信号保安负荷的独立保护分区。
6. **校核循环寿命经济性**。用日均等效满充次数除以电芯循环寿命；若合同期内需换电，应把高频脉冲层交给LTO/超容/飞轮，由LFP承担较慢的能量层。

控制策略与容量同等重要。工程现场普遍采用分级网压阈值（如空载1,740V，10-50V分档启动）或模型预测控制决定何时吸收、保持与释放。北京交通大学2026年研究显示，APSO-MPC策略在仿真线路上使间接再生能量利用增加16.91kWh/次，同时减少28次充放电切换。

## 五、2025-2026年可核验项目的真实表现

| 项目 | 技术路线与规模 | 公开成效 |
|---|---|---|
| **北京地铁八通线**（全线，2026年8月披露） | 多介质地面储能+全线路智慧能源管理 | 全线年节电超390万度、年节费超327.6万元、年减排CO₂超2355.6吨 |
| **青岛地铁6号线一期** | 4站飞轮（2台1MW）+11站中压逆变 | 飞轮预计年节电约280万度，30年节费5880万元 |
| **青岛地铁11号线既有线改造** | 6台兆瓦级飞轮+12台能量回馈装置 | 日节电12000度以上，年均净节电430余万度、省电费约310余万元，30年净收益约9150万元 |
| **郑州地铁华南城站** | 1MW集装箱式飞轮，日均19小时挂网 | 日回收600kWh、年节电21.9万度，牵引网压波动降低25%（期刊实测） |
| **朔黄重载铁路**（2026年5月结题验收） | 飞轮+钛酸锂混合储能+跨变电所功率路由器，3站2区间 | 日均节电约4.2万度，年省电费超千万元，年减排CO₂超9500吨 |
| **包神铁路**（2025年9月，303公里） | 6.02MW新能源+**4MWh储能**，改造6座牵引变电所+1座分区所 | 27.5kV牵引供电接入、再生制动利用、牵引负荷削峰填谷与应急供电，年供绿电740万度 |
| **加尔各答地铁蓝线**（2026年2月） | **4MW/6.4MWh LFP储能**，台达印度承建，投资2亿卢比 | 印度首个地下地铁大规模电池储能；应急牵引至最近车站、尖峰管理、功率因数改善，回收期13-15年 |
| **雅典地铁1号线**（2026年7月试运行） | 西门子交通可逆变电所，投资410万欧元 | 预计年回收4,500MWh，相当于该线年用电量的12.5% |

从这些数字能看出两个商业现实：其一，多数地铁执行**直供电价、单向计量**，回馈电量往往缺乏补偿，因此轨旁储能可融资的收益常来自避免整流器/变电所增容、需量削减、制动闸瓦维护与应急保障，而不只是电价套利；其二，全线效果不能由单个标杆变电所外推，八通线390万度是整线协同优化结果，而非单台设备。

## 六、电池储能用在哪儿合适，哪儿不合适

若需求是**密集地铁、2分钟行车间隔下的直流母线高频脉冲捕获**，应优先选LTO、超级电容或飞轮，不要硬把LFP塞进500次/日的工况。而在以下四类场景，集装箱式LFP电池储能更具商业优势：

1. **重载与干线25kV交流走廊**：长下坡制动与剧烈波动的牵引负荷需要多分钟至小时级能量时移，LFP的能量密度与单位kWh成本胜出。
2. **网侧或共用中压母线削峰**：削减变电所最大需量、延缓主变增容，是典型的1-2次/日储能工况。
3. **光伏+储能牵引供电**：包神铁路"网—源—储—车"模式即以4MWh电池配合新能源实现削峰填谷与稳定供电。
4. **应急牵引与车站保安电源**：加尔各答4MW/6.4MWh LFP标杆说明，地下线路买电池的核心理由是电网故障时把载客列车安全牵引至最近车站，这是安全需求而非套利交易。

最具可融资性的方案往往是**双层混合**。可按变电所规模选用SolarStoragePro的[工商业电池储能柜](/products/ci-battery-cabinets)（100-500kWh模块），或针对1-5MW牵引削峰与网侧应用选用[电网级BESS集装箱](/products/energy-storage-system)。

## 七、铁路业主与EPC采购核查清单

建议把以下八项写进招标文件，而不是等到FAT阶段才发现：

1. **原始负荷数据**：要求提供不少于24小时、间隔不大于1秒的直流母线录波，并在约定节能分成前锁定基线。
2. **工况寿命保证**：明确日均等效满充次数、DoD、环境温度与寿命末期容量，质保条款须与该工况一致。
3. **响应与电压窗口**：规定功率阶跃<100ms、接触网允许电压带与分级阈值逻辑。
4. **混合仲裁边界**：明确功率层与能量层各自承担什么、EMS仲裁逻辑与并网点。
5. **应急模式实测**：SAT阶段演示载客列车牵引至最近车站及隧道通风备用切换。
6. **EMC与场地认证**：IEC 62236/EN 50121报告、振动与IP30+外壳证据，以及适用时的NFPA 855/UL 9540A。
7. **SCADA与信息安全**：对接牵引供电SCADA的IEC 61850或Modbus点表、时间同步与权限分级。
8. **节能量计量与验证**：界定计量表边界、单向/双向电价处理方式与基线调整方法。

轨旁储能已从示范走向规模化，北京、青岛、郑州、朔黄、包神、加尔各答与雅典均有可核验数据。真正决定项目成败的，是让储能介质匹配真实的时刻表与电价机制，而不是套用通用规格书。

**正在规划轨旁储能或牵引削峰项目？** 欢迎提供变电所24小时负荷曲线与电价结构，我们的工程团队将完成容量优化、混合拓扑比选与投资回收测算，并输出可直接用于招标的技术规格书。[联系 SolarStoragePro](/contact) 启动可行性评估。""",
}
