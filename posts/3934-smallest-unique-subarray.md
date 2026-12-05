---
title: "3934. 最短唯一子数组"
problem_id: "3934"
slug: "smallest-unique-subarray"
difficulty: "困难"
category: "二分查找"
tags: ["数组", "哈希表", "二分查找", "后缀数组", "哈希函数", "滚动哈希"]
language: "Python 3"
source: "https://leetcode.cn/problems/smallest-unique-subarray/"
generated: "2026-12-05"
---

# 3934. 最短唯一子数组

> **难度**：困难　**主题**：数组 · 哈希表 · 二分查找 · 后缀数组 · 哈希函数 · 滚动哈希　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/smallest-unique-subarray/)

## 一、题意与约束

给你一个整数数组 `nums` 。

找出 `nums` 中与其他任何 <strong>子数组</strong> 均 <strong>不</strong> <strong>相同</strong> 的 <strong>子数组</strong> 的 <strong>最小</strong>长度。

返回一个整数，表示此类 <strong>子数组</strong> 的 <strong>最小可能长度</strong> 。

<strong>子数组</strong> 是数组中的一个连续的非空元素序列。

如果两个 <strong>子数组</strong> 具有相同的长度，并且对应位置的元素也相同，则认为这两个 <strong>子数组</strong> 是相同的。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [3,3,3]

<strong>输出：</strong> 3

<strong>解释：</strong>

- 长度为 1 的子数组：`[3]` → 出现 3 次

- 长度为 2 的子数组：`[3, 3]` → 出现 2 次

- 长度为 3 的子数组：`[3, 3, 3]` → 出现 1 次

子数组 `[3, 3, 3]` 是唯一的，因此最小唯一子数组的长度为 3。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [2,1,2,3,3]

<strong>输出：</strong> 1

<strong>解释：</strong>

长度为 1 的子数组：

- `[2]` → 出现 2 次

- `[1]` → 出现 1 次

- `[3]` → 出现 2 次

子数组 `[1]` 是唯一的，因此最小唯一子数组的长度为 1。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [1,1,2,2,1]

<strong>输出：</strong> 2

<strong>解释：</strong>

长度为 1 的子数组：

- `[1]` → 出现 3 次

- `[2]` → 出现 2 次

长度为 2 的子数组：

- `[1, 1]` → 出现 1 次

- `[1, 2]` → 出现 1 次

- `[2, 2]` → 出现 1 次

- `[2, 1]` → 出现 1 次

至少有一个长度为 2 的子数组是唯一的，因此最小唯一子数组的长度为 2。

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**最短唯一子数组**。它被标记为「数组、哈希表、二分查找、后缀数组」，难度为「困难」。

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
    def smallestUniqueSubarray(self, nums: list[int]) -> int:
        nxt = [{}]
        link = [-1]
        ln = [0]
        occ = [0]
        last = 0
        for ch in nums:
            cur = len(nxt)
            nxt.append({})
            ln.append(ln[last] + 1)
            link.append(0)
            occ.append(1)
            p = last
            while p != -1 and ch not in nxt[p]:
                nxt[p][ch] = cur
                p = link[p]
            if p == -1:
                link[cur] = 0
            else:
                q = nxt[p][ch]
                if ln[p] + 1 == ln[q]:
                    link[cur] = q
                else:
                    clone = len(nxt)
                    nxt.append(dict(nxt[q]))
                    ln.append(ln[p] + 1)
                    link.append(link[q])
                    occ.append(0)
                    while p != -1 and nxt[p].get(ch) == q:
                        nxt[p][ch] = clone
                        p = link[p]
                    link[q] = clone
                    link[cur] = clone
            last = cur
        order = sorted(range(1, len(nxt)), key=lambda v: ln[v], reverse=True)
        for v in order:
            occ[link[v]] += occ[v]
        ans = len(nums)
        for v in range(1, len(nxt)):
            if occ[v] == 1 and ln[link[v]] + 1 < ans:
                ans = ln[link[v]] + 1
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 9 行：`for ch in nums:` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 44 行 `return ans` |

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
    A["读题：最短唯一子数组"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

