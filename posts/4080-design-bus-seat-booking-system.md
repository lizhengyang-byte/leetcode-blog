---
title: "4080. 设计公交车座位预订系统"
problem_id: "4080"
slug: "design-bus-seat-booking-system"
difficulty: "中等"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/design-bus-seat-booking-system/"
generated: "2026-12-05"
---

# 4080. 设计公交车座位预订系统

> **难度**：中等　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/design-bus-seat-booking-system/)

## 一、题意与约束

请你设计一个公交车座位预订系统。

公交车共有 `n` 排座位。每一排有四个座位，分别标记为 `"A"`、`"B"`、`"C"` 和 `"D"`。

座位 `"A"` 和 `"D"` 是<strong>靠窗</strong> 座位；座位 `"B"` 和 `"C"` 是<strong>中间</strong> 座位。在每一排中，座位 `"A"` 与座位 `"B"` <strong>相邻</strong>，座位 `"D"` 与座位 `"C"` <strong>相邻</strong>。

预订规则如下：

- 预订一个 <strong>中间</strong> 座位（`"B"` 或 `"C"`）始终需要 1 秒。

- 预订一个<strong>靠窗</strong> 座位（`"A"` 或 `"D"`）时，如果与其<strong>相邻的中间</strong> 座位 <strong>尚未</strong> 被预订，则需要 1 秒；如果相邻的中间座位 <strong>已经</strong> 被预订，则需要 3 秒（额外增加 2 秒延迟）。

一个座位由形如 `"A1"` 或 `"D20"` 的字符串表示，即一个从 `A` 到 `D` 的字母，后跟其所在的排号。

实现 `BusBooking` 类：

- `BusBooking(int n)`：使用 `n` 排<strong>空</strong>座位初始化系统。

- `void toggle(string seat)`：如果 `seat` 尚未被预订，则预订该座位；如果已经被预订，则释放该座位。

- `int getTotalTime()`：返回预订当前<strong>所有</strong> 已预订座位所需的总时间（秒），预订顺序按照这些座位对应的 `toggle` 调用顺序。如果当前没有已预订座位，则返回 0。

- `int getMinTime()`：返回预订当前<strong>所有</strong>已预订座位所需的 <strong>最小</strong> 总时间（秒），可以任意调整这些座位的预订顺序。如果当前没有已预订座位，则返回 0。

<strong>注意：</strong>一个座位的时间开销会在其被预订时确定，取决于当时其他座位的预订状态。之后再预订或释放其他座位，都不会改变已经预订座位的时间开销。

<strong>示例 1：</strong>

<strong>输入：</strong>

["BusBooking", "toggle", "toggle", "getTotalTime", "getMinTime", "toggle", "toggle", "getTotalTime", "getMinTime"]

[[20], ["B3"], ["A3"], [], [], ["C3"], ["D3"], [], []]

<strong>输出：</strong>

[null, null, null, 4, 2, null, null, 8, 4]

<strong>解释：</strong>

BusBooking busBooking = new BusBooking(20); // 初始有 20 排空座位

busBooking.toggle("B3"); // 预订 `"B3"`。这是一个中间座位，需要 1 秒。当前总时间为 1。

busBooking.toggle("A3"); // 预订 `"A3"`。这是一个靠窗座位，其相邻的中间座位 `"B3"` 已经被预订，因此需要 3 秒。当前总时间为 `1 + 3 = 4`。

busBooking.getTotalTime(); // 返回 4，因为按照 toggle 的调用顺序，`"B3"` 需要 1 秒，`"A3"` 需要 3 秒。

busBooking.getMinTime(); // 返回 2。如果先预订 `"A3"`，再预订 `"B3"`，就可以避免额外延迟，因此预订两个座位共需要 2 秒。

busBooking.toggle("C3"); // 预订 `"C3"`。这是一个中间座位，需要 1 秒。当前总时间为 `4 + 1 = 5`。

busBooking.toggle("D3"); // 预订 `"D3"`。这是一个靠窗座位，其相邻的中间座位 `"C3"` 已经被预订，因此需要 3 秒。当前总时间为 `5 + 3 = 8`。

busBooking.getTotalTime(); // 返回 8，因为按照 toggle 的调用顺序，各座位的时间开销依次为 1、3、1、3。

busBooking.getMinTime(); // 返回 4。按照最优预订顺序，不会产生任何额外延迟，因此预订 4 个座位需要 `4 * 1 = 4` 秒。

