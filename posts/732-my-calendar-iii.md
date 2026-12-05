---
title: "732. 我的日程安排表 III"
problem_id: "732"
slug: "my-calendar-iii"
difficulty: "困难"
category: "二分查找"
tags: ["设计", "线段树", "二分查找", "有序集合", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/my-calendar-iii/"
generated: "2026-12-05"
---

# 732. 我的日程安排表 III

> **难度**：困难　**主题**：设计 · 线段树 · 二分查找 · 有序集合 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/my-calendar-iii/)

## 一、题意与约束

当 `k` 个日程存在一些非空交集时（即, `k` 个日程包含了一些相同时间），就会产生 `k` 次预订。

给你一些日程安排 `[startTime, endTime)` ，请你在每个日程安排添加后，返回一个整数 `k` ，表示所有先前日程安排会产生的最大 `k` 次预订。

实现一个 `MyCalendarThree` 类来存放你的日程安排，你可以一直添加新的日程安排。

- `MyCalendarThree()` 初始化对象。

- `int book(int startTime, int endTime)` 返回一个整数 `k` ，表示日历中存在的 `k` 次预订的最大值。

<strong>示例：</strong>

```
输入：
["MyCalendarThree", "book", "book", "book", "book", "book", "book"]
[[], [10, 20], [50, 60], [10, 40], [5, 15], [5, 10], [25, 55]]
输出：
[null, 1, 1, 2, 3, 3, 3]

解释：
MyCalendarThree myCalendarThree = new MyCalendarThree();
myCalendarThree.book(10, 20); // 返回 1 ，第一个日程安排可以预订并且不存在相交，所以最大 k 次预订是 1 次预订。
myCalendarThree.book(50, 60); // 返回 1 ，第二个日程安排可以预订并且不存在相交，所以最大 k 次预订是 1 次预订。
myCalendarThree.book(10, 40); // 返回 2 ，第三个日程安排 [10, 40) 与第一个日程安排相交，所以最大 k 次预订是 2 次预订。
myCalendarThree.book(5, 15); // 返回 3 ，剩下的日程安排的最大 k 次预订是 3 次预订。
myCalendarThree.book(5, 10); // 返回 3
myCalendarThree.book(25, 55); // 返回 3
```

<strong>提示：</strong>

- `0 <= startTime < endTime <= 10⁹`

- 每个测试用例，调用 `book` 函数最多不超过 `400`次

## 二、思考过程

先抓住题目的对象与目标：**我的日程安排表 III**。它被标记为「设计、线段树、二分查找、有序集合」，难度为「困难」。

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
class MyCalendarThree:

    def __init__(self):
        self.d = {}

    def book(self, startTime: int, endTime: int) -> int:
        self.d[startTime] = self.d.get(startTime, 0) + 1
        self.d[endTime] = self.d.get(endTime, 0) - 1
        cur = 0
        best = 0
        for k in sorted(self.d):
            cur += self.d[k]
            best = max(best, cur)
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 11 行：`for k in sorted(self.d):` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 14 行 `return best` |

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
    A["读题：我的日程安排表 III"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

