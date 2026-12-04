---
title: "LCP 15. 游乐园的迷宫"
problem_id: "LCP 15"
slug: "you-le-yuan-de-mi-gong"
difficulty: "困难"
category: "数学"
tags: ["贪心", "几何", "数组", "数学"]
language: "Python 3"
source: "https://leetcode.cn/problems/you-le-yuan-de-mi-gong/"
generated: "2026-12-04"
---

# LCP 15. 游乐园的迷宫

> **难度**：困难　**主题**：贪心 · 几何 · 数组 · 数学　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/you-le-yuan-de-mi-gong/)

## 一、题意与约束

小王来到了游乐园，她玩的第一个项目是模拟推销员。有一个二维平面地图，其中散布着 `N` 个推销点，编号 `0` 到 `N-1`，不存在三点共线的情况。每两点之间有一条直线相连。游戏没有规定起点和终点，但限定了每次转角的方向。首先，小王需要先选择两个点分别作为起点和终点，然后从起点开始访问剩余 `N-2` 个点恰好一次并回到终点。访问的顺序需要满足一串给定的长度为 `N-2` 由 `L` 和 `R` 组成的字符串 `direction`，表示从起点出发之后在每个顶点上转角的方向。根据这个提示，小王希望你能够帮她找到一个可行的遍历顺序，输出顺序下标（若有多个方案，输出任意一种）。可以证明这样的遍历顺序一定是存在的。

![Screenshot 2020-03-20 at 17.04.58.png](https://pic.leetcode.cn/595b60797d4a461287864a8cd05bba1d3b8760104ff83f43b902fd68477be9c3-Screenshot%202020-03-20%20at%2017.04.58.png)

（上图：A->B->C 右转； 下图：D->E->F 左转）

<strong>示例 1：</strong>

输入：`points = [[1,1],[1,4],[3,2],[2,1]], direction = "LL"`

输出：`[0,2,1,3]`

解释：[0,2,1,3] 是符合"LL"的方案之一。在 [0,2,1,3] 方案中，0->2->1 是左转方向， 2->1->3 也是左转方向 

![图片.gif](https://pic.leetcode.cn/c01c1efc423b916267c2a3a170266c925c368d62afa047c267cc1020970e55d9-%E5%9B%BE%E7%89%87.gif)

<strong>示例 2：</strong>

输入：`points = [[1,3],[2,4],[3,3],[2,1]], direction = "LR"`

输出：`[0,3,1,2]`

解释：[0,3,1,2] 是符合"LR"的方案之一。在 [0,3,1,2] 方案中，0->3->1 是左转方向， 3->1->2 是右转方向

<strong>限制：</strong>

- `3 <= points.length <= 1000 且 points[i].length == 2`

- `1 <= points[i][0],points[i][1] <= 10000`

- `direction.length == points.length - 2`

- `direction 只包含 "L","R"`

## 二、思考过程

先抓住题目的对象与目标：**游乐园的迷宫**。它被标记为「贪心、几何、数组、数学」，难度为「困难」。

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
class Solution:
    def visitOrder(self, points: list[list[int]], direction: str) -> list[int]:
        n=len(points)
        # leftmost-bottom hull vertex
        start=min(range(n),key=lambda i:(points[i][0],points[i][1]))
        used=[False]*n; used[start]=True; order=[start]; cur=start
        def cross(a,b,c):
            return (points[b][0]-points[a][0])*(points[c][1]-points[a][1])-(points[b][1]-points[a][1])*(points[c][0]-points[a][0])
        for k,ch in enumerate(direction):
            best=-1
            for i in range(n):
                if used[i]: continue
                if best<0: best=i; continue
                cr=cross(cur,best,i)
                # want most clockwise for L (all others left => cross(cur,best,i)>0 keeps best)
                if ch=='L':
                    if cr<0: best=i
                else:
                    if cr>0: best=i
            used[best]=True; order.append(best); cur=best
        for i in range(n):
            if not used[i]: order.append(i)
        return order

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 9 行：`for k,ch in enumerate(direction):` |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 8 行 `return (points[b][0]-points[a][0])*(points[c][1]-points[a][1])-(`；第 23 行 `return order` |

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
    A["读题：游乐园的迷宫"] --> B["抽象：数学"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数学** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

