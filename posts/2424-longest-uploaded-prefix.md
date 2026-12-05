---
title: "2424. 最长上传前缀"
problem_id: "2424"
slug: "longest-uploaded-prefix"
difficulty: "中等"
category: "图论"
tags: ["并查集", "设计", "树状数组", "线段树", "哈希表", "二分查找", "有序集合", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/longest-uploaded-prefix/"
generated: "2026-12-05"
---

# 2424. 最长上传前缀

> **难度**：中等　**主题**：并查集 · 设计 · 树状数组 · 线段树 · 哈希表 · 二分查找 · 有序集合 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/longest-uploaded-prefix/)

## 一、题意与约束

给你一个 `n` 个视频的上传序列，每个视频编号为 `1` 到 `n` 之间的 <strong>不同</strong> 数字，你需要依次将这些视频上传到服务器。请你实现一个数据结构，在上传的过程中计算 <strong>最长上传前缀</strong> 。

如果 <strong>闭区间</strong> `1` 到 `i` 之间的视频全部都已经被上传到服务器，那么我们称 `i` 是上传前缀。最长上传前缀指的是符合定义的 `i` 中的 <strong>最大值</strong> 。

请你实现 `LUPrefix` 类：

- `LUPrefix(int n)` 初始化一个 `n` 个视频的流对象。

- `void upload(int video)` 上传 `video` 到服务器。

- `int longest()` 返回上述定义的 <strong>最长上传前缀</strong> 的长度。

<strong>示例 1：</strong>

```
输入：
["LUPrefix", "upload", "longest", "upload", "longest", "upload", "longest"]
[[4], [3], [], [1], [], [2], []]
输出：
[null, null, 0, null, 1, null, 3]

解释：
LUPrefix server = new LUPrefix(4); // 初始化 4个视频的上传流
server.upload(3); // 上传视频 3 。
server.longest(); // 由于视频 1 还没有被上传，最长上传前缀是 0 。
server.upload(1); // 上传视频 1 。
server.longest(); // 前缀 [1] 是最长上传前缀，所以我们返回 1 。
server.upload(2); // 上传视频 2 。
server.longest(); // 前缀 [1,2,3] 是最长上传前缀，所以我们返回 3 。
```

<strong>提示：</strong>

- `1 <= n <= 10⁵`

- `1 <= video <= 10⁵`

- `video` 中所有值 <strong>互不相同</strong> 。

- `upload` 和 `longest` <strong>总调用</strong> 次数至多不超过 `2 * 10⁵` 次。

- 至少会调用 `longest` 一次。

## 二、思考过程

先抓住题目的对象与目标：**最长上传前缀**。它被标记为「并查集、设计、树状数组、线段树」，难度为「中等」。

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
class LUPrefix:

    def __init__(self, n: int):
        self.uploaded = set()
        self.long = 0

    def upload(self, video: int) -> None:
        self.uploaded.add(video)
        while self.long + 1 in self.uploaded:
            self.long += 1

    def longest(self) -> int:
        return self.long

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 9 行：`while self.long + 1 in self.uploaded:` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 13 行 `return self.long` |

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
    A["读题：最长上传前缀"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

