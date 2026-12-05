---
title: "1847. 最近的房间"
problem_id: "1847"
slug: "closest-room"
difficulty: "困难"
category: "二分查找"
tags: ["数组", "二分查找", "有序集合", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/closest-room/"
generated: "2026-12-05"
---

# 1847. 最近的房间

> **难度**：困难　**主题**：数组 · 二分查找 · 有序集合 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/closest-room/)

## 一、题意与约束

一个酒店里有 `n` 个房间，这些房间用二维整数数组 `rooms` 表示，其中 `rooms[i] = [roomId<sub>i</sub>, size<sub>i</sub>]` 表示有一个房间号为 `roomId<sub>i</sub>` 的房间且它的面积为 `size<sub>i</sub>` 。每一个房间号 `roomId<sub>i</sub>` 保证是 <strong>独一无二</strong> 的。

同时给你 `k` 个查询，用二维数组 `queries` 表示，其中 `queries[j] = [preferred<sub>j</sub>, minSize<sub>j</sub>]` 。第 `j` 个查询的答案是满足如下条件的房间 `id` ：

- 房间的面积 <strong>至少</strong> 为 `minSize<sub>j</sub>` ，且

- `abs(id - preferred<sub>j</sub>)` 的值 <strong>最小</strong> ，其中 `abs(x)` 是 `x` 的绝对值。

如果差的绝对值有 <strong>相等</strong> 的，选择 <strong>最小</strong> 的 `id` 。如果 <strong>没有满足条件的房间</strong> ，答案为 `-1` 。

请你返回长度为 `k` 的数组 `answer` ，其中<em></em>`answer[j]` 为第 `j` 个查询的结果。

<strong>示例 1：</strong>

```
输入：rooms = [[2,2],[1,2],[3,2]], queries = [[3,1],[3,3],[5,2]]
输出：[3,-1,3]
解释：查询的答案如下：
查询 [3,1] ：房间 3 的面积为 2 ，大于等于 1 ，且号码是最接近 3 的，为 abs(3 - 3) = 0 ，所以答案为 3 。
查询 [3,3] ：没有房间的面积至少为 3 ，所以答案为 -1 。
查询 [5,2] ：房间 3 的面积为 2 ，大于等于 2 ，且号码是最接近 5 的，为 abs(3 - 5) = 2 ，所以答案为 3 。
```

<strong>示例 2：</strong>

```
输入：rooms = [[1,4],[2,3],[3,5],[4,1],[5,2]], queries = [[2,3],[2,4],[2,5]]
输出：[2,1,3]
解释：查询的答案如下：
查询 [2,3] ：房间 2 的面积为 3 ，大于等于 3 ，且号码是最接近的，为 abs(2 - 2) = 0 ，所以答案为 2 。
查询 [2,4] ：房间 1 和 3 的面积都至少为 4 ，答案为 1 因为它房间编号更小。
查询 [2,5] ：房间 3 是唯一面积大于等于 5 的，所以答案为 3 。
```

<strong>提示：</strong>

- `n == rooms.length`

- `1 <= n <= 10⁵`

- `k == queries.length`

- `1 <= k <= 10⁴`

- `1 <= roomId<sub>i</sub>, preferred<sub>j</sub><= 10⁷`

- `1 <= size<sub>i</sub>, minSize<sub>j</sub><= 10⁷`

## 二、思考过程

先抓住题目的对象与目标：**最近的房间**。它被标记为「数组、二分查找、有序集合、排序」，难度为「困难」。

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
class Solution:
    def closestRoom(self, rooms, queries):
        rooms.sort(key=lambda x:-x[1])
        order=sorted(range(len(queries)),key=lambda i:-queries[i][1])
        ids=[]; ptr=0; n=len(rooms); res=[0]*len(queries)
        for qi in order:
            pref,msz=queries[qi]
            while ptr<n and rooms[ptr][1]>=msz:
                bisect.insort(ids,rooms[ptr][0]); ptr+=1
            if not ids: res[qi]=-1; continue
            p=bisect.bisect_left(ids,pref)
            best=None
            if p<len(ids): best=ids[p]
            if p>0:
                c=ids[p-1]
                if best is None or pref-c<=best-pref: best=c
            res[qi]=best
        return res
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 7 行：`for qi in order:` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 19 行 `return res` |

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
    A["读题：最近的房间"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

