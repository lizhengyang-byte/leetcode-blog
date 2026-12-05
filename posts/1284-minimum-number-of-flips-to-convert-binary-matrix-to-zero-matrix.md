---
title: "1284. 转化为全零矩阵的最少反转次数"
problem_id: "1284"
slug: "minimum-number-of-flips-to-convert-binary-matrix-to-zero-matrix"
difficulty: "困难"
category: "哈希表"
tags: ["位运算", "广度优先搜索", "数组", "哈希表", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-number-of-flips-to-convert-binary-matrix-to-zero-matrix/"
generated: "2026-12-05"
---

# 1284. 转化为全零矩阵的最少反转次数

> **难度**：困难　**主题**：位运算 · 广度优先搜索 · 数组 · 哈希表 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-number-of-flips-to-convert-binary-matrix-to-zero-matrix/)

## 一、题意与约束

给你一个 `m x n` 的二进制矩阵 `mat`。每一步，你可以选择一个单元格并将它反转（反转表示 `0` 变 `1` ，`1` 变 `0` ）。如果存在和它相邻的单元格，那么这些相邻的单元格也会被反转。相邻的两个单元格共享同一条边。

请你返回将矩阵 `mat` 转化为全零矩阵的<em>最少反转次数</em>，如果无法转化为全零矩阵，请返回 `-1` 。

<strong>二进制矩阵</strong> 的每一个格子要么是 `0` 要么是 `1` 。

<strong>全零矩阵</strong> 是所有格子都为 `0` 的矩阵。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2019/12/13/matrix.png)

```
输入：mat = [[0,0],[0,1]]
输出：3
解释：一个可能的解是反转 (1, 0)，然后 (0, 1) ，最后是 (1, 1) 。
```

<strong>示例 2：</strong>

```
输入：mat = [[0]]
输出：0
解释：给出的矩阵是全零矩阵，所以你不需要改变它。
```

<strong>示例 3：</strong>

```
输入：mat = [[1,0,0],[1,0,0]]
输出：-1
解释：该矩阵无法转变成全零矩阵
```

<strong>提示：</strong>

- `m == mat.length`

- `n == mat[0].length`

- `1 <= m <= 3`

- `1 <= n <= 3`

- `mat[i][j]` 是 0 或 1 。

## 二、思考过程

先抓住题目的对象与目标：**转化为全零矩阵的最少反转次数**。它被标记为「位运算、广度优先搜索、数组、哈希表」，难度为「困难」。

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
    def minFlips(self, mat):
        m = len(mat); n = len(mat[0])
        start = 0
        for i in range(m):
            for j in range(n):
                if mat[i][j]:
                    start |= 1 << (i * n + j)
        if start == 0:
            return 0
        from collections import deque
        flips = []
        for i in range(m):
            for j in range(n):
                mask = 0
                for di in (-1, 0, 1):
                    for dj in (-1, 0, 1):
                        if (di == 0) != (dj == 0):
                            ni, nj = i + di, j + dj
                            if 0 <= ni < m and 0 <= nj < n:
                                mask |= 1 << (ni * n + nj)
                mask |= 1 << (i * n + j)
                flips.append(mask)
        q = deque([(start, 0)])
        seen = {start}
        while q:
            state, d = q.popleft()
            for f in flips:
                ns = state ^ f
                if ns == 0:
                    return d + 1
                if ns not in seen:
                    seen.add(ns)
                    q.append((ns, d + 1))
        return -1

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 5 行：`for i in range(m):` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；队列控制搜索顺序 |
| 返回 | 第 10 行 `return 0`；第 31 行 `return d + 1` |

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
    A["读题：转化为全零矩阵的最少反转次数"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

