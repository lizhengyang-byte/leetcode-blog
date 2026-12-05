---
title: "1916. 统计为蚁群构筑房间的不同顺序"
problem_id: "1916"
slug: "count-ways-to-build-rooms-in-an-ant-colony"
difficulty: "困难"
category: "动态规划"
tags: ["树", "深度优先搜索", "图", "拓扑排序", "数组", "数学", "动态规划", "组合数学", "树形 DP", "费马小定理"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-ways-to-build-rooms-in-an-ant-colony/"
generated: "2026-12-05"
---

# 1916. 统计为蚁群构筑房间的不同顺序

> **难度**：困难　**主题**：树 · 深度优先搜索 · 图 · 拓扑排序 · 数组 · 数学 · 动态规划 · 组合数学　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-ways-to-build-rooms-in-an-ant-colony/)

## 一、题意与约束

你是一只蚂蚁，负责为蚁群构筑 `n` 间编号从 `0` 到 `n-1` 的新房间。给你一个 <strong>下标从 0 开始</strong> 且长度为 `n` 的整数数组 `prevRoom` 作为扩建计划。其中，`prevRoom[i]` 表示在构筑房间 `i` 之前，你必须先构筑房间 `prevRoom[i]` ，并且这两个房间必须 <strong>直接</strong> 相连。房间 `0` 已经构筑完成，所以 `prevRoom[0] = -1` 。扩建计划中还有一条硬性要求，在完成所有房间的构筑之后，从房间 `0` 可以访问到每个房间。

你一次只能构筑 <strong>一个</strong> 房间。你可以在 <strong>已经构筑好的</strong> 房间之间自由穿行，只要这些房间是 <strong>相连的</strong> 。如果房间 `prevRoom[i]` 已经构筑完成，那么你就可以构筑房间 `i`。

返回你构筑所有房间的 <strong>不同顺序的数目</strong> 。由于答案可能很大，请返回对 `10⁹+ 7` <strong>取余</strong> 的结果。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/06/19/d1.JPG)

```
输入：prevRoom = [-1,0,1]
输出：1
解释：仅有一种方案可以完成所有房间的构筑：0 → 1 → 2
```

<strong>示例 2：</strong>

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/06/19/d2.JPG)

</strong>

```
输入：prevRoom = [-1,0,0,1,2]
输出：6
解释：
有 6 种不同顺序：
0 → 1 → 3 → 2 → 4
0 → 2 → 4 → 1 → 3
0 → 1 → 2 → 3 → 4
0 → 1 → 2 → 4 → 3
0 → 2 → 1 → 3 → 4
0 → 2 → 1 → 4 → 3
```

<strong>提示：</strong>

- `n == prevRoom.length`

- `2 <= n <= 10⁵`

- `prevRoom[0] == -1`

- 对于所有的 `1 <= i < n` ，都有 `0 <= prevRoom[i] < n`

- 题目保证所有房间都构筑完成后，从房间 `0` 可以访问到每个房间

## 二、思考过程

先抓住题目的对象与目标：**统计为蚁群构筑房间的不同顺序**。它被标记为「树、深度优先搜索、图、拓扑排序」，难度为「困难」。

第一层思考：把“求一个最优值/方案数”转成“求一组状态的值”。先确定最后一步从哪里来，再倒推状态转移；用表格保存重叠子问题的答案，避免重复搜索。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **动态规划**。形式化建模如下：

设状态集合为 $S$，$dp[s]$ 表示到达状态 $s$ 的最优值或方案数。转移写作
$$dp[s]=\operatorname*{opt}_{t\in \operatorname{pre}(s)}\lbrace dp[t]\oplus w(t,s)\rbrace,$$
其中 $\operatorname{pre}(s)$ 是前驱集合，$\oplus$ 依题意取加、取最小或计数相加。初始状态满足 $dp[s_0]=base$，最终答案是目标状态的值。

![动态规划结构示意图](../assets/diagrams/dp.svg)

*图：状态依赖图：先算前驱，再算当前状态。*

## 四、算法设计

1. 定义状态与答案的对应关系
2. 写出转移方程和初值
3. 按依赖顺序递推
4. 从目标状态取答案

## 五、代码实现

```python3
class Solution:
    def waysToBuildRooms(self, prevRoom):
        MOD=10**9+7
        n=len(prevRoom)
        ch=[[] for _ in range(n)]
        for i in range(1,n): ch[prevRoom[i]].append(i)
        sz=[1]*n
        order=[]; st=[0]
        while st:
            u=st.pop(); order.append(u); st.extend(ch[u])
        for u in reversed(order):
            for v in ch[u]: sz[u]+=sz[v]
        fact=[1]*(n+1)
        for i in range(1,n+1): fact[i]=fact[i-1]*i%MOD
        ans=fact[n]
        for i in range(n): ans=ans*pow(sz[i],MOD-2,MOD)%MOD
        return ans
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 5 行：`ch=[[] for _ in range(n)]` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 17 行 `return ans` |

代码的骨架是“维护 动态规划 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

归纳假设：所有前驱状态的最优值已正确。转移枚举了到达当前状态的最后一步，故不漏解；取最优或计数相加保持最优性/计数完备性。

## 八、复杂度分析

- **时间**：O(状态数 × 单状态转移数)，常见为 O(n)、O(n²) 或 O(n·W)
- **空间**：O(状态数)，可用滚动数组压缩

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 初始化是否覆盖空状态/长度为 1 的状态
- 转移顺序是否保证前驱先算
- 答案取最大值还是计数相加

## 十、算法地图

```mermaid
flowchart LR
    A["读题：统计为蚁群构筑房间的不同顺序"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

