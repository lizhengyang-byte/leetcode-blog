---
title: "2133. 检查是否每一行每一列都包含全部整数"
problem_id: "2133"
slug: "check-if-every-row-and-column-contains-all-numbers"
difficulty: "简单"
category: "哈希表"
tags: ["数组", "哈希表", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/check-if-every-row-and-column-contains-all-numbers/"
generated: "2026-12-05"
---

# 2133. 检查是否每一行每一列都包含全部整数

> **难度**：简单　**主题**：数组 · 哈希表 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/check-if-every-row-and-column-contains-all-numbers/)

## 一、题意与约束

对一个大小为 `n x n` 的矩阵而言，如果其每一行和每一列都包含从 `1` 到 `n` 的 <strong>全部</strong> 整数（含 `1` 和 `n`），则认为该矩阵是一个 <strong>有效</strong> 矩阵。

给你一个大小为 `n x n` 的整数矩阵 `matrix` ，请你判断矩阵是否为一个有效矩阵：如果是，返回 `true` ；否则，返回 `false` 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/12/21/example1drawio.png)

```
输入：matrix = [[1,2,3],[3,1,2],[2,3,1]]
输出：true
解释：在此例中，n = 3 ，每一行和每一列都包含数字 1、2、3 。
因此，返回 true 。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/12/21/example2drawio.png)

```
输入：matrix = [[1,1,1],[1,2,3],[1,2,3]]
输出：false
解释：在此例中，n = 3 ，但第一行和第一列不包含数字 2 和 3 。
因此，返回 false 。
```

<strong>提示：</strong>

- `n == matrix.length == matrix[i].length`

- `1 <= n <= 100`

- `1 <= matrix[i][j] <= n`

## 二、思考过程

先抓住题目的对象与目标：**检查是否每一行每一列都包含全部整数**。它被标记为「数组、哈希表、矩阵」，难度为「简单」。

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
    def checkValid(self, matrix):
        n=len(matrix); full=set(range(1,n+1))
        for row in matrix:
            if set(row)!=full: return False
        for c in range(n):
            if set(matrix[r][c] for r in range(n))!=full: return False
        return True
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 4 行：`for row in matrix:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 5 行 `if set(row)!=full: return False`；第 7 行 `if set(matrix[r][c] for r in range(n))!=full: return False` |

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
    A["读题：检查是否每一行每一列都包含全部整数"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

