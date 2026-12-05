---
title: "3501. 操作后最大活跃区段数 II"
problem_id: "3501"
slug: "maximize-active-section-with-trade-ii"
difficulty: "困难"
category: "二分查找"
tags: ["线段树", "数组", "字符串", "二分查找"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximize-active-section-with-trade-ii/"
generated: "2026-12-05"
---

# 3501. 操作后最大活跃区段数 II

> **难度**：困难　**主题**：线段树 · 数组 · 字符串 · 二分查找　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximize-active-section-with-trade-ii/)

## 一、题意与约束

给你一个长度为 `n` 的二进制字符串 `s` ，其中：

- `'1'` 表示一个 <strong>活跃</strong> 区段。

- `'0'` 表示一个 <strong>非活跃</strong> 区段。

你最多可以进行一次 <strong>操作</strong> 来最大化 `s` 中活跃区段的数量。在一次操作中，你可以：

- 将一个被 `'0'` 包围的连续 `'1'` 区块转换为全 `'0'`。

- 然后，将一个被 `'1'` 包围的连续 `'0'` 区块转换为全 `'1'`。

此外，你还有一个 <strong>二维数组</strong> `queries`，其中 `queries[i] = [l<sub>i</sub>, r<sub>i</sub>]` 表示子字符串 `s[l<sub>i</sub>...r<sub>i</sub>]`。

对于每个查询，确定在对子字符串 `s[l<sub>i</sub>...r<sub>i</sub>]` 进行最优操作后，字符串 `s` 中 <strong>可能的最大</strong> 活跃区段数。

返回一个数组 `answer`，其中 `answer[i]` 是 `queries[i]` 的结果。

<strong>注意</strong>

- 对于每个查询，仅对 `s[l<sub>i</sub>...r<sub>i</sub>]` 处理时，将其看作是在两端都加上一个 `'1'` 后的字符串，形成 `t = '1' + s[l<sub>i</sub>...r<sub>i</sub>] + '1'`。这些额外的 `'1'` 不会对最终的活跃区段数有贡献。

- 各个查询相互独立。

<strong>示例 1：</strong>

<strong>输入：</strong> s = "01", queries = [[0,1]]

<strong>输出：</strong> [1]

<strong>解释：</strong>

因为没有被 `'0'` 包围的 `'1'` 区块，所以没有有效的操作可以进行。最大活跃区段数是 1。

<strong>示例 2：</strong>

<strong>输入：</strong> s = "0100", queries = [[0,3],[0,2],[1,3],[2,3]]

<strong>输出：</strong> [4,3,1,1]

<strong>解释：</strong>

- 

查询 `[0, 3]` → 子字符串 `"0100"` → 变为 `"101001"`

	选择 `"0100"`，`"0100"` → `"0000"` → `"1111"`。

	最终字符串（去掉添加的 `'1'`）为 `"1111"`。最大活跃区段数为 4。

- 

查询 `[0, 2]` → 子字符串 `"010"` → 变为 `"10101"`

	选择 `"010"`，`"010"` → `"000"` → `"111"`。

	最终字符串（去掉添加的 `'1'`）为 `"1110"`。最大活跃区段数为 3。

- 

查询 `[1, 3]` → 子字符串 `"100"` → 变为 `"11001"`

	因为没有被 `'0'` 包围的 `'1'` 区块，所以没有有效的操作可以进行。最大活跃区段数为 1。

- 

查询 `[2, 3]` → 子字符串 `"00"` → 变为 `"1001"`

	因为没有被 `'0'` 包围的 `'1'` 区块，所以没有有效的操作可以进行。最大活跃区段数为 1。

<strong>示例 3：</strong>

<strong>输入：</strong> s = "1000100", queries = [[1,5],[0,6],[0,4]]

<strong>输出：</strong> [6,7,2]

<strong>解释：</strong>

- 

查询 `[1, 5]` → 子字符串 `"00010"` → 变为 `"1000101"`

	选择 `"00010"`，`"00010"` → `"00000"` → `"11111"`。

	最终字符串（去掉添加的 `'1'`）为 `"1111110"`。最大活跃区段数为 6。

- 

查询 `[0, 6]` → 子字符串 `"1000100"` → 变为 `"110001001"`

	选择 `"000100"`，`"000100"` → `"000000"` → `"111111"`。

	最终字符串（去掉添加的 `'1'`）为 `"1111111"`。最大活跃区段数为 7。

