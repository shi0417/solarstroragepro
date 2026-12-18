# -*- coding: utf-8 -*-
"""Content module: BESS grounding, bonding and lightning protection design guide."""

SLUG = "bess-grounding-earthing-lightning-protection-design"
DATE = "2026-12-18"
READ_TIME = 11
TAGS = ["BESS", "Grounding", "Lightning Protection", "NEC 706", "IEC 62305", "Electrical Safety"]

EN = {
    "category": "Engineering Design",
    "title": "BESS Grounding, Bonding & Lightning Protection Design Guide: NEC 706, IEEE 80 and IEC 62305",
    "description": (
        "A 2026 engineering guide to grounding and lightning protection for containerized BESS: "
        "NEC 706 and IEC 60364 earthing rules, IEEE 80 step/touch safety, IEC 62305 lightning "
        "protection levels, coordinated SPDs, single-point comms shielding, and a commissioning checklist."
    ),
    "body": """A battery container can pass IEC 62619, UN38.3 and UL 9540A and still be unsafe the moment it is energized, because the single most neglected system — the grounding and lightning-protection design — was copied from the PV array next to it. In lightning-active regions, poorly earthed storage sites see failure rates 43–68% higher, and a single strike can mean RMB 150,000–800,000 of direct equipment loss before downtime is counted. Grounding is the cheapest safety system on a project and the most expensive to retrofit. This guide covers what EPCs and grid operators should actually specify.

## Three Networks, One Bonding Point

The most common design error is treating every earth connection as the same thing. A compliant BESS has three distinct networks that meet at a single bonded reference:

1. **Power-system grounding** — the fault-current return path for the AC and DC sides, governed by **NEC Article 706** in North America (>50 V AC or 60 V DC) and IEC 60364 TN/TT/IT classes elsewhere.
3. **Lightning protection** — an external air-termination and down-conductor system designed to NFPA 780 or IEC 62305, which deliberately draws a 200 kA strike to earth.
4. **Signal and communications referencing** — CAN-bus, RS-485 and IEC 61850 cable shields, which should be grounded at **one point only**.

Keep these three networks electrically separate along their run and **bond them together at grade** through a common grounding electrode system. Merging them into one conductor at every enclosure creates exactly the ground loop that produces noisy BMS readings and unexplained SCADA dropouts. Conversely, leaving them genuinely separate — an unbonded lightning ground beside an unbonded power ground — allows a lightning strike to raise one network hundreds of kilovolts above the other. NEC 250.106 and NFPA 780-2026 §4.13.3 both require the lightning electrodes to be interconnected with the electrical service and communications grounding electrodes.

## What the Codes Actually Require

| Standard | Scope | Requirement that matters for BESS |
|---|---|---|
| NEC 706 (US ESS) | >50 VAC / 60 VDC stationary storage | Bonding, disconnect and circuit-protection rules |
| IEC 60364 | TN / TT / IT supply systems (most non-US markets) | Earthing class and fault-loop impedance |
| NEC 250.52(A)(3) | Concrete-encased "Ufer" electrode | A poured BESS pad can double as the electrode |
| IEEE 80 | Utility-scale substation/plant | Step- and touch-voltage safety analysis |
| IEC 62305-3/4 | Lightning protection & SPDs | LPL selection, LPZ zones, SPD coordination |
| NFPA 780-2026 | Lightning protection (US) | Air terminals, down conductors, bonding distance |

For a permanently installed ESS above 50 V AC or 60 V DC, **NEC Article 706** sets the bonding, disconnect and circuit-protection baseline. The familiar 25 Ω figure is a benchmark for a single rod, pipe or plate electrode — if one rod misses it, add a second at least 6 ft (1.83 m) away. In dry or rocky soil a poured concrete pad used as a **Ufer ground** (NEC 250.52(A)(3)) often beats a driven rod. Outside North America, IEC 60364's TN, TT and IT system classes govern. One detail is routinely got wrong: many modern transformerless PCS designs run the **DC bus ungrounded or high-resistance grounded with continuous insulation monitoring**, not solidly grounded. Follow the PCS manufacturer's topology rather than a default assumption.

## Step and Touch: Why Low Resistance Alone Is Not Safety

**Ground potential rise (GPR)** is the real hazard. A utility-scale site needs a **IEEE 80 step- and touch-voltage analysis**; a low resistance reading does not guarantee a safe voltage gradient across the surface. With a 2–5 MWh container the available fault current is large, and a ring or grid must distribute metal through the soil so a person standing near the cabinet during a fault sees tolerable step and touch potentials. This is why NFPA 780-2026 says in Annex B that low earth resistance is desirable but not essential — spreading enough metal in the earth matters more. For lightning grounding it sets no earth-resistance value at all; the hard limits it sets (200 milliohms, 7.6.2.2.2) apply to **bonds**, not to earth.

## Earthing Resistance Targets: Three Numbers, Three Contexts

Buyers often quote one number as universal. It is not:

- **≤ 25 Ω** — NEC benchmark for a single rod/pipe/plate electrode.
- **< 10 Ω** — practical IEC 62305-3 target for reliable lightning performance.
- **~50 Ω** — acceptable in average soil under common US practice; NFPA 780 itself sets no earth-resistance limit for lightning grounding.

The Chinese practice commonly cited for storage areas is **≤ 1 Ω** (with ion-type electrodes in high-resistivity soil), and GB/T 34120 requires an **equipotential bonding resistance ≤ 0.03 Ω**. Soil resistivity changes with seasonal moisture, so a compliant reading at commissioning can drift; re-test on a defined maintenance cycle.

## Selecting the Lightning Protection Level

Under IEC 62305, estimate the expected annual strike frequency with ND = Ng × Ae × C1 × 10⁻⁶, where Ng is the regional ground flash density, Ae the equivalent collection area and C1 an environmental factor. Then pick the Lightning Protection Level:

| LPL | Efficacy | Rolling sphere | Mesh size | Min. current |
|---|---|---|---|---|
| I | 98% | 20 m | 5 × 5 m | 200 kA |
| II | 95% | 30 m | 10 × 10 m | 150 kA |
| III | 90% | 45 m | 15 × 15 m | 100 kA |
| IV | 80% | 60 m | 20 × 20 m | 100 kA |

**LPL I** is the right choice for utility-scale sites, lithium storage in regions above 10 flashes/km²/year, and any installation near hospitals or data centres. Do not accept **ESE (early streamer emission)** air terminals as a substitute: NFPA 780 has never listed them, and its technical committee found no empirical evidence for the claimed extended radius.

## SPDs Must Be Coordinated, Not Just Installed

IEC 62305-4 divides the site into nested **lightning protection zones (LPZ 0–3)**, with SPDs staged at the boundaries: Type 1 at the service entrance (10/350 µs, the direct-strike waveform), Type 2 at the distribution panel (8/20 µs), and Type 3 at sensitive PCS and BMS inputs. A practical container specification calls for DC SPDs at every PCS input and AC SPDs at every output, with a **residual voltage ≤ 1.5 kV** and a nominal discharge current of at least 20 kA. Anything less leaves the IGBTs exposed to the ground-potential counterstrike that burns them when grounding impedance exceeds roughly 10 Ω.

## The Container: Terminals, Shields and Corrosion

Specify **at least four symmetrically distributed grounding terminals** per metal enclosure, spaced no more than 5 m apart, connected with ≥ 50 mm² multi-strand copper; a three-box site should use a ≥ 25 mm² copper bus for the equipotential mesh. Two field details cause most of the long-term failures:

- **Shields:** ground a CAN-bus, RS-485 or IEC 61850 shield at **one end only**. Bonding both ends creates a loop that shows up as noisy telemetry and communications dropouts.
- **Corrosion:** never bond bare copper directly to galvanized steel in humid or coastal soil — it accelerates galvanic corrosion at the connection point. Aluminium must never touch soil or concrete. Use stainless-steel washers with hot-dip galvanized bolts, and inspect torque before each wet season.

## Commissioning Checklist

1. Run **Wenner four-pin soil resistivity tests** at multiple locations before the design is frozen — one sample across a large site is not representative.
2. Model the full grounding system (CDEGS or equivalent) and issue a step/touch and GPR report for utility-scale sites.
3. Verify **bonding continuity ≤ 0.03 Ω** (GB/T 34120) and earth resistance at commissioning with a fall-of-potential test; the potential probe sits at ~62% of the current-probe distance.
4. Confirm the lightning electrodes are bonded to the electrical service and communications grounds at grade.
5. Check SPD type, waveform rating, residual voltage and status indicators on both AC and DC sides.
6. Confirm PCS DC-bus grounding matches the manufacturer's topology and that insulation monitoring is active.
7. Space multiple rods at least the sum of their driven depths apart; a second rod closer than that adds almost nothing.
8. Re-test earth resistance and continuity every 3–5 years and after any ground disturbance.

## Two Field Results Worth Noting

A coastal 5 MW / 10 MWh wind-plus-storage project in a 45-thunderstorm-day zone used three-stage SPDs plus a Faraday-cage shield: a 62 m protection radius, ≤ 1.5 kV SPD residual and ≤ 3 m grid tap spacing; in three years of operation it recorded zero lightning-related faults. A Gobi-desert wind-storage site with 28 Ω native soil used deep-well electrodes with resistance-reducing backfill to reach 2.3 Ω, holding step voltage below 50 V.

Grounding, short-circuit protection and overvoltage protection are one coordinated safety strategy, not three separate checklists. Our [C&I battery cabinets](/products/ci-battery-cabinets) and [grid-scale storage systems](/products/energy-storage-system) are delivered with documented earthing schemes; if you want your next tender's grounding clauses reviewed before the drawings are issued, [talk to our engineering team](/contact).
""",
}

