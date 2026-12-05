---
title: "3617. 查找具有螺旋学习模式的学生"
problem_id: "3617"
slug: "find-students-with-study-spiral-pattern"
difficulty: "困难"
category: "综合算法"
tags: []
language: "MySQL"
source: "https://leetcode.cn/problems/find-students-with-study-spiral-pattern/"
generated: "2026-12-05"
---

# 3617. 查找具有螺旋学习模式的学生

> **难度**：困难　**主题**：算法　**代码**：MySQL　[原题链接](https://leetcode.cn/problems/find-students-with-study-spiral-pattern/)

## 一、题意与约束

表：`students`

```
+--------------+---------+
| Column Name | Type |
+--------------+---------+
| student_id | int |
| student_name | varchar |
| major | varchar |
+--------------+---------+
student_id 是这张表的唯一主键。
每一行包含有关学生及其学术专业的信息。
```

表：`study_sessions`

```
+---------------+---------+
| Column Name | Type |
+---------------+---------+
| session_id | int |
| student_id | int |
| subject | varchar |
| session_date | date |
| hours_studied | decimal |
+---------------+---------+
session_id 是这张表的唯一主键。
每一行代表一个学生针对特定学科的学习时段。
```

编写一个解决方案来找出遵循 <strong>螺旋学习模式</strong> 的学生——即那些持续学习多个学科并按循环周期进行学习的学生。

- 螺旋学习模式意味着学生以重复的顺序学习至少 `3` 个 <strong>不同的学科</strong>。

- 模式必须重复 <strong>至少</strong><strong></strong>`2`<strong>个完整周期</strong>（最少 `6` 次学习记录）。

- 两次学习记录必须是间隔不超过 `2` 天的 <strong>连续日期</strong>。

- 计算 <strong>循环长度</strong>（模式中不同的学科数量）。

- 计算模式中所有学习记录的 <strong>总学习时长</strong>。

- 仅包含循环长度 <strong>至少为</strong><strong></strong>`3`<strong>门学科</strong> 的学生。

返回结果表按循环长度 <strong>降序</strong> 排序，然后按总学习时间 <strong>降序</strong> 排序。

结果格式如下所示。

<strong>示例：</strong>

<strong>输入：</strong>

students 表：

```
+------------+--------------+------------------+
| student_id | student_name | major |
+------------+--------------+------------------+
| 1 | Alice Chen | Computer Science |
| 2 | Bob Johnson | Mathematics |
| 3 | Carol Davis | Physics |
| 4 | David Wilson | Chemistry |
| 5 | Emma Brown | Biology |
+------------+--------------+------------------+
```

study_sessions 表：

```
+------------+------------+------------+--------------+---------------+
| session_id | student_id | subject | session_date | hours_studied |
+------------+------------+------------+--------------+---------------+
| 1 | 1 | Math | 2023-10-01 | 2.5 |
| 2 | 1 | Physics | 2023-10-02 | 3.0 |
| 3 | 1 | Chemistry | 2023-10-03 | 2.0 |
| 4 | 1 | Math | 2023-10-04 | 2.5 |
| 5 | 1 | Physics | 2023-10-05 | 3.0 |
| 6 | 1 | Chemistry | 2023-10-06 | 2.0 |
| 7 | 2 | Algebra | 2023-10-01 | 4.0 |
| 8 | 2 | Calculus | 2023-10-02 | 3.5 |
| 9 | 2 | Statistics | 2023-10-03 | 2.5 |
| 10 | 2 | Geometry | 2023-10-04 | 3.0 |
| 11 | 2 | Algebra | 2023-10-05 | 4.0 |
| 12 | 2 | Calculus | 2023-10-06 | 3.5 |
| 13 | 2 | Statistics | 2023-10-07 | 2.5 |
| 14 | 2 | Geometry | 2023-10-08 | 3.0 |
| 15 | 3 | Biology | 2023-10-01 | 2.0 |
| 16 | 3 | Chemistry | 2023-10-02 | 2.5 |
| 17 | 3 | Biology | 2023-10-03 | 2.0 |
| 18 | 3 | Chemistry | 2023-10-04 | 2.5 |
| 19 | 4 | Organic | 2023-10-01 | 3.0 |
| 20 | 4 | Physical | 2023-10-05 | 2.5 |
+------------+------------+------------+--------------+---------------+
```

<strong>输出：</strong>

```
+------------+--------------+------------------+--------------+-------------------+
| student_id | student_name | major | cycle_length | total_study_hours |
+------------+--------------+------------------+--------------+-------------------+
| 2 | Bob Johnson | Mathematics | 4 | 26.0 |
| 1 | Alice Chen | Computer Science | 3 | 15.0 |
+------------+--------------+------------------+--------------+-------------------+
```

<strong>解释：</strong>

- <strong>Alice Chen (student_id = 1):</strong>

- 学习序列：Math → Physics → Chemistry → Math → Physics → Chemistry

- 模式：3 门学科（Math，Physics，Chemistry）重复 2 个完整周期

- 连续日期：十月 1-6，没有超过 2 天的间隔

- 循环长度：3 门学科

- 总时间：2.5 + 3.0 + 2.0 + 2.5 + 3.0 + 2.0 = 15.0 小时

- <strong>Bob Johnson (student_id = 2):</strong>

- 学习序列：Algebra → Calculus → Statistics → Geometry → Algebra → Calculus → Statistics → Geometry

- 模式：4 门学科（Algebra，Calculus，Statistics，Geometry）重复 2 个完整周期

- 连续日期：十月 1-8，没有超过 2 天的间隔

- 循环长度：4 门学科

- 总时间：4.0 + 3.5 + 2.5 + 3.0 + 4.0 + 3.5 + 2.5 + 3.0 = 26.0 小时

- <strong>未包含学生：</strong>

- Carol Davis (student_id = 3)：仅 2 门学科（生物，化学）- 未满足至少 3 门学科的要求

- David Wilson (student_id = 4)：仅 2 次学习课程，间隔 4 天 - 不符合连续日期要求

- Emma Brown (student_id = 5)：没有记录学习课程

结果表以 cycle_length 降序排序，然后以 total_study_hours 降序排序。

## 二、思考过程

先抓住题目的对象与目标：**查找具有螺旋学习模式的学生**。它被标记为「基础算法」，难度为「困难」。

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
with a as (
select a.*,
       b.subject,
       b.session_date,
       b.hours_studied,
       lag(session_date,1,session_date) over(partition by student_id order by session_date) last_session_date,
       row_number() over(partition by student_id order by session_date) rn,
       c.t,
       count(1) over(partition by student_id) total
  from students a
 inner join study_sessions b
 using(student_id)
 inner join (
     select student_id, count(distinct subject) t
       from study_sessions
      group by 1
 ) c
 using(student_id)
)
select student_id,
       student_name,
       major,
       max(t) cycle_length,
       sum(hours_studied) total_study_hours
  from a
 group by 1,2,3
having max(t) > 2
   and max(total) >= max(t) * 2
   and count(distinct subject,(rn-1)%t) = max(t)
   and sum(if(DATE_SUB(session_date, INTERVAL 2 DAY) <= last_session_date,1,0)) = max(total)
 order by 4 desc, 5 desc
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 2 行 `select a.*,`；第 14 行 `select student_id, count(distinct subject) t` |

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
    A["读题：查找具有螺旋学习模式的学生"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。


## 十二、深读：从会写到写对

这道题适合作为 **综合算法** 的迁移训练。深读要回到“问题归约”：把新题化成已知的图、序列、计数或搜索模型。归约的代价必须算进复杂度；若归约后规模变大，原算法可能不再是多项式。先证明归约等价，再谈优化。

把当前解法拆成三层：

1. **表示层**：输入被压缩成什么状态？状态必须足够小，且能区分不同答案。
2. **转移层**：每一步只改变常数个状态；若一次改变太多，说明状态定义还不够抽象。
3. **证明层**：用「初始成立 → 转移保持 → 终止给出答案」三段式检查，而不是只靠样例。

进一步追问：如果数据规模扩大十倍，当前最昂贵的操作是什么？能否用预处理、单调性、空间换时间或在线维护把它压掉？把答案写进代码注释，下一篇同类题就能直接复用这套骨架。
