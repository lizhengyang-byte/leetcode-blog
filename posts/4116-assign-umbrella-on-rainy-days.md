---
title: "4116. 下雨天安排伞"
problem_id: "4116"
slug: "assign-umbrella-on-rainy-days"
difficulty: "简单"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/assign-umbrella-on-rainy-days/"
generated: "2026-12-05"
---

# 4116. 下雨天安排伞

> **难度**：简单　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/assign-umbrella-on-rainy-days/)

## 一、题意与约束

给你一个长度为 `n` 的 <strong>二进制数组</strong> `rain`，其中 `rain[i] == 1` 表示第 `i` 天下雨，`rain[i] == 0` 表示第 `i` 天不下雨。

Alice 和 Bob 在这 `n` 天里共用 <strong>一把伞</strong>。在每一天 `i`：

- 对于 `0 <= i < n - 1`，如果 `rain[i] == rain[i + 1] == 1`，则 Alice 在第 `i` 天需要伞。

- 如果 `rain[i] == 1`，则 Bob 需要伞。

- 他们之中 <strong>至多一人</strong> 可以得到伞。

- 如果只有一个人需要伞，则由这个人得到伞。

- 如果 <strong>两人</strong> 都需要伞，则伞归目前为止得到伞次数 <strong>较少</strong> 的人。如果次数 <strong>相同</strong>，则伞归 Alice。

- 如果两人都不需要伞，则没有人得到伞。

一个人的计数只有在其得到伞的那一天才会 <strong>增加</strong>。初始时，两人的计数均为 0。

返回一个长度为 `n` 的字符串数组 `answer`，其中 `answer[i]` 为 `"Alice"`、`"Bob"` 或 `"None"`，表示第 `i` 天得到伞的人。

<strong>二进制数组</strong> 是只包含 0 和 1 的数组。

<strong>示例 1：</strong>

<strong>输入：</strong> rain = [1,1,0,1,1]

<strong>输出：</strong> ["Alice","Bob","None","Alice","Bob"]

<strong>解释：</strong>

- 第 0 天：`rain[0] == 1` 且 `rain[1] == 1`，所以两人都需要伞。计数相同，所以 Alice 得到伞。

- 第 1 天：`rain[1] == 1`，所以 Bob 需要伞，但 `rain[2] == 0`，所以 Alice 不需要伞。因此 Bob 得到伞。

- 第 2 天：没有下雨，所以没有人得到伞。

- 第 3 天：`rain[3] == 1` 且 `rain[4] == 1`，所以两人都需要伞。计数均为 1，相同，所以 Alice 得到伞。

- 第 4 天：最后一天，所以只有 Bob 需要伞，由他得到伞。

- 因此，`answer = ["Alice", "Bob", "None", "Alice", "Bob"]`。

<strong>示例 2：</strong>

<strong>输入：</strong> rain = [0,1,0,1]

<strong>输出：</strong> ["None","Bob","None","Bob"]

<strong>解释：</strong>

- 从未出现连续两天下雨的情况，所以 Alice 从不需要伞。

- Bob 在第 1 天和第 3 天得到伞，第 0 天和第 2 天没有人得到伞。

- 因此，`answer = ["None", "Bob", "None", "Bob"]`。

<strong>提示：</strong>

- `1 <= n == rain.length <= 100`

- `rain[i]` 为 0 或 1。

## 二、思考过程

先抓住题目的对象与目标：**下雨天安排伞**。它被标记为「基础算法」，难度为「简单」。

第一层思考：先把输入、输出与约束形式化，再寻找可复用的子结构；用不变量约束每一步，最后检查边界与复杂度。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **综合算法**。形式化建模如下：

将问题抽象为状态空间 $(X,\to)$，解是一条从初始状态到目标状态的路径。若状态数为 $N$、平均分支为 $b$，朴素搜索代价约为 $O(b^d)$；利用记忆化或单调性可把已计算状态折叠为 $O(N)$。

![综合算法结构示意图](../assets/diagrams/general.svg)

*图：四步框架：形式化、建模、求解、验证。*

## 四、算法设计

1. 形式化输入输出
2. 选择状态表示
3. 迭代或递归求解
4. 验证边界

## 五、代码实现

```python3
class Solution:
    def assignUmbrella(self, rain: list[int]) -> list[str]:
        ca = cb = 0; res = []; n = len(rain)
        for i, x in enumerate(rain):
            an = x == 1 and i + 1 < n and rain[i+1] == 1
            bn = x == 1
            if not an and not bn:
                res.append("None")
            elif an and not bn:
                res.append("Alice"); ca += 1
            elif bn and not an:
                res.append("Bob"); cb += 1
            elif ca <= cb:
                res.append("Alice"); ca += 1
            else:
                res.append("Bob"); cb += 1
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 4 行：`for i, x in enumerate(rain):` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 17 行 `return res` |

代码的骨架是“维护 综合算法 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对状态数或递归深度归纳：初始状态正确；每次转移只依赖已证明正确的状态，终止时得到目标解。

## 八、复杂度分析

- **时间**：O(n)（线性扫描）
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 输入为空
- 答案不存在
- 极端数据规模

## 十、算法地图

```mermaid
flowchart LR
    A["读题：下雨天安排伞"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

