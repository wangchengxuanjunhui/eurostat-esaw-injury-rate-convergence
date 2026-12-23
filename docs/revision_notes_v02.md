# Revision notes v0.1 → v0.2（Eurostat ESAW 欧洲工作事故率跨国趋同）

- 日期：2026-12-23
- 依据：`对抗自审_v01.md`（Gate B，deepseek-v4-pro，Major revision）与 `v0.2_补充分析.md`（`results_v02_supplement.json`、`results_v02_employment.json`）
- v0.1 原样保留，未改动。

## 1. 摘要重写（193 词，≤200）

- 删去原先的 OLS p 值单一口径，改为报告：致死率三种离散度在等权、就业加权、HAC 与国家整群 bootstrap 下均无趋势；非致死等权 CV/Theil 上升（HAC p<0.001）但 country-cluster bootstrap 区间跨 0、就业加权后不显著（p=0.071/0.091），log-SD 下降不稳健；三分位组间份额下降（80.0%→20.9%；81.0%→51.5%）而 EU 队列非致死组间份额上升（35.9%→43.8%）；beta 非致死有支持（bootstrap CI −0.310 至 −0.051）、致死不成立。

## 2. 方法新增

- 2.1：就业人数数据来源 Eurostat `lfsa_egan2`（sex=T, age=Y15-64, NACE TOTAL，千人，2026-12-23 取），522 国年/31 国。
- 2.2：断点旗标敏感性——剔除全部 b/p 旗标国年后 2020 年不足 10 国（致死 0、非致死 1），趋势在 16 个年份（2008–2019、2021–2024）上估计；另做"只剔除非 2020 旗标、保留全部 2020 观测"敏感性。
- 2.3：主 Theil 分解改为固定 28 国平衡样本（按样本内 2008 年率分三分位：低 10、中 9、高 9 国）；原 29 国横截面三分位分解保留为 Panel B；EU 队列分组保留为 Panel C。
- 2.3：新增 HAC（Newey–West，lag 2）标准误与 95% CI、国家整群 bootstrap（2000 次，seed 20261223，百分位区间）；beta 加 country-level bootstrap CI 与留一法影响诊断；新增就业加权敏感性（加权 CV、加权 Theil、加权 log-SD、加权 beta）。

## 3. 结果新增（§3.2–3.5）

- §3.2：Table 2 Panel A 增列 2008/2024 值、HAC p、HAC 95% CI、bootstrap 95% CI；正文并列报告 OLS p、HAC p、bootstrap CI。
- §3.3：固定 28 国样本的分解与 HAC 趋势；说明 29 国横截面分解方向相同；EU 队列非致死组间份额 35.9%→43.8%（p=0.008）与三分位方向相反，显式并列。
- §3.4：Table 4 加 bootstrap 95% CI、留一法范围、剔除 France 结果、就业加权 beta。
- §3.5：Table 2 新增 Panel C（断点旗标剔除与非 2020 旗标剔除 HAC p、就业加权 HAC p）；原年份剔除/零值敏感性保留为 Panel B。

## 4. 讨论与结论重写

- 明确"收敛方向取决于度量尺度、加权方式与分组方式"；删去把三分位组间份额下降当作一般性"catch-up"结论的表述。
- 说明非致死等权 CV/Theil 上升在 country-cluster bootstrap 与就业加权下不稳健；致死 beta 对 France 敏感（剔 France 后 −0.149，p=0.316）。
- Limitations 删去"未校正自相关"一句（已做 HAC 与 bootstrap），改写为"17 个年度点、HAC 与 bootstrap 区间仍宽、p 值为描述性"；补分组敏感、就业加权口径（总就业、15–64 岁）限制。

## 5. 数字与门禁

- `check_numbers_v02.py`：对 v0.2 全文关键数值逐项断言（stage-2 results.json、results_v02_supplement.json、results_v02_employment.json），FAILS=0；摘要 193 词；引文首现顺序 1–15 连续；15 条参考文献未改。
- `writing_check.py` 通过（分号、破折号 0，省略号 0，无 AI 腔词）。
- `gate_text.py`：FAIL 0 / WARN 0。
- `writing-gate.py`：PASS_WITH_WARN，AI 率 54.3 low，3 处警告均为统计术语 "robust"（autocorrelation-robust inference），保留不改。
- 未改：Table 1、Figure 1–4 文件与图注（图 2/3/4 仍对应 v0.1 数据，数值未变）、参考文献 1–15、作者/声明占位。
