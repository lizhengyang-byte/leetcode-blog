---
title: "2101. 引爆最多的炸弹"
problem_id: "2101"
slug: "detonate-the-maximum-bombs"
difficulty: "中等"
category: "图论"
tags: ["深度优先搜索", "广度优先搜索", "图", "几何", "数组", "数学"]
language: "Python 3"
source: "https://leetcode.cn/problems/detonate-the-maximum-bombs/"
generated: "2026-12-04"
---

# 2101. 引爆最多的炸弹

> **难度**：中等　**主题**：深度优先搜索 · 广度优先搜索 · 图 · 几何 · 数组 · 数学　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/detonate-the-maximum-bombs/)

## 一、题意与约束

给你一个炸弹列表。一个炸弹的 <strong>爆炸范围</strong> 定义为以炸弹为圆心的一个圆。

炸弹用一个下标从 <strong>0</strong> 开始的二维整数数组 `bombs` 表示，其中 `bombs[i] = [x<sub>i</sub>, y<sub>i</sub>, r<sub>i</sub>]` 。`x<sub>i</sub>` 和 `y<sub>i</sub>` 表示第 `i` 个炸弹的 X 和 Y 坐标，`r<sub>i</sub>` 表示爆炸范围的 <strong>半径</strong> 。

你需要选择引爆 <strong>一个</strong>炸弹。当这个炸弹被引爆时，<strong>所有</strong> 在它爆炸范围内的炸弹都会被引爆，这些炸弹会进一步将它们爆炸范围内的其他炸弹引爆。

给你数组 `bombs` ，请你返回在引爆 <strong>一个</strong> 炸弹的前提下，<strong>最多</strong> 能引爆的炸弹数目。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/11/06/desmos-eg-3.png)

```
输入：bombs = [[2,1,3],[6,1,4]]
输出：2
解释：
上图展示了 2 个炸弹的位置和爆炸范围。
如果我们引爆左边的炸弹，右边的炸弹不会被影响。
但如果我们引爆右边的炸弹，两个炸弹都会爆炸。
所以最多能引爆的炸弹数目是 max(1, 2) = 2 。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/11/06/desmos-eg-2.png)

```
输入：bombs = [[1,1,5],[10,10,5]]
输出：1
解释：
引爆任意一个炸弹都不会引爆另一个炸弹。所以最多能引爆的炸弹数目为 1 。
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/11/07/desmos-eg1.png)

```
输入：bombs = [[1,2,3],[2,3,1],[3,4,2],[4,5,3],[5,6,4]]
输出：5
解释：
最佳引爆炸弹为炸弹 0 ，因为：
- 炸弹 0 引爆炸弹 1 和 2 。红色圆表示炸弹 0 的爆炸范围。
- 炸弹 2 引爆炸弹 3 。蓝色圆表示炸弹 2 的爆炸范围。
- 炸弹 3 引爆炸弹 4 。绿色圆表示炸弹 3 的爆炸范围。
所以总共有 5 个炸弹被引爆。
```

<strong>提示：</strong>

- `1 <= bombs.length <= 100`

- `bombs[i].length == 3`

- `1 <= x<sub>i</sub>, y<sub>i</sub>, r<sub>i</sub><= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**引爆最多的炸弹**。它被标记为「深度优先搜索、广度优先搜索、图、几何」，难度为「中等」。

第一层思考：把元素间关系写成边，问题就从“枚举组合”转为“在图上传播信息”。先确认是有向/无向、带权/无权，再选择遍历、最短路或连通性工具。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **图论**。形式化建模如下：

图 $G=(V,E)$，边权 $w:E\to\mathbb{R}$。BFS 按层扩展，满足
$$dist[v]=dist[u]+1,\quad (u,v)\in E,$$
得到无权图最短路；带权非负边使用 Dijkstra 的松弛
$$dist[v]=\min(dist[v],dist[u]+w(u,v)).$$
连通分量则等价于顶点集上的等价关系。

![图论结构示意图](../assets/diagrams/graph.svg)

*图：图模型：顶点是对象，边是关系或代价。*

## 四、算法设计

1. 建图并确定边权
2. 选择 BFS/DFS/最短路
3. 维护距离或访问标记
4. 汇总连通块或目标点

## 五、代码实现

```python3
class Solution:
    def maximumDetonation(self, bombs):
        n = len(bombs)
        def reach(i):
            seen = {i}
            stack = [i]
            while stack:
                j = stack.pop()
                xj, yj, rj = bombs[j]
                for k in range(n):
                    if k not in seen:
                        x, y, _ = bombs[k]
                        if (x - xj) ** 2 + (y - yj) ** 2 <= rj * rj:
                            seen.add(k)
                            stack.append(k)
            return len(seen)
        return max(reach(i) for i in range(n))

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 7 行：`while stack:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；栈保存待处理状态 |
| 返回 | 第 16 行 `return len(seen)`；第 17 行 `return max(reach(i) for i in range(n))` |

代码的骨架是“维护 图论 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

BFS 按距离分层，首次到达即最短；Dijkstra 每次取出当前最小未确定点，非负边保证其距离不再被改进。

## 八、复杂度分析

- **时间**：O(|V| + |E|)（BFS/DFS）或 O(|E| log |V|)（最短路）
- **空间**：O(|V| + |E|)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 重边与自环
- 节点编号 0/1 基准
- 非连通图

## 十、算法地图

```mermaid
flowchart LR
    A["读题：引爆最多的炸弹"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

