---
title: "2049. 统计最高分的节点数目"
problem_id: "2049"
slug: "count-nodes-with-the-highest-score"
difficulty: "中等"
category: "动态规划"
tags: ["树", "深度优先搜索", "数组", "二叉树", "树形 DP"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-nodes-with-the-highest-score/"
generated: "2026-12-05"
---

# 2049. 统计最高分的节点数目

> **难度**：中等　**主题**：树 · 深度优先搜索 · 数组 · 二叉树 · 树形 DP　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-nodes-with-the-highest-score/)

## 一、题意与约束

给你一棵根节点为 `0` 的 <strong>二叉树</strong> ，它总共有 `n` 个节点，节点编号为 `0` 到 `n - 1` 。同时给你一个下标从 <strong>0</strong> 开始的整数数组 `parents` 表示这棵树，其中 `parents[i]` 是节点 `i` 的父节点。由于节点 `0` 是根，所以 `parents[0] == -1` 。

一个子树的 <strong>大小</strong> 为这个子树内节点的数目。每个节点都有一个与之关联的 <strong>分数</strong> 。求出某个节点分数的方法是，将这个节点和与它相连的边全部 <strong>删除</strong> ，剩余部分是若干个 <strong>非空</strong> 子树，这个节点的 <strong>分数</strong> 为所有这些子树 <strong>大小的乘积</strong> 。

请你返回有 <strong>最高得分</strong> 节点的 <strong>数目</strong> 。

<strong>示例 1:</strong>

![example-1](https://assets.leetcode.com/uploads/2021/10/03/example-1.png)

```
输入：parents = [-1,2,0,2,0]
输出：3
解释：
- 节点 0 的分数为：3 * 1 = 3
- 节点 1 的分数为：4 = 4
- 节点 2 的分数为：1 * 1 * 2 = 2
- 节点 3 的分数为：4 = 4
- 节点 4 的分数为：4 = 4
最高得分为 4 ，有三个节点得分为 4 （分别是节点 1，3 和 4 ）。
```

<strong>示例 2：</strong>

![example-2](https://assets.leetcode.com/uploads/2021/10/03/example-2.png)

```
输入：parents = [-1,2,0]
输出：2
解释：
- 节点 0 的分数为：2 = 2
- 节点 1 的分数为：2 = 2
- 节点 2 的分数为：1 * 1 = 1
最高分数为 2 ，有两个节点分数为 2 （分别为节点 0 和 1 ）。
```

<strong>提示：</strong>

- `n == parents.length`

- `2 <= n <= 10⁵`

- `parents[0] == -1`

- 对于 `i != 0` ，有 `0 <= parents[i] <= n - 1`

- `parents` 表示一棵二叉树。

## 二、思考过程

先抓住题目的对象与目标：**统计最高分的节点数目**。它被标记为「树、深度优先搜索、数组、二叉树」，难度为「中等」。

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
    def countHighestScoreNodes(self, parents):
        n=len(parents)
        ch=[[] for _ in range(n)]
        for i,p in enumerate(parents):
            if p!=-1: ch[p].append(i)
        sz=[1]*n
        order=[0]; i=0
        while i<len(order):
            u=order[i]; i+=1
            for v in ch[u]: order.append(v)
        for u in reversed(order):
            for v in ch[u]: sz[u]+=sz[v]
        best=-1; cnt=0
        for u in range(n):
            sc=1
            for v in ch[u]: sc*=sz[v]
            rest=n-sz[u]
            if rest>0: sc*=rest
            if sc>best: best=sc; cnt=1
            elif sc==best: cnt+=1
        return cnt
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 4 行：`ch=[[] for _ in range(n)]` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 22 行 `return cnt` |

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
    A["读题：统计最高分的节点数目"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

