---
title: "3145. 大数组元素的乘积"
problem_id: "3145"
slug: "find-products-of-elements-of-big-array"
difficulty: "困难"
category: "二分查找"
tags: ["位运算", "数组", "二分查找"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-products-of-elements-of-big-array/"
generated: "2026-12-05"
---

# 3145. 大数组元素的乘积

> **难度**：困难　**主题**：位运算 · 数组 · 二分查找　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-products-of-elements-of-big-array/)

## 一、题意与约束

一个非负整数 `x` 的 <strong>强数组</strong> 指的是满足元素为 2 的幂且元素总和为 `x` 的最短有序数组。下表说明了如何确定 <strong>强数组</strong> 的示例。可以证明，`x` 对应的强数组是独一无二的。

| 数字 | 二进制表示 | 强数组 |
| --- | --- | --- |
| 1 | 0000 1 | [1] |
| 8 | 0 1 000 | [8] |
| 10 | 0 1 0 1 0 | [2, 8] |
| 13 | 0 11 0 1 | [1, 4, 8] |
| 23 | 1 0 111 | [1, 2, 4, 16] |

我们将每一个升序的正整数 `i` （即1，2，3等等）的 <strong>强数组</strong> 连接得到数组 `big_nums` ，`big_nums` 开始部分为 `[1,2,1, 2,4,1, 4,2, 4,1, 2, 4,8, ...]` 。

给你一个二维整数数组 `queries` ，其中 `queries[i] = [from<sub>i</sub>, to<sub>i</sub>, mod<sub>i</sub>]` ，你需要计算 `(big_nums[from<sub>i</sub>] * big_nums[from<sub>i</sub>+ 1] * ... * big_nums[to<sub>i</sub>]) % mod<sub>i</sub>` 。

请你返回一个整数数组 `answer` ，其中 `answer[i]` 是第 `i` 个查询的答案。

<strong>示例 1：</strong>

<strong>输入：</strong>queries = [[1,3,7]]

<strong>输出：</strong>[4]

<strong>解释：</strong>

只有一个查询。

`big_nums[1..3] = [2,1,2]` 。它们的乘积为 4。结果为 `4 % 7 = 4`。

<strong>示例 2：</strong>

<strong>输入：</strong>queries = [[2,5,3],[7,7,4]]

<strong>输出：</strong>[2,2]

<strong>解释：</strong>

有两个查询。

第一个查询：`big_nums[2..5] = [1,2,4,1]` 。它们的乘积为 8 。结果为 `8 % 3 = 2`。

第二个查询：`big_nums[7] = 2` 。结果为 `2 % 4 = 2`。

<strong>提示：</strong>

- `1 <= queries.length <= 500`

- `queries[i].length == 3`

- `0 <= queries[i][0] <= queries[i][1] <= 10¹⁵`

- `1 <= queries[i][2] <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**大数组元素的乘积**。它被标记为「位运算、数组、二分查找」，难度为「困难」。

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
    def findProductsOfElements(self, queries: List[List[int]]) -> List[int]:
        def ones(x):
            if x <= 0:
                return 0
            total = 0
            b = 0
            while (1 << b) <= x:
                half = 1 << b
                full = (x + 1) // (half << 1)
                rem = (x + 1) % (half << 1)
                total += full * half + max(0, rem - half)
                b += 1
            return total
        def bitsum(x):
            if x <= 0:
                return 0
            total = 0
            b = 0
            while (1 << b) <= x:
                half = 1 << b
                full = (x + 1) // (half << 1)
                rem = (x + 1) % (half << 1)
                cnt = full * half + max(0, rem - half)
                total += b * cnt
                b += 1
            return total
        def first_n_sum(n):
            if n <= 0:
                return 0
            lo, hi = 0, 1
            while ones(hi) <= n:
                hi <<= 1
            while lo < hi:
                mid = (lo + hi + 1) // 2
                if ones(mid) <= n:
                    lo = mid
                else:
                    hi = mid - 1
            x = lo
            s = bitsum(x)
            rem = n - ones(x)
            y = x + 1
            b = 0
            while rem > 0:
                if (y >> b) & 1:
                    s += b
                    rem -= 1
                b += 1
            return s
        ans = []
        for l, r, mod in queries:
            if mod == 1:
                ans.append(0)
                continue
            e = first_n_sum(r + 1) - first_n_sum(l)
            ans.append(pow(2, e, mod))
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 8 行：`while (1 << b) <= x:` |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 5 行 `return 0`；第 14 行 `return total` |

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
    A["读题：大数组元素的乘积"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

