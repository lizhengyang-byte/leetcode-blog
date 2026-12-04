---
title: "3764. 最常见的课程组合"
problem_id: "3764"
slug: "most-common-course-pairs"
difficulty: "困难"
category: "综合算法"
tags: []
language: "MySQL"
source: "https://leetcode.cn/problems/most-common-course-pairs/"
generated: "2026-12-04"
---

# 3764. 最常见的课程组合

> **难度**：困难　**主题**：算法　**代码**：MySQL　[原题链接](https://leetcode.cn/problems/most-common-course-pairs/)

## 一、题意与约束

表：`course_completions`

```
+-------------------+---------+
| Column Name | Type | 
+-------------------+---------+
| user_id | int |
| course_id | int |
| course_name | varchar |
| completion_date | date |
| course_rating | int |
+-------------------+---------+
(user_id, course_id) 是此表中具有不同值的列的组合。
每一行代表一个用户完成的课程及其评分（1-5 分）。
```

编写一个解决方案，通过分析顶尖学生完成课程的序列来识别 <strong>课程路径</strong>：

- 只考虑 <strong>顶尖学生</strong>（完成 <strong>至少</strong> `5` <strong>门课程且平均评分</strong> `4` <strong>分或以上</strong>的人）。

- 对每个顶尖学生，确定他们按时间顺序完成的 <strong>课程序列</strong>。

- 找出这些学生所学的所有 <strong>连续课程对</strong>（`课程 A → 课程 B`）。

- 返回课程对的频率，确定顶尖学生中最常见的课程路径。

返回结果表，按课程对频率 <strong>降序</strong> 排列，若频率相同则按第一课程名称和第二课程名称 <strong>升序</strong> 排列。

结果格式如下所示。

<strong>示例：</strong>

<strong>输入：</strong>

course_completions 表：

```
+---------+-----------+------------------+-----------------+---------------+
| user_id | course_id | course_name | completion_date | course_rating |
+---------+-----------+------------------+-----------------+---------------+
| 1 | 101 | Python Basics | 2024-01-05 | 5 |
| 1 | 102 | SQL Fundamentals | 2024-02-10 | 4 |
| 1 | 103 | JavaScript | 2024-03-15 | 5 |
| 1 | 104 | React Basics | 2024-04-20 | 4 |
| 1 | 105 | Node.js | 2024-05-25 | 5 |
| 1 | 106 | Docker | 2024-06-30 | 4 |
| 2 | 101 | Python Basics | 2024-01-08 | 4 |
| 2 | 104 | React Basics | 2024-02-14 | 5 |
| 2 | 105 | Node.js | 2024-03-20 | 4 |
| 2 | 106 | Docker | 2024-04-25 | 5 |
| 2 | 107 | AWS Fundamentals | 2024-05-30 | 4 |
| 3 | 101 | Python Basics | 2024-01-10 | 3 |
| 3 | 102 | SQL Fundamentals | 2024-02-12 | 3 |
| 3 | 103 | JavaScript | 2024-03-18 | 3 |
| 3 | 104 | React Basics | 2024-04-22 | 2 |
| 3 | 105 | Node.js | 2024-05-28 | 3 |
| 4 | 101 | Python Basics | 2024-01-12 | 5 |
| 4 | 108 | Data Science | 2024-02-16 | 5 |
| 4 | 109 | Machine Learning | 2024-03-22 | 5 |
+---------+-----------+------------------+-----------------+---------------+
```

<strong>输出：</strong>

```
+------------------+------------------+------------------+
| first_course | second_course | transition_count |
+------------------+------------------+------------------+
| Node.js | Docker | 2 |
| React Basics | Node.js | 2 |
| Docker | AWS Fundamentals | 1 |
| JavaScript | React Basics | 1 |
| Python Basics | React Basics | 1 |
| Python Basics | SQL Fundamentals | 1 |
| SQL Fundamentals | JavaScript | 1 |
+------------------+------------------+------------------+
```

<strong>解释：</strong>

- <strong>用户 1：</strong>完成了 6 门课程，平均分为 4.5（满足顶尖学生）

- <strong>用户 2：</strong>完成了 5 门课程，平均分为 4.4（满足顶尖学生）

- <strong>用户 3：</strong>完成了 5 门课程但平均得分为 2.8（不满足资格）

- <strong>用户 4：</strong>只完成了 3 门课程（不满足资格）

- <strong>顶尖学生的课程对：</strong>

- 用户 1：Python Basics → SQL Fundamentals → JavaScript → React Basics → Node.js → Docker

- 用户 2：Python Basics → React Basics → Node.js → Docker → AWS Fundamentals

- 最常见的路径：Node.js → Docker (2 次)，React Basics → Node.js (2 次)

结果按 transition_count 降序排列，然后按 first_course 升序排列，再按 second_course 升序排列。

## 二、思考过程

先抓住题目的对象与目标：**最常见的课程组合**。它被标记为「基础算法」，难度为「困难」。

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
with top as (
  select user_id
    from course_completions
   group by user_id
  having count(*) >= 5 and avg(course_rating) >= 4
),
seq as (
  select c.user_id,
         c.completion_date,
         c.course_id,
         c.course_name,
         lag(c.course_name) over (partition by c.user_id order by c.completion_date, c.course_id) prev_course
    from course_completions c
    join top t using(user_id)
)
select prev_course first_course,
       course_name second_course,
       count(*) transition_count
  from seq
 where prev_course is not null
 group by 1,2
 order by 3 desc, 1 asc, 2 asc
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 2 行 `select user_id`；第 8 行 `select c.user_id,` |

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
    A["读题：最常见的课程组合"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

