# 阶段 1.5：知识点与真题关联报告

日期：2026-12-10。仅修改 `data/questions.json` 的 `concept_ids`，由现有脚本重建 `data/stats.json`，新增本报告。没有新增依赖。

## 结果

- 要点覆盖 **132/132（100%）**；题目关联 **400/400（100%）**；原来29道空关联题全部补齐。
- 关联边从 481 条变为 629 条：新增 295 条，保留 334 条，移除 147 条明显错误关联（下文逐条列出）。
- 每要点题数：最少 **1**，中位 **2**，最多 **60**。
- 每题要点数：1个231题、2个111题、3个56题、4个2题。398/400题在1–3个范围；4个的两题为 `2024-h1-25`、`2023-h1-pm-25`，为保留原有同科目关联，同时补充实际端子知识或故障定位。
- 兜底 **36/295 条新增关联（12.20%）**，占全部关联 **36/629（5.72%）**；涉及 34 道题。

覆盖指“可打开相关真题练习”，不等于132个要点都有直接考查其全部内容的真题。兜底仍存在明显的教学精度限制。

## 方法与保留原则

1. 先展开知识树，建立概念→科目映射，对所有候选及最终全部关联执行科目一致断言。原有跨科目关联145条与硬约束冲突，逐条删除；另删除2条纯电抗相位题误挂的 `ohm-basic`，理由见末表。同科目其余旧关联全部保留；未把“保留”当成已全面复核的质量保证。
2. 通读132个要点的title/tags/body，按正文的实际对象、公式和条件匹配题干，排除章末重复通用段落带来的假匹配。规范空白、结合日文同义表达：許容電流/電流容量、接地/アース、遮断器/ブレーカー。没有仅用词频分数把最高分候选自动挂上。
3. 对题干缺失细节的题结合四个选项、官方答案与原图。否定问核查所有选项，不把错误选项中的错误陈述当知识结论。回次/题号/PDF位置用于定位主科目和相邻章节（1–5理论、6–10配电、11–18器材、19–23施工、24–27检查、28–30法规、31–50配线图），位置只作辅助，不替代内容判断。
4. 直接用本机图像查看查看原题图片，没有启动Qwen或占用其约29GB内存。查看串并联/开关短接、L/C波形、剥线/压接工具、灯座照片等；配线题还查看2025-h2、2024-h2、2023-h1-pm、2023-h2-am的公共图。确认2025-h2第37题为片切支路、2024-h2第46题为楼梯3路区段、2023-h1-pm第42题关联楼梯4路开关セ回路。没有把局部题干的空白当作无图。
5. 真题未直接涉及的细分知识采用同科目前置知识、相邻材料或综合检查题兜底，逐条写明没有考到的内容。没有随机选题；随机数仅用于质量抽查。优先控制每题1–3个关联，保留已有正确关联时允许上述2题达到4个。

## 15条随机抽查

抽样总体为最终295条新增边，以 `(题目ID, concept_id)` 排序后运行 `random.Random(20261210).sample(edges, 15)`。逐条对照题干、选项、原题图片和要点正文；依赖指定位置的配线题结合公共图。抽查单位是新增边，不是整道题。

首轮抽查曾发现1条错误：特殊场所（可燃气体/粉尘）工法题误挂“屋外・湿気のある場所の器具”。已修正2023-h2-pm-22及2025-h1-22的同类新增关联为金属管工事，并重新检查工法规则。随后补强导通试验的直接关联、删除一条多余兜底，在最终边集合上重新按相同种子抽样，结果如下。没有因错误数未超过2而保留已发现的错误。

| 题号 | 题目摘要 | 新关联要点 | 判断 | 核对依据 |
|---|---|---|---|---|
| 2025-h2-28 | 用品安全法的制造销售规制与危险预防目的 | 電気用品安全法の目的 (`pse-purpose`) | 合理 | 选项分别陈述工事士法和用品安全法的对象/目的 |
| 2024-h1-17 | 照片识别线附防水灯座 | スイッチとコンセント (`switch-outlet`) | 勉强 | 灯座与插座均用于电源接续，但图中是灯座，不直接考开关/插座。已降级兜底。 |
| 2025-h1-37 | 公共图⑦接地电阻上限，题设无地络保护 | 機器・分電盤・接地の表示 (`symbol-machine`) | 合理 | 图纸指定的设备接地显示及接地条件 |
| 2025-h1-26 | 接地电阻计的电池、地电压和辅助极检查 | 地電圧と測定誤差 (`earth-voltage`) | 合理 | 选项明确要求测量前检查地电压 |
| 2023-h2-pm-23 | 硬质PVC管的支持间距、接头与湿气施工 | 合成樹脂管工事 (`plastic-work`) | 合理 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2023-h2-am-05 | 三相三线三角负载断线后的支路电流 | 三相交流の線間電圧と電力 (`three-phase`) | 合理 | 三相结线的电压、电流或功率计算 |
| 2024-h2-49 | 图⑲连接盒接线作业不用哪种工具 | 施工に必要な工具 (`drawing-tool`) | 合理 | 接线盒内连接作业所需工具 |
| 2024-h1-21 | 三相电动机线路的可挠管种类与施工环境 | 金属可とう電線管工事 (`flexible-work`) | 合理 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2024-h1-10 | 分支回路遮断器、电线及插座额定值组合 | コンセントの定格 (`outlet-rating`) | 合理 | 分支回路、断路器与插座额定值配合 |
| 2023-h1-pm-21 | 住宅分电盘的中性极、保护极与结线 | ねじ端子への接続 (`terminal`) | 勉强 | 涉及分电盘中性极接线，但未直接考螺丝端子工艺。已降级兜底。 |
| 2024-h2-08 | 30℃以下管内四根IV线的许容电流折减 | 抵抗と温度の関係 (`temperature`) | 勉强 | 题设30℃约束载流量，并不考R随温度的变化。 |
| 2025-h2-24 | 完工检查④用回路计/导通检查器进行导通试验 | 導通試験 (`continuity`) | 合理 | 题干④明确列出导通试验与回路计/导通检查器 |
| 2023-h1-pm-35 | 公共图⑤指定200V回路的绝缘电阻下限 | 指定箇所と回路の追跡 (`drawing-route`) | 合理 | 追踪指定回路及其电压，判断该处绝缘条件 |
| 2023-h2-am-12 | IV、HIV、MI及VVF等材料的耐热比较 | IV電線と絶縁電線 (`iv`) | 勉强 | 耐热比较选项包含IV，正解为MI电缆；只覆盖部分材料基础。 |
| 2025-h1-15 | 霓虹变压器与灯具等设备组合辨错 | 変圧器の変圧比 (`transformer`) | 合理 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |

**最终抽查：11条合理、4条勉强、0条错误。严格“合理”通过率11/15（73.3%）；包含已披露相关基础练习则15/15可用。没有将“勉强”计为精确匹配。** 小样本不证明其余关联都已达到直接命中水平。

## 仍然较弱的要点

以下要点的最终练习入口仅由兜底建立（没有保留边或本次精确边）；优先补充真正直接考题时应从这些要点开始。

`business-law`（電気工事業と作業者の資格）, `c-earth`（C種接地工事）, `capacitance`（静電容量と電荷）, `capacitor-correction`（進相コンデンサと力率改善）, `clamp`（クランプ形電流計）, `conductor-insulator`（導体と絶縁体）, `current-density`（電流密度と発熱）, `dedicated`（専用回路と分電盤）, `drop-rate`（電圧降下率）, `fault-location`（絶縁不良箇所の切り分け）, `frequency`（周波数と周期）, `ground-voltage`（使用電圧と対地電圧）, `loss`（電線の電力損失）, `magnetic-induction`（磁界と電磁誘導）, `meters`（電圧計・電流計・抵抗計）, `phase-check`（相順と電動機の回転方向）, `rms`（正弦波交流の実効値）, `service`（引込線と責任分界点）, `technical-earth`（接地に関する規定の読み方）, `technical-version`（法令・規格と過去問の時点）, `temperature`（抵抗と温度の関係）, `terminal`（ねじ端子への接続）。

其他要点虽有直接/保留关联，也可能同时有较弱边，如IV的非IV材料题、张线器到通线工具、光伏逆变设备到变压器、灯座到开关插座；逐条见下表。保留的旧边还可能粒度过宽（例如一般施工/检查要点），本次未对所有保留边作全面语义认证。

## 全部兜底关联与限制

