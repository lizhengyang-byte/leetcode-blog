---
title: "3709. 设计考试分数记录器"
problem_id: "3709"
slug: "design-exam-scores-tracker"
difficulty: "中等"
category: "二分查找"
tags: ["设计", "数组", "二分查找", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/design-exam-scores-tracker/"
generated: "2026-12-05"
---

# 3709. 设计考试分数记录器

> **难度**：中等　**主题**：设计 · 数组 · 二分查找 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/design-exam-scores-tracker/)

## 一、题意与约束

Alice 经常参加考试，并希望跟踪她的分数以及计算特定时间段内的总分数。

请实现 `ExamTracker` 类：

- `ExamTracker()`: 初始化 `ExamTracker` 对象。

- `void record(int time, int score)`: Alice 在时间 `time` 参加了一次新考试，获得了分数 `score`。

- `long long totalScore(int startTime, int endTime)`: 返回一个整数，表示 Alice 在 `startTime` 和 `endTime`（两者都包含）之间参加的所有考试的 <strong>总</strong>分数。如果在指定时间间隔内 Alice 没有参加任何考试，则返回 0。

保证函数调用是按时间顺序进行的。即，

- 对 `record()` 的调用将按照 <strong>严格递增</strong>的 `time` 进行。

- Alice 永远不会查询需要未来信息的总分数。也就是说，如果最近一次 `record()` 调用中的 `time = t`，那么 `totalScore()` 总是满足 `startTime <= endTime <= t` 。

<strong>示例 1:</strong>

<strong>输入:</strong>

["ExamTracker", "record", "totalScore", "record", "totalScore", "totalScore", "totalScore", "totalScore"]

[[], [1, 98], [1, 1], [5, 99], [1, 3], [1, 5], [3, 4], [2, 5]]

<strong>输出:</strong>

[null, null, 98, null, 98, 197, 0, 99] 

<strong>解释</strong>

ExamTracker examTracker = new ExamTracker();

examTracker.record(1, 98); // Alice 在时间 1 参加了一次新考试，获得了 98 分。

examTracker.totalScore(1, 1); // 在时间 1 和时间 1 之间，Alice 参加了 1 次考试，时间为 1，得分为 98。总分是 98。

examTracker.record(5, 99); // Alice 在时间 5 参加了一次新考试，获得了 99 分。

examTracker.totalScore(1, 3); // 在时间 1 和时间 3 之间，Alice 参加了 1 次考试，时间为 1，得分为 98。总分是 98。

examTracker.totalScore(1, 5); // 在时间 1 和时间 5 之间，Alice 参加了 2 次考试，时间分别为 1 和 5，得分分别为 98 和 99。总分是 `98 + 99 = 197`。

examTracker.totalScore(3, 4); // 在时间 3 和时间 4 之间，Alice 没有参加任何考试。因此，答案是 0。

examTracker.totalScore(2, 5); // 在时间 2 和时间 5 之间，Alice 参加了 1 次考试，时间为 5，得分为 99。总分是 99。

<strong>提示:</strong>

- `1 <= time <= 10⁹`

- `1 <= score <= 10⁹`

- `1 <= startTime <= endTime <= t`，其中 `t` 是最近一次调用 `record()` 时的 `time` 值。

- 对 `record()` 的调用将以 <strong>严格递增</strong>的 `time` 进行。

- 在 `ExamTracker()` 之后，第一个函数调用总是 `record()`。

- 对 `record()` 和 `totalScore()` 的总调用次数最多为 `10⁵` 次。

## 二、思考过程

先抓住题目的对象与目标：**设计考试分数记录器**。它被标记为「设计、数组、二分查找、前缀和」，难度为「中等」。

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
import bisect

class ExamTracker:
    def __init__(self):
        self.times = []
        self.pref = [0]

    def record(self, time: int, score: int) -> None:
        self.times.append(time)
        self.pref.append(self.pref[-1] + score)

    def totalScore(self, startTime: int, endTime: int) -> int:
        lo = bisect.bisect_left(self.times, startTime)
        hi = bisect.bisect_right(self.times, endTime)
        return self.pref[hi] - self.pref[lo]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 15 行 `return self.pref[hi] - self.pref[lo]` |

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
    A["读题：设计考试分数记录器"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

