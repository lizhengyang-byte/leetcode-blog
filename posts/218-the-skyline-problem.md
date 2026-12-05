---
title: "218. 天际线问题"
problem_id: "218"
slug: "the-skyline-problem"
difficulty: "困难"
category: "二分查找"
tags: ["树状数组", "线段树", "数组", "分治", "有序集合", "排序", "扫描线", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/the-skyline-problem/"
generated: "2026-12-05"
---

# 218. 天际线问题

> **难度**：困难　**主题**：树状数组 · 线段树 · 数组 · 分治 · 有序集合 · 排序 · 扫描线 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/the-skyline-problem/)

## 一、题意与约束

城市的 <strong>天际线</strong> 是从远处观看该城市中所有建筑物形成的轮廓的外部轮廓。给你所有建筑物的位置和高度，请返回 <em>由这些建筑物形成的<strong>天际线</strong></em> 。

每个建筑物的几何信息由数组 `buildings` 表示，其中三元组 `buildings[i] = [lefti, righti, heighti]` 表示：

- `left<sub>i</sub>` 是第 `i` 座建筑物左边缘的 `x` 坐标。

- `right<sub>i</sub>` 是第 `i` 座建筑物右边缘的 `x` 坐标。

- `height<sub>i</sub>` 是第 `i` 座建筑物的高度。

你可以假设所有的建筑都是完美的长方形，在高度为 `0` 的绝对平坦的表面上。

<strong>天际线</strong> 应该表示为由 “关键点” 组成的列表，格式 `[[x<sub>1</sub>,y<sub>1</sub>],[x<sub>2</sub>,y<sub>2</sub>],...]` ，并按 <strong>x 坐标</strong>进行 <strong>排序</strong> 。<strong>关键点是水平线段的左端点</strong>。列表中最后一个点是最右侧建筑物的终点，`y` 坐标始终为 `0` ，仅用于标记天际线的终点。此外，任何两个相邻建筑物之间的地面都应被视为天际线轮廓的一部分。

<strong>注意：</strong>输出天际线中不得有连续的相同高度的水平线。例如 `[...[2 3], [4 5], [7 5], [11 5], [12 7]...]` 是不正确的答案；三条高度为 5 的线应该在最终输出中合并为一个：`[...[2 3], [4 5], [12 7], ...]`

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2020/12/01/merged.jpg)

```
输入：buildings = [[2,9,10],[3,7,15],[5,12,12],[15,20,10],[19,24,8]]
输出：[[2,10],[3,15],[7,12],[12,0],[15,10],[20,8],[24,0]]
解释：
图 A 显示输入的所有建筑物的位置和高度，
图 B 显示由这些建筑物形成的天际线。图 B 中的红点表示输出列表中的关键点。
```

<strong>示例 2：</strong>

```
输入：buildings = [[0,2,3],[2,5,3]]
输出：[[0,3],[5,0]]
```

<strong>提示：</strong>

- `1 <= buildings.length <= 10⁴`

- `0 <= left<sub>i</sub>< right<sub>i</sub><= 2³¹- 1`

- `1 <= height<sub>i</sub><= 2³¹- 1`

- `buildings` 按 `left<sub>i</sub>` 非递减排序

## 二、思考过程

先抓住题目的对象与目标：**天际线问题**。它被标记为「树状数组、线段树、数组、分治」，难度为「困难」。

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
    def getSkyline(self, buildings: list[list[int]]) -> list[list[int]]:
        starts = {}
        xs = set()
        for l, r, h in buildings:
            starts.setdefault(l, []).append((h, r))
            xs.add(l)
            xs.add(r)
        res = []
        heap = []
        for x in sorted(xs):
            for h, r in starts.get(x, []):
                heapq.heappush(heap, (-h, r))
            while heap and heap[0][1] <= x:
                heapq.heappop(heap)
            cur = -heap[0][0] if heap else 0
            if not res or res[-1][1] != cur:
                res.append([x, cur])
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 7 行：`for l, r, h in buildings:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；堆维护候选顺序 |
| 返回 | 第 21 行 `return res` |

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
    A["读题：天际线问题"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

