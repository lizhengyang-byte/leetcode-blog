---
title: "3117. 划分数组得到最小的值之和"
problem_id: "3117"
slug: "minimum-sum-of-values-by-dividing-array"
difficulty: "困难"
category: "动态规划"
tags: ["位运算", "线段树", "队列", "数组", "二分查找", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-sum-of-values-by-dividing-array/"
generated: "2026-12-05"
---

# 3117. 划分数组得到最小的值之和

> **难度**：困难　**主题**：位运算 · 线段树 · 队列 · 数组 · 二分查找 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-sum-of-values-by-dividing-array/)

## 一、题意与约束

给你两个数组 `nums` 和 `andValues`，长度分别为 `n` 和 `m`。

数组的 <strong>值</strong>等于该数组的 <strong>最后一个</strong>元素。

你需要将 `nums` 划分为 `m` 个 <strong>不相交的连续</strong>子数组，对于第 `i<sup>th</sup>` 个子数组 `[l<sub>i</sub>, r<sub>i</sub>]`，子数组元素的按位 `AND` 运算结果等于 `andValues[i]`，换句话说，对所有的 `1 <= i <= m`，`nums[l<sub>i</sub>] & nums[l<sub>i</sub>+ 1] & ... & nums[r<sub>i</sub>] == andValues[i]` ，其中 `&` 表示按位 `AND` 运算符。

返回将 `nums` 划分为 `m` 个子数组所能得到的可能的 <strong>最小</strong>子数组 <strong>值</strong> 之和。如果无法完成这样的划分，则返回 `-1` 。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [1,4,3,3,2], andValues = [0,3,3,2]

<strong>输出：</strong> 12

<strong>解释：</strong>

唯一可能的划分方法为：

- `[1,4]` 因为 `1 & 4 == 0`

- `[3]` 因为单元素子数组的按位 `AND` 结果就是该元素本身

- `[3]` 因为单元素子数组的按位 `AND` 结果就是该元素本身

- `[2]` 因为单元素子数组的按位 `AND` 结果就是该元素本身

这些子数组的值之和为 `4 + 3 + 3 + 2 = 12`

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [2,3,5,7,7,7,5], andValues = [0,7,5]

<strong>输出：</strong> 17

<strong>解释：</strong>

划分 `nums` 的三种方式为：

- `[[2,3,5],[7,7,7],[5]]` 其中子数组的值之和为 `5 + 7 + 5 = 17`

- `[[2,3,5,7],[7,7],[5]]` 其中子数组的值之和为 `7 + 7 + 5 = 19`

- `[[2,3,5,7,7],[7],[5]]` 其中子数组的值之和为 `7 + 7 + 5 = 19`

子数组值之和的最小可能值为 `17`

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [1,2,3,4], andValues = [2]

<strong>输出：</strong> -1

<strong>解释：</strong>

整个数组 `nums` 的按位 `AND` 结果为 `0`。由于无法将 `nums` 划分为单个子数组使得元素的按位 `AND` 结果为 `2`，因此返回 `-1`。

<strong>提示：</strong>

- `1 <= n == nums.length <= 10⁴`

- `1 <= m == andValues.length <= min(n, 10)`

- `1 <= nums[i] < 10⁵`

- `0 <= andValues[j] < 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**划分数组得到最小的值之和**。它被标记为「位运算、线段树、队列、数组」，难度为「困难」。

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
    def minimumValueSum(self, nums: List[int], andValues: List[int]) -> int:
        n = len(nums); m = len(andValues)
        INF = 10**18
        # log table
        lg = [0] * (n + 2)
        for i in range(2, n + 2):
            lg[i] = lg[i // 2] + 1
        def build(a):
            K = lg[n + 1] + 1
            st = [a[:]]
            for k in range(1, K):
                prev = st[-1]; step = 1 << (k - 1)
                cur = [min(prev[i], prev[i + step]) if i + step < len(prev) else prev[i] for i in range(len(prev))]
                st.append(cur)
            return st
        def qmin(st, l, r):
            if l > r:
                return INF
            k = lg[r - l + 1]
            return min(st[k][l], st[k][r - (1 << k) + 1])
        dp = [INF] * (n + 1)
        dp[0] = 0
        segs = []  # list of (and_value, l, r) p ranges increasing
        for i in range(1, n + 1):
            v = nums[i-1]
            ns = []
            for (sv, l, r) in segs:
                nv = sv & v
                if ns and ns[-1][0] == nv:
                    ns[-1] = (nv, ns[-1][1], r)
                else:
                    ns.append((nv, l, r))
            if ns and ns[-1][0] == v:
                ns[-1] = (v, ns[-1][1], i)
            else:
                ns.append((v, i, i))
            segs = ns
        for j in range(1, m + 1):
            st = build(dp)
            ndp = [INF] * (n + 1)
            target = andValues[j-1]
            segs = []
            for i in range(1, n + 1):
                v = nums[i-1]
                ns = []
                for (sv, l, r) in segs:
                    nv = sv & v
                    if ns and ns[-1][0] == nv:
                        ns[-1] = (nv, ns[-1][1], r)
                    else:
                        ns.append((nv, l, r))
                if ns and ns[-1][0] == v:
                    ns[-1] = (v, ns[-1][1], i)
                else:
                    ns.append((v, i, i))
                segs = ns
                best = INF
                for (sv, l, r) in segs:
                    if sv == target:
                        q = qmin(st, l - 1, r - 1)
                        if q < best:
                            best = q
                if best < INF:
                    ndp[i] = best + nums[i-1]
            dp = ndp
        return dp[n] if dp[n] < INF else -1

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 9 处循环；首个循环在第 7 行：`for i in range(2, n + 2):` |
| 分支 | 14 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 16 行 `return st`；第 19 行 `return INF` |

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
    A["读题：划分数组得到最小的值之和"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

