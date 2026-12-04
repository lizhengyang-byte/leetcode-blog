---
title: "3716. 寻找流失风险客户"
problem_id: "3716"
slug: "find-churn-risk-customers"
difficulty: "中等"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/find-churn-risk-customers/"
generated: "2026-12-04"
---

# 3716. 寻找流失风险客户

> **难度**：中等　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-churn-risk-customers/)

## 一、题意与约束

表：`subscription_events`

```
+------------------+---------+
| Column Name | Type | 
+------------------+---------+
| event_id | int |
| user_id | int |
| event_date | date |
| event_type | varchar |
| plan_name | varchar |
| monthly_amount | decimal |
+------------------+---------+
event_id 是这张表的唯一主键。
event_type 可以是 start，upgrade，downgrade 或 cancel。
plan_name 可以是 basic，standard，premium 或 NULL（当 event_type 是 cancel）。
monthly_amount 表示此次事件后的月度订阅费用。
对于 cancel 的事件，monthly_amount 为 0。
```

编写一个解决方案来 <strong>寻找流失风险用户</strong> - 出现预流失信号的用户。如果用户符合以下所有条件，则被视为 <strong>有流失风险</strong> 的客户：

- 目前有 <strong>有效的订阅</strong>（他们的最后事件不是 cancel）。

- 已在其订阅历史中 <strong>至少进行过一次</strong> 降级。

- 他们 <strong>目前的订阅费用</strong> 低于历史最高订阅费用的 `50%`。

- 已订阅 <strong>至少</strong> `60` 天。

返回结果表按 `days_as_subscriber` <strong>降序</strong> 排序，然后按 `user_id` <strong>升序</strong>排序。

结果格式如下所示。

<strong>示例：</strong>

<strong>输入：</strong>

subscription_events 表：

```
+----------+---------+------------+------------+-----------+----------------+
| event_id | user_id | event_date | event_type | plan_name | monthly_amount |
+----------+---------+------------+------------+-----------+----------------+
| 1 | 501 | 2024-01-01 | start | premium | 29.99 |
| 2 | 501 | 2024-02-15 | downgrade | standard | 19.99 |
| 3 | 501 | 2024-03-20 | downgrade | basic | 9.99 |
| 4 | 502 | 2024-01-05 | start | standard | 19.99 |
| 5 | 502 | 2024-02-10 | upgrade | premium | 29.99 |
| 6 | 502 | 2024-03-15 | downgrade | basic | 9.99 |
| 7 | 503 | 2024-01-10 | start | basic | 9.99 |
| 8 | 503 | 2024-02-20 | upgrade | standard | 19.99 |
| 9 | 503 | 2024-03-25 | upgrade | premium | 29.99 |
| 10 | 504 | 2024-01-15 | start | premium | 29.99 |
| 11 | 504 | 2024-03-01 | downgrade | standard | 19.99 |
| 12 | 504 | 2024-03-30 | cancel | NULL | 0.00 |
| 13 | 505 | 2024-02-01 | start | basic | 9.99 |
| 14 | 505 | 2024-02-28 | upgrade | standard | 19.99 |
| 15 | 506 | 2024-01-20 | start | premium | 29.99 |
| 16 | 506 | 2024-03-10 | downgrade | basic | 9.99 |
+----------+---------+------------+------------+-----------+----------------+
```

<strong>输出：</strong>

```
+----------+--------------+------------------------+-----------------------+--------------------+
| user_id | current_plan | current_monthly_amount | max_historical_amount | days_as_subscriber |
+----------+--------------+------------------------+-----------------------+--------------------+
| 501 | basic | 9.99 | 29.99 | 79 |
| 502 | basic | 9.99 | 29.99 | 70 |
+----------+--------------+------------------------+-----------------------+--------------------+
```

<strong>解释：</strong>

- <strong>用户 501：</strong>

- 当前订阅有效：最近一次事件是降级到基础（未取消）

- 有降级记录：是，历史上有 2 次降级

- 当前订阅（9.99）vs 最大订阅（29.99）：9.99/29.99 = 33.3%（少于 50%）

- 订阅天数：1 月 1 日到 3 月 20 日 = 79 天（至少 60 天）

