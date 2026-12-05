---
title: "3939. 统计有根树中不相邻子集的数目"
problem_id: "3939"
slug: "count-non-adjacent-subsets-in-a-rooted-tree"
difficulty: "困难"
category: "动态规划"
tags: ["树", "深度优先搜索", "数组", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-non-adjacent-subsets-in-a-rooted-tree/"
generated: "2026-12-05"
---

# 3939. 统计有根树中不相邻子集的数目

> **难度**：困难　**主题**：树 · 深度优先搜索 · 数组 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-non-adjacent-subsets-in-a-rooted-tree/)

## 一、题意与约束

给你一棵有 `n` 个节点的有根树，节点编号从 0 到 `n - 1` ，由一个长度为 `n` 的整数数组 `parent` 表示，其中：

- `parent[0] = -1` （节点 0 是根节点）。

- 对于每个 `1 <= i < n` ，`parent[i]` 是节点 `i` 的父节点（`0 <= parent[i] < i`）。

另外给你一个长度为 `n` 的整数数组 `nums` ，其中 `nums[i]` 是节点 `i` 的值，以及一个整数 `k`。

如果节点的一个非空子集满足以下条件，则称为 <strong>有效</strong> 子集：

- 所选节点的值之 <strong>和</strong> 可以被 `k` <strong>整除</strong> 。

- 所选节点中没有 <strong>两</strong> 个节点在树中是 <strong>相邻</strong> 的（即没有节点及其直接父节点同时包含在子集中）。

返回有效子集的数量对 `10⁹+ 7` 取余的结果。

<strong>示例 1：</strong>

<strong>输入：</strong> parent = [-1,0,1], nums = [1,2,3], k = 3

<strong>输出：</strong> 1

<strong>解释：</strong>

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/07/17/image1.png)

</strong>

唯一有效的子集是 `{2}` 。它包含值为 3 的节点 2，可以被 3 整除。

<strong>示例 2：</strong>

<strong>输入：</strong> parent = [-1,0,0,0], nums = [2,1,2,1], k = 3

<strong>输出：</strong> 2

<strong>解释：</strong>

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/07/17/image2.png)

</strong>

有效的子集有：

- `{1, 2}`：节点 1 和 2 都是节点 0 的子节点，且彼此不直接相连。它们的值之和为 `1 + 2 = 3` ，可以被 3 整除。

- `{2, 3}`：节点 2 和 3 也不相邻。它们的值之和为 `2 + 1 = 3` ，可以被 3 整除。

没有其他子集同时满足两个条件。因此，答案是 2 。

<strong>提示：</strong>

- `n == parent.length == nums.length`

- `1 <= n <= 1000`

- `parent[0] == -1`

- 对于所有的 `1 <= i < n`：

- `0 <= parent[i] < i`

- `1 <= nums[i] <= 10⁹`

- `1 <= k <= 100`​​​​​​​`​​​​​​​`

- `parent` 表示一棵有效的有根树。

## 二、思考过程

先抓住题目的对象与目标：**统计有根树中不相邻子集的数目**。它被标记为「树、深度优先搜索、数组、动态规划」，难度为「困难」。

第一层思考：把“求一个最优值/方案数”转成“求一组状态的值”。先确定最后一步从哪里来，再倒推状态转移；用表格保存重叠子问题的答案，避免重复搜索。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **动态规划**。形式化建模如下：

设状态集合为 $S$，$dp[s]$ 表示到达状态 $s$ 的最优值或方案数。转移写作
$$dp[s]=\operatorname*{opt}_{t\in \operatorname{pre}(s)}\lbrace dp[t]\oplus w(t,s)\rbrace,$$
其中 $\operatorname{pre}(s)$ 是前驱集合，$\oplus$ 依题意取加、取最小或计数相加。初始状态满足 $dp[s_0]=base$，最终答案是目标状态的值。

![动态规划结构示意图](../assets/diagrams/dp.svg)

*图：状态依赖图：先算前驱，再算当前状态。*

## 四、算法设计

1. 定义状态与答案的对应关系
2. 写出转移方程和初值
3. 按依赖顺序递推
4. 从目标状态取答案

## 五、代码实现

```python3
from typing import List

MOD = 10**9 + 7

class Solution:
    def countValidSubsets(self, parent: List[int], nums: List[int], k: int) -> int:
        n = len(parent)
        children = [[] for _ in range(n)]
        root = -1
        for i, p in enumerate(parent):
            if p == -1: root = i
            else: children[p].append(i)
        def conv(a, b):
            res = [0] * k
            for ra, ca in enumerate(a):
                if ca:
                    for rb, cb in enumerate(b):
                        if cb:
                            res[(ra + rb) % k] = (res[(ra + rb) % k] + ca * cb) % MOD
            return res
        dp0 = [None] * n; dp1 = [None] * n
        def dfs(u):
            c0 = [0] * k; c0[0] = 1
            c1 = [0] * k; c1[nums[u] % k] = 1
            for v in children[u]:
                dfs(v)
                child = [(dp0[v][r] + dp1[v][r]) % MOD for r in range(k)]
                c0 = conv(c0, child)
                c1 = conv(c1, dp0[v])
            dp0[u] = c0; dp1[u] = c1
        dfs(root)
        return (dp0[root][0] + dp1[root][0] - 1) % MOD

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 5 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 8 行：`children = [[] for _ in range(n)]` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 搜索函数展开状态空间 |
| 返回 | 第 20 行 `return res`；第 32 行 `return (dp0[root][0] + dp1[root][0] - 1) % MOD` |

代码的骨架是“维护 动态规划 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

归纳假设：所有前驱状态的最优值已正确。转移枚举了到达当前状态的最后一步，故不漏解；取最优或计数相加保持最优性/计数完备性。

## 八、复杂度分析

- **时间**：O(状态数 × 单状态转移数)，常见为 O(n)、O(n²) 或 O(n·W)
- **空间**：O(状态数)，可用滚动数组压缩

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 初始化是否覆盖空状态/长度为 1 的状态
- 转移顺序是否保证前驱先算
- 答案取最大值还是计数相加

## 十、算法地图

```mermaid
flowchart LR
    A["读题：统计有根树中不相邻子集的数目"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

