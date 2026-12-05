---
title: "3497. 分析订阅转化"
problem_id: "3497"
slug: "analyze-subscription-conversion"
difficulty: "中等"
category: "数据库"
tags: ["数据库"]
language: "Python 3"
source: "https://leetcode.cn/problems/analyze-subscription-conversion/"
generated: "2026-12-05"
---

# 3497. 分析订阅转化

> **难度**：中等　**主题**：数据库　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/analyze-subscription-conversion/)

## 一、题意与约束

表：`UserActivity`

```
+------------------+---------+
| Column Name | Type | 
+------------------+---------+
| user_id | int |
| activity_date | date |
| activity_type | varchar |
| activity_duration| int |
+------------------+---------+
(user_id, activity_date, activity_type) 是这张表的唯一主键。
activity_type 是('free_trial', 'paid', 'cancelled')中的一个。
activity_duration 是用户当天在平台上花费的分钟数。
每一行表示一个用户在特定日期的活动。
```

订阅服务想要分析用户行为模式。公司提供7天免费试用，试用结束后，用户可以选择订阅 <strong>付费计划</strong> 或 <strong>取消</strong>。编写解决方案：

- 查找从免费试用转为付费订阅的用户

- 计算每位用户在 <strong>免费试用</strong> 期间的 <strong>平均每日活动时长</strong>（四舍五入至小数点后 `2` 位）

- 计算每位用户在 <strong>付费</strong> 订阅期间的 <strong>平均每日活动时长</strong>（四舍五入到小数点后 `2` 位）

返回结果表以<em></em>`user_id`<em></em><strong>升序</strong>排序。

结果格式如下所示。

<strong>示例：</strong>

<strong>输入：</strong>

UserActivity 表：

```
+---------+---------------+---------------+-------------------+
| user_id | activity_date | activity_type | activity_duration |
+---------+---------------+---------------+-------------------+
| 1 | 2023-01-01 | free_trial | 45 |
| 1 | 2023-01-02 | free_trial | 30 |
| 1 | 2023-01-05 | free_trial | 60 |
| 1 | 2023-01-10 | paid | 75 |
| 1 | 2023-01-12 | paid | 90 |
| 1 | 2023-01-15 | paid | 65 |
| 2 | 2023-02-01 | free_trial | 55 |
| 2 | 2023-02-03 | free_trial | 25 |
| 2 | 2023-02-07 | free_trial | 50 |
| 2 | 2023-02-10 | cancelled | 0 |
| 3 | 2023-03-05 | free_trial | 70 |
| 3 | 2023-03-06 | free_trial | 60 |
| 3 | 2023-03-08 | free_trial | 80 |
| 3 | 2023-03-12 | paid | 50 |
| 3 | 2023-03-15 | paid | 55 |
| 3 | 2023-03-20 | paid | 85 |
| 4 | 2023-04-01 | free_trial | 40 |
| 4 | 2023-04-03 | free_trial | 35 |
| 4 | 2023-04-05 | paid | 45 |
| 4 | 2023-04-07 | cancelled | 0 |
+---------+---------------+---------------+-------------------+
```

<strong>输出：</strong>

```
+---------+--------------------+-------------------+
| user_id | trial_avg_duration | paid_avg_duration |
+---------+--------------------+-------------------+
| 1 | 45.00 | 76.67 |
| 3 | 70.00 | 63.33 |
| 4 | 37.50 | 45.00 |
+---------+--------------------+-------------------+
```

<strong>解释：</strong>

- <strong>用户 1:</strong>

- 体验了 3 天免费试用，时长分别为 45，30 和 60 分钟。

- 平均试用时长：(45 + 30 + 60) / 3 = 45.00 分钟。

- 拥有 3 天付费订阅，时长分别为 75，90 和 65分钟。

- 平均花费时长：(75 + 90 + 65) / 3 = 76.67 分钟。

- <strong>用户 2:</strong>

- 体验了 3 天免费试用，时长分别为 55，25 和 50 分钟。

- 平均试用时长：(55 + 25 + 50) / 3 = 43.33 分钟。

- 没有转为付费订阅（只有 free_trial 和 cancelled 活动）。

- 未包含在输出中，因为他未转换为付费用户。

- <strong>用户 3:</strong>

- 体验了 3 天免费试用，时长分别为 70，60 和 80 分钟。

- 平均试用时长：(70 + 60 + 80) / 3 = 70.00 分钟。

- 拥有 3 天付费订阅，时长分别为 50，55 和 85 分钟。

- 平均花费时长：(50 + 55 + 85) / 3 = 63.33 分钟。

- <strong>用户 4:</strong>

- 体验了 2 天免费试用，时长分别为 40 和 35 分钟。

- 平均试用时长：(40 + 35) / 2 = 37.50 分钟。

- 在取消前有 1 天的付费订阅，时长为45分钟。

- 平均花费时长：45.00 分钟。

结果表仅包括从免费试用转为付费订阅的用户（用户 1，3 和 4），并且以 user_id 升序排序。

## 二、思考过程

先抓住题目的对象与目标：**分析订阅转化**。它被标记为「数据库」，难度为「中等」。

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
from decimal import Decimal, ROUND_HALF_UP

def r2(x):
    return float(Decimal(str(x)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))

def analyze_subscription_conversion(user_activity: pd.DataFrame) -> pd.DataFrame:
    g = user_activity.groupby(['user_id','activity_type'])['activity_duration'].mean().unstack()
    g = g.dropna(subset=['free_trial','paid'])
    r = g.reset_index()[['user_id','free_trial','paid']]
    r.columns = ['user_id','trial_avg_duration','paid_avg_duration']
    r['trial_avg_duration'] = r['trial_avg_duration'].apply(r2)
    r['paid_avg_duration'] = r['paid_avg_duration'].apply(r2)
    return r.sort_values('user_id').reset_index(drop=True)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 5 行 `return float(Decimal(str(x)).quantize(Decimal('0.01'), rounding=`；第 14 行 `return r.sort_values('user_id').reset_index(drop=True)` |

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
    A["读题：分析订阅转化"] --> B["抽象：数据库"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数据库** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

