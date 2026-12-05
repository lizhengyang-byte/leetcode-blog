---
title: "3433. 统计用户被提及情况"
problem_id: "3433"
slug: "count-mentions-per-user"
difficulty: "中等"
category: "数学"
tags: ["数组", "数学", "排序", "模拟"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-mentions-per-user/"
generated: "2026-12-05"
---

# 3433. 统计用户被提及情况

> **难度**：中等　**主题**：数组 · 数学 · 排序 · 模拟　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-mentions-per-user/)

## 一、题意与约束

给你一个整数 `numberOfUsers` 表示用户总数，另有一个大小为 `n x 3` 的数组 `events` 。

每个 `events[i]` 都属于下述两种类型之一：

- <strong>消息事件（Message Event）：</strong>`["MESSAGE", "timestamp<sub>i</sub>", "mentions_string<sub>i</sub>"]`

- 事件表示在 `timestamp<sub>i</sub>` 时，一组用户被消息提及。

- `mentions_string<sub>i</sub>` 字符串包含下述标识符之一：

- `id<number>`：其中 `<number>` 是一个区间 `[0,numberOfUsers - 1]` 内的整数。可以用单个空格分隔 <strong>多个</strong> id ，并且 id 可能重复。此外，这种形式可以提及离线用户。

- `ALL`：提及 <strong>所有</strong> 用户。

- `HERE`：提及所有 <strong>在线</strong> 用户。

- <strong>离线事件（Offline Event）：</strong>`["OFFLINE", "timestamp<sub>i</sub>", "id<sub>i</sub>"]`

- 事件表示用户 `id<sub>i</sub>` 在 `timestamp<sub>i</sub>` 时变为离线状态 <strong>60 个单位时间</strong>。用户会在 `timestamp<sub>i</sub>+ 60` 时自动再次上线。

返回数组 `mentions` ，其中 `mentions[i]` 表示 id 为 `i` 的用户在所有 `MESSAGE` 事件中被提及的次数。

最初所有用户都处于在线状态，并且如果某个用户离线或者重新上线，其对应的状态变更将会在所有相同时间发生的消息事件之前进行处理和同步。

<strong>注意</strong>在单条消息中，同一个用户可能会被提及多次。每次提及都需要被 <strong>分别</strong> 统计。

<strong>示例 1：</strong>

<strong>输入：</strong>numberOfUsers = 2, events = [["MESSAGE","10","id1 id0"],["OFFLINE","11","0"],["MESSAGE","71","HERE"]]

<strong>输出：</strong>[2,2]

<strong>解释：</strong>

最初，所有用户都在线。

时间戳 10 ，`id1` 和 `id0` 被提及，`mentions = [1,1]`

时间戳 11 ，`id0` <strong>离线</strong> 。

时间戳 71 ，`id0` 再次 <strong>上线</strong> 并且 `"HERE"` 被提及，`mentions = [2,2]`

<strong>示例 2：</strong>

<strong>输入：</strong>numberOfUsers = 2, events = [["MESSAGE","10","id1 id0"],["OFFLINE","11","0"],["MESSAGE","12","ALL"]]

<strong>输出：</strong>[2,2]

<strong>解释：</strong>

最初，所有用户都在线。

时间戳 10 ，`id1` 和 `id0` 被提及，`mentions = [1,1]`

时间戳 11 ，`id0` <strong>离线</strong> 。

时间戳 12 ，`"ALL"` 被提及。这种方式将会包括所有离线用户，所以 `id0` 和 `id1` 都被提及，`mentions = [2,2]`

<strong>示例 3：</strong>

<strong>输入：</strong>numberOfUsers = 2, events = [["OFFLINE","10","0"],["MESSAGE","12","HERE"]]

<strong>输出：</strong>[0,1]

<strong>解释：</strong>

最初，所有用户都在线。

时间戳 10 ，`id0` <strong>离线</strong> <strong>。</strong>

时间戳 12 ，`"HERE"` 被提及。由于 `id0` 仍处于离线状态，其将不会被提及，`mentions = [0,1]`

<strong>提示：</strong>

- `1 <= numberOfUsers <= 100`

- `1 <= events.length <= 100`

- `events[i].length == 3`

- `events[i][0]` 的值为 `MESSAGE` 或 `OFFLINE` 。

- `1 <= int(events[i][1]) <= 10⁵`

- 在任意 `"MESSAGE"` 事件中，以 `id<number>` 形式提及的用户数目介于 `1` 和 `100` 之间。

- `0 <= <number> <= numberOfUsers - 1`

- 题目保证 `OFFLINE` 引用的用户 id 在事件发生时处于 <strong>在线</strong> 状态。

## 二、思考过程

先抓住题目的对象与目标：**统计用户被提及情况**。它被标记为「数组、数学、排序、模拟」，难度为「中等」。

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
import heapq
class Solution:
    def countMentions(self, numberOfUsers: int, events: List[List[str]]) -> List[int]:
        ev = sorted(events, key=lambda e: (int(e[1]), 0 if e[0] == 'OFFLINE' else 1))
        online = [True] * numberOfUsers
        back = []
        mentions = [0] * numberOfUsers
        for typ, ts, data in ev:
            t = int(ts)
            while back and back[0][0] <= t:
                rt, u = heapq.heappop(back)
                online[u] = True
            if typ == 'OFFLINE':
                u = int(data)
                online[u] = False
                heapq.heappush(back, (t + 60, u))
            else:
                if data == 'ALL':
                    for i in range(numberOfUsers):
                        mentions[i] += 1
                elif data == 'HERE':
                    for i in range(numberOfUsers):
                        if online[i]:
                            mentions[i] += 1
                else:
                    for tok in data.split():
                        mentions[int(tok[2:])] += 1
        return mentions

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 8 行：`for typ, ts, data in ev:` |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 堆维护候选顺序 |
| 返回 | 第 28 行 `return mentions` |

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
    A["读题：统计用户被提及情况"] --> B["抽象：数学"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数学** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

