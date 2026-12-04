---
title: "57. 插入区间"
problem_id: "57"
slug: "insert-interval"
difficulty: "中等"
category: "数组与序列"
tags: ["数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/insert-interval/"
generated: "2026-12-04"
---

# 57. 插入区间

> **难度**：中等　**主题**：数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/insert-interval/)

## 一、题意与约束

给你一个<strong>无重叠的</strong><em>，</em>按照区间起始端点排序的区间列表 `intervals`，其中 `intervals[i] = [start<sub>i</sub>, end<sub>i</sub>]` 表示第 `i` 个区间的开始和结束，并且 `intervals` 按照 `start<sub>i</sub>` 升序排列。同样给定一个区间 `newInterval = [start, end]` 表示另一个区间的开始和结束。

如果两个区间 <strong>至少</strong> 共享一个点，则认为它们是重叠的。

在 `intervals` 中插入区间 `newInterval`，使得 `intervals` 依然按照 `start<sub>i</sub>` 升序排列，且区间之间不重叠（如果有必要的话，可以合并区间）。

返回插入之后的 `intervals`。

<strong>注意</strong> 你不需要原地修改 `intervals`。你可以创建一个新数组然后返回它。

<strong>示例 1：</strong>

```
输入：intervals = [[1,3],[6,9]], newInterval = [2,5]
输出：[[1,5],[6,9]]
```

<strong>示例 2：</strong>

```
输入：intervals = [[1,2],[3,5],[6,7],[8,10],[12,16]], newInterval = [4,8]
输出：[[1,2],[3,10],[12,16]]
解释：这是因为新的区间 [4,8] 与 [3,5],[6,7],[8,10] 重叠。
```

<strong>提示：</strong>

- `0 <= intervals.length <= 10⁴`

- `intervals[i].length == 2`

- `0 <= start<sub>i</sub><= end<sub>i</sub><= 10⁵`

- `intervals` 根据 `start<sub>i</sub>` 按 <strong>升序</strong> 排列

- `newInterval.length == 2`

- `0 <= start <= end <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**插入区间**。它被标记为「数组」，难度为「中等」。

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
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        res = []
        i, n = 0, len(intervals)
        s, e = newInterval
        while i < n and intervals[i][1] < s:
            res.append(intervals[i])
            i += 1
        while i < n and intervals[i][0] <= e:
            s = min(s, intervals[i][0])
            e = max(e, intervals[i][1])
            i += 1
        res.append([s, e])
        while i < n:
            res.append(intervals[i])
            i += 1
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 6 行：`while i < n and intervals[i][1] < s:` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 17 行 `return res` |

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
    A["读题：插入区间"] --> B["抽象：数组与序列"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数组与序列** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