| 题号 | 要点 | 兜底依据及局限 |
|---|---|---|
| 2025-h2-11 | `metal-conduit` 金属管と附属品 | 金属线槽与金属管同属金属保护材料，但题目不直接考管附件 |
| 2025-h2-12 | `iv` IV電線と絶縁電線 | EEF电缆耐热等级；IV要点仅覆盖绝缘材料和电线类型的基础 |
| 2025-h2-15 | `transformer` 変圧器の変圧比 | 光伏逆变设备与变压器都是电能变换设备，但本题不考变压比 |
| 2025-h2-18 | `drill-tools` 穴あけ工具と通線工具 | 张线器属于施工工具，本要点为开孔和穿线工具，无专用张线器要点 |
| 2025-h1-12 | `iv` IV電線と絶縁電線 | 橡胶软线载流量，只能练习绝缘电线与导体规格基础 |
| 2024-h2-12 | `iv` IV電線と絶縁電線 | CV电缆的耐热等级，非IV专用题 |
| 2024-h2-16 | `iv` IV電線と絶縁電線 | EEF电缆识别，非IV专用题 |
| 2024-h1-17 | `switch-outlet` スイッチとコンセント | 线附防水灯座与插座同属电源接续器具，但不是开关/插座专用题 |
| 2023-h2-am-12 | `iv` IV電線と絶縁電線 | MI电缆耐热比较，选项包含IV但不直接考IV主体 |
| 2023-h2-am-17 | `lighting` 照明器具と光源 | 进相电容器用于灯具补偿，属于照明附属设备，非光源本体 |
| 2023-h2-pm-12 | `iv` IV電線と絶縁電線 | 无卤电缆特性，非IV专用题 |
| 2023-h1-am-12 | `iv` IV電線と絶縁電線 | CV/HIV/VVR/IV耐热比较，与IV有交集但非专用题 |
| 2023-h1-am-16 | `iv` IV電線と絶縁電線 | EEF电缆环保特性，非IV专用题 |
| 2023-h1-pm-12 | `iv` IV電線と絶縁電線 | 器具软线的使用环境，与IV只共享绝缘电线基础 |
| 2023-h1-pm-21 | `terminal` ねじ端子への接続 | 分电盘中性极/保护极的端子接线；没有直接考螺丝拧紧或轮作方向 |
| 2024-h2-03 | `loss` 電線の電力損失 | 接触点I²Rt发热与导线I²R损耗共享基础，但不是线路损耗专题 |
| 2023-h1-am-04 | `rms` 正弦波交流の実効値 | 交流100V与支路电流按有效值计算功率；不直接考峰值换算 |
| 2025-h2-04 | `frequency` 周波数と周期 | 正弦波周期与相位的入门识图；不考T=1/f数值计算 |
| 2024-h2-04 | `capacitance` 静電容量と電荷 | 图中C元件及相位超前；不直接考Q=CV |
| 2024-h2-04 | `capacitor-correction` 進相コンデンサと力率改善 | 电容电流超前是补偿滞后无功的前置知识；本题不含补偿计算 |
| 2025-h2-04 | `magnetic-induction` 磁界と電磁誘導 | 图中L的交流响应是电磁感应的相关基础；不考磁通/感应公式 |
| 2025-h1-02 | `current-density` 電流密度と発熱 | 直径与截面积关系是电流密度计算的前置知识；不直接考J=I/A |
| 2024-h1-02 | `conductor-insulator` 導体と絶縁体 | 导体电阻率和材质的基础题；不考绝缘体识别 |
| 2025-h1-06 | `drop-rate` 電圧降下率 | 给定200V和允许4V压降，可换算2%；原题问选线，不直接问百分率 |
| 2024-h2-08 | `temperature` 抵抗と温度の関係 | 许容电流题限定周温30℃，用于复习温度与载流基础；不考电阻温度系数 |
| 2023-h1-pm-09 | `service` 引込線と責任分界点 | 从幹线到分支的电路边界识别；没有直接考供电责任分界点 |
| 2024-h1-09 | `dedicated` 専用回路と分電盤 | 含电动机的幹线与分支保护计划；不直接问分电盘专用回路布置 |
| 2023-h1-am-22 | `c-earth` C種接地工事 | 200V的D种接地题对照C/D电压界限；本题不是C种直接题 |
| 2023-h1-pm-25 | `fault-location` 絶縁不良箇所の切り分け | 异常电压定位中性线断线，练习故障分段思路；非绝缘不良定位题 |
| 2023-h1-pm-24 | `phase-check` 相順と電動機の回転方向 | 竣工通电试验的综合检查入口；不直接考三相相序/反转 |
| 2023-h2-am-30 | `ground-voltage` 使用電圧と対地電圧 | 练习先辨认电压概念；仅考低压分类，未直接比较对地电压 |
| 2023-h1-am-30 | `technical-earth` 接地に関する規定の読み方 | 保护条文中的地络及遮断器，与接地保护相关；不直接考接地电阻 |
| 2024-h1-30 | `technical-version` 法令・規格と過去問の時点 | 保留2024年省令原题作为法规时点复习；不考法规修订对比 |
| 2023-h2-pm-28 | `business-law` 電気工事業と作業者の資格 | 工事士个人资格作业范围，用于区分企业手续与个人资格；不直接考企业登记 |
| 2025-h1-15 | `meters` 電圧計・電流計・抵抗計 | 选项中的零相互感器/漏电报警用于电气检测；未直接考电压电流电阻表 |
| 2023-h2-pm-15 | `clamp` クランプ形電流計 | 漏电断路器零相互感器与钳形表共享磁检测基础；未直接考钳表操作 |

## 每要点题数分布

| 题数 | 要点个数 |
|---:|---:|
| 1 | 56 |
| 2 | 13 |
| 3 | 6 |
| 4 | 13 |
| 5 | 6 |
| 6 | 8 |
| 7 | 5 |
| 8 | 11 |
| 9 | 5 |
| 10 | 2 |
| 13 | 1 |
| 15 | 1 |
| 18 | 1 |
| 22 | 1 |
| 37 | 1 |
| 46 | 1 |
| 60 | 1 |

