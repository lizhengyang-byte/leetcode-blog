---
title: "1889. 装包裹的最小浪费空间"
problem_id: "1889"
slug: "minimum-space-wasted-from-packaging"
difficulty: "困难"
category: "二分查找"
tags: ["数组", "二分查找", "前缀和", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-space-wasted-from-packaging/"
generated: "2026-12-05"
---

# 1889. 装包裹的最小浪费空间

> **难度**：困难　**主题**：数组 · 二分查找 · 前缀和 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-space-wasted-from-packaging/)

## 一、题意与约束

给你 `n` 个包裹，你需要把它们装在箱子里，<strong>每个箱子装一个包裹</strong>。总共有 `m` 个供应商提供 <strong>不同尺寸</strong> 的箱子（每个规格都有无数个箱子）。如果一个包裹的尺寸 <strong>小于等于</strong> 一个箱子的尺寸，那么这个包裹就可以放入这个箱子之中。

包裹的尺寸用一个整数数组 `packages` 表示，其中 `packages[i]` 是第 `i` 个包裹的尺寸。供应商用二维数组 `boxes` 表示，其中 `boxes[j]` 是第 `j` 个供应商提供的所有箱子尺寸的数组。

你想要选择 <strong>一个供应商</strong> 并只使用该供应商提供的箱子，使得 <strong>总浪费空间最小</strong> 。对于每个装了包裹的箱子，我们定义 <strong>浪费的</strong> 空间等于 `箱子的尺寸 - 包裹的尺寸` 。<strong>总浪费空间</strong> 为 <strong>所有</strong> 箱子中浪费空间的总和。

- 比方说，如果你想要用尺寸数组为 `[4,8]` 的箱子装下尺寸为 `[2,3,5]` 的包裹，你可以将尺寸为 `2` 和 `3` 的两个包裹装入两个尺寸为 `4` 的箱子中，同时把尺寸为 `5` 的包裹装入尺寸为 `8` 的箱子中。总浪费空间为 `(4-2) + (4-3) + (8-5) = 6` 。

请你选择 <strong>最优</strong> 箱子供应商，使得 <strong>总浪费空间最小</strong> 。如果 <strong>无法</strong> 将所有包裹放入箱子中，请你返回 `-1` 。由于答案可能会 <strong>很大</strong> ，请返回它对<strong></strong>`10⁹+ 7` <strong>取余</strong> 的结果。

<strong>示例 1：</strong>

```
输入：packages = [2,3,5], boxes = [[4,8],[2,8]]
输出：6
解释：选择第一个供应商最优，用两个尺寸为 4 的箱子和一个尺寸为 8 的箱子。
总浪费空间为 (4-2) + (4-3) + (8-5) = 6 。
```

<strong>示例 2：</strong>

```
输入：packages = [2,3,5], boxes = [[1,4],[2,3],[3,4]]
输出：-1
解释：没有箱子能装下尺寸为 5 的包裹。
```

<strong>示例 3：</strong>

```
输入：packages = [3,5,8,10,11,12], boxes = [[12],[11,9],[10,5,14]]
输出：9
解释：选择第三个供应商最优，用两个尺寸为 5 的箱子，两个尺寸为 10 的箱子和两个尺寸为 14 的箱子。
总浪费空间为 (5-3) + (5-5) + (10-8) + (10-10) + (14-11) + (14-12) = 9 。
```

<strong>提示：</strong>

- `n == packages.length`

- `m == boxes.length`

- `1 <= n <= 10⁵`

- `1 <= m <= 10⁵`

- `1 <= packages[i] <= 10⁵`

- `1 <= boxes[j].length <= 10⁵`

- `1 <= boxes[j][k] <= 10⁵`

- `sum(boxes[j].length) <= 10⁵`

- `boxes[j]` 中的元素 <strong>互不相同</strong> 。

## 二、思考过程

先抓住题目的对象与目标：**装包裹的最小浪费空间**。它被标记为「数组、二分查找、前缀和、排序」，难度为「困难」。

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
    def minWastedSpace(self, packages, boxes):
        packages.sort(); tot=sum(packages)
        best=None; MOD=10**9+7
        for bs in boxes:
            bs.sort()
            if bs[-1]<packages[-1]: continue
            s=0; prev=0
            for b in bs:
                idx=bisect.bisect_right(packages,b)
                if idx>prev:
                    s+=b*(idx-prev); prev=idx
                if prev==len(packages): break
            w=s-tot
            if best is None or w<best: best=w
        return -1 if best is None else best%MOD
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 6 行：`for bs in boxes:` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 17 行 `return -1 if best is None else best%MOD` |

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
    A["读题：装包裹的最小浪费空间"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

