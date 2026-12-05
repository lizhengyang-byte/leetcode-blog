---
title: "1311. 获取你好友已观看的视频"
problem_id: "1311"
slug: "get-watched-videos-by-your-friends"
difficulty: "中等"
category: "图论"
tags: ["广度优先搜索", "图", "数组", "哈希表", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/get-watched-videos-by-your-friends/"
generated: "2026-12-05"
---

# 1311. 获取你好友已观看的视频

> **难度**：中等　**主题**：广度优先搜索 · 图 · 数组 · 哈希表 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/get-watched-videos-by-your-friends/)

## 一、题意与约束

有 `n` 个人，每个人都有一个 `0` 到 `n-1` 的唯一 <em>id</em> 。

给你数组 `watchedVideos` 和 `friends` ，其中 `watchedVideos[i]` 和 `friends[i]` 分别表示 `id = i` 的人观看过的视频列表和他的好友列表。

Level <strong>1</strong> 的视频包含所有你好友观看过的视频，level <strong>2</strong> 的视频包含所有你好友的好友观看过的视频，以此类推。一般的，Level 为 <strong>k</strong> 的视频包含所有从你出发，最短距离为 <strong>k</strong> 的好友观看过的视频。

给定你的 `id` 和一个 `level` 值，请你找出所有指定 `level` 的视频，并将它们按观看频率升序返回。如果有频率相同的视频，请将它们按字母顺序从小到大排列。

<strong>示例 1：</strong>

<strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/01/03/leetcode_friends_1.png)

</strong>

```
输入：watchedVideos = [["A","B"],["C"],["B","C"],["D"]], friends = [[1,2],[0,3],[0,3],[1,2]], id = 0, level = 1
输出：["B","C"] 
解释：
你的 id 为 0（绿色），你的朋友包括（黄色）：
id 为 1 -> watchedVideos = ["C"] 
id 为 2 -> watchedVideos = ["B","C"] 
你朋友观看过视频的频率为：
B -> 1 
C -> 2
```

<strong>示例 2：</strong>

<strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/01/03/leetcode_friends_2.png)

</strong>

```
输入：watchedVideos = [["A","B"],["C"],["B","C"],["D"]], friends = [[1,2],[0,3],[0,3],[1,2]], id = 0, level = 2
输出：["D"]
解释：
你的 id 为 0（绿色），你朋友的朋友只有一个人，他的 id 为 3（黄色）。
```

<strong>提示：</strong>

- `n == watchedVideos.length == friends.length`

- `2 <= n <= 100`

- `1 <= watchedVideos[i].length <= 100`

- `1 <= watchedVideos[i][j].length <= 8`

- `0 <= friends[i].length < n`

- `0 <= friends[i][j] < n`

- `0 <= id < n`

- `1 <= level < n`

- 如果 `friends[i]` 包含 `j` ，那么 `friends[j]` 包含 `i`

## 二、思考过程

先抓住题目的对象与目标：**获取你好友已观看的视频**。它被标记为「广度优先搜索、图、数组、哈希表」，难度为「中等」。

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
    def watchedVideosByFriends(self, watchedVideos, friends, id, level):
        from collections import deque, Counter
        q = deque([(id, 0)])
        seen = {id}
        people = []
        while q:
            u, d = q.popleft()
            if d == level:
                people.append(u)
                continue
            for v in friends[u]:
                if v not in seen:
                    seen.add(v)
                    q.append((v, d + 1))
        cnt = Counter()
        for p in people:
            for mv in watchedVideos[p]:
                cnt[mv] += 1
        return [k for k, _ in sorted(cnt.items(), key=lambda x: (x[1], x[0]))]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 7 行：`while q:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；队列控制搜索顺序 |
| 返回 | 第 20 行 `return [k for k, _ in sorted(cnt.items(), key=lambda x: (x[1], x` |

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
    A["读题：获取你好友已观看的视频"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

