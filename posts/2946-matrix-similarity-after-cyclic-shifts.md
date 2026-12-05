---
title: "2946. 循环移位后的矩阵相似检查"
problem_id: "2946"
slug: "matrix-similarity-after-cyclic-shifts"
difficulty: "简单"
category: "数学"
tags: ["数组", "数学", "矩阵", "模拟"]
language: "Python 3"
source: "https://leetcode.cn/problems/matrix-similarity-after-cyclic-shifts/"
generated: "2026-12-05"
---

# 2946. 循环移位后的矩阵相似检查

> **难度**：简单　**主题**：数组 · 数学 · 矩阵 · 模拟　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/matrix-similarity-after-cyclic-shifts/)

## 一、题意与约束

给你一个<strong>下标从 0 开始</strong>且大小为 `m x n` 的整数矩阵 `mat` 和一个整数 `k` 。矩阵行的下标是从 0 开始的。

进行下面操作 `k` 次：

- <strong>偶数行</strong>（0, 2, 4, ...）循环向左移动。

![题面示意图](https://assets.leetcode.com/uploads/2024/05/19/lshift.jpg)

- <strong>奇数行</strong>（1, 3, 5, ...）循环向右移动。

![题面示意图](https://assets.leetcode.com/uploads/2024/05/19/rshift-stlone.jpg)

如果经过 `k` 步后的最终修改矩阵与原始矩阵相同，则返回 `true`，否则返回 `false`。

<strong>示例 1：</strong>

<strong>输入：</strong>mat = [[1,2,3],[4,5,6],[7,8,9]], k = 4

<strong>输出：</strong>false

<strong>解释：</strong>

在每一步中，行 0 和行 2（偶数下标）进行左移，行 1（奇数下标）进行右移。

![题面示意图](https://assets.leetcode.com/uploads/2024/05/19/t1-2.jpg)

<strong>示例 2：</strong>

<strong>输入：</strong>mat = [[1,2,1,2],[5,5,5,5],[6,3,6,3]], k = 2

<strong>输出：</strong>true

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/05/19/t1-3.jpg)

<strong>示例 3：</strong>

<strong>输入：</strong>mat = [[2,2],[2,2]], k = 3

<strong>输出：</strong>true

<strong>解释：</strong>

矩阵中的所有值都相等，即使进行循环移位，矩阵也会保持不变。

<strong>提示：</strong>

- `1 <= mat.length <= 25`

- `1 <= mat[i].length <= 25`

- `1 <= mat[i][j] <= 25`

- `1 <= k <= 50`

## 二、思考过程

先抓住题目的对象与目标：**循环移位后的矩阵相似检查**。它被标记为「数组、数学、矩阵、模拟」，难度为「简单」。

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
    def areSimilar(self, mat, k):
        m, n = len(mat), len(mat[0])
        k %= n
        for i in range(m):
            for j in range(n):
                if i % 2 == 0:
                    if mat[i][j] != mat[i][(j+k) % n]: return False
                else:
                    if mat[i][j] != mat[i][(j-k) % n]: return False
        return True

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 5 行：`for i in range(m):` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 8 行 `if mat[i][j] != mat[i][(j+k) % n]: return False`；第 10 行 `if mat[i][j] != mat[i][(j-k) % n]: return False` |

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
    A["读题：循环移位后的矩阵相似检查"] --> B["抽象：数学"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数学** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

