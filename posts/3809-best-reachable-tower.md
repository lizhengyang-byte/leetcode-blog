---
title: "3809. 最好可到达的塔"
problem_id: "3809"
slug: "best-reachable-tower"
difficulty: "中等"
category: "数组与序列"
tags: ["数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/best-reachable-tower/"
generated: "2026-12-05"
---

# 3809. 最好可到达的塔

> **难度**：中等　**主题**：数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/best-reachable-tower/)

## 一、题意与约束

给你一个二维整数数组 `towers`，其中 `towers[i] = [x<sub>i</sub>, y<sub>i</sub>, q<sub>i</sub>]` 表示第 `i` 座塔的坐标 `(x<sub>i</sub>, y<sub>i</sub>)` 和质量因子 `q<sub>i</sub>`。

另外给你一个整数数组 `center = [cx, cy]` 表示你的位置，以及一个整数 `radius`。

如果一座塔与 `center` 之间的 <strong>曼哈顿距离</strong><strong>小于或等于</strong> `radius`，则称该塔是 <strong>可到达的</strong>。

在所有可到达的塔中：

- 返回质量因子 <strong>最大</strong> 的塔的坐标。

- 如果存在并列的塔，返回坐标 <strong>字典序最小</strong> 的塔。如果没有塔是可到达的，返回 `[-1, -1]`。

两点 `(x<sub>i</sub>, y<sub>i</sub>)` 和 `(x<sub>j</sub>, y<sub>j</sub>)` 之间的 <strong>曼哈顿距离</strong> 为 `|x<sub>i</sub>- x<sub>j</sub>| + |y<sub>i</sub>- y<sub>j</sub>|`。

坐标 `[x<sub>i</sub>, y<sub>i</sub>]` <strong>字典序小于</strong> `[x<sub>j</sub>, y<sub>j</sub>]` 是指：`x<sub>i</sub>< x<sub>j</sub>`，或者 `x<sub>i</sub>== x<sub>j</sub>` 且 `y<sub>i</sub>< y<sub>j</sub>`。

`|x|` 表示 `x` 的 <strong>绝对值</strong>。

<strong>示例 1：</strong>

<strong>输入：</strong> towers = [[1,2,5], [2,1,7], [3,1,9]], center = [1,1], radius = 2

<strong>输出：</strong> [3,1]

<strong>解释：</strong>

- 塔 `[1, 2, 5]`：曼哈顿距离 = `|1 - 1| + |2 - 1| = 1`，可到达。

- 塔 `[2, 1, 7]`：曼哈顿距离 = `|2 - 1| + |1 - 1| = 1`，可到达。

- 塔 `[3, 1, 9]`：曼哈顿距离 = `|3 - 1| + |1 - 1| = 2`，可到达。

所有塔都是可到达的。最大质量因子为 9，对应塔 `[3, 1]`。

<strong>示例 2：</strong>

<strong>输入：</strong> towers = [[1,3,4], [2,2,4], [4,4,7]], center = [0,0], radius = 5

<strong>输出：</strong> [1,3]

<strong>解释：</strong>

- 塔 `[1, 3, 4]`：曼哈顿距离 = `|1 - 0| + |3 - 0| = 4`，可到达。

- 塔 `[2, 2, 4]`：曼哈顿距离 = `|2 - 0| + |2 - 0| = 4`，可到达。

- 塔 `[4, 4, 7]`：曼哈顿距离 = `|4 - 0| + |4 - 0| = 8`，不可到达。

在可到达的塔中，最大质量因子为 4。`[1, 3]` 和 `[2, 2]` 的质量因子相同，因此返回字典序较小的坐标 `[1, 3]`。

<strong>示例 3：</strong>

<strong>输入：</strong> towers = [[5,6,8], [0,3,5]], center = [1,2], radius = 1

<strong>输出：</strong> [-1,-1]

<strong>解释：</strong>

- 塔 `[5, 6, 8]`：曼哈顿距离 = `|5 - 1| + |6 - 2| = 8`，不可到达。

- 塔 `[0, 3, 5]`：曼哈顿距离 = `|0 - 1| + |3 - 2| = 2`，不可到达。

在给定半径内没有可到达的塔，故返回 `[-1, -1]`。

<strong>提示：</strong>

- `1 <= towers.length <= 10⁵`

- `towers[i] = [x<sub>i</sub>, y<sub>i</sub>, q<sub>i</sub>]`

- `center = [cx, cy]`

- `0 <= x<sub>i</sub>, y<sub>i</sub>, q<sub>i</sub>, cx, cy <= 10⁵`

- `0 <= radius <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**最好可到达的塔**。它被标记为「数组」，难度为「中等」。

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
from typing import List

class Solution:
    def bestTower(self, towers: List[List[int]], center: List[int], radius: int) -> List[int]:
        cx, cy = center
        best = None
        for x, y, q in towers:
            if abs(x - cx) + abs(y - cy) <= radius:
                if best is None or q > best[2] or (q == best[2] and (x, y) < (best[0], best[1])):
                    best = (x, y, q)
        return [best[0], best[1]] if best else [-1, -1]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 7 行：`for x, y, q in towers:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 11 行 `return [best[0], best[1]] if best else [-1, -1]` |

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
    A["读题：最好可到达的塔"] --> B["抽象：数组与序列"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数组与序列** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

