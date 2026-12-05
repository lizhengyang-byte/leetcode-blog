---
title: "986. 区间列表的交集"
problem_id: "986"
slug: "interval-list-intersections"
difficulty: "中等"
category: "数组与序列"
tags: ["数组", "双指针", "扫描线"]
language: "Python 3"
source: "https://leetcode.cn/problems/interval-list-intersections/"
generated: "2026-12-05"
---

# 986. 区间列表的交集

> **难度**：中等　**主题**：数组 · 双指针 · 扫描线　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/interval-list-intersections/)

## 一、题意与约束

给定两个由一些<strong>闭区间</strong>组成的列表，`firstList` 和 `secondList` ，其中 `firstList[i] = [start<sub>i</sub>, end<sub>i</sub>]` 而 `secondList[j] = [start<sub>j</sub>, end<sub>j</sub>]` 。每个区间列表都是成对 <strong>不相交</strong> 的，并且 <strong>已经排序</strong> 。

返回这 <strong>两个区间列表的交集</strong> 。

形式上，<strong>闭区间</strong> `[a, b]`（其中 `a <= b`）表示实数 `x` 的集合，而 `a <= x <= b` 。

两个闭区间的 <strong>交集</strong> 是一组实数，要么为空集，要么为闭区间。例如，`[1, 3]` 和 `[2, 4]` 的交集为 `[2, 3]` 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2019/01/30/interval1.png)

```
输入：firstList = [[0,2],[5,10],[13,23],[24,25]], secondList = [[1,5],[8,12],[15,24],[25,26]]
输出：[[1,2],[5,5],[8,10],[15,23],[24,24],[25,25]]
```

<strong>示例 2：</strong>

```
输入：firstList = [[1,3],[5,9]], secondList = []
输出：[]
```

<strong>示例 3：</strong>

```
输入：firstList = [], secondList = [[4,8],[10,12]]
输出：[]
```

<strong>示例 4：</strong>

```
输入：firstList = [[1,7]], secondList = [[3,10]]
输出：[[3,7]]
```

<strong>提示：</strong>

- `0 <= firstList.length, secondList.length <= 1000`

- `firstList.length + secondList.length >= 1`

- `0 <= start<sub>i</sub>< end<sub>i</sub><= 10⁹`

- `end<sub>i</sub>< start<sub>i+1</sub>`

- `0 <= start<sub>j</sub>< end<sub>j</sub><= 10⁹`

- `end<sub>j</sub>< start<sub>j+1</sub>`

## 二、思考过程

先抓住题目的对象与目标：**区间列表的交集**。它被标记为「数组、双指针、扫描线」，难度为「中等」。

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
    def intervalIntersection(self, firstList, secondList):
        i = j = 0
        res = []
        while i < len(firstList) and j < len(secondList):
            lo = max(firstList[i][0], secondList[j][0])
            hi = min(firstList[i][1], secondList[j][1])
            if lo <= hi:
                res.append([lo, hi])
            if firstList[i][1] < secondList[j][1]:
                i += 1
            else:
                j += 1
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 5 行：`while i < len(firstList) and j < len(secondList):` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 14 行 `return res` |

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
    A["读题：区间列表的交集"] --> B["抽象：数组与序列"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数组与序列** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