<strong>示例 2：</strong>

<strong>输入：</strong>

["BusBooking", "toggle", "toggle", "getTotalTime", "toggle", "toggle", "toggle", "getTotalTime", "getMinTime"]

[[10], ["C7"], ["D7"], [], ["D7"], ["C7"], ["D7"], [], []]

<strong>输出：</strong>

[null, null, null, 4, null, null, null, 1, 1]

<strong>解释：</strong>

BusBooking busBooking = new BusBooking(10); // 初始有 10 排空座位

busBooking.toggle("C7"); // 预订 `"C7"`。这是一个中间座位，需要 1 秒。当前总时间为 1。

busBooking.toggle("D7"); // 预订 `"D7"`。这是一个靠窗座位，其相邻的中间座位 `"C7"` 已经被预订，因此需要 3 秒。当前总时间为 `1 + 3 = 4`。

busBooking.getTotalTime(); // 返回 4，因为按照 toggle 的调用顺序，`"C7"` 需要 1 秒，`"D7"` 需要 3 秒。

busBooking.toggle("D7"); // `"D7"` 已经被预订，因此将其释放。这会移除它对应的 3 秒时间开销。当前总时间为 `4 - 3 = 1`。

busBooking.toggle("C7"); // `"C7"` 已经被预订，因此将其释放。这会移除它对应的 1 秒时间开销。当前总时间为 `1 - 1 = 0`，此时第 7 排为空。

busBooking.toggle("D7"); // 再次预订 `"D7"`。这是一个靠窗座位，这次其相邻的中间座位 `"C7"` 尚未被预订，因此只需要 1 秒。当前总时间为 `0 + 1 = 1`。

busBooking.getTotalTime(); // 返回 1，因为当前只有 `"D7"` 被预订，并且这次预订的时间开销为 1 秒。

busBooking.getMinTime(); // 返回 1。按照最优预订顺序，当前唯一一个已预订座位需要 `1 * 1 = 1` 秒。

<strong>提示：</strong>

- `1 <= n <= 10⁵`

- `seat[0]` 是 `'A'`、`'B'`、`'C'`、`'D'` 之一。

- `seat` 中剩余字符组成一个整数 `row`，满足 `1 <= row <= n`。

- 对 `toggle`、`getTotalTime` 和 `getMinTime` 的调用总次数不超过 `10⁵`。

## 二、思考过程

先抓住题目的对象与目标：**设计公交车座位预订系统**。它被标记为「基础算法」，难度为「中等」。

第一层思考：先把输入、输出与约束形式化，再寻找可复用的子结构；用不变量约束每一步，最后检查边界与复杂度。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **综合算法**。形式化建模如下：

将问题抽象为状态空间 $(X,\to)$，解是一条从初始状态到目标状态的路径。若状态数为 $N$、平均分支为 $b$，朴素搜索代价约为 $O(b^d)$；利用记忆化或单调性可把已计算状态折叠为 $O(N)$。

![综合算法结构示意图](../assets/diagrams/general.svg)

*图：四步框架：形式化、建模、求解、验证。*

## 四、算法设计

1. 形式化输入输出
2. 选择状态表示
3. 迭代或递归求解
4. 验证边界

## 五、代码实现

```python3
class BusBooking:

    def __init__(self, n: int):
        self.booked = {}
        self.total = 0

    def toggle(self, seat: str) -> None:
        if seat in self.booked:
            self.total -= self.booked.pop(seat)
            return
        ch = seat[0]
        row = seat[1:]
        if ch in ("B", "C"):
            cost = 1
        else:
            mid = "B" if ch == "A" else "C"
            cost = 3 if (mid + row) in self.booked else 1
        self.booked[seat] = cost
        self.total += cost

    def getTotalTime(self) -> int:
        return self.total

    def getMinTime(self) -> int:
        return len(self.booked)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 10 行 `return`；第 22 行 `return self.total` |

代码的骨架是“维护 综合算法 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对状态数或递归深度归纳：初始状态正确；每次转移只依赖已证明正确的状态，终止时得到目标解。

## 八、复杂度分析

- **时间**：O(1) / O(n)，依输入规模而定
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 输入为空
- 答案不存在
- 极端数据规模

## 十、算法地图

```mermaid
flowchart LR
    A["读题：设计公交车座位预订系统"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

