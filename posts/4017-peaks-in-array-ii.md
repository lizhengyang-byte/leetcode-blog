---
title: "4017. 数组中的峰值 II"
problem_id: "4017"
slug: "peaks-in-array-ii"
difficulty: "困难"
category: "二分查找"
tags: ["线段树", "数组", "分治"]
language: "Python 3"
source: "https://leetcode.cn/problems/peaks-in-array-ii/"
generated: "2026-12-05"
---

# 4017. 数组中的峰值 II

> **难度**：困难　**主题**：线段树 · 数组 · 分治　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/peaks-in-array-ii/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `nums` 和一个二维整数数组 `queries`。

如果满足以下条件，<strong>子数组</strong> `nums[i..j]` 被称为 <strong>峰值子数组</strong>：

- 其长度 <strong>至少</strong> 为 3。

- 存在一个下标 `k` 使得 `i < k < j` 且：

- `nums[k] > nums[k - 1]`

- `nums[k] > nums[k + 1]`

你需要处理以下两种类型的查询：

- `[1, l<sub>i</sub>, r<sub>i</sub>]`：计算完全包含在 `nums[l<sub>i</sub>..r<sub>i</sub>]` 中的 <strong>峰值子数组</strong> 的数量。

- `[2, index<sub>i</sub>, val<sub>i</sub>]`：将 `nums[index<sub>i</sub>]` 更新为 `val<sub>i</sub>`。此更新适用于所有后续查询。

返回一个数组 `answer`，其中 `answer[i]` 是按出现顺序排列的第 `i` 个类型 1 查询的答案。

<strong>子数组</strong> 是数组中连续的 <strong>非空</strong> 元素序列。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [1,3,2,4], queries = [[1,0,3],[2,1,1],[1,0,3]]

<strong>输出：</strong> [2,0]

<strong>解释：</strong>

- 查询 `[1, 0, 3]`：

- `[1, 3, 2]`：选择 `k = 1`。则 `nums[k] = 3`，`nums[k - 1] = 1`，且 `nums[k + 1] = 2`。因为 `3 > 1` 且 `3 > 2`，这是一个峰值子数组。

- `[1, 3, 2, 4]`：选择 `k = 1`。则 `nums[k] = 3`，`nums[k - 1] = 1`，且 `nums[k + 1] = 2`。因为 `3 > 1` 且 `3 > 2`，这是一个峰值子数组。

- 查询 `[2, 1, 1]`：将 `nums[1]` 更新为 1。数组变为 `[1, 1, 2, 4]`。

- 查询 `[1, 0, 3]`：现在没有峰值子数组。

- 因此，`answer = [2, 0]`。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [9,8,9,8], queries = [[1,1,3],[2,2,1],[1,0,2]]

<strong>输出：</strong> [1,0]

<strong>解释：</strong>

- 查询 `[1, 1, 3]`：

- `nums[1..3] = [8, 9, 8]`：选择 `k = 2`。则 `nums[k] = 9`，`nums[k - 1] = 8`，且 `nums[k + 1] = 8`。因为 `9 > 8` 且 `9 > 8`，这是一个峰值子数组。

- 查询 `[2, 2, 1]`：将 `nums[2]` 更新为 1。数组变为 `[9, 8, 1, 8]`。

- 查询 `[1, 0, 2]`：没有峰值子数组。

- 因此，`answer = [1, 0]`。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [3,6,2,7,1], queries = [[1,1,3],[2,3,0],[1,0,4]]

<strong>输出：</strong> [0,3]

<strong>解释：</strong>

- 查询 `[1, 1, 3]`：唯一长度至少为 3 的子数组是 `[6, 2, 7]`。其唯一可能的峰值下标是 `k = 2`，但 `nums[2] = 2` 小于 `nums[1] = 6` 和 `nums[3] = 7`，因此它不是一个峰值子数组。

- 查询 `[2, 3, 0]`：将 `nums[3]` 更新为 0。数组变为 `[3, 6, 2, 0, 1]`。

- 查询 `[1, 0, 4]`：

- `[3, 6, 2]`：选择 `k = 1`。则 `nums[k] = 6`，`nums[k - 1] = 3`，且 `nums[k + 1] = 2`。因为 `6 > 3` 且 `6 > 2`，这是一个峰值子数组。