| 科目 | 要点ID | 标题 | 题数 |
|---|---|---|---:|
| kiso-riron | `ohm-basic` | オームの法則の基本 | 10 |
| kiso-riron | `series` | 抵抗の直列接続 | 5 |
| kiso-riron | `parallel` | 抵抗の並列接続 | 4 |
| kiso-riron | `wire-resistance` | 導体の抵抗と寸法 | 7 |
| kiso-riron | `kirchhoff` | 接続点の電流と閉回路の電圧 | 1 |
| kiso-riron | `switch-circuit` | スイッチを含む合成抵抗 | 2 |
| kiso-riron | `dc-power` | 抵抗負荷の電力 | 5 |
| kiso-riron | `energy` | 電力量と使用時間 | 4 |
| kiso-riron | `joule` | ジュール熱と接触不良 | 5 |
| kiso-riron | `efficiency` | 効率と入力・出力 | 1 |
| kiso-riron | `heat-unit` | 熱量の単位換算 | 1 |
| kiso-riron | `loss` | 電線の電力損失 | 1 |
| kiso-riron | `rms` | 正弦波交流の実効値 | 1 |
| kiso-riron | `frequency` | 周波数と周期 | 1 |
| kiso-riron | `reactance` | コイルとコンデンサのリアクタンス | 2 |
| kiso-riron | `impedance` | インピーダンスと直列交流回路 | 2 |
| kiso-riron | `power-factor` | 有効電力と力率 | 5 |
| kiso-riron | `three-phase` | 三相交流の線間電圧と電力 | 9 |
| kiso-riron | `conductor-insulator` | 導体と絶縁体 | 1 |
| kiso-riron | `current-density` | 電流密度と発熱 | 1 |
| kiso-riron | `capacitance` | 静電容量と電荷 | 1 |
| kiso-riron | `magnetic-induction` | 磁界と電磁誘導 | 1 |
| kiso-riron | `capacitor-correction` | 進相コンデンサと力率改善 | 1 |
| kiso-riron | `specific-heat` | 比熱と加熱に必要な電力量 | 1 |
| haiden | `single-two` | 単相2線式 | 4 |
| haiden | `single-three` | 単相3線式 | 8 |
| haiden | `neutral` | 中性線の電流と断線 | 8 |
| haiden | `three-wire` | 三相3線式 | 3 |
| haiden | `service` | 引込線と責任分界点 | 1 |
| haiden | `load-balance` | 負荷の平衡と配電計画 | 6 |
| haiden | `voltage-drop` | 単相2線式の電圧降下 | 6 |
| haiden | `drop-rate` | 電圧降下率 | 1 |
| haiden | `ampacity` | 電線の許容電流 | 15 |
| haiden | `derating` | 電流減少係数 | 8 |
| haiden | `temperature` | 抵抗と温度の関係 | 1 |
| haiden | `wire-size` | 電線の太さの選定手順 | 4 |
| haiden | `branch-basic` | 分岐回路の役割 | 8 |
| haiden | `breaker-wire` | 遮断器と電線の協調 | 8 |
| haiden | `outlet-rating` | コンセントの定格 | 8 |
| haiden | `motor-feeder` | 電動機を含む幹線 | 8 |
| haiden | `demand` | 需要率と不等率 | 1 |
| haiden | `dedicated` | 専用回路と分電盤 | 1 |
| kiki | `motor` | 三相誘導電動機 | 9 |
| kiki | `transformer` | 変圧器の変圧比 | 4 |
| kiki | `lighting` | 照明器具と光源 | 7 |
| kiki | `mccb` | 配線用遮断器 | 4 |
| kiki | `elcb` | 漏電遮断器 | 1 |
| kiki | `switch-outlet` | スイッチとコンセント | 4 |
| kiki | `vvf` | VVFケーブル | 1 |
| kiki | `iv` | IV電線と絶縁電線 | 10 |
| kiki | `metal-conduit` | 金属管と附属品 | 3 |
| kiki | `plastic-conduit` | 合成樹脂管 | 7 |
| kiki | `connectors` | リングスリーブと差込形コネクタ | 1 |
| kiki | `boxes` | ボックスと支持材料 | 8 |
| kiki | `stripper` | ワイヤストリッパとケーブルストリッパ | 1 |
| kiki | `crimper` | 圧着工具 | 1 |
| kiki | `pipe-tools` | リーマ・パイプベンダ・ねじ切り器 | 9 |
| kiki | `drill-tools` | 穴あけ工具と通線工具 | 6 |
| kiki | `meters` | 電圧計・電流計・抵抗計 | 1 |
| kiki | `clamp` | クランプ形電流計 | 1 |
| sekou | `splice` | 電線接続の基本条件 | 18 |
| sekou | `sleeve-size` | リングスリーブの選定 | 3 |
| sekou | `terminal` | ねじ端子への接続 | 1 |
| sekou | `polarity` | 極性と器具端子 | 1 |
| sekou | `cord` | コードとキャブタイヤケーブル | 1 |
| sekou | `waterproof` | 屋外・湿気のある場所の器具 | 3 |
| sekou | `cable-work` | ケーブル工事 | 6 |
| sekou | `metal-work` | 金属管工事 | 6 |
| sekou | `plastic-work` | 合成樹脂管工事 | 6 |
| sekou | `flexible-work` | 金属可とう電線管工事 | 4 |
| sekou | `duct-work` | 金属線ぴとダクト | 6 |
| sekou | `fire-stop` | 貫通部と他設備との関係 | 1 |
| sekou | `d-earth` | D種接地工事 | 5 |
| sekou | `c-earth` | C種接地工事 | 1 |
| sekou | `earth-wire` | 接地線と接地極 | 1 |
| sekou | `earth-omit` | 接地工事の省略条件 | 4 |
| sekou | `leak-protection` | 漏電遮断器と接地の併用 | 7 |
| sekou | `shock` | 感電防止と停電作業 | 3 |
| kensa | `visual` | 目視点検 | 1 |
| kensa | `continuity` | 導通試験 | 1 |
| kensa | `tester` | 回路計の使い方 | 8 |
| kensa | `voltage-measure` | 電圧と極性の確認 | 2 |
| kensa | `current-measure` | 電流と電力の測定 | 2 |
| kensa | `sequence` | 検査の順序と記録 | 22 |
| kensa | `megger` | 絶縁抵抗計の原理 | 4 |
| kensa | `insulation-limit` | 低圧電路の絶縁抵抗基準 | 5 |
| kensa | `megger-setup` | 絶縁抵抗測定の準備 | 13 |
| kensa | `megger-terminals` | 絶縁抵抗計の端子 | 1 |
| kensa | `leak-current` | 漏れ電流による確認 | 4 |
| kensa | `fault-location` | 絶縁不良箇所の切り分け | 1 |
| kensa | `earth-meter` | 接地抵抗計 | 3 |
| kensa | `earth-layout` | 補助接地極の配置 | 1 |
| kensa | `earth-voltage` | 地電圧と測定誤差 | 1 |
| kensa | `earth-result` | 接地抵抗値の判定 | 4 |
| kensa | `phase-check` | 相順と電動機の回転方向 | 1 |
| kensa | `troubleshoot` | 停電・短絡・漏電の切り分け | 1 |
| haisen-zu | `symbol-light` | 照明器具の図記号 | 2 |
| haisen-zu | `symbol-switch` | スイッチの図記号 | 8 |
| haisen-zu | `symbol-outlet` | コンセントの図記号 | 9 |
| haisen-zu | `symbol-route` | 配線の線種と敷設場所 | 1 |
| haisen-zu | `symbol-wire` | 電線・ケーブル・管の表記 | 4 |
| haisen-zu | `symbol-machine` | 機器・分電盤・接地の表示 | 60 |
| haisen-zu | `multi-basic` | 単線図から複線図へ | 1 |
| haisen-zu | `multi-single` | 片切スイッチの結線 | 1 |
| haisen-zu | `multi-three` | 3路スイッチの結線 | 1 |
| haisen-zu | `multi-four` | 4路スイッチの結線 | 1 |
| haisen-zu | `multi-count` | ボックス内の接続本数 | 37 |
| haisen-zu | `multi-earth` | 接地線を含む複線図 | 1 |
| haisen-zu | `drawing-notes` | 共通注意事項の読み取り | 1 |
| haisen-zu | `drawing-route` | 指定箇所と回路の追跡 | 46 |
| haisen-zu | `drawing-material` | 材料写真との対応 | 2 |
| haisen-zu | `drawing-tool` | 施工に必要な工具 | 7 |
| haisen-zu | `drawing-count` | 器具数・心線数の数え方 | 1 |
| haisen-zu | `drawing-review` | 配線図の解答後の確認 | 1 |
| hourei | `law-purpose` | 電気工事士法の目的 | 2 |
| hourei | `work-category` | 一般用電気工作物等の区分 | 2 |
| hourei | `second-scope` | 第二種電気工事士の作業範囲 | 6 |
| hourei | `minor-work` | 軽微な工事と資格を要する作業 | 1 |
| hourei | `license-duty` | 免状の携帯と提示 | 2 |
| hourei | `first-recognized` | 第一種免状と認定制度 | 1 |
| hourei | `voltage-class` | 低圧・高圧・特別高圧 | 2 |
| hourei | `ground-voltage` | 使用電圧と対地電圧 | 1 |
| hourei | `technical-safety` | 絶縁と過電流保護の原則 | 9 |
| hourei | `technical-earth` | 接地に関する規定の読み方 | 1 |
| hourei | `technical-location` | 施設場所による制限 | 1 |
| hourei | `technical-version` | 法令・規格と過去問の時点 | 1 |
| hourei | `pse-purpose` | 電気用品安全法の目的 | 1 |
| hourei | `pse-mark` | PSEマークの区別 | 8 |
| hourei | `pse-business` | 届出事業者と適合確認 | 2 |
| hourei | `pse-rating` | 製品表示と使用条件 | 1 |
| hourei | `business-law` | 電気工事業と作業者の資格 | 1 |
| hourei | `safety-system` | 設備保安と管理責任 | 2 |

## 新增关联审计清单

下表记录全部新增边，兜底的详细限制以上表为准。题目ID保留回次与题号，可回查questions.json中figure及context_figures。

