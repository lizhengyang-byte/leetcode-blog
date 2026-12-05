---
title: "1179. 重新格式化部门表"
problem_id: "1179"
slug: "reformat-department-table"
difficulty: "简单"
category: "数据库"
tags: ["数据库"]
language: "MySQL"
source: "https://leetcode.cn/problems/reformat-department-table/"
generated: "2026-12-05"
---

# 1179. 重新格式化部门表

> **难度**：简单　**主题**：数据库　**代码**：MySQL　[原题链接](https://leetcode.cn/problems/reformat-department-table/)

## 一、题意与约束

表 `Department`：

```
+---------------+---------+
| Column Name | Type |
+---------------+---------+
| id | int |
| revenue | int |
| month | varchar |
+---------------+---------+
在 SQL 中，(id, month) 是表的联合主键。
这个表格有关于每个部门每月收入的信息。
月份（month）可以取下列值 ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]。
```

重新格式化表格，使得 <strong>每个月</strong>都有一个部门 id 列和一个收入列。

以 <strong>任意顺序</strong> 返回结果表。

结果格式如以下示例所示。

<strong>示例 1：</strong>

```
输入：
Department table:
+------+---------+-------+
| id | revenue | month |
+------+---------+-------+
| 1 | 8000 | Jan |
| 2 | 9000 | Jan |
| 3 | 10000 | Feb |
| 1 | 7000 | Feb |
| 1 | 6000 | Mar |
+------+---------+-------+
输出：
+------+-------------+-------------+-------------+-----+-------------+
| id | Jan_Revenue | Feb_Revenue | Mar_Revenue | ... | Dec_Revenue |
+------+-------------+-------------+-------------+-----+-------------+
| 1 | 8000 | 7000 | 6000 | ... | null |
| 2 | 9000 | null | null | ... | null |
| 3 | null | 10000 | null | ... | null |
+------+-------------+-------------+-------------+-----+-------------+
解释：四月到十二月的收入为空。 
请注意，结果表共有 13 列（1 列用于部门 ID，其余 12 列用于各个月份）。
```

## 二、思考过程

先抓住题目的对象与目标：**重新格式化部门表**。它被标记为「数据库」，难度为「简单」。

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

```mysql
SELECT id, MAX(CASE WHEN month='Jan' THEN revenue END) AS Jan_Revenue, MAX(CASE WHEN month='Feb' THEN revenue END) AS Feb_Revenue, MAX(CASE WHEN month='Mar' THEN revenue END) AS Mar_Revenue, MAX(CASE WHEN month='Apr' THEN revenue END) AS Apr_Revenue, MAX(CASE WHEN month='May' THEN revenue END) AS May_Revenue, MAX(CASE WHEN month='Jun' THEN revenue END) AS Jun_Revenue, MAX(CASE WHEN month='Jul' THEN revenue END) AS Jul_Revenue, MAX(CASE WHEN month='Aug' THEN revenue END) AS Aug_Revenue, MAX(CASE WHEN month='Sep' THEN revenue END) AS Sep_Revenue, MAX(CASE WHEN month='Oct' THEN revenue END) AS Oct_Revenue, MAX(CASE WHEN month='Nov' THEN revenue END) AS Nov_Revenue, MAX(CASE WHEN month='Dec' THEN revenue END) AS Dec_Revenue FROM Department GROUP BY id
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 1 行 `SELECT id, MAX(CASE WHEN month='Jan' THEN revenue END) AS Jan_Re` |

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
    A["读题：重新格式化部门表"] --> B["抽象：数据库"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数据库** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

