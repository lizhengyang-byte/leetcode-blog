---
title: "3832. 查找具有持续行为模式的用户"
problem_id: "3832"
slug: "find-users-with-persistent-behavior-patterns"
difficulty: "困难"
category: "综合算法"
tags: []
language: "MySQL"
source: "https://leetcode.cn/problems/find-users-with-persistent-behavior-patterns/"
generated: "2026-12-05"
---

# 3832. 查找具有持续行为模式的用户

> **难度**：困难　**主题**：算法　**代码**：MySQL　[原题链接](https://leetcode.cn/problems/find-users-with-persistent-behavior-patterns/)

## 一、题意与约束

表：`activity`

```
+--------------+---------+
| Column Name | Type |
+--------------+---------+
| user_id | int |
| action_date | date |
| action | varchar |
+--------------+---------+
(user_id, action_date, action) 是这张表的主键（值互不相同）。
每一行代表一个用户在特定日期执行的具体操作。
```

根据以下定义，编写一个解决方案来识别 <strong>行为稳定的用户</strong>：

- 一个用户如果存在一个 <strong>连续至少</strong>`5` 天的行为序列满足以下条件，则认为他是 <strong>行为稳定</strong> 的：

- 该用户在该期间 <strong>每天只执行了一个操作</strong>。

- 这些连续的日子里，<strong>操作都是相同的</strong>。

- 如果一个用户有多个符合条件的序列，只考虑 <strong>最长</strong> 的那条序列。

返回结果表按 `streak_length` <strong>降序</strong>排序，然后按<em></em>`user_id` <strong>升序</strong> 排序。

结果格式如下所示。

<strong>示例：</strong>

<strong>输入：</strong>

activity 表：

```
+---------+-------------+--------+
| user_id | action_date | action |
+---------+-------------+--------+
| 1 | 2024-01-01 | login |
| 1 | 2024-01-02 | login |
| 1 | 2024-01-03 | login |
| 1 | 2024-01-04 | login |
| 1 | 2024-01-05 | login |
| 1 | 2024-01-06 | logout |
| 2 | 2024-01-01 | click |
| 2 | 2024-01-02 | click |
| 2 | 2024-01-03 | click |
| 2 | 2024-01-04 | click |
| 3 | 2024-01-01 | view |
| 3 | 2024-01-02 | view |
| 3 | 2024-01-03 | view |
| 3 | 2024-01-04 | view |
| 3 | 2024-01-05 | view |
| 3 | 2024-01-06 | view |
| 3 | 2024-01-07 | view |
+---------+-------------+--------+
```

<strong>输出：</strong>

```
+---------+--------+---------------+------------+------------+
| user_id | action | streak_length | start_date | end_date |
+---------+--------+---------------+------------+------------+
| 3 | view | 7 | 2024-01-01 | 2024-01-07 |
| 1 | login | 5 | 2024-01-01 | 2024-01-05 |
+---------+--------+---------------+------------+------------+
```

<strong>解释：</strong>

- <strong>用户 1：</strong>

- 从 2024 年 1 月 1 日至 2024 年 1 月 5 日连续五天执行 `login` 操作

- 每一天都恰好有一个操作，且操作相同

- 连续长度 = 5（满足最小要求）

- 行动在 2024-01-06 发生变化，结束连续计数

- <strong>用户 2：</strong>

- 只连续执行了 4 天 `click` 操作

- 不满足最小连续计数 5 天的要求

- 从结果排除

- <strong>用户 3：</strong>

- 连续 7 天执行了 `view` 操作

- 这是此用户的最长有效序列

- 包含在结果中

结果表按 streak_length 降序排序，然后按 user_id 升序排序。

## 二、思考过程

先抓住题目的对象与目标：**查找具有持续行为模式的用户**。它被标记为「基础算法」，难度为「困难」。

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

```mysql
with valid as (
  select user_id, action_date, action
    from activity a
   where (select count(*) from activity b
           where b.user_id = a.user_id and b.action_date = a.action_date) = 1
),
a as (
  select user_id,
         action_date,
         action,
         to_days(action_date) - row_number() over(partition by user_id, action order by action_date) gp_id
    from valid
),
b as (
  select user_id,
         action,
         min(action_date) start_date,
         max(action_date) end_date,
         count(1) streak_length,
         row_number() over(partition by user_id
                           order by count(1) desc, action asc, min(action_date) desc) rn
    from a
   group by 1,2,gp_id
)
select user_id, action, streak_length, start_date, end_date
  from b
 where rn = 1 and streak_length >= 5
 order by streak_length desc, user_id asc
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 2 行 `select user_id, action_date, action`；第 8 行 `select user_id,` |

代码的骨架是“维护 综合算法 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对状态数或递归深度归纳：初始状态正确；每次转移只依赖已证明正确的状态，终止时得到目标解。

## 八、复杂度分析

- **时间**：O(1) / O(n)，依输入规模而定
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 输入为空
- 答案不存在
- 极端数据规模

## 十、算法地图

```mermaid
flowchart LR
    A["读题：查找具有持续行为模式的用户"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

