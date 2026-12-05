---
title: "1803. 统计异或值在范围内的数对有多少"
problem_id: "1803"
slug: "count-pairs-with-xor-in-a-range"
difficulty: "困难"
category: "树与递归"
tags: ["位运算", "字典树", "数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-pairs-with-xor-in-a-range/"
generated: "2026-12-05"
---

# 1803. 统计异或值在范围内的数对有多少

> **难度**：困难　**主题**：位运算 · 字典树 · 数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-pairs-with-xor-in-a-range/)

## 一、题意与约束

给你一个整数数组 `nums` （下标 <strong>从 0 开始</strong> 计数）以及两个整数：`low` 和 `high` ，请返回 <strong>漂亮数对</strong> 的数目。

<strong>漂亮数对</strong> 是一个形如 `(i, j)` 的数对，其中 `0 <= i < j < nums.length` 且 `low <= (nums[i] XOR nums[j]) <= high` 。

<strong>示例 1：</strong>

```
输入：nums = [1,4,2,7], low = 2, high = 6
输出：6
解释：所有漂亮数对 (i, j) 列出如下：
 - (0, 1): nums[0] XOR nums[1] = 5 
 - (0, 2): nums[0] XOR nums[2] = 3
 - (0, 3): nums[0] XOR nums[3] = 6
 - (1, 2): nums[1] XOR nums[2] = 6
 - (1, 3): nums[1] XOR nums[3] = 3
 - (2, 3): nums[2] XOR nums[3] = 5
```

<strong>示例 2：</strong>

```
输入：nums = [9,8,4,2,1], low = 5, high = 14
输出：8
解释：所有漂亮数对 (i, j) 列出如下：
​​​​​ - (0, 2): nums[0] XOR nums[2] = 13
 - (0, 3): nums[0] XOR nums[3] = 11
 - (0, 4): nums[0] XOR nums[4] = 8
 - (1, 2): nums[1] XOR nums[2] = 12
 - (1, 3): nums[1] XOR nums[3] = 10
 - (1, 4): nums[1] XOR nums[4] = 9
 - (2, 3): nums[2] XOR nums[3] = 6
 - (2, 4): nums[2] XOR nums[4] = 5
```

<strong>提示：</strong>

- `1 <= nums.length <= 2 * 10⁴`

- `1 <= nums[i] <= 2 * 10⁴`

- `1 <= low <= high <= 2 * 10⁴`

## 二、思考过程

先抓住题目的对象与目标：**统计异或值在范围内的数对有多少**。它被标记为「位运算、字典树、数组」，难度为「困难」。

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
    def countPairs(self, nums, low, high):
        maxv = max(max(nums) if nums else 0, high + 1)
        bits = max(1, maxv.bit_length())
        def count_less(limit):
            if limit <= 0:
                return 0
            ch0 = [-1]; ch1 = [-1]; cnt = [0]
            total = 0
            for v in nums:
                node = 0
                for b in range(bits - 1, -1, -1):
                    xb = (v >> b) & 1
                    lb = (limit >> b) & 1
                    same = ch0[node] if xb == 0 else ch1[node]
                    diff = ch1[node] if xb == 0 else ch0[node]
                    if lb:
                        if same != -1:
                            total += cnt[same]
                        nxt = diff
                    else:
                        nxt = same
                    if nxt == -1:
                        break
                    node = nxt
                node = 0
                cnt[0] += 1
                for b in range(bits - 1, -1, -1):
                    bit = (v >> b) & 1
                    arr = ch1 if bit else ch0
                    if arr[node] == -1:
                        arr[node] = len(cnt)
                        ch0.append(-1); ch1.append(-1); cnt.append(0)
                    node = arr[node]
                    cnt[node] += 1
            return total
        return count_less(high + 1) - count_less(low)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 10 行：`for v in nums:` |
| 分支 | 10 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 7 行 `return 0`；第 36 行 `return total` |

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
    A["读题：统计异或值在范围内的数对有多少"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

