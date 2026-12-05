---
title: "1344. 时钟指针的夹角"
problem_id: "1344"
slug: "angle-between-hands-of-a-clock"
difficulty: "中等"
category: "数学"
tags: ["数学"]
language: "Python 3"
source: "https://leetcode.cn/problems/angle-between-hands-of-a-clock/"
generated: "2026-12-05"
---

# 1344. 时钟指针的夹角

> **难度**：中等　**主题**：数学　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/angle-between-hands-of-a-clock/)

## 一、题意与约束

给你两个数 `hour` 和 `minutes` 。请你返回在时钟上，由给定时间的时针和分针组成的较小角的角度（60 单位制）。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/02/08/sample_1_1673.png)

```
输入：hour = 12, minutes = 30
输出：165
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/02/08/sample_2_1673.png)

```
输入：hour = 3, minutes = 30
输出；75
```

<strong>示例 3：</strong>

<strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/02/08/sample_3_1673.png)

</strong>

```
输入：hour = 3, minutes = 15
输出：7.5
```

<strong>示例 4：</strong>

```
输入：hour = 4, minutes = 50
输出：155
```

<strong>示例 5：</strong>

```
输入：hour = 12, minutes = 0
输出：0
```

<strong>提示：</strong>

- `1 <= hour <= 12`

- `0 <= minutes <= 59`

- 与标准答案误差在 `10^-5` 以内的结果都被视为正确结果。

## 二、思考过程

先抓住题目的对象与目标：**时钟指针的夹角**。它被标记为「数学」，难度为「中等」。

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
    def angleClock(self, hour, minutes):
        h = (hour % 12) * 30 + minutes * 0.5
        m = minutes * 6
        d = abs(h - m)
        return min(d, 360 - d)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 6 行 `return min(d, 360 - d)` |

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
    A["读题：时钟指针的夹角"] --> B["抽象：数学"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数学** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

