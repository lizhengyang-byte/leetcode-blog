---
title: "2334. 元素值大于变化阈值的子数组"
problem_id: "2334"
slug: "subarray-with-elements-greater-than-varying-threshold"
difficulty: "困难"
category: "图论"
tags: ["栈", "并查集", "数组", "单调栈"]
language: "Python 3"
source: "https://leetcode.cn/problems/subarray-with-elements-greater-than-varying-threshold/"
generated: "2026-12-04"
---

# 2334. 元素值大于变化阈值的子数组

> **难度**：困难　**主题**：栈 · 并查集 · 数组 · 单调栈　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/subarray-with-elements-greater-than-varying-threshold/)

## 一、题意与约束

给你一个整数数组 `nums` 和一个整数 `threshold` 。

找到长度为 `k` 的 `nums` 子数组，满足数组中 <strong>每个</strong> 元素都 <strong>大于</strong> `threshold / k` 。

请你返回满足要求的 <strong>任意</strong> 子数组的 <strong>大小</strong> 。如果没有这样的子数组，返回 `-1` 。

<strong>子数组</strong> 是数组中一段连续非空的元素序列。

<strong>示例 1：</strong>

```
输入：nums = [1,3,4,3,1], threshold = 6
输出：3
解释：子数组 [3,4,3] 大小为 3 ，每个元素都大于 6 / 3 = 2 。
注意这是唯一合法的子数组。
```

<strong>示例 2：</strong>

```
输入：nums = [6,5,6,5,8], threshold = 7
输出：1
解释：子数组 [8] 大小为 1 ，且 8 > 7 / 1 = 7 。所以返回 1 。
注意子数组 [6,5] 大小为 2 ，每个元素都大于 7 / 2 = 3.5 。
类似的，子数组 [6,5,6] ，[6,5,6,5] ，[6,5,6,5,8] 都是符合条件的子数组。
所以返回 2, 3, 4 和 5 都可以。
```

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `1 <= nums[i], threshold <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**元素值大于变化阈值的子数组**。它被标记为「栈、并查集、数组、单调栈」，难度为「困难」。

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
    def validSubarraySize(self, nums: list[int], threshold: int) -> int:
        n = len(nums)
        left = [-1] * n
        st = []
        for i in range(n):
            while st and nums[st[-1]] >= nums[i]:
                st.pop()
            left[i] = st[-1] if st else -1
            st.append(i)
        right = [n] * n
        st = []
        for i in range(n - 1, -1, -1):
            while st and nums[st[-1]] >= nums[i]:
                st.pop()
            right[i] = st[-1] if st else n
            st.append(i)
        best = -1
        for i in range(n):
            span = right[i] - left[i] - 1
            need = threshold // nums[i] + 1
            if need <= span and (best < 0 or need < best):
                best = need
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 7 行：`for i in range(n):` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 25 行 `return best` |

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
    A["读题：元素值大于变化阈值的子数组"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

