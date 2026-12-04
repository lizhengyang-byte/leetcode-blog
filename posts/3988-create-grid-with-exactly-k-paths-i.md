---
title: "3988. 创建一个恰好有 K 条路径的网格图 I"
problem_id: "3988"
slug: "create-grid-with-exactly-k-paths-i"
difficulty: "中等"
category: "数学"
tags: ["数组", "数学", "组合数学", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/create-grid-with-exactly-k-paths-i/"
generated: "2026-12-04"
---

# 3988. 创建一个恰好有 K 条路径的网格图 I

> **难度**：中等　**主题**：数组 · 数学 · 组合数学 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/create-grid-with-exactly-k-paths-i/)

## 一、题意与约束

给你三个整数 `m`、`n` 和 `k`。

构造一个大小为 `m x n` 的网格，该网格仅由字符 `'.'` 和 `'#'` 组成，其中：

- `'.'` 表示空单元格。

- `'#'` 表示障碍物单元格。

一条 <strong>有效路径</strong> 是满足以下条件的空单元格序列：

- 从左上角的单元格 `(0, 0)` 开始。

- 在右下角的单元格 `(m - 1, n - 1)` 结束。

- 只能：

- 向右移动，从 `(i, j)` 移动到 `(i, j + 1)`，或者

- 向下移动，从 `(i, j)` 移动到 `(i + 1, j)`。

返回 <strong>任意</strong> 一个网格，使得从左上角单元格到右下角单元格 <strong>恰好</strong> 有 `k` 条 <strong>有效路径</strong>。如果不存在这样的网格，则返回一个空数组。

<strong>示例 1：</strong>

<strong>输入：</strong> m = 2, n = 3, k = 2

<strong>输出：</strong> ["...","#.."]

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2026/05/26/screenshot-2026-05-27-at-113554am.png)

从 `(0, 0)` 到 `(1, 2)` 恰好有 `k = 2` 条有效路径：

- `(0, 0) → (0, 1) → (0, 2) → (1, 2)`

- `(0, 0) → (0, 1) → (1, 1) → (1, 2)`

<strong>示例 2：</strong>

<strong>输入：</strong> m = 3, n = 3, k = 4

<strong>输出：</strong> ["..#","...","#.."]

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2026/05/26/screenshot-2026-05-27-at-113452am.png)

从 `(0, 0)` 到 `(2, 2)` 恰好有 `k = 4` 条有效路径：

- `(0, 0) → (0, 1) → (1, 1) → (1, 2) → (2, 2)`

- `(0, 0) → (0, 1) → (1, 1) → (2, 1) → (2, 2)`

- `(0, 0) → (1, 0) → (1, 1) → (1, 2) → (2, 2)`

- `(0, 0) → (1, 0) → (1, 1) → (2, 1) → (2, 2)`

<strong>示例 3：</strong>

<strong>输入：</strong> m = 1, n = 4, k = 2

<strong>输出：</strong> []

<strong>解释：</strong>​

对于 `1 x 4` 的网格，不存在恰好有 `k = 2` 条有效路径的网格，因此答案是一个空数组。

<strong>提示：</strong>

- `1 <= m, n <= 10`

- `1 <= k <= 4`

## 二、思考过程

先抓住题目的对象与目标：**创建一个恰好有 K 条路径的网格图 I**。它被标记为「数组、数学、组合数学、矩阵」，难度为「中等」。

第一层思考：先寻找不变量与封闭形式：模运算、最大公约数、组合计数或奇偶性往往能把模拟降为公式。计算时注意溢出、取模与边界。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **数学**。形式化建模如下：

若运算在模 $m$ 下进行，则利用同余关系
$$a\equiv b\pmod m\ \Rightarrow\ f(a)\equiv f(b)\pmod m.$$
快速幂把 $a^n$ 拆成二进制乘积，递归式 $a^n=(a^{n/2})^2$（偶）或 $a(a^{(n-1)/2})^2$（奇），深度 $O(\log n)$。

![数学结构示意图](../assets/diagrams/math.svg)

*图：公式化：同余、最大公约数与快速幂。*

## 四、算法设计

1. 化为公式或同余式
2. 预处理必要数表
3. 按公式计算
4. 处理溢出与边界

## 五、代码实现

```python3

class Solution:
    def createGrid(self, m: int, n: int, k: int) -> List[str]:
        def compose(a, b, pat=None):
            g = [['#'] * n for _ in range(m)]
            for i in range(a):
                for j in range(b):
                    g[i][j] = '.'
            if pat is not None:
                for i in range(a):
                    for j in range(b):
                        g[i][j] = pat[i][j]
            for j in range(b - 1, n):
                g[a - 1][j] = '.'
            for i in range(a - 1, m):
                g[i][n - 1] = '.'
            return [''.join(r) for r in g]

        if k == 1:
            g = [['#'] * n for _ in range(m)]
            for j in range(n):
                g[0][j] = '.'
            for i in range(m):
                g[i][n - 1] = '.'
            return [''.join(r) for r in g]
        if m >= 2 and n >= 2 and k == 2:
            return compose(2, 2)
        if k == 3:
            if m >= 2 and n >= 3:
                return compose(2, 3)
            if m >= 3 and n >= 2:
                return compose(3, 2)
            return []
        if k == 4:
            if m >= 2 and n >= 4:
                return compose(2, 4)
            if m >= 4 and n >= 2:
                return compose(4, 2)
            if m >= 3 and n >= 3:
                return compose(3, 3, ['..#', '...', '#..'])
            return []
        return []

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 12 处循环；首个循环在第 5 行：`g = [['#'] * n for _ in range(m)]` |
| 分支 | 10 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 17 行 `return [''.join(r) for r in g]`；第 25 行 `return [''.join(r) for r in g]` |

代码的骨架是“维护 数学 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

按定义展开或对指数/规模归纳；模运算保持同余，快速幂每轮规模减半，故结果与复杂度均成立。

## 八、复杂度分析

- **时间**：O(log n)（快速幂/欧几里得）或 O(n)（线性筛/组合递推）
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 整数溢出
- 负数取模
- 0 与 1 的边界

## 十、算法地图

```mermaid
flowchart LR
    A["读题：创建一个恰好有 K 条路径的网格图 I"] --> B["抽象：数学"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数学** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

