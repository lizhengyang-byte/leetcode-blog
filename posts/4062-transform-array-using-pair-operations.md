---
title: "4062. 成对操作转化数组"
problem_id: "4062"
slug: "transform-array-using-pair-operations"
difficulty: "中等"
category: "数组与序列"
tags: ["脑筋急转弯", "数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/transform-array-using-pair-operations/"
generated: "2026-12-05"
---

# 4062. 成对操作转化数组

> **难度**：中等　**主题**：脑筋急转弯 · 数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/transform-array-using-pair-operations/)

## 一、题意与约束

给你两个整数数组 `source` 和 `target`。

在一次 <strong>操作</strong>中，你可以选择 `source` 中两个 <strong>不同</strong>的下标 `i` 和 `j`，以及任何整数 `delta`。然后按如下方式更新 `source`：

- `source[i] = source[i] + source[j] - delta`

- `source[j] = delta`

如果在执行该操作 <strong>任意</strong>次（包括零次）后能够使 `source` 等于 `target`，则返回 `true`。否则，返回 `false`。

<strong>示例 1：</strong>

<strong>输入：</strong> source = [1,2,3], target = [0,2,4]

<strong>输出：</strong> true

<strong>解释：</strong>

- 选择下标 `i = 0` 和 `j = 2`，并设置 `delta = 4`。

- 操作前，`source[0] = 1` 且 `source[2] = 3`。

- 操作后，

- `source[0] = 1 + 3 - 4 = 0`

- `source[2] = 4`

- 因此，`source` 变为 `[0, 2, 4]`，这与 `target` 相等。

- 因此，答案为 `true`。

<strong>示例 2：</strong>

<strong>输入：</strong> source = [-5,-5], target = [-15,5]

<strong>输出：</strong> true

<strong>解释：</strong>

- 选择下标 `i = 1` 和 `j = 0`，并设置 `delta = -15`。

- 操作前，`source[1] = -5` 且 `source[0] = -5`。

- 操作后，

- `source[1] = -5 + (-5) - (-15) = 5`

- `source[0] = -15`

- 因此，`source` 变为 `[-15, 5]`，这与 `target` 相等。

- 因此，答案为 `true`。

<strong>示例 3：</strong>

<strong>输入：</strong> source = [1,2,1], target = [0,2,5]

<strong>输出：</strong> false

<strong>解释：</strong>

可以证明，无论执行什么操作，都无法使 `source` 等于 `target`。因此，答案为 `false`。

<strong>提示：</strong>

- `2 <= source.length == target.length <= 10⁵`

- `-10⁹<= source[i], target[i] <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**成对操作转化数组**。它被标记为「脑筋急转弯、数组」，难度为「中等」。

第一层思考：数组问题的第一抓手是下标与区间。先明确要维护的是前缀、后缀、窗口还是差分，再决定扫描方向。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **数组与序列**。形式化建模如下：

数组 $a_0,\ldots,a_{n-1}$ 的前缀和定义为
$$S_i=\sum_{j<i}a_j,\qquad \sum_{j=l}^{r-1}a_j=S_r-S_l.$$
差分是其逆运算：区间加 $x$ 只需修改 $d_l+=x,\ d_r-=x$，最后前缀还原。

![数组与序列结构示意图](../assets/diagrams/array.svg)

*图：前缀和：区间和化为两个前缀之差。*

## 四、算法设计

1. 确定扫描方向
2. 维护前缀/差分/窗口
3. 逐元素更新
4. 输出区间结果

## 五、代码实现

```python3
class Solution:
    def canTransform(self, source: list[int], target: list[int]) -> bool:
        return sum(source) == sum(target)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 3 行 `return sum(source) == sum(target)` |

代码的骨架是“维护 数组与序列 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

前缀和归纳：$S_{i+1}=S_i+a_i$，故任意区间和可由两个前缀相减得到；差分与前缀互为逆运算。

## 八、复杂度分析

- **时间**：O(1) / O(n)，依输入规模而定
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空数组
- 单元素
- 下标越界与负数下标

## 十、算法地图

```mermaid
flowchart LR
    A["读题：成对操作转化数组"] --> B["抽象：数组与序列"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数组与序列** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

