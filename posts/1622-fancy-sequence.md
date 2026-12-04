---
title: "1622. 奇妙序列"
problem_id: "1622"
slug: "fancy-sequence"
difficulty: "困难"
category: "树与递归"
tags: ["设计", "线段树", "数学", "数论", "费马小定理"]
language: "Python 3"
source: "https://leetcode.cn/problems/fancy-sequence/"
generated: "2026-12-04"
---

# 1622. 奇妙序列

> **难度**：困难　**主题**：设计 · 线段树 · 数学 · 数论 · 费马小定理　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/fancy-sequence/)

## 一、题意与约束

请你实现三个 API `append`，`addAll` 和 `multAll` 来实现奇妙序列。

请实现 `Fancy` 类 ：

- `Fancy()` 初始化一个空序列对象。

- `void append(val)` 将整数 `val` 添加在序列末尾。

- `void addAll(inc)` 将所有序列中的现有数值都增加 `inc` 。

- `void multAll(m)` 将序列中的所有现有数值都乘以整数 `m` 。

- `int getIndex(idx)` 得到下标为 `idx` 处的数值（下标从 0 开始），并将结果对 `10⁹+ 7` 取余。如果下标大于等于序列的长度，请返回 `-1` 。

<strong>示例：</strong>

```
输入：
["Fancy", "append", "addAll", "append", "multAll", "getIndex", "addAll", "append", "multAll", "getIndex", "getIndex", "getIndex"]
[[], [2], [3], [7], [2], [0], [3], [10], [2], [0], [1], [2]]
输出：
[null, null, null, null, null, 10, null, null, null, 26, 34, 20]

解释：
Fancy fancy = new Fancy();
fancy.append(2); // 奇妙序列：[2]
fancy.addAll(3); // 奇妙序列：[2+3] -> [5]
fancy.append(7); // 奇妙序列：[5, 7]
fancy.multAll(2); // 奇妙序列：[5*2, 7*2] -> [10, 14]
fancy.getIndex(0); // 返回 10
fancy.addAll(3); // 奇妙序列：[10+3, 14+3] -> [13, 17]
fancy.append(10); // 奇妙序列：[13, 17, 10]
fancy.multAll(2); // 奇妙序列：[13*2, 17*2, 10*2] -> [26, 34, 20]
fancy.getIndex(0); // 返回 26
fancy.getIndex(1); // 返回 34
fancy.getIndex(2); // 返回 20
```

<strong>提示：</strong>

- `1 <= val, inc, m <= 100`

- `0 <= idx <= 10⁵`

- 总共最多会有 `10⁵` 次对 `append`，`addAll`，`multAll` 和 `getIndex` 的调用。

## 二、思考过程

先抓住题目的对象与目标：**奇妙序列**。它被标记为「设计、线段树、数学、数论」，难度为「困难」。

第一层思考：树的结构天然递归：整棵树的答案由若干子树的答案组合而成。先定义子问题返回什么，再决定先序、后序或层序合并。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **树与递归**。形式化建模如下：

以 $u$ 为根的子树记为 $T(u)$。若子问题的解为 $F(u)$，常见合并式为
$$F(u)=\bigoplus_{v\in child(u)} F(v)\ \oplus\ val(u),$$
其中 $\oplus$ 依题意取和、最值或计数。递归深度等于树高 $h$，最坏 $h=n$。

![树与递归结构示意图](../assets/diagrams/tree.svg)

*图：子树分解：递归返回值合并为父节点答案。*

## 四、算法设计

1. 定义递归函数返回值
2. 处理空节点
3. 递归子树并合并
4. 返回当前子树答案

## 五、代码实现

```python3
class Fancy:
    def __init__(self):
        self.MOD = 10**9 + 7
        self.a = 1
        self.b = 0
        self.vals = []

    def append(self, val):
        inv = pow(self.a, self.MOD - 2, self.MOD) if self.a != 1 else 1
        self.vals.append((val - self.b) % self.MOD * inv % self.MOD)

    def addAll(self, inc):
        self.b = (self.b + inc) % self.MOD

    def multAll(self, m):
        self.a = self.a * m % self.MOD
        self.b = self.b * m % self.MOD

    def getIndex(self, idx):
        if idx >= len(self.vals):
            return -1
        return (self.vals[idx] * self.a + self.b) % self.MOD

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 21 行 `return -1`；第 22 行 `return (self.vals[idx] * self.a + self.b) % self.MOD` |

代码的骨架是“维护 树与递归 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对树高归纳：叶子直接成立；若所有子树答案正确，则父节点按定义合并后正确。

## 八、复杂度分析

- **时间**：O(n)（每个节点访问常数次）或 O(n log n)
- **空间**：O(h) 递归栈，h 为树高

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空节点
- 单节点
- 递归深度与栈溢出

## 十、算法地图

```mermaid
flowchart LR
    A["读题：奇妙序列"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