- 

查询 `[0, 4]` → 子字符串 `"10001"` → 变为 `"1100011"`

	因为没有被 `'0'` 包围的 `'1'` 区块，所以没有有效的操作可以进行。最大活跃区段数为 2。

<strong>示例 4：</strong>

<strong>输入：</strong> s = "01010", queries = [[0,3],[1,4],[1,3]]

<strong>输出：</strong> [4,4,2]

<strong>解释：</strong>

- 

查询 `[0, 3]` → 子字符串 `"0101"` → 变为 `"101011"`

	选择 `"010"`，`"010"` → `"000"` → `"111"`。

	最终字符串（去掉添加的 `'1'`）为 `"11110"`。最大活跃区段数为 4。

- 

查询 `[1, 4]` → 子字符串 `"1010"` → 变为 `"110101"`

	选择 `"010"`，`"010"` → `"000"` → `"111"`。

	最终字符串（去掉添加的 `'1'`）为 `"01111"`。最大活跃区段数为 4。

- 

查询 `[1, 3]` → 子字符串 `"101"` → 变为 `"11011"`

	因为没有被 `'0'` 包围的 `'1'` 区块，所以没有有效的操作可以进行。最大活跃区段数为 2。

<strong>提示：</strong>

- `1 <= n == s.length <= 10⁵`

- `1 <= queries.length <= 10⁵`

- `s[i]` 只有 `'0'` 或 `'1'`。

- `queries[i] = [l<sub>i</sub>, r<sub>i</sub>]`

- `0 <= l<sub>i</sub><= r<sub>i</sub>< n`

## 二、思考过程

先抓住题目的对象与目标：**操作后最大活跃区段数 II**。它被标记为「线段树、数组、字符串、二分查找」，难度为「困难」。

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
from typing import List

class Solution:
    def maxActiveSectionsAfterTrade(self, s: str, queries: List[List[int]]) -> List[int]:
        n = len(s)
        total = s.count('1')
        zeros = []
        belong = [-1] * n
        cur = -1
        for i, ch in enumerate(s):
            if ch == '0':
                if i == 0 or s[i - 1] == '1':
                    zeros.append([i, 1])
                    cur += 1
                else:
                    zeros[cur][1] += 1
            belong[i] = cur

        m = len(zeros)
        arr = [zeros[j][1] + zeros[j + 1][1] for j in range(m - 1)]
        st = [arr]
        k = 1
        while (1 << k) <= len(arr):
            prev = st[-1]
            half = 1 << (k - 1)
            ln = len(arr) - (1 << k) + 1
            st.append([max(prev[i], prev[i + half]) for i in range(ln)])
            k += 1

        def rmq(l, r):
            if l > r or not arr:
                return 0
            kk = (r - l + 1).bit_length() - 1
            return max(st[kk][l], st[kk][r - (1 << kk) + 1])

        out = []
        for L, R in queries:
            iL = belong[L]
            iR = belong[R]
            gain = 0
            cntL = -1 if s[L] == '1' else zeros[iL][1] - (L - zeros[iL][0])
            cntR = -1 if s[R] == '1' else R - zeros[iR][0] + 1

            # a 1-block with both its 0-neighbours fully inside
            left = iL + 1
            right = iR - (1 if s[R] == '0' else 0) - 1
            if left <= right:
                gain = max(gain, rmq(left, right))

            # both boundary 0-blocks clipped, only one 1-block between them
            if s[L] == '0' and s[R] == '0' and iL + 1 == iR:
                gain = max(gain, cntL + cntR)

            # left boundary 0-block clipped
            if s[L] == '0' and iL + 1 <= iR - (1 if s[R] == '0' else 0):
                gain = max(gain, cntL + zeros[iL + 1][1])

            # right boundary 0-block clipped
            if s[R] == '0' and iR - 1 >= iL + 1:
                gain = max(gain, cntR + zeros[iR - 1][1])

            out.append(total + gain)
        return out

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 10 行：`for i, ch in enumerate(s):` |
| 分支 | 11 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 32 行 `return 0`；第 34 行 `return max(st[kk][l], st[kk][r - (1 << kk) + 1])` |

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
    A["读题：操作后最大活跃区段数 II"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

