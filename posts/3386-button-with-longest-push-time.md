---
title: "3386. 按下时间最长的按钮"
problem_id: "3386"
slug: "button-with-longest-push-time"
difficulty: "简单"
category: "数组与序列"
tags: ["数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/button-with-longest-push-time/"
generated: "2026-12-05"
---

# 3386. 按下时间最长的按钮

> **难度**：简单　**主题**：数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/button-with-longest-push-time/)

## 一、题意与约束

给你一个二维数组 `events`，表示孩子在键盘上按下一系列按钮触发的按钮事件。

每个 `events[i] = [index<sub>i</sub>, time<sub>i</sub>]` 表示在时间 `time<sub>i</sub>` 时，按下了下标为 `index<sub>i</sub>` 的按钮。

- 数组按照 `time` 的递增顺序<strong>排序</strong>。

- 按下一个按钮所需的时间是连续两次按钮按下的时间差。按下第一个按钮所需的时间就是其时间戳。

返回按下时间 <strong>最长</strong>的按钮的 `index`。如果有多个按钮的按下时间相同，则返回 `index` 最小的按钮。

<strong>示例 1：</strong>

<strong>输入：</strong> events = [[1,2],[2,5],[3,9],[1,15]]

<strong>输出：</strong> 1

<strong>解释：</strong>

- 下标为 1 的按钮在时间 2 被按下。

- 下标为 2 的按钮在时间 5 被按下，因此按下时间为 `5 - 2 = 3`。

- 下标为 3 的按钮在时间 9 被按下，因此按下时间为 `9 - 5 = 4`。

- 下标为 1 的按钮再次在时间 15 被按下，因此按下时间为 `15 - 9 = 6`。

最终，下标为 1 的按钮按下时间最长，为 6。

<strong>示例 2：</strong>

<strong>输入：</strong> events = [[10,5],[1,7]]

<strong>输出：</strong> 10

<strong>解释：</strong>

- 下标为 10 的按钮在时间 5 被按下。

- 下标为 1 的按钮在时间 7 被按下，因此按下时间为 `7 - 5 = 2`。

最终，下标为 10 的按钮按下时间最长，为 5。

<strong>提示：</strong>

- `1 <= events.length <= 1000`

- `events[i] == [index<sub>i</sub>, time<sub>i</sub>]`

- `1 <= index<sub>i</sub>, time<sub>i</sub><= 10⁵`

- 输入保证数组 `events` 按照 `time<sub>i</sub>` 的递增顺序排序。

## 二、思考过程

先抓住题目的对象与目标：**按下时间最长的按钮**。它被标记为「数组」，难度为「简单」。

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
    def buttonWithLongestTime(self, events: List[List[int]]) -> int:
        prev = 0
        best_d = -1
        best_i = None
        for idx, t in events:
            d = t - prev
            prev = t
            if d > best_d or (d == best_d and idx < best_i):
                best_d = d
                best_i = idx
        return best_i

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 6 行：`for idx, t in events:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 12 行 `return best_i` |

代码的骨架是“维护 数组与序列 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

前缀和归纳：$S_{i+1}=S_i+a_i$，故任意区间和可由两个前缀相减得到；差分与前缀互为逆运算。

## 八、复杂度分析

- **时间**：O(n)（线性扫描）
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空数组
- 单元素
- 下标越界与负数下标

## 十、算法地图

```mermaid
flowchart LR
    A["读题：按下时间最长的按钮"] --> B["抽象：数组与序列"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数组与序列** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

