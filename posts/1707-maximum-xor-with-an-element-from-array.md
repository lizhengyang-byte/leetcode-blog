---
title: "1707. 与数组中元素的最大异或值"
problem_id: "1707"
slug: "maximum-xor-with-an-element-from-array"
difficulty: "困难"
category: "树与递归"
tags: ["位运算", "字典树", "数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-xor-with-an-element-from-array/"
generated: "2026-12-05"
---

# 1707. 与数组中元素的最大异或值

> **难度**：困难　**主题**：位运算 · 字典树 · 数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-xor-with-an-element-from-array/)

## 一、题意与约束

给你一个由非负整数组成的数组 `nums` 。另有一个查询数组 `queries` ，其中 `queries[i] = [x<sub>i</sub>, m<sub>i</sub>]` 。

第 `i` 个查询的答案是 `x<sub>i</sub>` 和任何 `nums` 数组中不超过 `m<sub>i</sub>` 的元素按位异或（`XOR`）得到的最大值。换句话说，答案是 `max(nums[j] XOR x<sub>i</sub>)` ，其中所有 `j` 均满足 `nums[j] <= m<sub>i</sub>` 。如果 `nums` 中的所有元素都大于 `m<sub>i</sub>`，最终答案就是 `-1` 。

返回一个整数数组<em></em>`answer`<em></em>作为查询的答案，其中<em></em>`answer.length == queries.length`<em></em>且<em></em>`answer[i]`<em></em>是第<em></em>`i`<em></em>个查询的答案。

<strong>示例 1：</strong>

```
输入：nums = [0,1,2,3,4], queries = [[3,1],[1,3],[5,6]]
输出：[3,3,7]
解释：
1) 0 和 1 是仅有的两个不超过 1 的整数。0 XOR 3 = 3 而 1 XOR 3 = 2 。二者中的更大值是 3 。
2) 1 XOR 2 = 3.
3) 5 XOR 2 = 7.
```

<strong>示例 2：</strong>

```
输入：nums = [5,2,4,6,6,3], queries = [[12,4],[8,1],[6,3]]
输出：[15,-1,5]
```

<strong>提示：</strong>

- `1 <= nums.length, queries.length <= 10⁵`

- `queries[i].length == 2`

- `0 <= nums[j], x<sub>i</sub>, m<sub>i</sub><= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**与数组中元素的最大异或值**。它被标记为「位运算、字典树、数组」，难度为「困难」。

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
    def maximizeXor(self, nums, queries):
        trie = {}
        for v in nums:
            node = trie
            for b in range(30, -1, -1):
                bit = (v >> b) & 1
                node = node.setdefault(bit, {})
        res = [0] * len(queries)
        order = sorted(range(len(queries)), key=lambda i: queries[i][1])
        nums.sort()
        idx = 0
        active = {}
        def insert(v):
            node = active
            for b in range(30, -1, -1):
                bit = (v >> b) & 1
                node = node.setdefault(bit, {})
        for qi in order:
            x, lim = queries[qi]
            while idx < len(nums) and nums[idx] <= lim:
                insert(nums[idx])
                idx += 1
            if idx == 0:
                res[qi] = -1
                continue
            node = active
            val = 0
            for b in range(30, -1, -1):
                bit = (x >> b) & 1
                want = 1 - bit
                if want in node:
                    val |= 1 << b
                    node = node[want]
                else:
                    node = node[bit]
            res[qi] = val
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 4 行：`for v in nums:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 38 行 `return res` |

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
    A["读题：与数组中元素的最大异或值"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

