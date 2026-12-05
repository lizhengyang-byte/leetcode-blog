---
title: "2271. 毯子覆盖的最多白色砖块数"
problem_id: "2271"
slug: "maximum-white-tiles-covered-by-a-carpet"
difficulty: "中等"
category: "二分查找"
tags: ["贪心", "数组", "二分查找", "前缀和", "排序", "滑动窗口"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-white-tiles-covered-by-a-carpet/"
generated: "2026-12-05"
---

# 2271. 毯子覆盖的最多白色砖块数

> **难度**：中等　**主题**：贪心 · 数组 · 二分查找 · 前缀和 · 排序 · 滑动窗口　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-white-tiles-covered-by-a-carpet/)

## 一、题意与约束

给你一个二维整数数组 `tiles` ，其中 `tiles[i] = [l<sub>i</sub>, r<sub>i</sub>]` ，表示所有在 `l<sub>i</sub><= j <= r<sub>i</sub>` 之间的每个瓷砖位置 `j` 都被涂成了白色。

同时给你一个整数 `carpetLen` ，表示可以放在 <strong>任何位置</strong> 的一块毯子的长度。

请你返回使用这块毯子，<strong>最多</strong> 可以盖住多少块白色瓷砖。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/03/25/example1drawio3.png)

```
输入：tiles = [[1,5],[10,11],[12,18],[20,25],[30,32]], carpetLen = 10
输出：9
解释：将毯子从瓷砖 10 开始放置。
总共覆盖 9 块瓷砖，所以返回 9 。
注意可能有其他方案也可以覆盖 9 块瓷砖。
可以看出，瓷砖无法覆盖超过 9 块瓷砖。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/03/24/example2drawio.png)

```
输入：tiles = [[10,11],[1,1]], carpetLen = 2
输出：2
解释：将毯子从瓷砖 10 开始放置。
总共覆盖 2 块瓷砖，所以我们返回 2 。
```

<strong>提示：</strong>

- `1 <= tiles.length <= 5 * 10⁴`

- `tiles[i].length == 2`

- `1 <= l<sub>i</sub><= r<sub>i</sub><= 10⁹`

- `1 <= carpetLen <= 10⁹`

- `tiles` 互相 <strong>不会重叠</strong> 。

## 二、思考过程

先抓住题目的对象与目标：**毯子覆盖的最多白色砖块数**。它被标记为「贪心、数组、二分查找、前缀和」，难度为「中等」。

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
class Solution:
    def maximumWhiteTiles(self, tiles, carpetLen):
        tiles.sort()
        m = len(tiles)
        pref = [0] * (m + 1)
        for i, (l, r) in enumerate(tiles):
            pref[i + 1] = pref[i] + (r - l + 1)
        j = 0
        ans = 0
        for i in range(m):
            end = tiles[i][0] + carpetLen - 1
            while j < m and tiles[j][1] <= end:
                j += 1
            total = pref[j] - pref[i]
            if j < m:
                total += max(0, end - tiles[j][0] + 1)
            ans = max(ans, total)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 6 行：`for i, (l, r) in enumerate(tiles):` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 18 行 `return ans` |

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
    A["读题：毯子覆盖的最多白色砖块数"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