| 题号 | 新增要点 | 类型 | 依据 |
|---|---|---|---|
| 2023-h1-am-01 | `series` | 精确 | 开关改变支路、短接电阻后进行串并联计算 |
| 2023-h1-am-01 | `switch-circuit` | 精确 | 开关改变支路、短接电阻后进行串并联计算 |
| 2023-h1-am-04 | `dc-power` | 精确 | 电阻负载的电压、电流和功率关系 |
| 2023-h1-am-04 | `rms` | 兜底 | 交流100V与支路电流按有效值计算功率；不直接考峰值换算 |
| 2023-h1-am-06 | `three-wire` | 精确 | 三相3线供电、断线或三线电损 |
| 2023-h1-am-07 | `load-balance` | 精确 | 两侧负载平衡对中性线电流、损耗的影响 |
| 2023-h1-am-07 | `single-three` | 精确 | 单相3线电源和中性线 |
| 2023-h1-am-10 | `branch-basic` | 精确 | 分支回路、断路器与插座额定值配合 |
| 2023-h1-am-10 | `outlet-rating` | 精确 | 分支回路、断路器与插座额定值配合 |
| 2023-h1-am-11 | `boxes` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2023-h1-am-12 | `iv` | 兜底 | CV/HIV/VVR/IV耐热比较，与IV有交集但非专用题 |
| 2023-h1-am-13 | `boxes` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2023-h1-am-13 | `drill-tools` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2023-h1-am-15 | `lighting` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2023-h1-am-15 | `transformer` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2023-h1-am-16 | `iv` | 兜底 | EEF电缆环保特性，非IV专用题 |
| 2023-h1-am-17 | `lighting` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2023-h1-am-17 | `switch-outlet` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2023-h1-am-18 | `stripper` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2023-h1-am-18 | `vvf` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2023-h1-am-21 | `leak-protection` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2023-h1-am-22 | `c-earth` | 兜底 | 200V的D种接地题对照C/D电压界限；本题不是C种直接题 |
| 2023-h1-am-23 | `flexible-work` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2023-h1-am-24 | `tester` | 精确 | 仪表量程、读数、零位或仪表形式 |
| 2023-h1-am-26 | `earth-result` | 精确 | 测得接地电阻与保护装置条件的判定 |
| 2023-h1-am-27 | `current-measure` | 精确 | 电压并联、电流串联及功率表结线 |
| 2023-h1-am-27 | `voltage-measure` | 精确 | 电压并联、电流串联及功率表结线 |
| 2023-h1-am-28 | `first-recognized` | 精确 | 自家用低压部分超出第二种范围，与认证制度作业范围对照 |
| 2023-h1-am-30 | `technical-earth` | 兜底 | 保护条文中的地络及遮断器，与接地保护相关；不直接考接地电阻 |
| 2023-h1-am-33 | `symbol-machine` | 精确 | 图纸指定的设备接地显示及接地条件 |
| 2023-h1-am-36 | `drawing-route` | 精确 | 追踪指定回路及其电压，判断该处绝缘条件 |
| 2023-h1-am-38 | `symbol-wire` | 精确 | 图纸指定导线的种类与最小尺寸 |
| 2023-h1-am-41 | `multi-count` | 精确 | 由公共图展开接线，统计连接群、线径与连接器数量 |
| 2023-h1-am-42 | `multi-count` | 精确 | 由公共图展开接线，统计连接群、线径与连接器数量 |
| 2023-h1-am-47 | `multi-count` | 精确 | 由公共图展开接线，统计连接群、线径与连接器数量 |
| 2023-h1-pm-01 | `parallel` | 精确 | 原图为串并联电阻网络 |
| 2023-h1-pm-01 | `series` | 精确 | 原图为串并联电阻网络 |
| 2023-h1-pm-03 | `dc-power` | 精确 | 用电量/时间求功率，再利用P=VI求电压 |
| 2023-h1-pm-06 | `single-two` | 精确 | 单相2线往返导线电阻 |
| 2023-h1-pm-06 | `voltage-drop` | 精确 | 分段线路的电压降计算 |
| 2023-h1-pm-07 | `single-three` | 精确 | 单相3线电源和中性线 |
| 2023-h1-pm-08 | `derating` | 精确 | 管内多根导线或多芯电缆的载流量折减 |
| 2023-h1-pm-09 | `service` | 兜底 | 从幹线到分支的电路边界识别；没有直接考供电责任分界点 |
| 2023-h1-pm-10 | `branch-basic` | 精确 | 分支回路、断路器与插座额定值配合 |
| 2023-h1-pm-10 | `outlet-rating` | 精确 | 分支回路、断路器与插座额定值配合 |
| 2023-h1-pm-11 | `boxes` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2023-h1-pm-12 | `iv` | 兜底 | 器具软线的使用环境，与IV只共享绝缘电线基础 |
| 2023-h1-pm-13 | `drill-tools` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2023-h1-pm-13 | `pipe-tools` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2023-h1-pm-16 | `plastic-conduit` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2023-h1-pm-17 | `mccb` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2023-h1-pm-18 | `drill-tools` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2023-h1-pm-20 | `duct-work` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2023-h1-pm-20 | `waterproof` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2023-h1-pm-21 | `polarity` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2023-h1-pm-21 | `terminal` | 兜底 | 分电盘中性极/保护极的端子接线；没有直接考螺丝拧紧或轮作方向 |
| 2023-h1-pm-22 | `earth-omit` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2023-h1-pm-23 | `waterproof` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2023-h1-pm-24 | `phase-check` | 兜底 | 竣工通电试验的综合检查入口；不直接考三相相序/反转 |
| 2023-h1-pm-24 | `visual` | 精确 | 选项明确要求目视确认配线设备和器具施工状态 |
| 2023-h1-pm-25 | `fault-location` | 兜底 | 异常电压定位中性线断线，练习故障分段思路；非绝缘不良定位题 |
| 2023-h1-pm-25 | `troubleshoot` | 精确 | 测得150V异常电压，以中性线断线定位故障 |
| 2023-h1-pm-25 | `voltage-measure` | 精确 | 测得150V异常电压，以中性线断线定位故障 |
| 2023-h1-pm-27 | `leak-current` | 精确 | 带电回路的漏电流测量和绝缘判定 |
| 2023-h1-pm-28 | `law-purpose` | 精确 | 选项包含电气事业法的一般用区分及法律目的 |
| 2023-h1-pm-28 | `safety-system` | 精确 | 选项包含电气事业法的一般用区分及法律目的 |
| 2023-h1-pm-35 | `drawing-route` | 精确 | 追踪指定回路及其电压，判断该处绝缘条件 |
| 2023-h1-pm-36 | `symbol-light` | 精确 | 题干明确为吊灯的图记号 |
| 2023-h1-pm-37 | `symbol-machine` | 精确 | 图纸指定的设备接地显示及接地条件 |
| 2023-h1-pm-42 | `multi-four` | 精确 | 原公共图⑫所在2楼楼梯照明セ回路含4路开关4セ，与1/3楼3路开关连接 |
| 2023-h1-pm-44 | `multi-count` | 精确 | 由公共图展开接线，统计连接群、线径与连接器数量 |
| 2023-h1-pm-45 | `multi-count` | 精确 | 由公共图展开接线，统计连接群、线径与连接器数量 |
| 2023-h1-pm-47 | `multi-count` | 精确 | 由公共图展开接线，统计连接群、线径与连接器数量 |
| 2023-h2-am-01 | `kirchhoff` | 精确 | 多电源电阻直流回路的端电压可用回路电压平衡求解 |
| 2023-h2-am-04 | `impedance` | 精确 | 串联R/X电压相量与阻抗、力率 |
| 2023-h2-am-05 | `three-phase` | 精确 | 三相结线的电压、电流或功率计算 |
| 2023-h2-am-06 | `single-two` | 精确 | 单相2线往返导线电阻 |
| 2023-h2-am-06 | `voltage-drop` | 精确 | 分段线路的电压降计算 |
| 2023-h2-am-07 | `load-balance` | 精确 | 两侧负载平衡对中性线电流、损耗的影响 |
| 2023-h2-am-07 | `single-three` | 精确 | 单相3线电源和中性线 |
| 2023-h2-am-08 | `derating` | 精确 | 管内多根导线或多芯电缆的载流量折减 |
| 2023-h2-am-10 | `branch-basic` | 精确 | 分支回路、断路器与插座额定值配合 |
| 2023-h2-am-10 | `outlet-rating` | 精确 | 分支回路、断路器与插座额定值配合 |
| 2023-h2-am-11 | `boxes` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2023-h2-am-12 | `iv` | 兜底 | MI电缆耐热比较，选项包含IV但不直接考IV主体 |
| 2023-h2-am-13 | `pipe-tools` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2023-h2-am-14 | `motor` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2023-h2-am-16 | `connectors` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2023-h2-am-17 | `lighting` | 兜底 | 进相电容器用于灯具补偿，属于照明附属设备，非光源本体 |
| 2023-h2-am-18 | `pipe-tools` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2023-h2-am-18 | `plastic-conduit` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2023-h2-am-20 | `duct-work` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2023-h2-am-20 | `plastic-work` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2023-h2-am-21 | `flexible-work` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2023-h2-am-21 | `plastic-work` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2023-h2-am-22 | `earth-omit` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2023-h2-am-22 | `leak-protection` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2023-h2-am-25 | `leak-current` | 精确 | 带电回路的漏电流测量和绝缘判定 |
| 2023-h2-am-26 | `earth-result` | 精确 | 测得接地电阻与保护装置条件的判定 |
| 2023-h2-am-27 | `tester` | 精确 | 仪表量程、读数、零位或仪表形式 |
| 2023-h2-am-30 | `ground-voltage` | 兜底 | 练习先辨认电压概念；仅考低压分类，未直接比较对地电压 |
| 2023-h2-am-30 | `voltage-class` | 精确 | 直流和交流低压上限 |
| 2023-h2-am-34 | `symbol-wire` | 精确 | 图纸指定导线的种类与最小尺寸 |
| 2023-h2-am-35 | `drawing-route` | 精确 | 追踪指定回路及其电压，判断该处绝缘条件 |
| 2023-h2-am-36 | `symbol-machine` | 精确 | 图纸指定的设备接地显示及接地条件 |
| 2023-h2-am-41 | `multi-count` | 精确 | 由公共图展开接线，统计连接群、线径与连接器数量 |
| 2023-h2-am-43 | `multi-count` | 精确 | 由公共图展开接线，统计连接群、线径与连接器数量 |
| 2023-h2-am-48 | `multi-count` | 精确 | 由公共图展开接线，统计连接群、线径与连接器数量 |
| 2023-h2-pm-01 | `dc-power` | 精确 | 电阻负载的电压、电流和功率关系 |
| 2023-h2-pm-05 | `three-phase` | 精确 | 三相结线的电压、电流或功率计算 |
| 2023-h2-pm-06 | `three-wire` | 精确 | 三相3线供电、断线或三线电损 |
| 2023-h2-pm-07 | `single-three` | 精确 | 单相3线电源和中性线 |
| 2023-h2-pm-10 | `branch-basic` | 精确 | 分支回路、断路器与插座额定值配合 |
| 2023-h2-pm-10 | `outlet-rating` | 精确 | 分支回路、断路器与插座额定值配合 |
| 2023-h2-pm-11 | `boxes` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2023-h2-pm-12 | `iv` | 兜底 | 无卤电缆特性，非IV专用题 |
| 2023-h2-pm-13 | `drill-tools` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2023-h2-pm-15 | `clamp` | 兜底 | 漏电断路器零相互感器与钳形表共享磁检测基础；未直接考钳表操作 |
| 2023-h2-pm-16 | `plastic-conduit` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2023-h2-pm-17 | `switch-outlet` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2023-h2-pm-18 | `pipe-tools` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2023-h2-pm-18 | `plastic-conduit` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2023-h2-pm-20 | `cord` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2023-h2-pm-20 | `duct-work` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2023-h2-pm-21 | `leak-protection` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2023-h2-pm-21 | `shock` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2023-h2-pm-22 | `metal-work` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2023-h2-pm-23 | `plastic-work` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2023-h2-pm-24 | `tester` | 精确 | 仪表量程、读数、零位或仪表形式 |
| 2023-h2-pm-27 | `current-measure` | 精确 | 钳形表测量负载电流 |
| 2023-h2-pm-28 | `business-law` | 兜底 | 工事士个人资格作业范围，用于区分企业手续与个人资格；不直接考企业登记 |
| 2023-h2-pm-29 | `pse-business` | 精确 | 制造进口方义务与销售限制 |
| 2023-h2-pm-35 | `drawing-route` | 精确 | 追踪指定回路及其电压，判断该处绝缘条件 |
| 2023-h2-pm-36 | `symbol-machine` | 精确 | 图纸指定的设备接地显示及接地条件 |
| 2023-h2-pm-41 | `multi-count` | 精确 | 由公共图展开接线，统计连接群、线径与连接器数量 |
| 2023-h2-pm-43 | `multi-count` | 精确 | 由公共图展开接线，统计连接群、线径与连接器数量 |
| 2023-h2-pm-45 | `symbol-machine` | 精确 | 图纸指定的设备接地显示及接地条件 |
| 2023-h2-pm-47 | `multi-count` | 精确 | 由公共图展开接线，统计连接群、线径与连接器数量 |
| 2024-h1-01 | `dc-power` | 精确 | 电阻负载的电压、电流和功率关系 |
| 2024-h1-02 | `conductor-insulator` | 兜底 | 导体电阻率和材质的基础题；不考绝缘体识别 |
| 2024-h1-04 | `three-phase` | 精确 | 三相结线的电压、电流或功率计算 |
| 2024-h1-07 | `load-balance` | 精确 | 两侧负载平衡对中性线电流、损耗的影响 |
| 2024-h1-07 | `single-three` | 精确 | 单相3线电源和中性线 |
| 2024-h1-09 | `dedicated` | 兜底 | 含电动机的幹线与分支保护计划；不直接问分电盘专用回路布置 |
| 2024-h1-10 | `branch-basic` | 精确 | 分支回路、断路器与插座额定值配合 |
| 2024-h1-10 | `outlet-rating` | 精确 | 分支回路、断路器与插座额定值配合 |
| 2024-h1-11 | `boxes` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2024-h1-12 | `iv` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2024-h1-13 | `pipe-tools` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2024-h1-13 | `plastic-conduit` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2024-h1-15 | `lighting` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2024-h1-15 | `transformer` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2024-h1-16 | `boxes` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2024-h1-17 | `lighting` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2024-h1-17 | `switch-outlet` | 兜底 | 线附防水灯座与插座同属电源接续器具，但不是开关/插座专用题 |
| 2024-h1-18 | `pipe-tools` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2024-h1-20 | `duct-work` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2024-h1-21 | `cable-work` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2024-h1-21 | `flexible-work` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2024-h1-22 | `fire-stop` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2024-h1-23 | `plastic-work` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2024-h1-24 | `tester` | 精确 | 仪表量程、读数、零位或仪表形式 |
| 2024-h1-25 | `megger-terminals` | 精确 | 选项明确给出E接地端子与L线路端子的短接检查 |
| 2024-h1-26 | `earth-result` | 精确 | 测得接地电阻与保护装置条件的判定 |
| 2024-h1-29 | `pse-business` | 精确 | 制造/进口/销售方及特定用品表示义务 |
| 2024-h1-30 | `technical-version` | 兜底 | 保留2024年省令原题作为法规时点复习；不考法规修订对比 |
| 2024-h1-34 | `symbol-light` | 精确 | 答案为诱导灯，照明设备图记号 |
| 2024-h1-36 | `symbol-machine` | 精确 | 图纸指定的设备接地显示及接地条件 |
| 2024-h1-38 | `drawing-route` | 精确 | 追踪指定回路及其电压，判断该处绝缘条件 |
| 2024-h1-41 | `multi-count` | 精确 | 由公共图展开接线，统计连接群、线径与连接器数量 |
| 2024-h1-44 | `drawing-tool` | 精确 | 按图纸指定的接地或漏电测量任务选择仪表 |
| 2024-h1-47 | `symbol-switch` | 精确 | 三路开关接点与图记号对应 |
| 2024-h1-48 | `multi-count` | 精确 | 由公共图展开接线，统计连接群、线径与连接器数量 |
| 2024-h1-48 | `multi-earth` | 精确 | 题干明确要求计入接地线接线 |
| 2024-h1-49 | `multi-count` | 精确 | 由公共图展开接线，统计连接群、线径与连接器数量 |
| 2024-h2-01 | `series` | 精确 | 原图为串并联电阻网络 |
| 2024-h2-03 | `loss` | 兜底 | 接触点I²Rt发热与导线I²R损耗共享基础，但不是线路损耗专题 |
| 2024-h2-04 | `capacitance` | 兜底 | 图中C元件及相位超前；不直接考Q=CV |
| 2024-h2-04 | `capacitor-correction` | 兜底 | 电容电流超前是补偿滞后无功的前置知识；本题不含补偿计算 |
| 2024-h2-04 | `reactance` | 精确 | L或C负载的电流电压相位关系，已核对原图 |
| 2024-h2-05 | `three-phase` | 精确 | 三相结线的电压、电流或功率计算 |
| 2024-h2-06 | `single-two` | 精确 | 单相2线往返导线电阻 |
| 2024-h2-06 | `voltage-drop` | 精确 | 分段线路的电压降计算 |
| 2024-h2-07 | `load-balance` | 精确 | 两侧负载平衡对中性线电流、损耗的影响 |
| 2024-h2-07 | `single-three` | 精确 | 单相3线电源和中性线 |
| 2024-h2-08 | `temperature` | 兜底 | 许容电流题限定周温30℃，用于复习温度与载流基础；不考电阻温度系数 |
| 2024-h2-10 | `branch-basic` | 精确 | 分支回路、断路器与插座额定值配合 |
| 2024-h2-10 | `outlet-rating` | 精确 | 分支回路、断路器与插座额定值配合 |
| 2024-h2-11 | `boxes` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2024-h2-12 | `iv` | 兜底 | CV电缆的耐热等级，非IV专用题 |
| 2024-h2-13 | `drill-tools` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2024-h2-16 | `iv` | 兜底 | EEF电缆识别，非IV专用题 |
| 2024-h2-17 | `motor` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2024-h2-18 | `crimper` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2024-h2-20 | `duct-work` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2024-h2-20 | `waterproof` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2024-h2-21 | `leak-protection` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2024-h2-21 | `shock` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2024-h2-22 | `earth-omit` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2024-h2-22 | `leak-protection` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2024-h2-24 | `tester` | 精确 | 仪表量程、读数、零位或仪表形式 |
| 2024-h2-26 | `earth-result` | 精确 | 测得接地电阻与保护装置条件的判定 |
| 2024-h2-26 | `insulation-limit` | 精确 | 该题同时比较绝缘电阻法定下限 |
| 2024-h2-27 | `leak-current` | 精确 | 带电回路的漏电流测量和绝缘判定 |
| 2024-h2-28 | `minor-work` | 精确 | 有资格作业与代码连接等轻微工事区分 |
| 2024-h2-30 | `voltage-class` | 精确 | 交流低压/高压电压分界 |
| 2024-h2-31 | `drawing-count` | 精确 | 指定区段最少心线数的计算 |
| 2024-h2-37 | `symbol-machine` | 精确 | 图纸指定的设备接地显示及接地条件 |
| 2024-h2-38 | `drawing-route` | 精确 | 追踪指定回路及其电压，判断该处绝缘条件 |
| 2024-h2-41 | `drawing-tool` | 精确 | 按图纸指定的接地或漏电测量任务选择仪表 |
| 2024-h2-42 | `multi-count` | 精确 | 由公共图展开接线，统计连接群、线径与连接器数量 |
| 2024-h2-43 | `multi-count` | 精确 | 由公共图展开接线，统计连接群、线径与连接器数量 |
| 2024-h2-46 | `multi-three` | 精确 | 原公共图⑯为楼梯ハ照明3路开关之间的区段，需识别渡线和共用回路 |
| 2024-h2-49 | `drawing-tool` | 精确 | 接线盒内连接作业所需工具 |
| 2025-h1-01 | `series` | 精确 | 开关改变支路、短接电阻后进行串并联计算 |
| 2025-h1-01 | `switch-circuit` | 精确 | 开关改变支路、短接电阻后进行串并联计算 |
| 2025-h1-02 | `current-density` | 兜底 | 直径与截面积关系是电流密度计算的前置知识；不直接考J=I/A |
| 2025-h1-03 | `heat-unit` | 精确 | 接触热从J换算为kJ，与热量单位换算直接对应 |
| 2025-h1-04 | `impedance` | 精确 | 串联R/X电压相量与阻抗、力率 |
| 2025-h1-06 | `drop-rate` | 兜底 | 给定200V和允许4V压降，可换算2%；原题问选线，不直接问百分率 |
| 2025-h1-06 | `single-two` | 精确 | 单相2线往返导线电阻 |
| 2025-h1-07 | `load-balance` | 精确 | 两侧负载平衡对中性线电流、损耗的影响 |
| 2025-h1-07 | `single-three` | 精确 | 单相3线电源和中性线 |
| 2025-h1-10 | `branch-basic` | 精确 | 分支回路、断路器与插座额定值配合 |
| 2025-h1-10 | `outlet-rating` | 精确 | 分支回路、断路器与插座额定值配合 |
| 2025-h1-11 | `metal-conduit` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2025-h1-12 | `iv` | 兜底 | 橡胶软线载流量，只能练习绝缘电线与导体规格基础 |
| 2025-h1-13 | `pipe-tools` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2025-h1-15 | `lighting` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2025-h1-15 | `meters` | 兜底 | 选项中的零相互感器/漏电报警用于电气检测；未直接考电压电流电阻表 |
| 2025-h1-15 | `transformer` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2025-h1-16 | `plastic-conduit` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2025-h1-17 | `mccb` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2025-h1-18 | `pipe-tools` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2025-h1-18 | `plastic-conduit` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2025-h1-21 | `leak-protection` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2025-h1-21 | `shock` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2025-h1-22 | `metal-work` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2025-h1-23 | `metal-work` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2025-h1-24 | `tester` | 精确 | 仪表量程、读数、零位或仪表形式 |
| 2025-h1-26 | `earth-voltage` | 精确 | 选项明确要求测量前检查地电压 |
| 2025-h1-27 | `tester` | 精确 | 仪表量程、读数、零位或仪表形式 |
| 2025-h1-28 | `license-duty` | 精确 | 选项直接考免状携带而非存放事务所 |
| 2025-h1-29 | `pse-rating` | 精确 | 按额定电压、电流和产品种类判别PSE分类 |
| 2025-h1-30 | `safety-system` | 精确 | 一般用设备区分取决于受电/发电和火药类场所 |
| 2025-h1-30 | `technical-location` | 精确 | 一般用设备区分取决于受电/发电和火药类场所 |
| 2025-h1-32 | `symbol-wire` | 精确 | 按图纸选用EM电线种类 |
| 2025-h1-37 | `symbol-machine` | 精确 | 图纸指定的设备接地显示及接地条件 |
| 2025-h1-42 | `drawing-notes` | 精确 | 题设指定VVF1.6及地下层最少心数，结合公共注意事项 |
| 2025-h1-48 | `multi-count` | 精确 | 由公共图展开接线，统计连接群、线径与连接器数量 |
| 2025-h2-01 | `series` | 精确 | 原图为串并联电阻网络 |
| 2025-h2-02 | `dc-power` | 精确 | 电阻负载的电压、电流和功率关系 |
| 2025-h2-03 | `efficiency` | 精确 | 明确给出热效率100%，输入电能与所需热量的换算 |
| 2025-h2-04 | `frequency` | 兜底 | 正弦波周期与相位的入门识图；不考T=1/f数值计算 |
| 2025-h2-04 | `magnetic-induction` | 兜底 | 图中L的交流响应是电磁感应的相关基础；不考磁通/感应公式 |
| 2025-h2-04 | `reactance` | 精确 | L或C负载的电流电压相位关系，已核对原图 |
| 2025-h2-05 | `three-phase` | 精确 | 三相结线的电压、电流或功率计算 |
| 2025-h2-06 | `three-wire` | 精确 | 三相3线供电、断线或三线电损 |
| 2025-h2-07 | `load-balance` | 精确 | 两侧负载平衡对中性线电流、损耗的影响 |
| 2025-h2-07 | `single-three` | 精确 | 单相3线电源和中性线 |
| 2025-h2-08 | `derating` | 精确 | 管内多根导线或多芯电缆的载流量折减 |
| 2025-h2-10 | `branch-basic` | 精确 | 分支回路、断路器与插座额定值配合 |
| 2025-h2-10 | `outlet-rating` | 精确 | 分支回路、断路器与插座额定值配合 |
| 2025-h2-11 | `metal-conduit` | 兜底 | 金属线槽与金属管同属金属保护材料，但题目不直接考管附件 |
| 2025-h2-12 | `iv` | 兜底 | EEF电缆耐热等级；IV要点仅覆盖绝缘材料和电线类型的基础 |
| 2025-h2-13 | `pipe-tools` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2025-h2-15 | `transformer` | 兜底 | 光伏逆变设备与变压器都是电能变换设备，但本题不考变压比 |
| 2025-h2-16 | `metal-conduit` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2025-h2-17 | `switch-outlet` | 精确 | 题干、各选项与官方答案共同确定材料/器具/工具类别；否定问检查全部选项 |
| 2025-h2-18 | `drill-tools` | 兜底 | 张线器属于施工工具，本要点为开孔和穿线工具，无专用张线器要点 |
| 2025-h2-20 | `cable-work` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2025-h2-20 | `duct-work` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2025-h2-20 | `plastic-work` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2025-h2-21 | `cable-work` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2025-h2-21 | `flexible-work` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2025-h2-22 | `earth-omit` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2025-h2-22 | `leak-protection` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2025-h2-23 | `metal-work` | 精确 | 题干或选项明确给出该工法、环境或端子/保护条件 |
| 2025-h2-24 | `continuity` | 精确 | 题干④明确列出导通试验与回路计/导通检查器 |
| 2025-h2-25 | `leak-current` | 精确 | 带电回路的漏电流测量和绝缘判定 |
| 2025-h2-26 | `earth-layout` | 精确 | 被测极与两个辅助接地极的直线配置 |
| 2025-h2-27 | `tester` | 精确 | 仪表量程、读数、零位或仪表形式 |
| 2025-h2-28 | `law-purpose` | 精确 | 选项分别陈述工事士法和用品安全法的对象/目的 |
| 2025-h2-28 | `pse-purpose` | 精确 | 选项分别陈述工事士法和用品安全法的对象/目的 |
| 2025-h2-31 | `symbol-route` | 精确 | 原公共图①虚线对应天井隐蔽布线，结合外部引入位置判断工法 |
| 2025-h2-32 | `symbol-outlet` | 精确 | 答案明确为接地端子附插座 |
| 2025-h2-34 | `symbol-wire` | 精确 | VE28管材及内径标注 |
| 2025-h2-37 | `multi-single` | 精确 | 原公共图⑦为2楼洋室ハ照明的片切开关支路，需展开非接地侧与回线 |
| 2025-h2-38 | `symbol-switch` | 精确 | 宽柄开关的符号识别 |
| 2025-h2-39 | `drawing-route` | 精确 | 追踪指定回路及其电压，判断该处绝缘条件 |
| 2025-h2-40 | `symbol-machine` | 精确 | 图纸指定的设备接地显示及接地条件 |
| 2025-h2-41 | `multi-basic` | 精确 | 公共单线图展开接线后统计盒内连接群 |
| 2025-h2-41 | `multi-count` | 精确 | 由公共图展开接线，统计连接群、线径与连接器数量 |
| 2025-h2-47 | `multi-count` | 精确 | 由公共图展开接线，统计连接群、线径与连接器数量 |
| 2025-h2-48 | `drawing-review` | 精确 | 否定问要求复核整张图上开关种类，与解答后检查一致 |