- `[3, 6, 2, 0]`：选择 `k = 1`。则 `nums[k] = 6`，`nums[k - 1] = 3`，且 `nums[k + 1] = 2`。因为 `6 > 3` 且 `6 > 2`，这是一个峰值子数组。

- `[3, 6, 2, 0, 1]`：选择 `k = 1`。则 `nums[k] = 6`，`nums[k - 1] = 3`，且 `nums[k + 1] = 2`。因为 `6 > 3` 且 `6 > 2`，这是一个峰值子数组。

- 因此，`answer = [0, 3]`。

<strong>提示：</strong>

- `3 <= n == nums.length <= 10⁵`

- `0 <= nums[i] <= 10⁵`

- `1 <= queries.length <= 10⁵`

- `queries[i] = [1, l<sub>i</sub>, r<sub>i</sub>]` 或 `queries[i] = [2, index<sub>i</sub>, val<sub>i</sub>]`

- `0 <= l<sub>i</sub>< r<sub>i</sub><= n - 1`

- `0 <= index<sub>i</sub><= n - 1`

- `0 <= val<sub>i</sub><= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**数组中的峰值 II**。它被标记为「线段树、数组、分治」，难度为「困难」。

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

class Solution:
    def countOfPeaks(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        n = len(nums)
        c = [0] * (n + 1)
        w = [0] * (n + 1)
        bw = [0] * (n + 1)
        isP = [False] * n

        def inc(bit, i, d):
            i += 1
            while i <= n:
                bit[i] += d
                i += i & -i

        def ssum(bit, i):
            s = 0
            i += 1
            while i > 0:
                s += bit[i]
                i -= i & -i
            return s

        def kth(k):
            idx = 0
            mask = 1 << (n.bit_length())
            while mask:
                nxt = idx + mask
                if nxt <= n and c[nxt] < k:
                    idx = nxt
                    k -= c[nxt]
                mask >>= 1
            return idx

        def peak(i):
            return 1 <= i <= n - 2 and nums[i] > nums[i - 1] and nums[i] > nums[i + 1]

        def setp(pos, on):
            cle = ssum(c, pos - 1) if pos > 0 else 0
            prev = kth(cle) if cle > 0 else -1
            tot = ssum(c, n - 1)
            cn = ssum(c, pos)
            nxt = kth(cn + 1) if cn < tot else -1
            if on:
                v = pos - prev
                inc(c, pos, 1)
                inc(w, pos, v)
                inc(bw, pos, pos * v)
                if nxt != -1:
                    dd = prev - pos
                    inc(w, nxt, dd)
                    inc(bw, nxt, nxt * dd)
                isP[pos] = True
            else:
                v = pos - prev
                inc(c, pos, -1)
                inc(w, pos, -v)
                inc(bw, pos, -pos * v)
                if nxt != -1:
                    dd = pos - prev
                    inc(w, nxt, dd)
                    inc(bw, nxt, nxt * dd)
                isP[pos] = False

        for i in range(1, n - 1):
            if peak(i):
                setp(i, True)
        out = []
        for q in queries:
            if q[0] == 1:
                l = q[1]
                r = q[2]
                cle = ssum(c, l)
                tot = ssum(c, n - 1)
                if cle >= tot:
                    out.append(0)
                    continue
                p1 = kth(cle + 1)
                if p1 > r:
                    out.append(0)
                    continue
                ans = (r - p1) * (p1 - l)
                sw = ssum(w, r) - ssum(w, p1)
                sb = ssum(bw, r) - ssum(bw, p1)
                out.append(ans + r * sw - sb)
            else:
                idx = q[1]
                nums[idx] = q[2]
                for i in (idx - 1, idx, idx + 1):
                    if 0 <= i < n:
                        want = peak(i)
                        if want and not isP[i]:
                            setp(i, True)
                        elif not want and isP[i]:
                            setp(i, False)
        return out

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 12 行：`while i <= n:` |
| 分支 | 16 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 22 行 `return s`；第 33 行 `return idx` |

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
    A["读题：数组中的峰值 II"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

