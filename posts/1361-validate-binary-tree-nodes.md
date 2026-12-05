---
title: "1361. 验证二叉树"
problem_id: "1361"
slug: "validate-binary-tree-nodes"
difficulty: "中等"
category: "图论"
tags: ["树", "深度优先搜索", "广度优先搜索", "并查集", "图", "二叉树"]
language: "Python 3"
source: "https://leetcode.cn/problems/validate-binary-tree-nodes/"
generated: "2026-12-05"
---

# 1361. 验证二叉树

> **难度**：中等　**主题**：树 · 深度优先搜索 · 广度优先搜索 · 并查集 · 图 · 二叉树　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/validate-binary-tree-nodes/)

## 一、题意与约束

二叉树上有 `n` 个节点，按从 `0` 到 `n - 1` 编号，其中节点 `i` 的两个子节点分别是 `leftChild[i]` 和 `rightChild[i]`。

只有 <strong>所有</strong> 节点能够形成且 <strong>只</strong> 形成 <strong>一颗</strong> 有效的二叉树时，返回 `true`；否则返回 `false`。

如果节点 `i` 没有左子节点，那么 `leftChild[i]` 就等于 `-1`。右子节点也符合该规则。

注意：节点没有值，本问题中仅仅使用节点编号。

<strong>示例 1：</strong>

<strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/02/23/1503_ex1.png)

</strong>

```
输入：n = 4, leftChild = [1,-1,3,-1], rightChild = [2,-1,-1,-1]
输出：true
```

<strong>示例 2：</strong>

<strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/02/23/1503_ex2.png)

</strong>

```
输入：n = 4, leftChild = [1,-1,3,-1], rightChild = [2,3,-1,-1]
输出：false
```

<strong>示例 3：</strong>

<strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/02/23/1503_ex3.png)

</strong>

```
输入：n = 2, leftChild = [1,0], rightChild = [-1,-1]
输出：false
```

<strong>提示：</strong>

- `n == leftChild.length == rightChild.length`

- `1 <= n <= 10⁴`

- `-1 <= leftChild[i], rightChild[i] <= n - 1`

## 二、思考过程

先抓住题目的对象与目标：**验证二叉树**。它被标记为「树、深度优先搜索、广度优先搜索、并查集」，难度为「中等」。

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
    def validateBinaryTreeNodes(self, n, leftChild, rightChild):
        parent = [-1] * n
        for i in range(n):
            for c in (leftChild[i], rightChild[i]):
                if c != -1:
                    if parent[c] != -1:
                        return False
                    parent[c] = i
        roots = [i for i in range(n) if parent[i] == -1]
        if len(roots) != 1:
            return False
        from collections import deque
        q = deque([roots[0]])
        cnt = 0
        while q:
            u = q.popleft()
            cnt += 1
            for c in (leftChild[u], rightChild[u]):
                if c != -1:
                    q.append(c)
        return cnt == n

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 4 行：`for i in range(n):` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 队列控制搜索顺序 |
| 返回 | 第 8 行 `return False`；第 12 行 `return False` |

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
    A["读题：验证二叉树"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

