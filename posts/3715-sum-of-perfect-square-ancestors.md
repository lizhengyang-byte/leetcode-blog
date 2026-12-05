---
title: "3715. 完全平方数的祖先个数总和"
problem_id: "3715"
slug: "sum-of-perfect-square-ancestors"
difficulty: "困难"
category: "哈希表"
tags: ["树", "深度优先搜索", "数组", "哈希表", "数学", "计数", "数论"]
language: "Python 3"
source: "https://leetcode.cn/problems/sum-of-perfect-square-ancestors/"
generated: "2026-12-05"
---

# 3715. 完全平方数的祖先个数总和

> **难度**：困难　**主题**：树 · 深度优先搜索 · 数组 · 哈希表 · 数学 · 计数 · 数论　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/sum-of-perfect-square-ancestors/)

## 一、题意与约束

给你一个整数 `n`，以及一棵以节点 0 为根、包含 `n` 个节点（编号从 0 到 `n - 1`）的无向树。该树由一个长度为 `n - 1` 的二维数组 `edges` 表示，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>]` 表示在节点 `u<sub>i</sub>` 与节点 `v<sub>i</sub>` 之间有一条无向边。

同时给你一个整数数组 `nums`，其中 `nums[i]` 是分配给节点 `i` 的正整数。

定义值 `t<sub>i</sub>` 为：节点 `i` 的 <strong>祖先</strong>节点中，满足乘积 `nums[i] * nums[ancestor]` 为 <strong>完全平方数</strong>的祖先个数。

请返回所有节点 `i`（范围为 `[1, n - 1]`）的 `t<sub>i</sub>` 之和。

<strong>说明</strong>：

- 在有根树中，节点 `i` 的<strong>祖先</strong>是指从节点 `i` 到根节点 0 的路径上、<strong>不包括</strong> `i` 本身的所有节点。

- <strong>完全平方数</strong>是可以表示为某个整数与其自身乘积的数，例如 `1、4、9、16`。

<strong>示例 1：</strong>

<strong>输入：</strong> n = 3, edges = [[0,1],[1,2]], nums = [2,8,2]

<strong>输出：</strong> 3

<strong>解释：</strong>

| i | 祖先 | nums[i] * nums[ancestor] | 平方数检查 | t i |
| --- | --- | --- | --- | --- |
| 1 | [0] | nums[1] * nums[0] = 8 * 2 = 16 | 16 是完全平方数 | 1 |
| 2 | [1, 0] | nums[2] * nums[1] = 2 * 8 = 16 nums[2] * nums[0] = 2 * 2 = 4 | 4 和 16 都是完全平方数 | 2 |

因此，所有非根节点的有效祖先配对总数为 `1 + 2 = 3`。

<strong>示例 2：</strong>

<strong>输入：</strong> n = 3, edges = [[0,1],[0,2]], nums = [1,2,4]

<strong>输出：</strong> 1

<strong>解释：</strong>

| i | 祖先 | nums[i] * nums[ancestor] | 平方数检查 | t i |
| --- | --- | --- | --- | --- |
| 1 | [0] | nums[1] * nums[0] = 2 * 1 = 2 | 2 不是 完全平方数 | 0 |
| 2 | [0] | nums[2] * nums[0] = 4 * 1 = 4 | 4 是完全平方数 | 1 |

因此，所有非根节点的有效祖先配对总数为 1。

<strong>示例 3：</strong>

<strong>输入：</strong> n = 4, edges = [[0,1],[0,2],[1,3]], nums = [1,2,9,4]

<strong>输出：</strong> 2

<strong>解释：</strong>

| i | 祖先 | nums[i] * nums[ancestor] | 平方数检查 | t i |
| --- | --- | --- | --- | --- |
| 1 | [0] | nums[1] * nums[0] = 2 * 1 = 2 | 2 不是 完全平方数 | 0 |
| 2 | [0] | nums[2] * nums[0] = 9 * 1 = 9 | 9 是完全平方数 | 1 |
| 3 | [1, 0] | nums[3] * nums[1] = 4 * 2 = 8 nums[3] * nums[0] = 4 * 1 = 4 | 只有 4 是完全平方数 | 1 |

因此，所有非根节点的有效祖先配对总数为 `0 + 1 + 1 = 2`。

<strong>提示：</strong>

- `1 <= n <= 10⁵`

- `edges.length == n - 1`

- `edges[i] = [u<sub>i</sub>, v<sub>i</sub>]`

- `0 <= u<sub>i</sub>, v<sub>i</sub><= n - 1`

- `nums.length == n`

- `1 <= nums[i] <= 10⁵`

- 输入保证 `edges` 表示一棵有效的树。

## 二、思考过程

先抓住题目的对象与目标：**完全平方数的祖先个数总和**。它被标记为「树、深度优先搜索、数组、哈希表」，难度为「困难」。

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
from collections import defaultdict

def _kernel(x: int) -> int:
    res = 1
    d = 2
    while d * d <= x:
        odd = 0
        while x % d == 0:
            x //= d
            odd ^= 1
        if odd:
            res *= d
        d += 1 if d == 2 else 2
    if x > 1:
        res *= x
    return res

class Solution:
    def sumOfAncestors(self, n: int, edges: List[List[int]], nums: List[int]) -> int:
        g = [[] for _ in range(n)]
        for u, v in edges:
            g[u].append(v)
            g[v].append(u)
        kern = [_kernel(x) for x in nums]
        cnt = defaultdict(int)
        ans = 0
        stack = [(0, -1, 0)]
        while stack:
            u, p, state = stack.pop()
            if state == 0:
                ans += cnt[kern[u]]
                cnt[kern[u]] += 1
                stack.append((u, p, 1))
                for v in g[u]:
                    if v != p:
                        stack.append((v, u, 0))
            else:
                cnt[kern[u]] -= 1
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 7 行：`while d * d <= x:` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；栈保存待处理状态 |
| 返回 | 第 17 行 `return res`；第 40 行 `return ans` |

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
    A["读题：完全平方数的祖先个数总和"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

