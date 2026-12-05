---
title: "3580. 寻找持续进步的员工"
problem_id: "3580"
slug: "find-consistently-improving-employees"
difficulty: "中等"
category: "数据库"
tags: ["数据库"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-consistently-improving-employees/"
generated: "2026-12-05"
---

# 3580. 寻找持续进步的员工

> **难度**：中等　**主题**：数据库　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-consistently-improving-employees/)

## 一、题意与约束

表：`employees`

```
+-------------+---------+
| Column Name | Type |
+-------------+---------+
| employee_id | int |
| name | varchar |
+-------------+---------+
employee_id 是这张表的唯一主键。
每一行包含一名员工的信息。
```

表：`performance_reviews`

```
+-------------+------+
| Column Name | Type |
+-------------+------+
| review_id | int |
| employee_id | int |
| review_date | date |
| rating | int |
+-------------+------+
review_id 是这张表的唯一主键。
每一行表示一名员工的绩效评估。评分在 1-5 的范围内，5分代表优秀，1分代表较差。
```

编写一个解决方案，以找到在过去三次评估中持续提高绩效的员工。

- 员工 <strong>至少需要</strong> `3` <strong>次评估</strong>才能被考虑

- 员工过去的 `3` 次评估，评分必须 <strong>严格递增</strong>（每次评价都比上一次好）

- 根据 `review_date` 为每位员工分析最近的 `3` 次评估

- <strong>进步分数</strong> 为最后 `3` 次评估中最后一次评分与最早一次评分之间的差值

返回结果表以<em></em><strong>进步分数 降序</strong> 排序，然后以 <strong>名字</strong> <strong>升序</strong> 排序。

结果格式如下所示。

<strong>示例：</strong>

<strong>输入：</strong>

employees 表：

```
+-------------+----------------+
| employee_id | name |
+-------------+----------------+
| 1 | Alice Johnson |
| 2 | Bob Smith |
| 3 | Carol Davis |
| 4 | David Wilson |
| 5 | Emma Brown |
+-------------+----------------+
```

performance_reviews 表：

```
+-----------+-------------+-------------+--------+
| review_id | employee_id | review_date | rating |
+-----------+-------------+-------------+--------+
| 1 | 1 | 2023-01-15 | 2 |
| 2 | 1 | 2023-04-15 | 3 |
| 3 | 1 | 2023-07-15 | 4 |
| 4 | 1 | 2023-10-15 | 5 |
| 5 | 2 | 2023-02-01 | 3 |
| 6 | 2 | 2023-05-01 | 2 |
| 7 | 2 | 2023-08-01 | 4 |
| 8 | 2 | 2023-11-01 | 5 |
| 9 | 3 | 2023-03-10 | 1 |
| 10 | 3 | 2023-06-10 | 2 |
| 11 | 3 | 2023-09-10 | 3 |
| 12 | 3 | 2023-12-10 | 4 |
| 13 | 4 | 2023-01-20 | 4 |
| 14 | 4 | 2023-04-20 | 4 |
| 15 | 4 | 2023-07-20 | 4 |
| 16 | 5 | 2023-02-15 | 3 |
| 17 | 5 | 2023-05-15 | 2 |
+-----------+-------------+-------------+--------+
```

<strong>输出：</strong>

```
+-------------+----------------+-------------------+
| employee_id | name | improvement_score |
+-------------+----------------+-------------------+
| 2 | Bob Smith | 3 |
| 1 | Alice Johnson | 2 |
| 3 | Carol Davis | 2 |
+-------------+----------------+-------------------+
```

<strong>解释：</strong>

- <strong>Alice Johnson (employee_id = 1)：</strong>

- 有 4 次评估，分数：2, 3, 4, 5

- 最后 3 次评估（按日期）：2023-04-15 (3), 2023-07-15 (4), 2023-10-15 (5)

- 评分严格递增：3 → 4 → 5

- 进步分数：5 - 3 = 2

- <strong>Carol Davis (employee_id = 3)：</strong>

- 有 4 次评估，分数：1, 2, 3, 4

- 最后 3 次评估（按日期）：2023-06-10 (2)，2023-09-10 (3)，2023-12-10 (4)

- 评分严格递增：2 → 3 → 4

- 进步分数：4 - 2 = 2

- <strong>Bob Smith (employee_id = 2)：</strong>

- 有 4 次评估，分数：3，2，4，5

- 最后 3 次评估（按日期）：2023-05-01 (2)，2023-08-01 (4)，2023-11-01 (5)

- 评分严格递增：2 → 4 → 5

- 进步分数：5 - 2 = 3

- <strong>未包含的员工：</strong>

- David Wilson (employee_id = 4)：之前 3 次评估都是 4 分（没有进步）

- Emma Brown (employee_id = 5)：只有 2 次评估（需要至少 3 次）

输出表以 improvement_score 降序排序，然后以 name 升序排序。

## 二、思考过程

先抓住题目的对象与目标：**寻找持续进步的员工**。它被标记为「数据库」，难度为「中等」。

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

def find_consistently_improving_employees(employees: pd.DataFrame, performance_reviews: pd.DataFrame) -> pd.DataFrame:
    pr = performance_reviews.copy()
    pr['review_date'] = pd.to_datetime(pr['review_date'])
    pr = pr.sort_values(['employee_id', 'review_date', 'review_id'])
    rows = []
    for eid, grp in pr.groupby('employee_id'):
        if len(grp) < 3:
            continue
        last3 = grp.tail(3)
        r = list(last3['rating'])
        if r[0] < r[1] < r[2]:
            rows.append((eid, r[2] - r[0]))
    res = pd.DataFrame(rows, columns=['employee_id', 'improvement_score'])
    out = employees.merge(res, on='employee_id')
    out = out.sort_values(['improvement_score', 'name'], ascending=[False, True])
    return out[['employee_id', 'name', 'improvement_score']].reset_index(drop=True)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 9 行：`for eid, grp in pr.groupby('employee_id'):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 19 行 `return out[['employee_id', 'name', 'improvement_score']].reset_i` |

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
    A["读题：寻找持续进步的员工"] --> B["抽象：数据库"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数据库** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

