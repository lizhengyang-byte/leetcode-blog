---
title: "4012. 统计每个班次结束后的未完成任务数"
problem_id: "4012"
slug: "count-of-unfinished-tasks-after-each-shift"
difficulty: "中等"
category: "二分查找"
tags: ["数组", "二分查找", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-of-unfinished-tasks-after-each-shift/"
generated: "2026-12-05"
---

# 4012. 统计每个班次结束后的未完成任务数

> **难度**：中等　**主题**：数组 · 二分查找 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-of-unfinished-tasks-after-each-shift/)

## 一、题意与约束

给你两个整数数组 `tasks` 和 `shifts`。

- `tasks[i]` 表示完成第 `i<sup>th</sup>` 个任务所需的时间。

- `shifts[j]` 表示第 `j<sup>th</sup>` 个班次可用的时间。

任务 <strong>必须</strong>按照从左到右的顺序处理。

- <strong>延续处理：</strong>如果一个任务在当前班次内没有完成，则下一班次会从该任务的<strong>相同进度位置</strong>继续处理。

- <strong>重新开始：</strong>如果一个班次内完成了所有任务，则该班次会结束<strong></strong>。该班次剩余的时间会被<strong>丢弃</strong>，下一班次会重新从第 0 个任务开始。

如果一个任务尚未被完全完成，则认为该任务是 <strong>未完成</strong>的。这包括当前正在执行中的任务。

返回一个整数数组 `ans`，其中 `ans[j]` 表示第 `j<sup>th</sup>` 个班次结束后剩余的 <strong>未完成</strong> 任务数量。

<strong>示例 1：</strong>

<strong>输入：</strong> tasks = [1,4,4], shifts = [9,1,4]

<strong>输出：</strong> [0,2,1]

<strong>解释：</strong>

- 班次 0：所有任务需要 `1 + 4 + 4 = 9` 单位时间，因此全部完成。未完成任务数量为 0。

- 班次 1：重新从任务 0 开始处理。该班次有 1 单位时间，因此任务 0 完成。未完成任务数量为 2。

- 班次 2：从任务 1 的当前位置继续处理。该班次有 4 单位时间，因此任务 1 完成。未完成任务数量为 1。

<strong>示例 2：</strong>

<strong>输入：</strong> tasks = [2,3,4], shifts = [20,4,5]

<strong>输出：</strong> [0,2,0]

<strong>解释：</strong>

- 班次 0：所有任务需要 `2 + 3 + 4 = 9` 单位时间，因此全部完成。剩余时间被忽略。未完成任务数量为 0。

- 班次 1：重新从任务 0 开始处理。该班次有 4 单位时间，因此任务 0 完成，任务 1 只完成了一部分。未完成任务数量为 2。

- 班次 2：从任务 1 的当前位置继续处理。剩余所需时间为 `1 + 4 = 5`，因此所有任务完成。未完成任务数量为 0。

<strong>示例 3：</strong>

<strong>输入：</strong> tasks = [4,2], shifts = [3,6,1]

<strong>输出：</strong> [2,0,2]

<strong>解释：</strong>

- 班次 0：该班次有 3 单位时间，因此任务 0 被部分完成，剩余 1 单位工作量。未完成任务数量为 2。

- 班次 1：继续处理任务 0。剩余所需时间为 `1 + 2 = 3`，因此所有任务完成。未完成任务数量为 0。

- 班次 2：重新从任务 0 开始处理。该班次有 1 单位时间，因此任务 0 被部分完成。未完成任务数量为 2。

<strong>提示：</strong>

- `1 <= tasks.length <= 10⁵`

- `1 <= shifts.length <= 10⁵`

- `1 <= tasks[i] <= 10⁹`

- `1 <= shifts[i] <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**统计每个班次结束后的未完成任务数**。它被标记为「数组、二分查找、前缀和」，难度为「中等」。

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
from typing import List

class Solution:
    def countTasks(self, tasks: List[int], shifts: List[int]) -> List[int]:
        n = len(tasks)
        P = [0] * (n + 1)
        for i, x in enumerate(tasks):
            P[i + 1] = P[i] + x
        idx = 0
        rem = 0
        ans = []
        for sh in shifts:
            t = sh
            completed = False
            while t > 0 and idx < n:
                if rem == 0:
                    lo, hi = idx, n
                    while lo < hi:
                        mid = (lo + hi + 1) // 2
                        if P[mid] - P[idx] <= t:
                            lo = mid
                        else:
                            hi = mid - 1
                    if lo == n:
                        completed = True
                        idx = 0
                        rem = 0
                        t = 0
                    else:
                        used = P[lo] - P[idx]
                        rem = tasks[lo] - (t - used)
                        idx = lo
                        t = 0
                else:
                    if rem <= t:
                        t -= rem
                        rem = 0
                        idx += 1
                    else:
                        rem -= t
                        t = 0
            if idx == n:
                completed = True
                idx = 0
                rem = 0
            ans.append(0 if completed else n - idx)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 7 行：`for i, x in enumerate(tasks):` |
| 分支 | 10 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 47 行 `return ans` |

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
    A["读题：统计每个班次结束后的未完成任务数"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