## 删除的明显错误关联

145条跨科目边全部违背本任务的第一道硬约束。此处删除表示不符合当前单科目数据模型，不表示跨学科知识本身无关系；按题目subject不变的约束，仅保留/补充同科目候选。另2条为相位题误挂直流电阻公式。

| 题号 | 删除要点 | 理由 |
|---|---|---|
| 2025-h2-08 | `wire-resistance` | 科目不一致：kiso-riron → haiden |
| 2025-h2-08 | `plastic-work` | 科目不一致：sekou → haiden |
| 2025-h2-10 | `mccb` | 科目不一致：kiki → haiden |
| 2025-h2-10 | `symbol-outlet` | 科目不一致：haisen-zu → haiden |
| 2025-h2-13 | `drawing-tool` | 科目不一致：haisen-zu → kiki |
| 2025-h2-16 | `drawing-material` | 科目不一致：haisen-zu → kiki |
| 2025-h2-18 | `drawing-tool` | 科目不一致：haisen-zu → kiki |
| 2025-h2-19 | `wire-resistance` | 科目不一致：kiso-riron → sekou |
| 2025-h2-19 | `drawing-tool` | 科目不一致：haisen-zu → sekou |
| 2025-h2-20 | `neutral` | 科目不一致：haiden → sekou |
| 2025-h2-21 | `motor` | 科目不一致：kiki → sekou |
| 2025-h2-22 | `elcb` | 科目不一致：kiki → sekou |
| 2025-h2-24 | `work-category` | 科目不一致：hourei → kensa |
| 2025-h2-25 | `breaker-wire` | 科目不一致：haiden → kensa |
| 2025-h2-25 | `clamp` | 科目不一致：kiki → kensa |
| 2025-h2-39 | `megger-setup` | 科目不一致：kensa → haisen-zu |
| 2025-h2-40 | `d-earth` | 科目不一致：sekou → haisen-zu |
| 2025-h2-41 | `connectors` | 科目不一致：kiki → haisen-zu |
| 2025-h2-46 | `sleeve-size` | 科目不一致：sekou → haisen-zu |
| 2025-h2-47 | `sleeve-size` | 科目不一致：sekou → haisen-zu |
| 2025-h1-01 | `symbol-switch` | 科目不一致：haisen-zu → kiso-riron |
| 2025-h1-08 | `wire-resistance` | 科目不一致：kiso-riron → haiden |
| 2025-h1-10 | `mccb` | 科目不一致：kiki → haiden |
| 2025-h1-10 | `symbol-outlet` | 科目不一致：haisen-zu → haiden |
| 2025-h1-11 | `metal-work` | 科目不一致：sekou → kiki |
| 2025-h1-12 | `ampacity` | 科目不一致：haiden → kiki |
| 2025-h1-13 | `drawing-tool` | 科目不一致：haisen-zu → kiki |
| 2025-h1-16 | `drawing-material` | 科目不一致：haisen-zu → kiki |
| 2025-h1-18 | `drawing-tool` | 科目不一致：haisen-zu → kiki |
| 2025-h1-29 | `wire-resistance` | 科目不一致：kiso-riron → hourei |
| 2025-h1-29 | `elcb` | 科目不一致：kiki → hourei |
| 2025-h1-37 | `d-earth` | 科目不一致：sekou → haisen-zu |
| 2025-h1-42 | `sleeve-size` | 科目不一致：sekou → haisen-zu |
| 2025-h1-47 | `sleeve-size` | 科目不一致：sekou → haisen-zu |
| 2025-h1-48 | `connectors` | 科目不一致：kiki → haisen-zu |
| 2024-h2-05 | `motor` | 科目不一致：kiki → kiso-riron |
| 2024-h2-10 | `mccb` | 科目不一致：kiki → haiden |
| 2024-h2-10 | `symbol-outlet` | 科目不一致：haisen-zu → haiden |
| 2024-h2-16 | `drawing-material` | 科目不一致：haisen-zu → kiki |
| 2024-h2-18 | `drawing-tool` | 科目不一致：haisen-zu → kiki |
| 2024-h2-21 | `drawing-material` | 科目不一致：haisen-zu → sekou |
| 2024-h2-22 | `elcb` | 科目不一致：kiki → sekou |
| 2024-h2-26 | `d-earth` | 科目不一致：sekou → kensa |
| 2024-h2-27 | `neutral` | 科目不一致：haiden → kensa |
| 2024-h2-27 | `clamp` | 科目不一致：kiki → kensa |
| 2024-h2-27 | `lighting` | 科目不一致：kiki → kensa |
| 2024-h2-37 | `wire-resistance` | 科目不一致：kiso-riron → haisen-zu |
| 2024-h2-37 | `d-earth` | 科目不一致：sekou → haisen-zu |
| 2024-h2-38 | `megger-setup` | 科目不一致：kensa → haisen-zu |
| 2024-h2-41 | `sequence` | 科目不一致：kensa → haisen-zu |
| 2024-h2-42 | `sleeve-size` | 科目不一致：sekou → haisen-zu |
| 2024-h2-43 | `connectors` | 科目不一致：kiki → haisen-zu |
| 2024-h1-04 | `motor` | 科目不一致：kiki → kiso-riron |
| 2024-h1-08 | `wire-resistance` | 科目不一致：kiso-riron → haiden |
| 2024-h1-09 | `motor` | 科目不一致：kiki → haiden |
| 2024-h1-10 | `mccb` | 科目不一致：kiki → haiden |
| 2024-h1-10 | `symbol-outlet` | 科目不一致：haisen-zu → haiden |
| 2024-h1-13 | `drawing-tool` | 科目不一致：haisen-zu → kiki |
| 2024-h1-16 | `drawing-material` | 科目不一致：haisen-zu → kiki |
| 2024-h1-18 | `drawing-tool` | 科目不一致：haisen-zu → kiki |
| 2024-h1-19 | `wire-resistance` | 科目不一致：kiso-riron → sekou |
| 2024-h1-19 | `drawing-tool` | 科目不一致：haisen-zu → sekou |
| 2024-h1-21 | `motor` | 科目不一致：kiki → sekou |
| 2024-h1-26 | `d-earth` | 科目不一致：sekou → kensa |
| 2024-h1-36 | `d-earth` | 科目不一致：sekou → haisen-zu |
| 2024-h1-38 | `megger-setup` | 科目不一致：kensa → haisen-zu |
| 2024-h1-41 | `connectors` | 科目不一致：kiki → haisen-zu |
| 2024-h1-44 | `sequence` | 科目不一致：kensa → haisen-zu |
| 2024-h1-46 | `earth-wire` | 科目不一致：sekou → haisen-zu |
| 2024-h1-48 | `earth-wire` | 科目不一致：sekou → haisen-zu |
| 2024-h1-48 | `sleeve-size` | 科目不一致：sekou → haisen-zu |
| 2024-h1-49 | `sleeve-size` | 科目不一致：sekou → haisen-zu |
| 2023-h2-am-07 | `loss` | 科目不一致：kiso-riron → haiden |
| 2023-h2-am-08 | `wire-resistance` | 科目不一致：kiso-riron → haiden |
| 2023-h2-am-09 | `mccb` | 科目不一致：kiki → haiden |
| 2023-h2-am-10 | `wire-resistance` | 科目不一致：kiso-riron → haiden |
| 2023-h2-am-10 | `mccb` | 科目不一致：kiki → haiden |
| 2023-h2-am-10 | `symbol-outlet` | 科目不一致：haisen-zu → haiden |
| 2023-h2-am-13 | `drawing-tool` | 科目不一致：haisen-zu → kiki |
| 2023-h2-am-16 | `drawing-material` | 科目不一致：haisen-zu → kiki |
| 2023-h2-am-18 | `drawing-tool` | 科目不一致：haisen-zu → kiki |
| 2023-h2-am-21 | `symbol-machine` | 科目不一致：haisen-zu → sekou |
| 2023-h2-am-26 | `d-earth` | 科目不一致：sekou → kensa |
| 2023-h2-am-34 | `wire-resistance` | 科目不一致：kiso-riron → haisen-zu |
| 2023-h2-am-35 | `megger-setup` | 科目不一致：kensa → haisen-zu |
| 2023-h2-am-36 | `d-earth` | 科目不一致：sekou → haisen-zu |
| 2023-h2-am-41 | `sleeve-size` | 科目不一致：sekou → haisen-zu |
| 2023-h2-am-43 | `connectors` | 科目不一致：kiki → haisen-zu |
| 2023-h2-am-48 | `sleeve-size` | 科目不一致：sekou → haisen-zu |
| 2023-h2-pm-06 | `loss` | 科目不一致：kiso-riron → haiden |
| 2023-h2-pm-07 | `mccb` | 科目不一致：kiki → haiden |
| 2023-h2-pm-09 | `mccb` | 科目不一致：kiki → haiden |
| 2023-h2-pm-10 | `symbol-outlet` | 科目不一致：haisen-zu → haiden |
| 2023-h2-pm-16 | `drawing-material` | 科目不一致：haisen-zu → kiki |
| 2023-h2-pm-18 | `drawing-tool` | 科目不一致：haisen-zu → kiki |
| 2023-h2-pm-21 | `drawing-material` | 科目不一致：haisen-zu → sekou |
| 2023-h2-pm-26 | `motor` | 科目不一致：kiki → kensa |
| 2023-h2-pm-27 | `clamp` | 科目不一致：kiki → kensa |
| 2023-h2-pm-27 | `lighting` | 科目不一致：kiki → kensa |
| 2023-h2-pm-35 | `megger-setup` | 科目不一致：kensa → haisen-zu |
| 2023-h2-pm-36 | `d-earth` | 科目不一致：sekou → haisen-zu |
| 2023-h2-pm-41 | `sleeve-size` | 科目不一致：sekou → haisen-zu |
| 2023-h2-pm-43 | `sleeve-size` | 科目不一致：sekou → haisen-zu |
| 2023-h2-pm-45 | `d-earth` | 科目不一致：sekou → haisen-zu |
| 2023-h2-pm-47 | `connectors` | 科目不一致：kiki → haisen-zu |
| 2023-h1-am-01 | `symbol-switch` | 科目不一致：haisen-zu → kiso-riron |
| 2023-h1-am-06 | `loss` | 科目不一致：kiso-riron → haiden |
| 2023-h1-am-08 | `wire-resistance` | 科目不一致：kiso-riron → haiden |
| 2023-h1-am-10 | `mccb` | 科目不一致：kiki → haiden |
| 2023-h1-am-10 | `symbol-outlet` | 科目不一致：haisen-zu → haiden |
| 2023-h1-am-13 | `drawing-tool` | 科目不一致：haisen-zu → kiki |
| 2023-h1-am-13 | `drawing-material` | 科目不一致：haisen-zu → kiki |
| 2023-h1-am-16 | `drawing-material` | 科目不一致：haisen-zu → kiki |
| 2023-h1-am-18 | `drawing-tool` | 科目不一致：haisen-zu → kiki |
| 2023-h1-am-21 | `work-category` | 科目不一致：hourei → sekou |
| 2023-h1-am-21 | `elcb` | 科目不一致：kiki → sekou |
| 2023-h1-am-22 | `wire-resistance` | 科目不一致：kiso-riron → sekou |
| 2023-h1-am-22 | `motor` | 科目不一致：kiki → sekou |
| 2023-h1-am-26 | `d-earth` | 科目不一致：sekou → kensa |
| 2023-h1-am-33 | `d-earth` | 科目不一致：sekou → haisen-zu |
| 2023-h1-am-36 | `megger-setup` | 科目不一致：kensa → haisen-zu |
| 2023-h1-am-38 | `wire-resistance` | 科目不一致：kiso-riron → haisen-zu |
| 2023-h1-am-41 | `connectors` | 科目不一致：kiki → haisen-zu |
| 2023-h1-am-42 | `sleeve-size` | 科目不一致：sekou → haisen-zu |
| 2023-h1-am-47 | `sleeve-size` | 科目不一致：sekou → haisen-zu |
| 2023-h1-pm-08 | `wire-resistance` | 科目不一致：kiso-riron → haiden |
| 2023-h1-pm-10 | `wire-resistance` | 科目不一致：kiso-riron → haiden |
| 2023-h1-pm-10 | `mccb` | 科目不一致：kiki → haiden |
| 2023-h1-pm-10 | `symbol-outlet` | 科目不一致：haisen-zu → haiden |
| 2023-h1-pm-13 | `drawing-tool` | 科目不一致：haisen-zu → kiki |
| 2023-h1-pm-16 | `drawing-material` | 科目不一致：haisen-zu → kiki |
| 2023-h1-pm-18 | `drawing-tool` | 科目不一致：haisen-zu → kiki |
| 2023-h1-pm-19 | `wire-resistance` | 科目不一致：kiso-riron → sekou |
| 2023-h1-pm-19 | `drawing-tool` | 科目不一致：haisen-zu → sekou |
| 2023-h1-pm-21 | `neutral` | 科目不一致：haiden → sekou |
| 2023-h1-pm-24 | `work-category` | 科目不一致：hourei → kensa |
| 2023-h1-pm-25 | `neutral` | 科目不一致：haiden → kensa |
| 2023-h1-pm-27 | `clamp` | 科目不一致：kiki → kensa |
| 2023-h1-pm-27 | `lighting` | 科目不一致：kiki → kensa |
| 2023-h1-pm-35 | `megger-setup` | 科目不一致：kensa → haisen-zu |
| 2023-h1-pm-36 | `lighting` | 科目不一致：kiki → haisen-zu |
| 2023-h1-pm-37 | `d-earth` | 科目不一致：sekou → haisen-zu |
| 2023-h1-pm-44 | `sleeve-size` | 科目不一致：sekou → haisen-zu |
| 2023-h1-pm-45 | `sleeve-size` | 科目不一致：sekou → haisen-zu |
| 2023-h1-pm-47 | `connectors` | 科目不一致：kiki → haisen-zu |
| 2025-h2-04 | `ohm-basic` | 纯L/C交流相位波形题，V=IR直流电阻要点不能解释相位关系 |
| 2024-h2-04 | `ohm-basic` | 纯L/C交流相位波形题，V=IR直流电阻要点不能解释相位关系 |

## 验证

已真实执行 `python3 scripts/update_stats.py` 与 `python3 scripts/validate.py`。验证结果：

```text
結果: PASS（構造・参照・分布・公式正解・ファイルハッシュ）
要点覆盖 132/132  空题 0/400
```

附加断言：所有629条边科目一致、无重复ID、原29道空题全部非空、295条新增/147条删除与差异集合一致、其余334条原关联全部保留。除concept_ids数组外，questions.json其余文本逐字节一致；题干/答案/图片/要点正文未改动。统计文件使用现有compute_stats重建并由validate比对。没有修改schema、验证脚本或题目subject以绕过验收。
