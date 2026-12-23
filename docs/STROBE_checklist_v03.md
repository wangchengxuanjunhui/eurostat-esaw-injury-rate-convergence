# STROBE checklist — Eurostat ESAW occupational injury rate convergence manuscript v0.3

> 2026-12-23｜对应稿件 `Manuscript_draft_v0.3.md`（270 行）｜状态说明：Reported = 已写，Partial = 部分写或待补充，Pending = 待补（作者信息/声明），N/A = 生态学汇总分析不适用
> 依据：STROBE Statement（von Elm E, et al. Lancet 2007;370:1453–1457，稿件参考文献 [15]），按观察性研究合并清单 22 个编号项展开，本稿为 Eurostat ESAW 公开汇总统计的生态学国家-年分析，条款按原意做等效映射（"participants" = 国家/国家-年，暴露/结局 = 每 10 万工人报告的职业伤害发生率）。
> 本表为报告完整性核查，不代表统计结论正确或可投稿。

| # | STROBE 条目 | 稿件位置 | 状态 | 说明 |
|---|---|---|---|---|
| 1a | 标题或摘要中用通用术语指明研究设计 | Title L3; Abstract L15 | Reported | "a descriptive ecological analysis" |
| 1b | 摘要给出信息均衡的概述 | Abstract L15 | Reported | 非结构摘要 199 词（≤200），含 31 国/2008–2024、致死与非致死变化、三种推断与就业加权、三分位与 EU 队列分解方向、beta CI |
| 2 | 科学背景与立论依据 | 1. INTRODUCTION L23–25 | Reported | 全球负担 [1]、Eurostat ESAW 口径 [2]、报告系统差异 [3,4]、既有欧洲描述与决定因素研究 [5–10] |
| 3 | 明确研究目标（含假设） | 1. INTRODUCTION L29 | Reported | 四问 (i)–(iv)，明示描述性生态学、无因果假设 |
| 4 | 在正文早期给出研究设计要素 | 2.1 L35–39; 2.3 L51–61 | Reported | 已发布汇总统计的跨国年度面板分析（31 国×17 年） |
| 5 | 研究现场、地点、相关日期 | 2.1 L37–39 | Reported | Eurostat 数据 2026-12-23 检索（指标表 2026-10-21 更新），研究期 2008–2024，31 个两字母国家码列出、排除 4 个聚合码 |
| 6a | 纳入/排除标准、来源与选择方法 | 2.2 L43–47; Figure 1 legend L247 | Reported | NACE TOTAL、两性合计，31 国×17 年=527 格/指标，无值按缺失，零值 5 格主分析剔除、敏感性保留，断点/暂定旗标主分析保留、敏感性剔除 |
| 6b | 配对研究给出配对标准 | — | N/A | 非配对研究（同一指标体系的国家-年面板） |
| 7 | 明确定义结局、暴露、预测因子、混杂因素、效应修饰因子 | 2.1 L37; 2.3 L51–61 | Reported | 结局 hsw_n2_02（致死）与 hsw_n2_01（非致死）RT_INC，离散度 CV/Theil/log-SD 与 beta 斜率，未纳入协变量（见 12a、Limitations） |
| 8 | 给出诊断标准（如有） | 2.1 L37 | Reported | 定义与报告规则遵循 ESAW summary methodology [14]，指标代码与单位明示 |
| 9 | 说明为控制潜在偏倚所做的努力 | 2.4 L65; 4. DISCUSSION L117, L121 | Reported | 列举报告系统口径/覆盖/参考人口/报告完整性差异、报告实践变化（断点旗标）、生态混杂，断点旗标敏感性与平衡面板、整群 bootstrap |
| 10 | 说明样本量如何确定 | 2.4 L65 | Reported | 纳入全部有发布值的国年，无先验样本量或功效计算，横断面 29–31 国，beta 分析 28 国 |
| 11 | 说明定量变量如何处理 | 2.3 L51–61 | Reported | Theil 公式、log 变换、beta 回归定义、百分比变化，就业加权敏感性定义 |
| 12a | 统计方法（含混杂控制） | 2.3 L57–61 | Reported | 年度离散度 OLS 趋势、Newey–West HAC lag 2、国家整群 bootstrap（2,000 次，seed 20261223）、beta 回归与留一法，未纳入协变量（已在 L121 说明） |
| 12b | 亚组与交互分析方法 | 2.3 L55; 3.3 L87–89; Table 3 | Reported | 基线三分位 Theil 分解、EU 队列辅助分组、就业加权，均说明定义与组样本数 |
| 12c | 缺失数据处理 | 2.2 L43–47; 2.4 L65 | Reported | 无发布值 12 格同两指标（L73 列出：HR 2008–09、IS 2008–10/2024、UK 2019–24），零值 5 格处理明示，未插补，平衡面板敏感性 |
| 12d | 抽样策略与权重 | 2.3 L61 | Reported | 明示非加权为主（每国等权），就业加权（lfsa_egan2，522 国年/31 国）作敏感性，未做抽样调查权重 |
| 12e | 敏感性分析 | 2.3 L61; 3.5 L99–101; Table 2 Panel B/C | Reported | 剔除 2020/2021/两年、保留零值、剔除断点/暂定旗标、仅剔非 2020 旗标、28 国平衡面板、就业加权、留一国家、剔 France |
| 13a | 各阶段参加（国家-年）数 | 3.1 L73; Figure 1 legend L247 | Reported | 527 格/指标→515 有值→缺失 12→零值 5 剔除→横断面 29–31 国→beta 28 国，就业 522 国年/31 国 |
| 13b | 未参加原因 | 2.2 L43–47; 3.1 L73 | Reported | 缺失国年逐项列出（HR 2008–09、IS 2008–10/2024、UK 2019–24），零值与旗标原因明示 |
| 13c | 流程图 | Figure 1 legend L247; `figures/Figure1.png/.tif` | Reported | Figure 1–4 已生成（600 dpi PNG + TIFF，`figure_sources.json` 与 `make_figures.py`），Figure 1 为样本构建流程图 |
| 14a | 参与者特征（含暴露/混杂分布） | 3.1 L75; Table 1 L145–160 | Reported | 选定年份 n、均值、中位、SD、CV、Theil、log-SD，2008/2024 极值国与数值，三分位均值见 Table 4 |
| 14b | 各变量缺失数 | 2.2 L43–47; 3.1 L73, L101 | Reported | 两指标各缺 12 格（同一组），零值 5 格，断点旗标 44 致死/42 非致死 + 1 暂定（Greece 2023） |
| 14c | 随访时间概述 | 2.2 L47; 3.1 L73 | Reported | 2008–2024 共 17 年，28 国两端点均有值，Croatia 2010 起、Iceland 2011 起、UK 2018 后停报 |
| 15 | 报告结局事件数或汇总测量 | 3.1 L75; 3.2 L79–83; Table 1–4 | Reported | 每年各国率、横断面分布、年度离散度趋势、Theil 分解、三分位均值与 beta |
| 16a | 主要结果（含 CI） | 3.2 L79–83; 3.3 L87–89; 3.4 L93; Table 2–4 | Reported | 斜率、OLS/HAC/bootstrap p 与 95% CI、beta 斜率与 bootstrap CI、留一法与剔 France 结果均给 |
| 16b | 类别边界 | 2.3 L55; Table 4 L230–243 | Reported | 三分位按 2008 年率定义、组数 10/9/9（致死）与 10/8/10（非致死，29 国截面 9/9/10 与 10/8/10），EU 队列 EU15 除 UK 14、EU13 13、其他 4 |
| 16c | 绝对风险 | — | N/A | 结局本身为每 10 万工人率，无额外绝对风险/风险差测量 |
| 17 | 主要发现的总结 | 4. DISCUSSION L107 | Reported | 致死 −46.8%、非致死 −40.0%，无单一方向趋同，度量尺度、加权与分组三重依赖 |
| 18 | 局限性 | 4. Limitations L121 | Reported | 生态学、无法因果、总量经济/两性合并、事后三分位、17 年序列与宽区间、断点旗标与缺失、就业分母、未纳入协变量、未预注册 |
| 19 | 审慎解释 | 4. DISCUSSION L109–115 | Reported | 只作描述性关联，点名 Castaldo [7]、Win [8]、Riccò [9]、Park [10]，不将 beta 解读为系统性追赶 |
| 20 | 结论的可推广性 | 4. Limitations L121; Conclusions L125 | Reported | 限定 31 个欧洲国家、报告体系与总量口径，建议同时报告水平变化与多种离散度度量 |
| 21 | 资金 | DECLARATIONS L135 | Pending | 声明区仍为占位：[To be completed.]（伦理/利益冲突/贡献/AI 披露同为占位），投稿版统一填写 |
| 22 | 参考文献 | References L254–270 | Reported | 15 条，含 3 条 Industrial Health 本刊自引 [8] Win 2021、[9] Riccò 2020、[10] Park 2026，[2] 为 Eurostat 数据源、[14] ESAW 手册、[15] STROBE |

