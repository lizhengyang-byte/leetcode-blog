---
title: "3776. 使循环数组余额非负的最少移动次数"
problem_id: "3776"
slug: "minimum-moves-to-balance-circular-array"
difficulty: "中等"
category: "排序与选择"
tags: ["贪心", "数组", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-moves-to-balance-circular-array/"
generated: "2026-12-05"
---

# 3776. 使循环数组余额非负的最少移动次数

> **难度**：中等　**主题**：贪心 · 数组 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-moves-to-balance-circular-array/)

## 一、题意与约束

给你一个长度为 `n` 的 <strong>环形</strong> 数组 `balance`，其中 `balance[i]` 是第 `i` 个人的净余额。

在一次移动中，一个人可以将 <strong>正好</strong> 1 个单位的余额转移给他的左邻居或右邻居。

返回使每个人都拥有 <strong>非负</strong> 余额所需的 <strong>最小</strong> 移动次数。如果无法实现，则返回 `-1`。

<strong>注意</strong>：输入保证初始时 <strong>至多</strong> 有一个下标具有 <strong>负</strong> 余额。

<strong>示例 1：</strong>

<strong>输入：</strong>balance = [5,1,-4]

<strong>输出：</strong>4

<strong>解释：</strong>

一种最优的移动序列如下：

- 从 `i = 1` 移动 1 个单位到 `i = 2`，结果 `balance = [5, 0, -3]`

- 从 `i = 0` 移动 1 个单位到 `i = 2`，结果 `balance = [4, 0, -2]`

- 从 `i = 0` 移动 1 个单位到 `i = 2`，结果 `balance = [3, 0, -1]`

- 从 `i = 0` 移动 1 个单位到 `i = 2`，结果 `balance = [2, 0, 0]`

因此，所需的最小移动次数是 4。

<strong>示例 2：</strong>

<strong>输入：</strong>balance = [1,2,-5,2]

<strong>输出：</strong>6

<strong>解释：</strong>

一种最优的移动序列如下：

- 从 `i = 1` 移动 1 个单位到 `i = 2`，结果 `balance = [1, 1, -4, 2]`

- 从 `i = 1` 移动 1 个单位到 `i = 2`，结果 `balance = [1, 0, -3, 2]`

- 从 `i = 3` 移动 1 个单位到 `i = 2`，结果 `balance = [1, 0, -2, 1]`

- 从 `i = 3` 移动 1 个单位到 `i = 2`，结果 `balance = [1, 0, -1, 0]`

- 从 `i = 0` 移动 1 个单位到 `i = 1`，结果 `balance = [0, 1, -1, 0]`

- 从 `i = 1` 移动 1 个单位到 `i = 2`，结果 `balance = [0, 0, 0, 0]`

因此，所需的最小移动次数是 6。

<strong>示例 3：</strong>

<strong>输入：</strong>balance = [-3,2]

<strong>输出：</strong>-1

<strong>解释：</strong>

对于 `balance = [-3, 2]`，无法使所有余额都非负，所以答案是 -1。

<strong>提示：</strong>

- `1 <= n == balance.length <= 10⁵`

- `-10⁹<= balance[i] <= 10⁹`

- `balance` 中初始至多有一个负值。

## 二、思考过程

先抓住题目的对象与目标：**使循环数组余额非负的最少移动次数**。它被标记为「贪心、数组、排序」，难度为「中等」。

第一层思考：排序把无序集合变成可利用的单调结构；很多“第 k 小/相邻差/区间合并”问题在排序后只需一次线性扫描。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **排序与选择**。形式化建模如下：

排序建立全序关系 $\preceq$，使任意相邻元素满足 $a_i\preceq a_{i+1}$。比较排序的决策树下界为
$$T(n)\ge \log_2(n!)=\Theta(n\log n).$$
排序后，第 $k$ 小、相邻差与区间合并都可在线性扫描中解决。

![排序与选择结构示意图](../assets/diagrams/sort.svg)

*图：排序把无序集合变成单调序列。*

## 四、算法设计

1. 确定排序键
2. 排序或维护前 k
3. 线性扫描统计
4. 输出结果

## 五、代码实现

```python3
from typing import List

class Solution:
    def minMoves(self, balance: List[int]) -> int:
        n = len(balance)
        if sum(balance) < 0:
            return -1
        neg = next((i for i, x in enumerate(balance) if x < 0), -1)
        if neg == -1:
            return 0
        need = -balance[neg]
        sources = []
        for i, x in enumerate(balance):
            if x > 0:
                d = abs(i - neg)
                sources.append((min(d, n - d), x))
        sources.sort()
        ans = 0
        for d, x in sources:
            take = min(need, x)
            ans += take * d
            need -= take
            if need == 0:
                break
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 8 行：`neg = next((i for i, x in enumerate(balance) if x < 0), -1)` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 7 行 `return -1`；第 10 行 `return 0` |

代码的骨架是“维护 排序与选择 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

比较排序的每次交换消除一个逆序；排序后全序成立。基于比较的决策树下界由 $n!$ 种可能排列推出。

## 八、复杂度分析

- **时间**：O(n log n)（比较排序）或 O(n + k)（计数排序）
- **空间**：O(n) 或 O(1)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 比较器是否满足全序
- 相同键的稳定性
- 第 k 小从 0 还是 1 开始

## 十、算法地图

```mermaid
flowchart LR
    A["读题：使循环数组余额非负的最少移动次数"] --> B["抽象：排序与选择"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **排序与选择** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

