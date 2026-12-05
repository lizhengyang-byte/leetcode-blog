---
title: "3068. 最大节点价值之和"
problem_id: "3068"
slug: "find-the-maximum-sum-of-node-values"
difficulty: "困难"
category: "动态规划"
tags: ["贪心", "位运算", "树", "数组", "动态规划", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-the-maximum-sum-of-node-values/"
generated: "2026-12-05"
---

# 3068. 最大节点价值之和

> **难度**：困难　**主题**：贪心 · 位运算 · 树 · 数组 · 动态规划 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-the-maximum-sum-of-node-values/)

## 一、题意与约束

给你一棵 `n` 个节点的 <strong>无向</strong> 树，节点从 `0` 到 `n - 1` 编号。树以长度为 `n - 1` 下标从 <strong>0</strong> 开始的二维整数数组 `edges` 的形式给你，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>]` 表示树中节点 `u<sub>i</sub>` 和 `v<sub>i</sub>` 之间有一条边。同时给你一个 <strong>正</strong> 整数 `k` 和一个长度为 `n` 下标从 <strong>0</strong> 开始的 <strong>非负</strong> 整数数组 `nums` ，其中 `nums[i]` 表示节点 `i` 的 <strong>价值</strong> 。

Alice 想 <strong>最大化</strong> 树中所有节点价值之和。为了实现这一目标，Alice 可以执行以下操作 <strong>任意</strong> 次（<strong>包括</strong><strong>0 次</strong>）：

- 选择连接节点 `u` 和 `v` 的边 `[u, v]` ，并将它们的值更新为：

- `nums[u] = nums[u] XOR k`

- `nums[v] = nums[v] XOR k`

请你返回 Alice 通过执行以上操作 <strong>任意次</strong> 后，可以得到所有节点 <strong>价值之和</strong> 的 <strong>最大值</strong> 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/11/09/screenshot-2023-11-10-012513.png)

```
输入：nums = [1,2,1], k = 3, edges = [[0,1],[0,2]]
输出：6
解释：Alice 可以通过一次操作得到最大价值和 6 ：
- 选择边 [0,2] 。nums[0] 和 nums[2] 都变为：1 XOR 3 = 2 ，数组 nums 变为：[1,2,1] -> [2,2,2] 。
所有节点价值之和为 2 + 2 + 2 = 6 。
6 是可以得到最大的价值之和。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/01/09/screenshot-2024-01-09-220017.png)

```
输入：nums = [2,3], k = 7, edges = [[0,1]]
输出：9
解释：Alice 可以通过一次操作得到最大和 9 ：
- 选择边 [0,1] 。nums[0] 变为：2 XOR 7 = 5 ，nums[1] 变为：3 XOR 7 = 4 ，数组 nums 变为：[2,3] -> [5,4] 。
所有节点价值之和为 5 + 4 = 9 。
9 是可以得到最大的价值之和。
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/11/09/screenshot-2023-11-10-012641.png)

```
输入：nums = [7,7,7,7,7,7], k = 3, edges = [[0,1],[0,2],[0,3],[0,4],[0,5]]
输出：42
解释：Alice 不需要执行任何操作，就可以得到最大价值之和 42 。
```

<strong>提示：</strong>

- `2 <= n == nums.length <= 2 * 10⁴`

- `1 <= k <= 10⁹`

- `0 <= nums[i] <= 10⁹`

- `edges.length == n - 1`

- `edges[i].length == 2`

- `0 <= edges[i][0], edges[i][1] <= n - 1`

- 输入保证 `edges` 构成一棵合法的树。

## 二、思考过程

先抓住题目的对象与目标：**最大节点价值之和**。它被标记为「贪心、位运算、树、数组」，难度为「困难」。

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

class Solution:
    def maximumValueSum(self, nums: List[int], k: int, edges: List[List[int]]) -> int:
        total = 0
        cnt = 0
        best = 10**18
        for v in nums:
            w = v ^ k
            g = w - v
            if g > 0:
                total += w
                cnt += 1
                if g < best:
                    best = g
            else:
                total += v
                if -g < best:
                    best = -g
        if cnt % 2 == 0:
            return total
        return total - best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 7 行：`for v in nums:` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 20 行 `return total`；第 21 行 `return total - best` |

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
    A["读题：最大节点价值之和"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

