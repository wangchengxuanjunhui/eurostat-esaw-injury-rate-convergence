# 阶段 2 · 数据字典：Eurostat ESAW 欧洲工作事故发生率面板（2008–2024）

## 1. 数据来源与口径

- 数据集：Eurostat ESAW（European Statistics on Accidents at Work）
  - `hsw_n2_02` Fatal Accidents at work by NACE Rev. 2 activity（致死事故发生率）
  - `hsw_n2_01` Non-fatal accidents at work by NACE Rev. 2 activity and sex（非致死事故发生率）
- 口径：`unit=RT_INC`（每 10 万就业者发生率）、`nace_r2=TOTAL`、`time=2008–2024` 逐年。非致死另取 `sex=T`（两性合计）。
- 下载：Eurostat dissemination API（JSON-stat 2.0），原始响应已缓存于 `阶段1-Eurostat事故趋同/_cache/`（两份文件 updated 字段均为 2026-10-21）。
- 复算脚本：`阶段2-Eurostat事故趋同/build_convergence_panel.py`（只读缓存，不联网，无随机性）。
- 地理范围：31 个两字母国别码（EU27 成员 + IS、NO、CH、UK），剔除 EU27_2020、EU28、EU27_2007、EU15 四个汇总码。

## 2. 派生文件

| 文件 | 内容 |
|---|---|
| `accident_rates_panel.csv` | 31 国 × 17 年 = 527 行，两指标率值 + 旗标（原始值，含零值） |
| `country_groups.csv` | 31 行：国别固定分组（EU 队列、2008 初年率三分位） |
| `results.json` | 横截面统计、Theil 分解、三分位轨迹、平衡面板、敏感性全部结果 |

## 3. 字段说明

### accident_rates_panel.csv

| 字段 | 说明 |
|---|---|
| `geo` | Eurostat 两字母国别码（BE、BG、…、UK） |
| `year` | 2008–2024 |
| `fatal_rate` | 致死事故发生率，每 10 万就业者（`hsw_n2_02`，RT_INC，TOTAL） |
| `fatal_flag` | JSON-stat `status` 旗标：`b` = 时间序列断点，`p` = 临时值，空 = 无旗标 |
| `nonfatal_rate` | 非致死事故发生率，每 10 万就业者（`hsw_n2_01`，RT_INC，TOTAL，sex=T） |
| `nonfatal_flag` | 同上 |

### country_groups.csv

| 字段 | 说明 |
|---|---|
| `geo` / `iso3` | Eurostat 两字母码 / World Bank ISO3 |
| `cohort` | 固定队列：`EU15_noUK`（14 国）、`EU13`（13 国）、`other`（IS、NO、CH、UK 共 4 国） |
| `fatal_2008` / `nonfatal_2008` | 2008 初年率（HR、IS 缺 2008 值，为空） |
| `fatal_tertile` / `nonfatal_tertile` | 按 2008 年率在 29 个有值国家内排序三等分：`low` / `mid` / `high`），HR、IS 为 `unassigned` |

## 4. 覆盖、缺失与零值

- 31 国 × 17 年 = 527 格，两指标实有均 515 格，缺失 12 格且完全相同：
  HR 2008–2009、IS 2008–2010 与 2024、UK 2019–2024。
- 零值：致死 4 格（IS 2011、2012、2013、2021），非致死 1 格（IS 2021）。主分析按缺失处理（与阶段 1 的 `rate > 0` 口径一致）。原始零值保留在 CSV，另做含零值敏感性（`sensitivity.include_zeros`）。
- 平衡面板：28 国 17 年齐全且无零值（剔除 HR、IS、UK），用于主结果复核。

## 5. 旗标（断点）

- 致死 44 个 `b`，非致死 42 个 `b` 加 1 个 `p`（EL 2023 临时值）。
- 2020 年 30 国同时为 `b`（两指标一致），与 COVID 期间就业分母与事故报告口径变化有关。
- 个别国家断点：DE 2017、ES 2011/2013/2019、FR 2014/2017/2022、EL 2014/2023、RO 2011、BE 2014、NL 2014、NO 2014/2023 等。

## 6. 分组说明

- EU 队列：`EU15_noUK` 14 国（原 EU15 去 UK）、`EU13` 13 国（2004 年后加入：BG、CZ、EE、HR、CY、LV、LT、HU、MT、PL、RO、SI、SK）、`other` 4 国（IS、NO、CH、UK）。
- 初年三分位为固定分组，不随年份变化，用于 Theil 组间/组内分解与追赶轨迹。
- 收入组核对：31 国在 World Bank 国家列表（缓存 `阶段2-ILOSTAT行业/_cache/wb_country.json`）中均为 High income，收入组不作为分层维度。

## 7. 口径限制

- RT_INC 的分子是报告事故数，受各国报告制度、保险覆盖与漏报差异影响。非致死事故定义各国执行口径存在差异（ESAW 共同框架下的实施差异）。
- 2020–2021 年受 COVID 就业人数波动与断点旗标影响，已做剔除敏感性。
- 31 国无低收入国家，结论不覆盖低收入地区。
