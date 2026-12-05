---
title: "4022. 无限字符串里第 K 个数字"
problem_id: "4022"
slug: "k-th-digit-in-infinite-string"
difficulty: "中等"
category: "二分查找"
tags: ["数学", "二分查找"]
language: "Python 3"
source: "https://leetcode.cn/problems/k-th-digit-in-infinite-string/"
generated: "2026-12-05"
---

# 4022. 无限字符串里第 K 个数字

> **难度**：中等　**主题**：数学 · 二分查找　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/k-th-digit-in-infinite-string/)

## 一、题意与约束

给你一个整数 `k` 。

一个 <strong>无限</strong> 字符串是通过将所有 <strong>正</strong> 整数的 <strong>十进制</strong> 表示不添加任何分隔符 <strong>拼接</strong> 而成的字符串。

对于每个非负整数 `b` ，块 `b` 包含从 `10 * b` 到 `10 * b + 9` 的 <strong>正</strong> 整数。每个块中的整数按以下方式附加：

- 如果 `b` 是偶数，则按 <strong>递增</strong> 顺序附加整数。

- 如果 `b` 是奇数，则按 <strong>递减</strong> 顺序附加整数。

因此，字符串以整数 1 到 9 开始，接着是 19 到 10 ，然后是 20 到 29 ，接着是 39 到 30 ，依此类推。

返回该字符串的第 `k` 位数字（下标从 1 开始）。

<strong>示例 1：</strong>

<strong>输入：</strong> k = 4

<strong>输出：</strong> 4

<strong>解释：</strong>

字符串的开头为 `"123456789.."` 。第 4 位数字是 `'4'` 。

<strong>示例 2：</strong>

<strong>输入：</strong> k = 15

<strong>输出：</strong> 7

<strong>解释：</strong>

字符串的开头为 `"123456789191817.."` 。第 15 位数字是 `'7'` 。

<strong>示例 3：</strong>

<strong>输入：</strong> k = 11

<strong>输出：</strong> 9

<strong>解释：</strong>

字符串的开头为 `"12345678919.."` 。第 11 位数字是 `'9'` 。

<strong>提示：</strong>

- `1 <= k <= 10¹⁵`

## 二、思考过程

先抓住题目的对象与目标：**无限字符串里第 K 个数字**。它被标记为「数学、二分查找」，难度为「中等」。

第一层思考：答案空间具有单调性：若某个候选可行，则比它更保守的候选也可行（或反之）。于是不必逐项枚举，只需维护一个始终包含答案的区间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **二分查找**。形式化建模如下：

设候选域为有序集合 $A$，谓词 $P:A\to\lbrace 0,1\rbrace$ 单调：$P(x)=1\Rightarrow P(y)=1\ (y\ge x)$。二分维护区间 $[L,R]$，并保持“答案始终在区间内”的不变量：
$$L\le x^{*}<R,\qquad mid=\left\lfloor\frac{L+R}{2}\right\rfloor.$$
每轮排除一半，区间长度满足 $R-L\le 2^{-t}(R_0-L_0)$，故至多 $O(\log n)$ 轮。

![二分查找结构示意图](../assets/diagrams/binary.svg)

*图：区间折半：每轮排除一半候选。*

## 四、算法设计

1. 确定单调谓词
2. 设定闭/半开区间
3. 循环折半并保持不变量
4. 返回边界答案

## 五、代码实现

```python3
class Solution:
    def kthDigit(self, k: int) -> int:
        if k <= 9:
            return k
        k -= 9
        L = 2
        while True:
            bd = 10 * L
            blocks = 9 * 10 ** (L - 2)
            total = bd * blocks
            if k <= total:
                break
            k -= total
            L += 1
        bd = 10 * L
        block_idx = (k - 1) // bd
        pos = (k - 1) % bd
        idx = pos // L
        d = pos % L
        b = 10 ** (L - 2) + block_idx
        num = 10 * b + idx if b % 2 == 0 else 10 * b + 9 - idx
        return int(str(num)[d])

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 7 行：`while True:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 4 行 `return k`；第 22 行 `return int(str(num)[d])` |

代码的骨架是“维护 二分查找 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

不变量：答案始终位于当前区间。折半时被排除的一半不可能含答案，归纳得区间收敛到唯一答案。

## 八、复杂度分析

- **时间**：O(log n) 量级（每次把候选区间折半）
- **空间**：O(1) 或 O(log n)（取决于是否保留辅助数组）

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 区间取闭还是半开
- `mid` 是否可能死循环
- 谓词等号边界

## 十、算法地图

```mermaid
flowchart LR
    A["读题：无限字符串里第 K 个数字"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

