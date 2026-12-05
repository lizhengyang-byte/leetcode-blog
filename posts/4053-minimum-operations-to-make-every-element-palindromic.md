---
title: "4053. 使每个元素变为回文数的最少操作次数"
problem_id: "4053"
slug: "minimum-operations-to-make-every-element-palindromic"
difficulty: "中等"
category: "二分查找"
tags: ["数组", "二分查找"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-operations-to-make-every-element-palindromic/"
generated: "2026-12-05"
---

# 4053. 使每个元素变为回文数的最少操作次数

> **难度**：中等　**主题**：数组 · 二分查找　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-operations-to-make-every-element-palindromic/)

## 一、题意与约束

给你一个整数数组 `nums`。

一次<strong>操作</strong>中，你可以选择一个下标 `i`，并将 `nums[i]` 增加 2 或减少 2。

返回将 `nums` 中的每个元素都变为 <strong>正回文整数</strong>所需的 <strong>最少</strong>操作次数。不同元素可以变成不同的回文整数。

如果一个整数正着读和反着读都相同，则称其为<strong>回文整数</strong>。例如，121 是回文整数，而 123 不是。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [10,12,14,16]

<strong>输出：</strong> 9

<strong>解释：</strong>

一种最优操作方案如下：

- 将 `nums[0]` 减少 2 一次，使其从 10 变为 8。

- 将 `nums[1]` 减少 2 两次，使其从 12 变为 8。

- 将 `nums[2]` 减少 2 三次，使其从 14 变为 8。

- 将 `nums[3]` 增加 2 三次，使其从 16 变为 22。

经过 `1 + 2 + 3 + 3 = 9` 次操作后，`nums = [8, 8, 8, 22]`，其中每个元素都是正回文整数。

可以证明，少于 9 次操作无法做到这一点。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [9,10,11,10]

<strong>输出：</strong> 2

<strong>解释：</strong>

分别将 `nums[1]` 和 `nums[3]` 减少 2 一次。

经过 2 次操作后，`nums = [9, 8, 11, 8]`，其中每个元素都是正回文整数。

这两个元素各至少需要一次操作，因此最少操作次数为 2。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [125]

<strong>输出：</strong> 2

<strong>解释：</strong>

将 `nums[0]` 减少 2 两次，使其从 125 变为 121，而 121 是一个正回文整数。

如果只执行一次操作，125 会变为 123 或 127，而它们都不是回文整数。因此，最少操作次数为 2。

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**使每个元素变为回文数的最少操作次数**。它被标记为「数组、二分查找」，难度为「中等」。

第一层思考：答案空间具有单调性：若某个候选可行，则比它更保守的候选也可行（或反之）。于是不必逐项枚举，只需维护一个始终包含答案的区间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **二分查找**。形式化建模如下：

设候选域为有序集合 $A$，谓词 $P:A\to\lbrace 0,1\rbrace$ 单调：$P(x)=1\Rightarrow P(y)=1\ (y\ge x)$。二分维护区间 $[L,R]$，并保持“答案始终在区间内”的不变量：
$$L\le x^{*}<R,\qquad mid=\left\lfloor\frac{L+R}{2}\right\rfloor.$$
每轮排除一半，区间长度满足 $R-L\le 2^{-t}(R_0-L_0)$，故至多 $O(\log n)$ 轮。

![二分查找结构示意图](../assets/diagrams/binary.svg)

*图：区间折半：每轮排除一半候选。*

## 四、算法设计

1. 确定单调谓词
2. 设定闭/半开区间
3. 循环折半并保持不变量
4. 返回边界答案

## 五、代码实现

```python3
import bisect
from typing import List

def _palindromes():
    res = []
    for L in range(1, 11):
        half_len = (L + 1) // 2
        start = 10 ** (half_len - 1)
        end = 10 ** half_len
        for h in range(start, end):
            s = str(h)
            if L % 2 == 0:
                p = s + s[::-1]
            else:
                p = s + s[-2::-1]
            res.append(int(p))
    return res

_P = _palindromes()
_E = [p for p in _P if p % 2 == 0]
_O = [p for p in _P if p % 2 == 1]

class Solution:
    def minOperations(self, nums: List[int]) -> int:
        total = 0
        for x in nums:
            arr = _E if x % 2 == 0 else _O
            i = bisect.bisect_left(arr, x)
            best = None
            for j in (i - 1, i):
                if 0 <= j < len(arr):
                    d = abs(x - arr[j])
                    if best is None or d < best:
                        best = d
            total += best // 2
        return total

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 6 行：`for L in range(1, 11):` |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 17 行 `return res`；第 36 行 `return total` |

代码的骨架是“维护 二分查找 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

不变量：答案始终位于当前区间。折半时被排除的一半不可能含答案，归纳得区间收敛到唯一答案。

## 八、复杂度分析

- **时间**：O(log n) 量级（每次把候选区间折半）
- **空间**：O(1) 或 O(log n)（取决于是否保留辅助数组）

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 区间取闭还是半开
- `mid` 是否可能死循环
- 谓词等号边界

## 十、算法地图

```mermaid
flowchart LR
    A["读题：使每个元素变为回文数的最少操作次数"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

