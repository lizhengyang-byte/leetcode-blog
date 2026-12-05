---
title: "4119. 有效整数中最少置位数目"
problem_id: "4119"
slug: "minimum-set-bits-in-a-valid-integer"
difficulty: "困难"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-set-bits-in-a-valid-integer/"
generated: "2026-12-05"
---

# 4119. 有效整数中最少置位数目

> **难度**：困难　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-set-bits-in-a-valid-integer/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `nums` 和一个整数 `k`。

令 `x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>n-k+1</sub>` 按从左到右的顺序，依次表示 `nums` 中每个长度为 `k` 的 <strong>子数组</strong> 的 <strong>按位与</strong> 结果。

如果对于每个 `1 <= i <= n - k + 1`，都有 `(y & x<sub>i</sub>) != 0`，则称正整数 `y` 是 <strong>有效的</strong>。

返回所有 <strong>有效</strong> 整数 `y` 中 <strong>置位</strong> 数量的 <strong>最小值</strong>。如果不存在有效的整数，返回 -1。

<strong>置位</strong> 是指一个数的二进制表示中值为 1 的位。

<strong>子数组</strong> 是数组中连续的 <strong>非空</strong> 元素序列。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [6,7,3], k = 2

<strong>输出：</strong> 1

<strong>解释：</strong>

- 长度为 `k = 2` 的两个子数组为 `[6, 7]` 和 `[7, 3]`。

- 它们的按位与结果为 `x<sub>1</sub>= 6 & 7 = 6` 和 `x<sub>2</sub>= 7 & 3 = 3`。

- `y = 2` 是有效的，因为 `2 & 6 = 2` 且 `2 & 3 = 2`，均不为零。

- `y = 2` 有 1 个置位（`"010"`），因此答案为 1。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [3,5,12], k = 1

<strong>输出：</strong> 2

<strong>解释：</strong>

- 由于 `k = 1`，每个子数组只有一个元素，因此 `x<sub>1</sub>= 3`，`x<sub>2</sub>= 5`，`x<sub>3</sub>= 12`。

- `y = 9` 是有效的，因为 `9 & 3 = 1`，`9 & 5 = 1`，且 `9 & 12 = 8`，均不为零。

- `y = 9` 有 2 个置位（`"1001"`），因此答案为 2。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [2,1], k = 2

<strong>输出：</strong> -1

<strong>解释：</strong>

- 长度为 `k = 2` 的唯一子数组为 `[2, 1]`，其按位与结果为 `x<sub>1</sub>= 2 & 1 = 0`。

- 由于 `x<sub>1</sub>= 0`，不存在有效的 `y`。因此，答案为 -1。

<strong>提示：</strong>

- `1 <= n == nums.length <= 10⁵`

- `1 <= k <= n`

- `0 <= nums[i] <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**有效整数中最少置位数目**。它被标记为「基础算法」，难度为「困难」。

第一层思考：先把输入、输出与约束形式化，再寻找可复用的子结构；用不变量约束每一步，最后检查边界与复杂度。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **综合算法**。形式化建模如下：

将问题抽象为状态空间 $(X,\to)$，解是一条从初始状态到目标状态的路径。若状态数为 $N$、平均分支为 $b$，朴素搜索代价约为 $O(b^d)$；利用记忆化或单调性可把已计算状态折叠为 $O(N)$。

![综合算法结构示意图](../assets/diagrams/general.svg)

*图：四步框架：形式化、建模、求解、验证。*

## 四、算法设计

1. 形式化输入输出
2. 选择状态表示
3. 迭代或递归求解
4. 验证边界

## 五、代码实现

```python3

class Solution:
    def minSetBits(self, nums: List[int], k: int) -> int:
        import itertools
        n = len(nums)
        st = [nums]
        j = 1
        while (1 << j) <= n:
            prev = st[-1]
            half = 1 << (j - 1)
            cur = [prev[i] & prev[i + half] for i in range(n - (1 << j) + 1)]
            st.append(cur)
            j += 1
        masks = []
        for i in range(n - k + 1):
            L = k
            idx = i
            v = -1
            p = 0
            while L:
                if L & 1:
                    seg = st[p]
                    v = seg[idx] if v < 0 else v & seg[idx]
                    idx += 1 << p
                L >>= 1
                p += 1
            if v == 0:
                return -1
            masks.append(v)
        mx = 0
        for v in masks:
            mx |= v
        B = mx.bit_length()
        size = 1 << B
        full = size - 1
        pres = bytearray(size)
        for v in masks:
            pres[v] = 1
        for b in range(B):
            step = 1 << b
            for t in range(size):
                if t & step and pres[t ^ step]:
                    pres[t] = 1
        for cnt in range(1, B + 1):
            for comb in itertools.combinations(range(B), cnt):
                s = 0
                for b in comb:
                    s |= 1 << b
                if not pres[full ^ s]:
                    return cnt
        return -1

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 11 处循环；首个循环在第 8 行：`while (1 << j) <= n:` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 28 行 `return -1`；第 50 行 `return cnt` |

代码的骨架是“维护 综合算法 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对状态数或递归深度归纳：初始状态正确；每次转移只依赖已证明正确的状态，终止时得到目标解。

## 八、复杂度分析

- **时间**：O(n²) 或更高（存在嵌套扫描）
- **空间**：O(n) 或 O(n²)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 输入为空
- 答案不存在
- 极端数据规模

## 十、算法地图

```mermaid
flowchart LR
    A["读题：有效整数中最少置位数目"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

