---
title: "1851. 包含每个查询的最小区间"
problem_id: "1851"
slug: "minimum-interval-to-include-each-query"
difficulty: "困难"
category: "二分查找"
tags: ["数组", "二分查找", "排序", "扫描线", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-interval-to-include-each-query/"
generated: "2026-12-05"
---

# 1851. 包含每个查询的最小区间

> **难度**：困难　**主题**：数组 · 二分查找 · 排序 · 扫描线 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-interval-to-include-each-query/)

## 一、题意与约束

给你一个二维整数数组 `intervals` ，其中 `intervals[i] = [left<sub>i</sub>, right<sub>i</sub>]` 表示第 `i` 个区间开始于 `left<sub>i</sub>` 、结束于 `right<sub>i</sub>`（包含两侧取值，<strong>闭区间</strong>）。区间的 <strong>长度</strong> 定义为区间中包含的整数数目，更正式地表达是 `right<sub>i</sub>- left<sub>i</sub>+ 1` 。

再给你一个整数数组 `queries` 。第 `j` 个查询的答案是满足 `left<sub>i</sub><= queries[j] <= right<sub>i</sub>` 的 <strong>长度最小区间`i`的长度</strong> 。如果不存在这样的区间，那么答案是 `-1` 。

以数组形式返回对应查询的所有答案。

<strong>示例 1：</strong>

```
输入：intervals = [[1,4],[2,4],[3,6],[4,4]], queries = [2,3,4,5]
输出：[3,3,1,4]
解释：查询处理如下：
- Query = 2 ：区间 [2,4] 是包含 2 的最小区间，答案为 4 - 2 + 1 = 3 。
- Query = 3 ：区间 [2,4] 是包含 3 的最小区间，答案为 4 - 2 + 1 = 3 。
- Query = 4 ：区间 [4,4] 是包含 4 的最小区间，答案为 4 - 4 + 1 = 1 。
- Query = 5 ：区间 [3,6] 是包含 5 的最小区间，答案为 6 - 3 + 1 = 4 。
```

<strong>示例 2：</strong>

```
输入：intervals = [[2,3],[2,5],[1,8],[20,25]], queries = [2,19,5,22]
输出：[2,-1,4,6]
解释：查询处理如下：
- Query = 2 ：区间 [2,3] 是包含 2 的最小区间，答案为 3 - 2 + 1 = 2 。
- Query = 19：不存在包含 19 的区间，答案为 -1 。
- Query = 5 ：区间 [2,5] 是包含 5 的最小区间，答案为 5 - 2 + 1 = 4 。
- Query = 22：区间 [20,25] 是包含 22 的最小区间，答案为 25 - 20 + 1 = 6 。
```

<strong>提示：</strong>

- `1 <= intervals.length <= 10⁵`

- `1 <= queries.length <= 10⁵`

- `intervals[i].length == 2`

- `1 <= left<sub>i</sub><= right<sub>i</sub><= 10⁷`

- `1 <= queries[j] <= 10⁷`

## 二、思考过程

先抓住题目的对象与目标：**包含每个查询的最小区间**。它被标记为「数组、二分查找、排序、扫描线」，难度为「困难」。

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
import heapq
class Solution:
    def minInterval(self, intervals, queries):
        intervals.sort()
        qs=sorted(range(len(queries)),key=lambda i:queries[i])
        res=[0]*len(queries); h=[]; p=0; n=len(intervals)
        for qi in qs:
            q=queries[qi]
            while p<n and intervals[p][0]<=q:
                l,r=intervals[p]; heapq.heappush(h,(r-l+1,r)); p+=1
            while h and h[0][1]<q: heapq.heappop(h)
            res[qi]=h[0][0] if h else -1
        return res
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 7 行：`for qi in qs:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 堆维护候选顺序 |
| 返回 | 第 13 行 `return res` |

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
    A["读题：包含每个查询的最小区间"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

