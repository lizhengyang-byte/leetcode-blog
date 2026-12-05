---
title: "352. 将数据流变为多个不相交区间"
problem_id: "352"
slug: "data-stream-as-disjoint-intervals"
difficulty: "困难"
category: "图论"
tags: ["并查集", "设计", "哈希表", "二分查找", "数据流", "有序集合"]
language: "Python 3"
source: "https://leetcode.cn/problems/data-stream-as-disjoint-intervals/"
generated: "2026-12-05"
---

# 352. 将数据流变为多个不相交区间

> **难度**：困难　**主题**：并查集 · 设计 · 哈希表 · 二分查找 · 数据流 · 有序集合　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/data-stream-as-disjoint-intervals/)

## 一、题意与约束

给你一个由非负整数组成的数据流输入 `a<sub>1</sub>, a<sub>2</sub>, ..., a<sub>n</sub>`，请你将目前为止看到的数字汇总为一组不相交的区间列表。

实现 `SummaryRanges` 类：

- `SummaryRanges()` 初始化一个空的数据流对象。

- `void addNum(int value)` 将整数 `value` 添加到数据流中。

- `int[][] getIntervals()` 返回当前数据流中的整数汇总为一组不相交的区间列表 `[start<sub>i</sub>, end<sub>i</sub>]`。答案应按 `start<sub>i</sub>` 升序排序。

<strong>示例 1：</strong>

```
输入
["SummaryRanges", "addNum", "getIntervals", "addNum", "getIntervals", "addNum", "getIntervals", "addNum", "getIntervals", "addNum", "getIntervals"]
[[], [1], [], [3], [], [7], [], [2], [], [6], []]
输出
[null, null, [[1, 1]], null, [[1, 1], [3, 3]], null, [[1, 1], [3, 3], [7, 7]], null, [[1, 3], [7, 7]], null, [[1, 3], [6, 7]]]

解释
SummaryRanges summaryRanges = new SummaryRanges();
summaryRanges.addNum(1); // arr = [1]
summaryRanges.getIntervals(); // 返回 [[1, 1]]
summaryRanges.addNum(3); // arr = [1, 3]
summaryRanges.getIntervals(); // 返回 [[1, 1], [3, 3]]
summaryRanges.addNum(7); // arr = [1, 3, 7]
summaryRanges.getIntervals(); // 返回 [[1, 1], [3, 3], [7, 7]]
summaryRanges.addNum(2); // arr = [1, 2, 3, 7]
summaryRanges.getIntervals(); // 返回 [[1, 3], [7, 7]]
summaryRanges.addNum(6); // arr = [1, 2, 3, 6, 7]
summaryRanges.getIntervals(); // 返回 [[1, 3], [6, 7]]
```

<strong>提示：</strong>

- `0 <= value <= 10⁴`

- 最多会调用 `addNum` 和 `getIntervals` 方法 `3 * 10⁴` 次。

- 最多会调用 `getIntervals` 方法 `10²` 次。

<strong>进阶：</strong>如果存在大量合并，并且与数据流的大小相比，不相交区间的数量很小，该怎么办?

## 二、思考过程

先抓住题目的对象与目标：**将数据流变为多个不相交区间**。它被标记为「并查集、设计、哈希表、二分查找」，难度为「困难」。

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
class SummaryRanges:

    def __init__(self):
        self.seen = set()

    def addNum(self, value: int) -> None:
        self.seen.add(value)

    def getIntervals(self) -> list[list[int]]:
        res = []
        for x in sorted(self.seen):
            if res and x == res[-1][1] + 1:
                res[-1][1] = x
            else:
                res.append([x, x])
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 11 行：`for x in sorted(self.seen):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 16 行 `return res` |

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
    A["读题：将数据流变为多个不相交区间"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

