---
title: "3482. 分析组织层级"
problem_id: "3482"
slug: "analyze-organization-hierarchy"
difficulty: "困难"
category: "数据库"
tags: ["数据库"]
language: "Python 3"
source: "https://leetcode.cn/problems/analyze-organization-hierarchy/"
generated: "2026-12-05"
---

# 3482. 分析组织层级

> **难度**：困难　**主题**：数据库　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/analyze-organization-hierarchy/)

## 一、题意与约束

表：`Employees`

```
+----------------+---------+
| Column Name | Type | 
+----------------+---------+
| employee_id | int |
| employee_name | varchar |
| manager_id | int |
| salary | int |
| department | varchar |
+----------------+----------+
employee_id 是这张表的唯一主键。
每一行包含关于一名员工的信息，包括他们的 ID，姓名，他们经理的 ID，薪水和部门。
顶级经理（CEO）的 manager_id 是空的。
```

编写一个解决方案来分析组织层级并回答下列问题：

- <strong>层级：</strong>对于每名员工，确定他们在组织中的层级（CEO 层级为 `1`，CEO 的直接下属员工层级为 `2`，以此类推）。

- <strong>团队大小：</strong>对于每个是经理的员工，计算他们手下的（直接或间接下属）总员工数。

- <strong>薪资预算：</strong>对于每个经理，计算他们控制的总薪资预算（所有手下员工的工资总和，包括间接下属，加上自己的工资）。

返回结果表以 <strong>层级</strong> <strong>升序</strong> 排序，然后以预算 <strong>降序</strong> 排序，最后以 <strong>employee_name 升序</strong>排序。

结果格式如下所示。

<strong>示例：</strong>

<strong>输入：</strong>

Employees 表：

```
+-------------+---------------+------------+--------+-------------+
| employee_id | employee_name | manager_id | salary | department |
+-------------+---------------+------------+--------+-------------+
| 1 | Alice | null | 12000 | Executive |
| 2 | Bob | 1 | 10000 | Sales |
| 3 | Charlie | 1 | 10000 | Engineering |
| 4 | David | 2 | 7500 | Sales |
| 5 | Eva | 2 | 7500 | Sales |
| 6 | Frank | 3 | 9000 | Engineering |
| 7 | Grace | 3 | 8500 | Engineering |
| 8 | Hank | 4 | 6000 | Sales |
| 9 | Ivy | 6 | 7000 | Engineering |
| 10 | Judy | 6 | 7000 | Engineering |
+-------------+---------------+------------+--------+-------------+
```

<strong>输出：</strong>

```
+-------------+---------------+-------+-----------+--------+
| employee_id | employee_name | level | team_size | budget |
+-------------+---------------+-------+-----------+--------+
| 1 | Alice | 1 | 9 | 84500 |
| 3 | Charlie | 2 | 4 | 41500 |
| 2 | Bob | 2 | 3 | 31000 |
| 6 | Frank | 3 | 2 | 23000 |
| 4 | David | 3 | 1 | 13500 |
| 7 | Grace | 3 | 0 | 8500 |
| 5 | Eva | 3 | 0 | 7500 |
| 9 | Ivy | 4 | 0 | 7000 |
| 10 | Judy | 4 | 0 | 7000 |
| 8 | Hank | 4 | 0 | 6000 |
+-------------+---------------+-------+-----------+--------+
```

<strong>解释：</strong>

- <strong>组织结构：</strong>

- Alice（ID：1）是 CEO（层级 1）没有经理。

- Bob（ID：2）和 Charlie（ID：3）是 Alice 的直接下属（层级 2）

- David（ID：4），Eva（ID：5）从属于 Bob，而 Frank（ID：6）和 Grace（ID：7）从属于 Charlie（层级 3）

- Hank（ID：8）从属于 David，而 Ivy（ID：9）和 Judy（ID：10）从属于 Frank（层级 4）

- <strong>层级计算：</strong>

- CEO（Alice）层级为 1

- 每个后续的管理层级都会使层级数加 1

- <strong>团队大小计算：</strong>

- Alice 手下有 9 个员工（除她以外的整个公司）

- Bob 手下有 3 个员工（David，Eva 和 Hank）

- Charlie 手下有 4 个员工（Frank，Grace，Ivy 和 Judy）

- David 手下有 1 个员工（Hank）

- Frank 手下有 2 个员工（Ivy 和 Judy）

- Eva，Grace，Hank，Ivy 和 Judy 没有直接下属（team_size = 0）

- <strong>预算计算：</strong>

- Alice 的预算：她的工资（12000）+ 所有员工的工资（72500）= 84500

- Charlie 的预算：他的工资（10000）+ Frank 的预算（23000）+ Grace 的工资（8500）= 41500

- Bob 的预算：他的工资 (10000) + David 的预算（13500）+ Eva 的工资（7500）= 31000

- Frank 的预算：他的工资 (9000) + Ivy 的工资（7000）+ Judy 的工资（7000）= 23000

- David 的预算：他的工资 (7500) + Hank 的工资（6000）= 13500

- 没有直接下属的员工的预算等于他们自己的工资。

<strong>注意：</strong>

- 结果先以层级升序排序

- 在同一层级内，员工按预算降序排序，然后按姓名升序排序

## 二、思考过程

先抓住题目的对象与目标：**分析组织层级**。它被标记为「数据库」，难度为「困难」。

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

def analyze_organization_hierarchy(employees: pd.DataFrame) -> pd.DataFrame:
    d=employees.copy()
    ch={}
    for _,r in d.iterrows(): ch.setdefault(r['manager_id'],[]).append(r['employee_id'])
    info={r['employee_id']:r for _,r in d.iterrows()}
    lvl={}; size={}; bud={}
    def dfs(u,dep):
        lvl[u]=dep; total=info[u]['salary']; n=0
        for v in ch.get(u,[]):
            dfs(v,dep+1); total+=bud[v]; n+=1+size[v]
        size[u]=n; bud[u]=total
    roots=[r['employee_id'] for _,r in d.iterrows() if pd.isna(r['manager_id'])]
    for rt in roots: dfs(rt,1)
    r=d[['employee_id','employee_name']].copy()
    r['level']=r['employee_id'].map(lvl); r['team_size']=r['employee_id'].map(size); r['budget']=r['employee_id'].map(bud)
    return r.sort_values(['level','budget','employee_name'],ascending=[True,False,True]).reset_index(drop=True)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 6 行：`for _,r in d.iterrows(): ch.setdefault(r['manager_id'],[]).append(r['employee_id'])` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；搜索函数展开状态空间 |
| 返回 | 第 18 行 `return r.sort_values(['level','budget','employee_name'],ascendin` |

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
    A["读题：分析组织层级"] --> B["抽象：数据库"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数据库** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

