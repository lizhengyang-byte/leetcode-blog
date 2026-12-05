---
title: "4109. 统计有效后缀排序的数量 II"
problem_id: "4109"
slug: "count-valid-suffix-sorts-ii"
difficulty: "困难"
category: "滑动窗口"
tags: ["数组", "哈希表", "计数", "String Matching", "滑动窗口", "哈希函数", "滚动哈希"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-valid-suffix-sorts-ii/"
generated: "2026-12-05"
---

# 4109. 统计有效后缀排序的数量 II

> **难度**：困难　**主题**：数组 · 哈希表 · 计数 · String Matching · 滑动窗口 · 哈希函数 · 滚动哈希　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-valid-suffix-sorts-ii/)

## 一、题意与约束

给你两个整数数组 `nums` 和 `target`，长度分别为 `n` 和 `m`，其中 `n <= m`。

对于每个下标 `i`，考虑将原数组的 <strong>后缀</strong> `nums[i..n - 1]` 按<strong>非递增顺序</strong>排序。

返回一个长度为 `m - n + 1` 的整数数组 `ans`，其中 `ans[k]` 表示使排序后的数组等于 `target[k..k + n - 1]` 的下标 `i` 的数量。

数组的 <strong>后缀</strong> 是从任意下标开始并延伸至数组末尾的子数组。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [2,2,3], target = [2,2,3,2,1,3,2,2]

<strong>输出：</strong> [1,1,0,0,0,1]

<strong>解释：</strong>

分别对从下标 0、1 和 2 开始的后缀排序，会依次得到 `[3, 2, 2]`、`[2, 3, 2]` 和 `[2, 2, 3]`。

- `k = 0`：选择 `i = 2` 可以得到 `[2, 2, 3]`。

- `k = 1`：选择 `i = 1` 可以得到 `[2, 3, 2]`。

- `k = 2, 3, 4`：均无法得到对应的子数组。

- `k = 5`：选择 `i = 0` 可以得到 `[3, 2, 2]`。

因此，答案为 `[1,1,0,0,0,1]`。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [5,6,5], target = [5,6,5,5,6,5]

<strong>输出：</strong> [2,1,0,2]

<strong>解释：</strong>

对从下标 0 开始的后缀排序，会得到 `[6, 5, 5]`；对从下标 1 或 2 开始的后缀排序，都会得到 `[5, 6, 5]`。

- `k = 0`：选择 `i = 1` 或 `i = 2` 可以得到 `[5, 6, 5]`。

- `k = 1`：选择 `i = 0` 可以得到 `[6, 5, 5]`。

- `k = 2`：无法得到 `[5, 5, 6]`。

- `k = 3`：选择 `i = 1` 或 `i = 2` 可以得到 `[5, 6, 5]`。

因此，答案为 `[2, 1, 0, 2]`。

<strong>提示：</strong>

- `n == nums.length`

- `m == target.length`

- `1 <= n <= m <= 10⁵`

- `1 <= nums[i], target[i] <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**统计有效后缀排序的数量 II**。它被标记为「数组、哈希表、计数、String Matching」，难度为「困难」。

第一层思考：区间答案只依赖窗口内部状态。左右端点都单调向右，扩张时加入一个元素，收缩时移除一个元素，避免每次重算整个区间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **滑动窗口**。形式化建模如下：

窗口记为半开区间 $[l,r)$，维护不变量 $I(l,r)$。扩张时 $r\leftarrow r+1$，收缩时 $l\leftarrow l+1$。由于两个指针单调不减，总移动次数满足
$$\sum \Delta l+\sum \Delta r\le 2n,$$
因此整体是线性的。

![滑动窗口结构示意图](../assets/diagrams/window.svg)

*图：双指针窗口：左右端点单调右移。*

## 四、算法设计

1. 初始化左右指针与窗口状态
2. 右端扩张
3. 不合法时左端收缩
4. 每个合法窗口更新答案

## 五、代码实现

```python3

class Solution:
    def countSuffix(self, nums: List[int], target: List[int]) -> List[int]:
        n, m = len(nums), len(target)
        out_len = m - n + 1
        # Z-function on nums#target
        comb = nums + [-1] + target
        N = len(comb)
        z = [0] * N
        l = r = 0
        for i in range(1, N):
            if i < r:
                z[i] = min(r - i, z[i - l])
            while i + z[i] < N and comb[z[i]] == comb[i + z[i]]:
                z[i] += 1
            if i + z[i] > r:
                l, r = i, i + z[i]
        lcp = [0] * out_len
        for k in range(out_len):
            v = z[n + 1 + k]
            if v > n:
                v = n
            lcp[k] = v
        # prefix counts of target values vs nums multiset
        base = {}
        for v in nums:
            base[v] = base.get(v, 0) + 1
        cur = {}
        diff = len(base)
        for k in range(n):
            v = target[k]
            c = cur.get(v, 0)
            old = base.get(v, 0)
            if c == old:
                diff += 1
            cur[v] = c + 1
            if c + 1 == old:
                diff -= 1
        # prev ascent positions
        pre = [-1] * max(1, m - 1)
        for p in range(m - 1):
            pre[p] = p if target[p] < target[p + 1] else (pre[p - 1] if p > 0 else -1)
        res = [0] * out_len
        for k in range(out_len):
            if k > 0:
                # slide window
                out_v = target[k - 1]
                c = cur.get(out_v, 0)
                old = base.get(out_v, 0)
                if c == old:
                    diff += 1
                cur[out_v] = c - 1
                if c - 1 == old:
                    diff -= 1
                in_v = target[k + n - 1]
                c2 = cur.get(in_v, 0)
                old2 = base.get(in_v, 0)
                if c2 == old2:
                    diff += 1
                cur[in_v] = c2 + 1
                if c2 + 1 == old2:
                    diff -= 1
            if diff != 0:
                res[k] = 0
                continue
            hi = lcp[k]
            if hi > n - 1:
                hi = n - 1
            a = pre[k + n - 2] if k + n - 2 >= 0 else -1
            lo = 0 if a < k else a - k + 1
            res[k] = hi - lo + 1 if hi >= lo else 0
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 11 行：`for i in range(1, N):` |
| 分支 | 16 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引 |
| 返回 | 第 72 行 `return res` |

代码的骨架是“维护 滑动窗口 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

扩张保持“候选窗口”性质，收缩移除不再可行的左端；两指针单调，故不遗漏任何合法区间。

## 八、复杂度分析

- **时间**：O(n)（左右指针各单调移动一次）
- **空间**：O(1) 或 O(k)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 窗口收缩的停止条件
- 空窗口是否合法
- 重复元素对窗口状态的影响

## 十、算法地图

```mermaid
flowchart LR
    A["读题：统计有效后缀排序的数量 II"] --> B["抽象：滑动窗口"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **滑动窗口** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

