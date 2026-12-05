---
title: "1998. 数组的最大公因数排序"
problem_id: "1998"
slug: "gcd-sort-of-an-array"
difficulty: "困难"
category: "图论"
tags: ["并查集", "数组", "数学", "最大公约数", "数论", "排序", "质因数分解", "欧几里得算法"]
language: "Python 3"
source: "https://leetcode.cn/problems/gcd-sort-of-an-array/"
generated: "2026-12-05"
---

# 1998. 数组的最大公因数排序

> **难度**：困难　**主题**：并查集 · 数组 · 数学 · 最大公约数 · 数论 · 排序 · 质因数分解 · 欧几里得算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/gcd-sort-of-an-array/)

## 一、题意与约束

给你一个整数数组 `nums` ，你可以在 `nums` 上执行下述操作 <strong>任意次</strong> ：

- 如果 `gcd(nums[i], nums[j]) > 1` ，交换 `nums[i]` 和 `nums[j]` 的位置。其中 `gcd(nums[i], nums[j])` 是 `nums[i]` 和 `nums[j]` 的最大公因数。

如果能使用上述交换方式将 `nums` 按 <strong>非递减顺序</strong> 排列，返回 `true` ；否则，返回 `false` 。

<strong>示例 1：</strong>

```
输入：nums = [7,21,3]
输出：true
解释：可以执行下述操作完成对 [7,21,3] 的排序：
- 交换 7 和 21 因为 gcd(7,21) = 7 。nums = [21,7,3]
- 交换 21 和 3 因为 gcd(21,3) = 3 。nums = [3,7,21]
```

<strong>示例 2：</strong>

```
输入：nums = [5,2,6,2]
输出：false
解释：无法完成排序，因为 5 不能与其他元素交换。
```

<strong>示例 3：</strong>

```
输入：nums = [10,5,9,3,15]
输出：true
解释：
可以执行下述操作完成对 [10,5,9,3,15] 的排序：
- 交换 10 和 15 因为 gcd(10,15) = 5 。nums = [15,5,9,3,10]
- 交换 15 和 3 因为 gcd(15,3) = 3 。nums = [3,5,9,15,10]
- 交换 10 和 15 因为 gcd(10,15) = 5 。nums = [3,5,9,10,15]
```

<strong>提示：</strong>

- `1 <= nums.length <= 3 * 10⁴`

- `2 <= nums[i] <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**数组的最大公因数排序**。它被标记为「并查集、数组、数学、最大公约数」，难度为「困难」。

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
    def gcdSort(self, nums):
        mx=max(nums)
        spf=list(range(mx+1))
        i=2
        while i*i<=mx:
            if spf[i]==i:
                for j in range(i*i,mx+1,i):
                    if spf[j]==j: spf[j]=i
            i+=1
        par={}
        def find(x):
            par.setdefault(x,x)
            while par[x]!=x:
                par[x]=par[par[x]]; x=par[x]
            return x
        def union(a,b):
            ra,rb=find(a),find(b)
            if ra!=rb: par[ra]=rb
        for v in set(nums):
            x=v
            while x>1:
                p=spf[x]
                union(v,p)
                while x%p==0: x//=p
        s=sorted(nums)
        return all(find(a)==find(b) for a,b in zip(nums,s))
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 6 行：`while i*i<=mx:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 16 行 `return x`；第 27 行 `return all(find(a)==find(b) for a,b in zip(nums,s))` |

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
    A["读题：数组的最大公因数排序"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

