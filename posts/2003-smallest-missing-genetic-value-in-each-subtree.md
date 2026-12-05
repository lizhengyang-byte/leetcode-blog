---
title: "2003. 每棵子树内缺失的最小基因值"
problem_id: "2003"
slug: "smallest-missing-genetic-value-in-each-subtree"
difficulty: "困难"
category: "动态规划"
tags: ["树", "深度优先搜索", "并查集", "数组", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/smallest-missing-genetic-value-in-each-subtree/"
generated: "2026-12-05"
---

# 2003. 每棵子树内缺失的最小基因值

> **难度**：困难　**主题**：树 · 深度优先搜索 · 并查集 · 数组 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/smallest-missing-genetic-value-in-each-subtree/)

## 一、题意与约束

有一棵根节点为 `0` 的 <strong>家族树</strong> ，总共包含 `n` 个节点，节点编号为 `0` 到 `n - 1` 。给你一个下标从 <strong>0</strong> 开始的整数数组 `parents` ，其中 `parents[i]` 是节点 `i` 的父节点。由于节点 `0` 是 <strong>根</strong> ，所以 `parents[0] == -1` 。

总共有 `10⁵` 个基因值，每个基因值都用 <strong>闭区间</strong> `[1, 10⁵]` 中的一个整数表示。给你一个下标从 <strong>0</strong> 开始的整数数组 `nums` ，其中 `nums[i]` 是节点 `i` 的基因值，且基因值 <strong>互不相同</strong> 。

请你返回一个数组<em></em>`ans` ，长度为 `n` ，其中 `ans[i]` 是以节点 `i` 为根的子树内 <strong>缺失</strong> 的 <strong>最小</strong> 基因值。

节点 `x` 为根的 <strong>子树</strong>包含节点 `x` 和它所有的 <strong>后代</strong> 节点。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/08/23/case-1.png)

```
输入：parents = [-1,0,0,2], nums = [1,2,3,4]
输出：[5,1,1,1]
解释：每个子树答案计算结果如下：
- 0：子树包含节点 [0,1,2,3] ，基因值分别为 [1,2,3,4] 。5 是缺失的最小基因值。
- 1：子树只包含节点 1 ，基因值为 2 。1 是缺失的最小基因值。
- 2：子树包含节点 [2,3] ，基因值分别为 [3,4] 。1 是缺失的最小基因值。
- 3：子树只包含节点 3 ，基因值为 4 。1是缺失的最小基因值。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/08/23/case-2.png)

```
输入：parents = [-1,0,1,0,3,3], nums = [5,4,6,2,1,3]
输出：[7,1,1,4,2,1]
解释：每个子树答案计算结果如下：
- 0：子树内包含节点 [0,1,2,3,4,5] ，基因值分别为 [5,4,6,2,1,3] 。7 是缺失的最小基因值。
- 1：子树内包含节点 [1,2] ，基因值分别为 [4,6] 。 1 是缺失的最小基因值。
- 2：子树内只包含节点 2 ，基因值为 6 。1 是缺失的最小基因值。
- 3：子树内包含节点 [3,4,5] ，基因值分别为 [2,1,3] 。4 是缺失的最小基因值。
- 4：子树内只包含节点 4 ，基因值为 1 。2 是缺失的最小基因值。
- 5：子树内只包含节点 5 ，基因值为 3 。1 是缺失的最小基因值。
```

<strong>示例 3：</strong>

```
输入：parents = [-1,2,3,0,2,4,1], nums = [2,3,4,5,6,7,8]
输出：[1,1,1,1,1,1,1]
解释：所有子树都缺失基因值 1 。
```

<strong>提示：</strong>

- `n == parents.length == nums.length`

- `2 <= n <= 10⁵`

- 对于 `i != 0` ，满足 `0 <= parents[i] <= n - 1`

- `parents[0] == -1`

- `parents` 表示一棵合法的树。

- `1 <= nums[i] <= 10⁵`

- `nums[i]` 互不相同。

## 二、思考过程

先抓住题目的对象与目标：**每棵子树内缺失的最小基因值**。它被标记为「树、深度优先搜索、并查集、数组」，难度为「困难」。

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

class Solution:
    def smallestMissingValueSubtree(self, parents: List[int], nums: List[int]) -> List[int]:
        n = len(nums)
        children = [[] for _ in range(n)]
        for i in range(1, n):
            children[parents[i]].append(i)

        ans = [1] * n
        if 1 not in nums:
            return ans

        one = nums.index(1)
        seen = set()
        visited = set()
        mex = 1

        def collect(u):
            stack = [u]
            while stack:
                x = stack.pop()
                if x in visited:
                    continue
                visited.add(x)
                seen.add(nums[x])
                stack.extend(children[x])

        cur = one
        path = []
        while cur != -1:
            path.append(cur)
            cur = parents[cur]

        for node in path:
            collect(node)
            while mex in seen:
                mex += 1
            ans[node] = mex
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 7 行：`children = [[] for _ in range(n)]` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引；栈保存待处理状态 |
| 返回 | 第 13 行 `return ans`；第 41 行 `return ans` |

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
    A["读题：每棵子树内缺失的最小基因值"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

