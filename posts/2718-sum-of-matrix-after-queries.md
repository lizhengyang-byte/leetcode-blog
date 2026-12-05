---
title: "2718. 查询后矩阵的和"
problem_id: "2718"
slug: "sum-of-matrix-after-queries"
difficulty: "中等"
category: "哈希表"
tags: ["数组", "哈希表"]
language: "Python 3"
source: "https://leetcode.cn/problems/sum-of-matrix-after-queries/"
generated: "2026-12-05"
---

# 2718. 查询后矩阵的和

> **难度**：中等　**主题**：数组 · 哈希表　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/sum-of-matrix-after-queries/)

## 一、题意与约束

给你一个整数 `n` 和一个下标从 <strong>0</strong> 开始的 <strong>二维数组</strong> `queries` ，其中 `queries[i] = [type<sub>i</sub>, index<sub>i</sub>, val<sub>i</sub>]` 。

一开始，给你一个下标从 <strong>0</strong> 开始的 `n x n` 矩阵，所有元素均为 `0` 。每一个查询，你需要执行以下操作之一：

- 如果 `type<sub>i</sub>== 0` ，将第 `index<sub>i</sub>` 行的元素全部修改为 `val<sub>i</sub>` ，覆盖任何之前的值。

- 如果 `type<sub>i</sub>== 1` ，将第 `index<sub>i</sub>` 列的元素全部修改为 `val<sub>i</sub>` ，覆盖任何之前的值。

请你执行完所有查询以后，返回矩阵中所有整数的和。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/05/11/exm1.png)

```
输入：n = 3, queries = [[0,0,1],[1,2,2],[0,2,3],[1,0,4]]
输出：23
解释：上图展示了每个查询以后矩阵的值。所有操作执行完以后，矩阵元素之和为 23 。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/05/11/exm2.png)

```
输入：n = 3, queries = [[0,0,4],[0,1,2],[1,0,1],[0,2,3],[1,2,1]]
输出：17
解释：上图展示了每一个查询操作之后的矩阵。所有操作执行完以后，矩阵元素之和为 17 。
```

<strong>提示：</strong>

- `1 <= n <= 10⁴`

- `1 <= queries.length <= 5 * 10⁴`

- `queries[i].length == 3`

- `0 <= type<sub>i</sub><= 1`

- `0 <= index<sub>i</sub>< n`

- `0 <= val<sub>i</sub><= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**查询后矩阵的和**。它被标记为「数组、哈希表」，难度为「中等」。

第一层思考：需要频繁回答“这个值出现过吗/出现几次/上次在哪里”。哈希表把查询从线性比较降为期望常数时间，用空间换时间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **哈希表**。形式化建模如下：

把值域 $U$ 映射到桶数组 $B[0..m-1]$：
$$h:U\to\lbrace 0,\ldots,m-1\rbrace.$$
理想均匀假设下，单次查找的期望代价为 $O(1+\alpha)$，其中 $\alpha=n/m$ 为装载因子。若用链地址法，桶内比较次数服从参数很小的分布。

![哈希表结构示意图](../assets/diagrams/hash.svg)

*图：桶与链地址法：键经哈希进入桶，冲突串成链。*

## 四、算法设计

1. 选择键与值
2. 边扫描边插入/查询
3. 命中时更新答案
4. 处理重复键

## 五、代码实现

```python3
class Solution:
    def matrixSumQueries(self, n, queries):
        rows=set(); cols=set(); tot=0
        for t,i,v in reversed(queries):
            if t==0:
                if i in rows: continue
                rows.add(i); tot+=v*(n-len(cols))
            else:
                if i in cols: continue
                cols.add(i); tot+=v*(n-len(rows))
        return tot
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 4 行：`for t,i,v in reversed(queries):` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 11 行 `return tot` |

代码的骨架是“维护 哈希表 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

每个键经同一哈希函数落入唯一桶；插入与查询访问同一桶，故能找回全部同键记录。

## 八、复杂度分析

- **时间**：期望 O(n)，最坏 O(n²)（哈希退化时）
- **空间**：O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 键是否存在与键值为 0 的区分
- 重复元素计数
- 哈希冲突与最坏复杂度

## 十、算法地图

```mermaid
flowchart LR
    A["读题：查询后矩阵的和"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

