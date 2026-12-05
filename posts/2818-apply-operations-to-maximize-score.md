---
title: "2818. 操作使得分最大"
problem_id: "2818"
slug: "apply-operations-to-maximize-score"
difficulty: "困难"
category: "堆与有序集合"
tags: ["栈", "贪心", "数组", "数学", "数论", "排序", "单调栈"]
language: "Python 3"
source: "https://leetcode.cn/problems/apply-operations-to-maximize-score/"
generated: "2026-12-05"
---

# 2818. 操作使得分最大

> **难度**：困难　**主题**：栈 · 贪心 · 数组 · 数学 · 数论 · 排序 · 单调栈　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/apply-operations-to-maximize-score/)

## 一、题意与约束

给你一个长度为 `n` 的正整数数组 `nums` 和一个整数 `k` 。

一开始，你的分数为 `1` 。你可以进行以下操作至多 `k` 次，目标是使你的分数最大：

- 选择一个之前没有选过的 <strong>非空</strong> 子数组 `nums[l, ..., r]` 。

- 从 `nums[l, ..., r]` 里面选择一个 <strong>质数分数</strong> 最高的元素 `x` 。如果多个元素质数分数相同且最高，选择下标最小的一个。

- 将你的分数乘以 `x` 。

`nums[l, ..., r]` 表示 `nums` 中起始下标为 `l` ，结束下标为 `r` 的子数组，两个端点都包含。

一个整数的 <strong>质数分数</strong> 等于 `x` 不同质因子的数目。比方说， `300` 的质数分数为 `3` ，因为 `300 = 2 * 2 * 3 * 5 * 5` 。

请你返回进行至多 `k` 次操作后，可以得到的 <strong>最大分数</strong> 。

由于答案可能很大，请你将结果对 `10⁹+ 7` 取余后返回。

<strong>示例 1：</strong>

```
输入：nums = [8,3,9,3,8], k = 2
输出：81
解释：进行以下操作可以得到分数 81 ：
- 选择子数组 nums[2, ..., 2] 。nums[2] 是子数组中唯一的元素。所以我们将分数乘以 nums[2] ，分数变为 1 * 9 = 9 。
- 选择子数组 nums[2, ..., 3] 。nums[2] 和 nums[3] 质数分数都为 1 ，但是 nums[2] 下标更小。所以我们将分数乘以 nums[2] ，分数变为 9 * 9 = 81 。
81 是可以得到的最高得分。
```

<strong>示例 2：</strong>

```
输入：nums = [19,12,14,6,10,18], k = 3
输出：4788
解释：进行以下操作可以得到分数 4788 ：
- 选择子数组 nums[0, ..., 0] 。nums[0] 是子数组中唯一的元素。所以我们将分数乘以 nums[0] ，分数变为 1 * 19 = 19 。
- 选择子数组 nums[5, ..., 5] 。nums[5] 是子数组中唯一的元素。所以我们将分数乘以 nums[5] ，分数变为 19 * 18 = 342 。
- 选择子数组 nums[2, ..., 3] 。nums[2] 和 nums[3] 质数分数都为 2，但是 nums[2] 下标更小。所以我们将分数乘以 nums[2] ，分数变为 342 * 14 = 4788 。
4788 是可以得到的最高的分。
```

<strong>提示：</strong>

- `1 <= nums.length == n <= 10⁵`

- `1 <= nums[i] <= 10⁵`

- `1 <= k <= min(n * (n + 1) / 2, 10⁹)`

## 二、思考过程

先抓住题目的对象与目标：**操作使得分最大**。它被标记为「栈、贪心、数组、数学」，难度为「困难」。

第一层思考：每次只需要当前最小/最大候选，而不需要完整排序。堆用局部有序性换取更低的维护成本；有序集合则支持排名与前后驱查询。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **堆与有序集合**。形式化建模如下：

堆维护偏序：父节点不大于（或不小于）子节点。插入与删除堆顶的代价为 $O(\log n)$，取极值为 $O(1)$。若只需前 $k$ 个候选，保留大小为 $k$ 的堆即可把空间压到 $O(k)$。

![堆与有序集合结构示意图](../assets/diagrams/heap.svg)

*图：局部堆序：堆顶始终是当前最优候选。*

## 四、算法设计

1. 选择极值方向
2. 维护容量或堆序
3. 弹出无效候选
4. 取堆顶作为答案

## 五、代码实现

```python3

class Solution:
    def maximumScore(self, nums: List[int], k: int) -> int:
        MOD = 10 ** 9 + 7
        n = len(nums)
        M = max(nums)
        spf = list(range(M + 1))
        i = 2
        while i * i <= M:
            if spf[i] == i:
                for j in range(i * i, M + 1, i):
                    if spf[j] == j:
                        spf[j] = i
            i += 1
        scores = [0] * n
        for idx, v in enumerate(nums):
            x = v
            c = 0
            while x > 1:
                p = spf[x]
                c += 1
                while x % p == 0:
                    x //= p
            scores[idx] = c
        left = [-1] * n
        st = []
        for i2 in range(n):
            while st and scores[st[-1]] < scores[i2]:
                st.pop()
            left[i2] = st[-1] if st else -1
            st.append(i2)
        right = [n] * n
        st = []
        for i2 in range(n - 1, -1, -1):
            while st and scores[st[-1]] <= scores[i2]:
                st.pop()
            right[i2] = st[-1] if st else n
            st.append(i2)
        cnt = [0] * n
        for i2 in range(n):
            cnt[i2] = (i2 - left[i2]) * (right[i2] - i2)
        order = sorted(range(n), key=lambda i2: -nums[i2])
        ans = 1
        remaining = k
        for i2 in order:
            if remaining <= 0:
                break
            c = cnt[i2]
            if c > remaining:
                c = remaining
            if c > 0:
                ans = ans * pow(nums[i2], c, MOD) % MOD
                remaining -= c
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 11 处循环；首个循环在第 9 行：`while i * i <= M:` |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 54 行 `return ans` |

代码的骨架是“维护 堆与有序集合 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

堆序保证堆顶是当前极值；每次弹出后下沉恢复堆序，因此连续取出的序列单调。

## 八、复杂度分析

- **时间**：O(n log n)（堆操作）或 O(n log k)
- **空间**：O(n) 或 O(k)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 堆顶为空
- 相同优先级元素的稳定性
- 容量 k 大于元素数

## 十、算法地图

```mermaid
flowchart LR
    A["读题：操作使得分最大"] --> B["抽象：堆与有序集合"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **堆与有序集合** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

