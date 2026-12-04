---
title: "3187. 数组中的峰值"
problem_id: "3187"
slug: "peaks-in-array"
difficulty: "困难"
category: "树与递归"
tags: ["树状数组", "线段树", "数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/peaks-in-array/"
generated: "2026-12-04"
---

# 3187. 数组中的峰值

> **难度**：困难　**主题**：树状数组 · 线段树 · 数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/peaks-in-array/)

## 一、题意与约束

数组 `arr` 中 <strong>大于</strong> 前面和后面相邻元素的元素被称为 <strong>峰值</strong> 元素。

给你一个整数数组 `nums` 和一个二维整数数组 `queries` 。

你需要处理以下两种类型的操作：

- `queries[i] = [1, l<sub>i</sub>, r<sub>i</sub>]` ，求出子数组 `nums[l<sub>i</sub>..r<sub>i</sub>]` 中 <strong>峰值</strong> 元素的数目。

- `queries[i] = [2, index<sub>i</sub>, val<sub>i</sub>]` ，将 `nums[index<sub>i</sub>]` 变为 `val<sub>i</sub>` 。

请你返回一个数组 `answer` ，它依次包含每一个第一种操作的答案。

<strong>注意：</strong>

- 子数组中 <strong>第一个</strong> 和 <strong>最后一个</strong> 元素都 <strong>不是</strong> 峰值元素。

<strong>示例 1：</strong>

<strong>输入：</strong>nums = [3,1,4,2,5], queries = [[2,3,4],[1,0,4]]

<strong>输出：</strong>[0]

<strong>解释：</strong>

第一个操作：我们将 `nums[3]` 变为 4 ，`nums` 变为 `[3,1,4,4,5]` 。

第二个操作：`[3,1,4,4,5]` 中峰值元素的数目为 0 。

<strong>示例 2：</strong>

<strong>输入：</strong>nums = [4,1,4,2,1,5], queries = [[2,2,4],[1,0,2],[1,0,4]]

<strong>输出：</strong>[0,1]

<strong>解释：</strong>

第一个操作：`nums[2]` 变为 4 ，它已经是 4 了，所以保持不变。

第二个操作：`[4,1,4]` 中峰值元素的数目为 0 。

第三个操作：第二个 4 是 `[4,1,4,2,1]` 中的峰值元素。

<strong>提示：</strong>

- `3 <= nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁵`

- `1 <= queries.length <= 10⁵`

- `queries[i][0] == 1` 或者 `queries[i][0] == 2`

- 对于所有的 `i` ，都有：

- `queries[i][0] == 1` ：`0 <= queries[i][1] <= queries[i][2] <= nums.length - 1`

- `queries[i][0] == 2` ：`0 <= queries[i][1] <= nums.length - 1`, `1 <= queries[i][2] <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**数组中的峰值**。它被标记为「树状数组、线段树、数组」，难度为「困难」。

第一层思考：树的结构天然递归：整棵树的答案由若干子树的答案组合而成。先定义子问题返回什么，再决定先序、后序或层序合并。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **树与递归**。形式化建模如下：

以 $u$ 为根的子树记为 $T(u)$。若子问题的解为 $F(u)$，常见合并式为
$$F(u)=\bigoplus_{v\in child(u)} F(v)\ \oplus\ val(u),$$
其中 $\oplus$ 依题意取和、最值或计数。递归深度等于树高 $h$，最坏 $h=n$。

![树与递归结构示意图](../assets/diagrams/tree.svg)

*图：子树分解：递归返回值合并为父节点答案。*

## 四、算法设计

1. 定义递归函数返回值
2. 处理空节点
3. 递归子树并合并
4. 返回当前子树答案

## 五、代码实现

```python3
class Solution:
    def countOfPeaks(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        n = len(nums)
        bit = [0] * (n + 1)
        def add(i, v):
            i += 1
            while i <= n:
                bit[i] += v
                i += i & -i
        def sm(i):
            r = 0
            i += 1
            while i > 0:
                r += bit[i]
                i -= i & -i
            return r
        def isp(i):
            return 1 <= i < n - 1 and nums[i] > nums[i - 1] and nums[i] > nums[i + 1]
        for i in range(1, n - 1):
            if isp(i):
                add(i, 1)
        ans = []
        for q in queries:
            if q[0] == 1:
                l, r = q[1], q[2]
                if r - l < 2:
                    ans.append(0)
                else:
                    ans.append(sm(r - 1) - sm(l))
            else:
                idx, val = q[1], q[2]
                for i in (idx - 1, idx, idx + 1):
                    if 0 <= i < n:
                        old = 1 if isp(i) else 0
                        if old:
                            add(i, -1)
                nums[idx] = val
                for i in (idx - 1, idx, idx + 1):
                    if 0 <= i < n and isp(i):
                        add(i, 1)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 7 行：`while i <= n:` |
| 分支 | 9 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 16 行 `return r`；第 18 行 `return 1 <= i < n - 1 and nums[i] > nums[i - 1] and nums[i] > nu` |

代码的骨架是“维护 树与递归 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对树高归纳：叶子直接成立；若所有子树答案正确，则父节点按定义合并后正确。

## 八、复杂度分析

- **时间**：O(n)（每个节点访问常数次）或 O(n log n)
- **空间**：O(h) 递归栈，h 为树高

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空节点
- 单节点
- 递归深度与栈溢出

## 十、算法地图

```mermaid
flowchart LR
    A["读题：数组中的峰值"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