ZH = {
    "category": "工程设计",
    "title": "储能电站接地、等电位与防雷设计指南：NEC 706、IEEE 80 与 IEC 62305 工程实践",
    "description": (
        "面向 2026 年的集装箱储能接地与防雷设计指南：NEC 706 与 IEC 60364 接地规则、IEEE 80 跨步/接触电压安全、"
        "IEC 62305 防雷等级、SPD 分级配合、通讯屏蔽单点接地，以及可直接用于招标的调试验收清单。"
    ),
    "body": """一个电池集装箱可以通过 IEC 62619、UN38.3 和 UL 9540A，却在送电瞬间仍然不安全——因为最容易被忽视的系统，也就是接地与防雷设计，被直接照搬了旁边光伏阵列的做法。在雷电活跃地区，接地不良的储能场站故障率会高出 43%–68%；一次雷击在停机损失之外，还可造成 15 万至 80 万元的直接设备损失。接地是全项目最便宜的安全系统，却是最难改造的。本文梳理 EPC 与电网业主真正需要写进规范的内容。

## 三套网络，一个接地点

最常见的设计错误，是把所有接地连接都当成同一回事。一套合规的 BESS 有三套彼此独立、最终在一点汇接的网络：

1. **电力接地**——交直流侧的故障电流返回路径，北美遵循 **NEC 第 706 条**（适用于 50 V 交流 / 60 V 直流以上），其他市场多遵循 IEC 60364 的 TN/TT/IT 制式。
2. **防雷保护**——按 NFPA 780 或 IEC 62305 设计的外部接闪器与引下线系统，其作用是主动把 200 kA 雷电流引入大地。
3. **信号与通讯参考**——CAN 总线、RS-485 与 IEC 61850 电缆屏蔽层，应**仅在一点接地**。

三套网络在走线阶段保持独立，在地面通过共用接地装置汇接。若在每个箱体处把它们并成一根导体，恰恰会产生让 BMS 读数抖动、SCADA 莫名掉线的地环路；反过来，若把防雷地与电力地真正分开、互不正确等电位，雷击瞬间两套网络之间可能出现数十万伏的电位差，引发反击。NEC 250.106 与 NFPA 780-2026 第 4.13.3 条都要求防雷接地极与电气服务接地极、通讯接地极互连。

## 规范到底要求什么

| 标准 | 适用范围 | 对储能最关键的要求 |
|---|---|---|
| NEC 706（美国 ESS） | 50 VAC / 60 VDC 以上固定式储能 | 等电位连接、隔离与电路保护规则 |
| IEC 60364 | TN / TT / IT 供电制式（多数非美市场） | 接地制式与故障环路阻抗 |
| NEC 250.52(A)(3) | 混凝土包覆「Ufer」接地极 | 浇筑的储能基础可兼作接地极 |
| IEEE 80 | 大型电站/变电站 | 跨步电压与接触电压安全分析 |
| IEC 62305-3/4 | 防雷保护与 SPD | LPL 选型、LPZ 分区、SPD 配合 |
| NFPA 780-2026 | 美国防雷保护 | 接闪器、引下线、安全距离 |

对 50 V 交流 / 60 V 直流以上的固定式储能，**NEC 第 706 条**规定了等电位连接、隔离开关与电路保护的最低要求。常见的 25 Ω 只是单根接地棒、钢管或板状接地极的基准值；若一根达不到，应在至少 1.83 m（6 ft）以外增设第二根。在干燥或多岩土壤中，浇筑混凝土基础形成的 **Ufer 接地极**（NEC 250.52(A)(3)）往往比打入式接地棒效果更好。北美之外以 IEC 60364 的 TN/TT/IT 制式为准。还有一个经常被搞错的细节：许多现代无变压器 PCS 采用**直流母线不接地或高阻接地 + 持续绝缘监测**，而非直接接地。应以 PCS 厂家的拓扑为准，不要凭默认假设设计。

## 跨步与接触电压：低电阻不等于安全

真正的危险是**地电位升高（GPR）**。大型地面电站需要做 **IEEE 80 跨步电压与接触电压分析**；接地电阻读数低，并不能保证地表电位梯度安全。对 2–5 MWh 的集装箱，故障电流很大，必须通过环形或网格接地体把金属均匀分布到土壤中，使人在故障期间站在柜体旁时承受的跨步、接触电压处于可承受范围。这也解释了 NFPA 780-2026 附录 B 的说法：低接地电阻可取，但并非必须——在土壤中铺开足够多的金属更重要。防雷接地本身不设接地电阻限值；它规定的硬指标（200 毫欧，第 7.6.2.2.2 条）针对的是**连接**，而不是大地。

## 接地电阻目标：三个数字，三种语境

采购方常把某一个数字当成通用标准，其实不然：

- **≤ 25 Ω**——NEC 对单根接地棒/管/板的基准值。
- **< 10 Ω**——IEC 62305-3 对可靠防雷性能的实用目标。
- **约 50 Ω**——美国常规土壤中可接受的做法；NFPA 780 本身对防雷接地不设电阻限值。

国内储能区常引用的做法是 **≤ 1 Ω**（高土壤电阻率时采用离子接地极），GB/T 34120 要求**等电位连接电阻 ≤ 0.03 Ω**。土壤电阻率随季节含水量变化，验收时合格不代表长期合格，应按固定周期复测。

## 防雷等级的选取

按 IEC 62305，先用 ND = Ng × Ae × C1 × 10⁻⁶ 估算年预计雷击次数，其中 Ng 为区域雷暴日密度、Ae 为等效截收面积、C1 为环境校正因子，再选择防雷等级（LPL）：

| LPL | 防护效率 | 滚球半径 | 网格尺寸 | 最小雷电流 |
|---|---|---|---|---|
| I | 98% | 20 m | 5 × 5 m | 200 kA |
| II | 95% | 30 m | 10 × 10 m | 150 kA |
| III | 90% | 45 m | 15 × 15 m | 100 kA |
| IV | 80% | 60 m | 20 × 20 m | 100 kA |

大型地面电站、雷暴日密度超过 10 次/km²/年地区的锂电储能，以及靠近医院或数据中心的场站，应采用 **LPL I**。不要接受用 **ESE（提前放电）接闪器**替代常规接闪杆：NFPA 780 从未将其列入规范，其技术委员会也未发现所谓「扩大保护半径」有任何实证依据。

## SPD 必须分级配合，而不是装了就行

IEC 62305-4 把场站划分为嵌套的**雷电防护区（LPZ 0–3）**，SPD 在各区边界分级设置：入户处 Type 1（10/350 µs 直击雷波形）、配电柜 Type 2（8/20 µs）、PCS 与 BMS 敏感输入端 Type 3。实用的集装箱配置要求：每个 PCS 直流输入端与交流输出端均设 SPD，**残压 ≤ 1.5 kV**、标称放电电流不小于 20 kA。若不达标，当接地阻抗超过约 10 Ω 时，地电位反击足以烧毁 IGBT。

## 箱体细节：端子、屏蔽与腐蚀

每个金属箱体应设**至少四个对称分布的接地端子**，相邻间距不超过 5 m，采用 ≥ 50 mm² 多股铜缆连接；多箱体场站应以 ≥ 25 mm² 铜排建立等电位网。两个现场细节导致大多数长期失效：

- **屏蔽层**：CAN 总线、RS-485 或 IEC 61850 屏蔽层**只在一端接地**。两端都接地会形成环路，表现为遥测噪声和通讯中断。
- **腐蚀**：在潮湿或沿海土壤中，切勿把裸铜直接压接到镀锌钢上，会加速连接点处的电偶腐蚀；铝材绝不可接触土壤或混凝土。应使用不锈钢垫片配热镀锌螺栓，并在雨季前检查紧固力矩。

## 调试验收清单

1. 设计冻结前在多个点位做 **Wenner 四极法土壤电阻率测试**——大型场站只取一个点不具代表性。
2. 用 CDEGS 或等效软件对整套接地系统进行建模，大型电站应出具跨步/接触电压与 GPR 分析报告。
3. 验收时以电位降法实测接地电阻（电位探针位于电流探针距离约 62% 处），并确认**等电位连接电阻 ≤ 0.03 Ω**（GB/T 34120）。
4. 确认防雷接地极已在地面与电气服务接地、通讯接地完成汇接。
5. 逐项检查交直流侧 SPD 的型式、波形额定值、残压与状态指示。
6. 确认 PCS 直流母线接地方式与厂家拓扑一致，且绝缘监测功能处于投入状态。
7. 多根接地棒的间距不小于各自入土深度之和；间距过近的第二根棒几乎不起作用。
8. 每 3–5 年以及任何地面开挖作业后，复测接地电阻与等电位连接。

## 两个值得参考的现场结果

某沿海 5 MW / 10 MWh 风储项目位于年雷暴日 45 天区域，采用三级 SPD 加法拉第笼屏蔽：保护半径 62 m、SPD 残压 ≤ 1.5 kV、接地网搭接间距 ≤ 3 m，投运三年零雷击故障。某戈壁风储场站原生土壤电阻率 28 Ω，通过深井接地极配降阻剂回填降至 2.3 Ω，跨步电压稳定控制在 50 V 以下。

接地、短路保护与过电压保护是一个协同的安全策略，而不是三份互不相干的检查表。我们的[工商业储能柜](/products/ci-battery-cabinets)与[电网级储能系统](/products/energy-storage-system)均随货提供成文的接地方案；若您希望在下一份招标的接地条款定稿前获得工程复核，欢迎[联系我们的技术团队](/contact)。
""",
}
