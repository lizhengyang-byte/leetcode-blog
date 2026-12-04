---
title: "2672. 有相同颜色的相邻元素数目"
problem_id: "2672"
slug: "number-of-adjacent-elements-with-the-same-color"
difficulty: "中等"
category: "数组与序列"
tags: ["数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/number-of-adjacent-elements-with-the-same-color/"
generated: "2026-12-04"
---

# 2672. 有相同颜色的相邻元素数目

> **难度**：中等　**主题**：数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/number-of-adjacent-elements-with-the-same-color/)

## 一、题意与约束

给定一个整数 `n` 表示一个长度为 `n` 的数组 `colors`，初始所有元素均为 0 ，表示是 <strong>未染色</strong>的。同时给定一个二维整数数组 `queries`，其中 `queries[i] = [index<sub>i</sub>, color<sub>i</sub>]`。对于第 `i` 个 <strong>查询</strong>：

- 将 `colors[index<sub>i</sub>]` 染色为 `color<sub>i</sub>`。

- 统计 `colors` 中颜色相同的相邻对的数量（无论 `color<sub>i</sub>`）。

请你返回一个长度与 `queries` 相等的数组<em></em>`answer`<em></em>，其中<em></em>`answer[i]`是前 `i` 个操作的答案。

<strong>示例 1：</strong>

<strong>输入：</strong>n = 4, queries = [[0,2],[1,2],[3,1],[1,1],[2,1]]

<strong>输出：</strong>[0,1,1,0,2]

<strong>解释：</strong>

- 一开始 colors = [0,0,0,0]，其中 0 表示数组中未染色的元素。

- 在第 1 次查询后 colors = [2,0,0,0]。颜色相同的相邻对的数量是 0。

- 在第 2 次查询后 colors = [2,2,0,0]。颜色相同的相邻对的数量是 1。

- 在第 3 次查询后 colors = [2,2,0,1]。颜色相同的相邻对的数量是 1。

- 在第 4 次查询后 colors = [2,1,0,1]。颜色相同的相邻对的数量是 0。

- 在第 5 次查询后 colors = [2,1,1,1]。颜色相同的相邻对的数量是 2。

<strong>示例 2：</strong>

<strong>输入：</strong>n = 1, queries = [[0,100000]]

<strong>输出：</strong>[0]

<strong>解释：</strong>

在第一次查询后 colors = [100000]。颜色相同的相邻对的数量是 0。

<strong>提示：</strong>

- `1 <= n <= 10⁵`

- `1 <= queries.length <= 10⁵`

- `queries[i].length == 2`

- `0 <= index<sub>i</sub><= n - 1`

- `1 <= color<sub>i</sub><= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**有相同颜色的相邻元素数目**。它被标记为「数组」，难度为「中等」。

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
    def colorTheArray(self, n: int, queries: List[List[int]]) -> List[int]:
        arr = [0] * n
        total = 0
        ans = []
        for i, c in queries:
            if arr[i] != c:
                for j in (i - 1, i + 1):
                    if 0 <= j < n and arr[i] != 0 and arr[j] == arr[i]:
                        total -= 1
                arr[i] = c
                for j in (i - 1, i + 1):
                    if 0 <= j < n and arr[i] != 0 and arr[j] == arr[i]:
                        total += 1
            ans.append(total)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 6 行：`for i, c in queries:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 16 行 `return ans` |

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
    A["读题：有相同颜色的相邻元素数目"] --> B["抽象：数组与序列"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数组与序列** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

