---
title: "3915. 距离至少为 K 的交替子序列的最大和"
problem_id: "3915"
slug: "maximum-sum-of-alternating-subsequence-with-distance-at-least-k"
difficulty: "困难"
category: "动态规划"
tags: ["线段树", "数组", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-sum-of-alternating-subsequence-with-distance-at-least-k/"
generated: "2026-12-05"
---

# 3915. 距离至少为 K 的交替子序列的最大和

> **难度**：困难　**主题**：线段树 · 数组 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-sum-of-alternating-subsequence-with-distance-at-least-k/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `nums` 和一个整数 `k`。

选择一个下标满足 `0 <= i<sub>1</sub>< i<sub>2</sub>< ... < i<sub>m</sub>< n` 的<strong>子序列</strong>，并满足：

- 对于每个 `1 <= t < m`，都有 `i<sub>t+1</sub>- i<sub>t</sub>>= k`。

- 所选的值构成一个<strong>严格交替</strong>序列。换句话说，满足以下两种形式之一：

- `nums[i<sub>1</sub>] < nums[i<sub>2</sub>] > nums[i<sub>3</sub>] < ...`，或

- `nums[i<sub>1</sub>] > nums[i<sub>2</sub>] < nums[i<sub>3</sub>] > ...`

长度为 1 的 <strong>子序列</strong>也被认为符合 <strong>严格交替</strong>。一个<strong>有效</strong>子序列的得分为其所选元素值的<strong>总和</strong>。

返回一个整数，表示有效子序列可能取得的<strong>最大</strong><strong>得分</strong>。

<strong>子序列</strong>是指通过删除原数组中的某些元素或不删除任何元素，并且不改变剩余元素相对顺序后得到的数组。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [5,4,2], k = 2

<strong>输出：</strong> 7

<strong>解释：</strong>

一种最优选择是下标 `[0, 2]`，对应的值为 `[5, 2]`。

- 距离条件成立，因为 `2 - 0 = 2 >= k`。

- 这些值严格交替，因为 `5 > 2`。

得分为 `5 + 2 = 7`。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [3,5,4,2,4], k = 1

<strong>输出：</strong> 14

<strong>解释：</strong>

一种最优选择是下标 `[0, 1, 3, 4]`，对应的值为 `[3, 5, 2, 4]`。

- 距离条件成立，因为任意两个相邻选中下标之差都至少为 `k = 1`。

- 这些值严格交替，因为 `3 < 5 > 2 < 4`。

得分为 `3 + 5 + 2 + 4 = 14`。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [5], k = 1

<strong>输出：</strong> 5

<strong>解释：</strong>

唯一的有效子序列是 `[5]`。长度为 1 的子序列始终是严格交替的，因此得分为 5。

<strong>提示：</strong>

- `1 <= n == nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁵`

- `1 <= k <= n`

## 二、思考过程

先抓住题目的对象与目标：**距离至少为 K 的交替子序列的最大和**。它被标记为「线段树、数组、动态规划」，难度为「困难」。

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
    def maxAlternatingSum(self, nums: List[int], k: int) -> int:
        n = len(nums)
        V = 10 ** 5 + 2
        treeLo = [0] * (V + 2)   # max over values <= x  (stores V values: valley endings)
        treeHi = [0] * (V + 2)   # suffix max: store reversed index
        lenV = [0] * (V + 2)
        lenP = [0] * (V + 2)
        def upd(tree, ln, idx, val, length):
            i = idx
            while i <= V:
                if val > tree[i]:
                    tree[i] = val; ln[i] = length
                i += i & (-i)
        def qry(tree, ln, idx):
            best = 0; bl = 0
            i = idx
            while i > 0:
                if tree[i] > best:
                    best = tree[i]; bl = ln[i]
                i -= i & (-i)
            return best, bl
        def updHi(idx, val, length):
            i = V - idx + 1
            while i <= V:
                if val > treeHi[i]:
                    treeHi[i] = val; lenP[i] = length
                i += i & (-i)
        def qryHi(idx):
            best = 0; bl = 0
            i = V - idx + 1
            while i > 0:
                if treeHi[i] > best:
                    best = treeHi[i]; bl = lenP[i]
                i -= i & (-i)
            return best, bl
        Pv = [0] * n
        Pl = [0] * n
        Vv = [0] * n
        Vl = [0] * n
        ans = max(nums)
        for i in range(n):
            x = nums[i]
            bestV, blV = qry(treeLo, lenV, x - 1)
            bestP, blP = qryHi(x + 1)
            if bestV > 0:
                Pv[i] = x + bestV; Pl[i] = blV + 1
            else:
                Pv[i] = x; Pl[i] = 1
            if bestP > 0:
                Vv[i] = x + bestP; Vl[i] = blP + 1
            else:
                Vv[i] = x; Vl[i] = 1
            if Pv[i] > ans: ans = Pv[i]
            if Vv[i] > ans: ans = Vv[i]
            j = i - k + 1
            if j >= 0:
                upd(treeLo, lenV, nums[j], Vv[j], Vl[j])
                updHi(nums[j], Pv[j], Pl[j])
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 12 行：`while i <= V:` |
| 分支 | 11 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 23 行 `return best, bl`；第 37 行 `return best, bl` |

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
    A["读题：距离至少为 K 的交替子序列的最大和"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