## 汇总

| 状态 | 条数 | 条目 |
|---|---:|---|
| Reported | 31 | 1a 1b 2 3 4 5 6a 7 8 9 10 11 12a 12b 12c 12d 12e 13a 13b 13c 14a 14b 14c 15 16a 16b 17 18 19 20 22 |
| Partial | 0 | — |
| Pending | 1 | 21 |
| N/A | 2 | 6b 16c |

说明：34 个展开子项中 Reported 31、Partial 0、Pending 1（21 资金：声明区占位，待投稿版统一填写作者块与全部声明）、N/A 2（6b 非配对研究，16c 结局本身为率，无额外绝对风险量）。核对依据：`Manuscript_draft_v0.3.md` 270 行、`Table 2/3/4`、`figures/Figure1–4`（600 dpi PNG+TIFF）与 `00_运行手册.md` 第六节自动声明规则。

## 下一步

1. 投稿版补作者块、全部 DECLARATIONS（伦理/数据可得性/利益冲突/基金/贡献/AI 披露）并写入公开仓库链接。
2. 建公开 GitHub 仓库（代码、派生数据、图、文档，不放原始微观数据）。
3. 按 Industrial Health 排版投稿 DOCX（上标引用、三线表、图题页、STROBE 附表），门 A 逐页目检，Cover Letter 与投稿。

（本表 2026-12-23 自动事件轮次对照 `Manuscript_draft_v0.3.md` 新建，稿件本体未改。）