- 结果：<strong>流失风险客户</strong>

- <strong>用户 502：</strong>

- 当前订阅有效：最近一次事件是降级到基础（未取消）

- 有降级记录：是，历史上有 1 次降级

- 当前订阅（9.99）vs 最大订阅（29.99）：9.99/29.99 = 33.3%（少于 50%）

- 订阅天数：1 月 5 日到 5 月 15 日 = 70 天（至少 60 天）

- 结果：<strong>流失风险客户</strong>

- <strong>用户 503：</strong>

- 当前订阅有效：最近一次事件是升级到高级（未取消）

- 有降级记录：历史上没有降级

- 结果：<strong>无风险客户</strong>（没有降级历史）

- <strong>用户 504：</strong>

- 当前订阅有效：最近一次事件是取消

- 结果：<strong>无风险客户</strong>（已取消订阅）

- <strong>用户 505：</strong>

- 当前订阅有效：最近一次事件是升级到标准（未取消）

- 有降级记录：历史上没有降级

- 结果：<strong>无风险客户</strong>（没有降级历史）

- <strong>用户 506：</strong>

- 当前订阅有效：最近一次事件是降级到标准（未取消）

- 有降级记录：是，历史上有 1 次降级

- 当前订阅（9.99）vs 最大订阅（29.99）：9.99/29.99 = 33.3%（少于 50%）

- 订阅天数：1 月 20 日到 5 月 10 日 = 50 天（少于 60 天）

- 结果：<strong>无风险客户</strong>（订阅时长不足）

结果表按 days_as_subscriber 降序排序，然后按 user_id 升序排序。

<strong>注意：</strong>days_as_subscriber 按照每个用户的第一个事件日期到最后一个事件日期进行计算。

## 二、思考过程

先抓住题目的对象与目标：**寻找流失风险客户**。它被标记为「基础算法」，难度为「中等」。

第一层思考：先把输入、输出与约束形式化，再寻找可复用的子结构；用不变量约束每一步，最后检查边界与复杂度。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **综合算法**。形式化建模如下：

将问题抽象为状态空间 $(X,\to)$，解是一条从初始状态到目标状态的路径。若状态数为 $N$、平均分支为 $b$，朴素搜索代价约为 $O(b^d)$；利用记忆化或单调性可把已计算状态折叠为 $O(N)$。

![综合算法结构示意图](../assets/diagrams/general.svg)

*图：四步框架：形式化、建模、求解、验证。*

## 四、算法设计

1. 形式化输入输出
2. 选择状态表示
3. 迭代或递归求解
4. 验证边界

## 五、代码实现

```python3
import pandas as pd

def find_churn_risk_customers(subscription_events: pd.DataFrame) -> pd.DataFrame:
    d = subscription_events.copy()
    d['event_date']=pd.to_datetime(d['event_date'])
    d=d.sort_values(['user_id','event_date','event_id'])
    rows=[]
    for uid, grp in d.groupby('user_id'):
        last=grp.iloc[-1]
        if last['event_type']=='cancel': continue
        if not (grp['event_type']=='downgrade').any(): continue
        cur=last['monthly_amount']; mx=grp['monthly_amount'].max()
        if not (cur < 0.5*mx): continue
        days=(grp['event_date'].max()-grp['event_date'].min()).days
        if days<60: continue
        rows.append((uid,last['plan_name'],cur,mx,days))
    r=pd.DataFrame(rows,columns=['user_id','current_plan','current_monthly_amount','max_historical_amount','days_as_subscriber'])
    return r.sort_values(['days_as_subscriber','user_id'],ascending=[False,True]).reset_index(drop=True)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 8 行：`for uid, grp in d.groupby('user_id'):` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 18 行 `return r.sort_values(['days_as_subscriber','user_id'],ascending=` |

代码的骨架是“维护 综合算法 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对状态数或递归深度归纳：初始状态正确；每次转移只依赖已证明正确的状态，终止时得到目标解。

## 八、复杂度分析

- **时间**：O(n)（线性扫描）
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 输入为空
- 答案不存在
- 极端数据规模

## 十、算法地图

```mermaid
flowchart LR
    A["读题：寻找流失风险客户"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

