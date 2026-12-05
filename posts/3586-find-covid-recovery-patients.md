---
title: "3586. 寻找 COVID 康复患者"
problem_id: "3586"
slug: "find-covid-recovery-patients"
difficulty: "中等"
category: "数据库"
tags: ["数据库"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-covid-recovery-patients/"
generated: "2026-12-05"
---

# 3586. 寻找 COVID 康复患者

> **难度**：中等　**主题**：数据库　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-covid-recovery-patients/)

## 一、题意与约束

表：`patients`

```
+-------------+---------+
| Column Name | Type |
+-------------+---------+
| patient_id | int |
| patient_name| varchar |
| age | int |
+-------------+---------+
patient_id 是这张表的唯一主键。
每一行表示一个患者的信息。
```

表：`covid_tests`

```
+-------------+---------+
| Column Name | Type |
+-------------+---------+
| test_id | int |
| patient_id | int |
| test_date | date |
| result | varchar |
+-------------+---------+
test_id 是这张表的唯一主键。
每一行代表一个 COVID 检测结果。结果可以是阳性、阴性或不确定。
```

编写一个解决方案以找到从 COVID 中康复的患者——那些曾经检测呈阳性但后来检测呈阴性的患者。

- 患者如果 <strong>至少有一次阳性</strong> 检测结果后，在 <strong>之后的日期</strong> 至少有一次 <strong>阴性</strong> 检测结果，则被认为已康复。

- 计算从 <strong>首次阳性检测</strong> 结果到 <strong>该阳性检测</strong> 后的 <strong>首次阴性检测结果</strong> 之间的 <strong>康复时间</strong>（以天为单位）

- <strong>仅包括</strong>同时具有阳性及阴性检测结果的患者

返回结果表以<em></em>`recovery_time`<em></em><strong>升序</strong>排序，然后以<em></em>`patient_name`<em></em><strong>升序</strong>排序。

结果格式如下所示。

<strong>示例：</strong>

<strong>输入：</strong>

patients 表：

```
+------------+--------------+-----+
| patient_id | patient_name | age |
+------------+--------------+-----+
| 1 | Alice Smith | 28 |
| 2 | Bob Johnson | 35 |
| 3 | Carol Davis | 42 |
| 4 | David Wilson | 31 |
| 5 | Emma Brown | 29 |
+------------+--------------+-----+
```

covid_tests 表：

```
+---------+------------+------------+--------------+
| test_id | patient_id | test_date | result |
+---------+------------+------------+--------------+
| 1 | 1 | 2023-01-15 | Positive |
| 2 | 1 | 2023-01-25 | Negative |
| 3 | 2 | 2023-02-01 | Positive |
| 4 | 2 | 2023-02-05 | Inconclusive |
| 5 | 2 | 2023-02-12 | Negative |
| 6 | 3 | 2023-01-20 | Negative |
| 7 | 3 | 2023-02-10 | Positive |
| 8 | 3 | 2023-02-20 | Negative |
| 9 | 4 | 2023-01-10 | Positive |
| 10 | 4 | 2023-01-18 | Positive |
| 11 | 5 | 2023-02-15 | Negative |
| 12 | 5 | 2023-02-20 | Negative |
+---------+------------+------------+--------------+
```

<strong>输出：</strong>

```
+------------+--------------+-----+---------------+
| patient_id | patient_name | age | recovery_time |
+------------+--------------+-----+---------------+
| 1 | Alice Smith | 28 | 10 |
| 3 | Carol Davis | 42 | 10 |
| 2 | Bob Johnson | 35 | 11 |
+------------+--------------+-----+---------------+
```

<strong>解释：</strong>

- <strong>Alice Smith (patient_id = 1):</strong>

- 首次阳性检测：2023-01-15

- 阳性检测后的首次阴性检测：2023-01-25

- 康复时间：25 - 15 = 10 天

- <strong>Bob Johnson (patient_id = 2):</strong>

- 首次阳性检测：2023-02-01

- 测试结果不明确：2023-02-05（忽略计算康复时间）

- 阳性检测后的首次阴性检测：2023-02-12

- 康复时间：12 - 1 = 11 天

- <strong>Carol Davis (patient_id = 3):</strong>

- 检测呈阴性：2023-01-20（在阳性检测前）

- 首次阳性检测：2023-02-10

- 阳性检测后的首次阴性检测：2023-02-20

- 康复时间：20 - 10 = 10 天

- <strong>没有包含的患者：</strong>

- David Wilson（patient_id = 4）：只有阳性检测，之后没有阴性检测。

- Emma Brown（patient_id = 5）：只有阴性检测，从未有阳性检测。

输出表以 recovery_time 升序排序，然后以 patient_name 升序排序。

## 二、思考过程

先抓住题目的对象与目标：**寻找 COVID 康复患者**。它被标记为「数据库」，难度为「中等」。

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

def find_covid_recovery_patients(patients: pd.DataFrame, covid_tests: pd.DataFrame) -> pd.DataFrame:
    t = covid_tests.copy()
    t['test_date'] = pd.to_datetime(t['test_date'])
    pos = t[t['result'] == 'Positive'].groupby('patient_id')['test_date'].min()
    rows = []
    for pid, pdate in pos.items():
        neg = t[(t['patient_id'] == pid) & (t['result'] == 'Negative') & (t['test_date'] > pdate)]['test_date'].min()
        if pd.isna(neg):
            continue
        rows.append((pid, (neg - pdate).days))
    rec = pd.DataFrame(rows, columns=['patient_id', 'recovery_time'])
    out = patients.merge(rec, on='patient_id')
    out = out.sort_values(['recovery_time', 'patient_name'], ascending=[True, True])
    return out[['patient_id', 'patient_name', 'age', 'recovery_time']].reset_index(drop=True)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 9 行：`for pid, pdate in pos.items():` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 17 行 `return out[['patient_id', 'patient_name', 'age', 'recovery_time'` |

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
    A["读题：寻找 COVID 康复患者"] --> B["抽象：数据库"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数据库** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

