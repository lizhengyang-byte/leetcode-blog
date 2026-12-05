---
title: "3611. 查找超预订员工"
problem_id: "3611"
slug: "find-overbooked-employees"
difficulty: "中等"
category: "数据库"
tags: ["数据库"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-overbooked-employees/"
generated: "2026-12-05"
---

# 3611. 查找超预订员工

> **难度**：中等　**主题**：数据库　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-overbooked-employees/)

## 一、题意与约束

表：`employees`

```
+---------------+---------+
| Column Name | Type |
+---------------+---------+
| employee_id | int |
| employee_name | varchar |
| department | varchar |
+---------------+---------+
employee_id 是这张表的唯一主键。
每一行包含一个员工和他们部门的信息。
```

表：`meetings`

```
+---------------+---------+
| Column Name | Type |
+---------------+---------+
| meeting_id | int |
| employee_id | int |
| meeting_date | date |
| meeting_type | varchar |
| duration_hours| decimal |
+---------------+---------+
meeting_id 是这张表的唯一主键。
每一行表示一位员工参加的会议。meeting_type 可以是 'Team'，'Client' 或 'Training'。
```

编写一个解决方案来查找会议密集型的员工 - 在任何给定周内，花费超过 `50%` 工作时间在会议上的员工。

- 假定一个标准工作周是 `40`<strong>小时</strong>

- 计算每位员工 <strong>每周</strong>（<strong>周一至周日</strong>）的 <strong>总会议小时数</strong>

- 员工如果每周会议时间超过 `20` 小时（`40` 小时工作时间的 `50%`），则被视为会议密集型。

- 统计每位员工有多少周是会议密集周

- <strong>仅查找 至少</strong> `2` 周会议密集的员工

返回结果表按会议密集周的数量降序排列，然后按员工姓名升序排列。结果格式如下所示。

<strong>示例：</strong>

<strong>Input:</strong>

employees 表：

```
+-------------+----------------+-------------+
| employee_id | employee_name | department |
+-------------+----------------+-------------+
| 1 | Alice Johnson | Engineering |
| 2 | Bob Smith | Marketing |
| 3 | Carol Davis | Sales |
| 4 | David Wilson | Engineering |
| 5 | Emma Brown | HR |
+-------------+----------------+-------------+
```

meetings 表：

```
+------------+-------------+--------------+--------------+----------------+
| meeting_id | employee_id | meeting_date | meeting_type | duration_hours |
+------------+-------------+--------------+--------------+----------------+
| 1 | 1 | 2023-06-05 | Team | 8.0 |
| 2 | 1 | 2023-06-06 | Client | 6.0 |
| 3 | 1 | 2023-06-07 | Training | 7.0 |
| 4 | 1 | 2023-06-12 | Team | 12.0 |
| 5 | 1 | 2023-06-13 | Client | 9.0 |
| 6 | 2 | 2023-06-05 | Team | 15.0 |
| 7 | 2 | 2023-06-06 | Client | 8.0 |
| 8 | 2 | 2023-06-12 | Training | 10.0 |
| 9 | 3 | 2023-06-05 | Team | 4.0 |
| 10 | 3 | 2023-06-06 | Client | 3.0 |
| 11 | 4 | 2023-06-05 | Team | 25.0 |
| 12 | 4 | 2023-06-19 | Client | 22.0 |
| 13 | 5 | 2023-06-05 | Training | 2.0 |
+------------+-------------+--------------+--------------+----------------+
```

<strong>输出：</strong>

```
+-------------+----------------+-------------+---------------------+
| employee_id | employee_name | department | meeting_heavy_weeks |
+-------------+----------------+-------------+---------------------+
| 1 | Alice Johnson | Engineering | 2 |
| 4 | David Wilson | Engineering | 2 |
+-------------+----------------+-------------+---------------------+
```

<strong>解释：</strong>

- <strong>Alice Johnson (employee_id = 1):</strong>

- 6 月 5 日至 11 日（2023-06-05 至 2023-06-11）：8.0 + 6.0 + 7.0 = 21.0 小时（> 20 小时）

- 6 月 12 日至 18 日（2023-06-12 至 2023-06-18）: 12.0 + 9.0 = 21.0 小时（> 20 小时）

- 2 周会议密集

- <strong>David Wilson (employee_id = 4):</strong>

- 6 月 5 日至 11 日：25.0 小时（> 20 小时）

- 6 月 19 日至 25 日：22.0 小时（> 20 小时）

- 2 周会议密集

- <strong>未包含的员工：</strong>

- Bob Smith（employee_id = 2）：6 月 5 日至 11 日：15.0 + 8.0 = 23.0 小时（> 20），6 月 12 日至 18 日：10.0 小时（< 20）。只有 1 个会议密集周。

- Carol Davis（employee_id = 3）：6 月 5 日至 11 日：4.0 + 3.0 = 7.0 小时（< 20）。没有会议密集周。

- Emma Brown（employee_id = 5）：6 月 5 日至 11 日：2.0 小时（< 20）。没有会议密集周。

结果表按 meeting_heavy_weeks 降序排列，然后按员工姓名升序排列。

## 二、思考过程

先抓住题目的对象与目标：**查找超预订员工**。它被标记为「数据库」，难度为「中等」。

第一层思考：先把业务条件翻译成关系代数：选择（WHERE）、连接（JOIN）、分组（GROUP BY）、聚合（SUM/COUNT）。再用窗口函数处理组内顺序。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **数据库**。形式化建模如下：

把查询写成关系代数：选择 $\sigma$、投影 $\pi$、连接 $\bowtie$、分组聚合 $\gamma$。窗口函数在分区 $P$ 内按序 $O$ 编号：
$$rank_i=1+\#\lbrace j\in P: o_j\prec o_i\rbrace.$$
它避免自连接，把组内排名降到一次排序。

![数据库结构示意图](../assets/diagrams/database.svg)

*图：分组与窗口：同键行归约，窗口函数保留行。*

## 四、算法设计

1. 筛选行
2. 连接/分组
3. 窗口排名或聚合
4. 排序输出

## 五、代码实现

```python3

import pandas as pd

def find_overbooked_employees(employees: pd.DataFrame, meetings: pd.DataFrame) -> pd.DataFrame:
    m = meetings.copy()
    d = pd.to_datetime(m['meeting_date'])
    m['week'] = d - pd.to_timedelta(d.dt.weekday, unit='D')
    wk = m.groupby(['employee_id', 'week'])['duration_hours'].sum().reset_index()
    heavy = wk[wk['duration_hours'] > 20]
    cnt = heavy.groupby('employee_id').size().reset_index(name='meeting_heavy_weeks')
    cnt = cnt[cnt['meeting_heavy_weeks'] >= 2]
    out = employees.merge(cnt, on='employee_id')
    out = out.sort_values(['meeting_heavy_weeks', 'employee_name'], ascending=[False, True])
    return out[['employee_id', 'employee_name', 'department', 'meeting_heavy_weeks']].reset_index(drop=True)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 14 行 `return out[['employee_id', 'employee_name', 'department', 'meeti` |

代码的骨架是“维护 数据库 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

GROUP BY 将同键行放入同一组，聚合函数对组内全部行归约；窗口函数不折叠行，只追加组内排名。

## 八、复杂度分析

- **时间**：取决于表规模、索引与连接方式；目标为一次扫描/一次分组
- **空间**：结果集大小

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- NULL 与空串
- 分组键的重复
- 并列名次的处理

## 十、算法地图

```mermaid
flowchart LR
    A["读题：查找超预订员工"] --> B["抽象：数据库"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数据库** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

