---
title: "3529. 统计水平子串和垂直子串重叠格子的数目"
problem_id: "3529"
slug: "count-cells-in-overlapping-horizontal-and-vertical-substrings"
difficulty: "中等"
category: "哈希表"
tags: ["数组", "字符串", "矩阵", "String Matching", "哈希函数", "滚动哈希"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-cells-in-overlapping-horizontal-and-vertical-substrings/"
generated: "2026-12-05"
---

# 3529. 统计水平子串和垂直子串重叠格子的数目

> **难度**：中等　**主题**：数组 · 字符串 · 矩阵 · String Matching · 哈希函数 · 滚动哈希　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-cells-in-overlapping-horizontal-and-vertical-substrings/)

## 一、题意与约束

给你一个由字符组成的 `m x n` 矩阵 `grid` 和一个字符串 `pattern`。

<strong>水平子串</strong> 是从左到右的一段连续字符序列。如果子串到达了某行的末尾，它将换行并从下一行的第一个字符继续。<strong>不会</strong>从最后一行回到第一行。

<strong>垂直子串</strong> 是从上到下的一段连续字符序列。如果子串到达了某列的底部，它将换列并从下一列的第一个字符继续。<strong>不会</strong>从最后一列回到第一列。

请统计矩阵中满足以下条件的单元格数量：

- 该单元格必须属于 <strong>至少</strong> 一个等于 `pattern` 的水平子串，且属于 <strong>至少</strong> 一个等于 `pattern` 的垂直子串。

返回满足条件的单元格数量。

<strong>示例 1：</strong>

![题面示意图](https://pic.leetcode.cn/1745660164-PjoTAy-gridtwosubstringsdrawio.png)

<strong>输入：</strong> grid = [["a","a","c","c"],["b","b","b","c"],["a","a","b","a"],["c","a","a","c"],["a","a","b","a"]], pattern = "abaca"

<strong>输出：</strong> 1

<strong>解释：</strong>

`"abaca"` 作为一个水平子串（蓝色）和一个垂直子串（红色）各出现一次，并在一个单元格（紫色）处相交。

<strong>示例 2：</strong>

![题面示意图](https://pic.leetcode.cn/1745660201-bMoajW-gridexample2fixeddrawio.png)

<strong>输入：</strong> grid = [["c","a","a","a"],["a","a","b","a"],["b","b","a","a"],["a","a","b","a"]], pattern = "aba"

<strong>输出：</strong> 4

<strong>解释：</strong>

上述被标记的单元格都同时属于至少一个 `"aba"` 的水平和垂直子串。

<strong>示例 3：</strong>

<strong>输入：</strong> grid = [["a"]], pattern = "a"

<strong>输出：</strong> 1

<strong>提示：</strong>

- `m == grid.length`

- `n == grid[i].length`

- `1 <= m, n <= 1000`

- `1 <= m * n <= 10⁵`

- `1 <= pattern.length <= m * n`

- `grid` 和 `pattern` 仅由小写英文字母组成。

## 二、思考过程

先抓住题目的对象与目标：**统计水平子串和垂直子串重叠格子的数目**。它被标记为「数组、字符串、矩阵、String Matching」，难度为「中等」。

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
from typing import List

class Solution:
    def countCells(self, grid: List[List[str]], pattern: str) -> int:
        m = len(grid)
        n = len(grid[0])
        N = m * n
        L = len(pattern)
        H = ''.join(grid[i][j] for i in range(m) for j in range(n))
        V = ''.join(grid[i][j] for j in range(n) for i in range(m))

        def cover(s):
            d = [0] * (N + 1)
            if L:
                fail = [0] * L
                k = 0
                for i in range(1, L):
                    while k and pattern[i] != pattern[k]:
                        k = fail[k - 1]
                    if pattern[i] == pattern[k]:
                        k += 1
                    fail[i] = k
                k = 0
                for i, ch in enumerate(s):
                    while k and ch != pattern[k]:
                        k = fail[k - 1]
                    if ch == pattern[k]:
                        k += 1
                    if k == L:
                        p = i - L + 1
                        d[p] += 1
                        d[p + L] -= 1
                        k = fail[k - 1]
            cur = 0
            res = [False] * N
            for i in range(N):
                cur += d[i]
                res[i] = cur > 0
            return res

        hc = cover(H)
        vc = cover(V)
        ans = 0
        for i in range(m):
            for j in range(n):
                if hc[i * n + j] and vc[j * m + i]:
                    ans += 1
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 9 处循环；首个循环在第 9 行：`H = ''.join(grid[i][j] for i in range(m) for j in range(n))` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 39 行 `return res`；第 48 行 `return ans` |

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
    A["读题：统计水平子串和垂直子串重叠格子的数目"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

