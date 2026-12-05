---
title: "LCP 49. 环形闯关游戏"
problem_id: "LCP 49"
slug: "K8GULz"
difficulty: "困难"
category: "图论"
tags: ["位运算", "并查集", "数组", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/K8GULz/"
generated: "2026-12-05"
---

# LCP 49. 环形闯关游戏

> **难度**：困难　**主题**：位运算 · 并查集 · 数组 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/K8GULz/)

## 一、题意与约束

「力扣挑战赛」中有一个由 `N` 个关卡组成的**环形**闯关游戏，关卡编号为 `0`~`N-1`，编号 `0` 的关卡和编号 `N-1` 的关卡相邻。每个关卡均有积分要求，`challenge[i]` 表示挑战编号 `i` 的关卡最少需要拥有的积分。
![图片.png](https://pic.leetcode.cn/1630392170-ucncVS-%E5%9B%BE%E7%89%87.png){:width="240px"}

小扣想要挑战关卡，闯关具体规则如下：

- 初始小扣可以指定其中一个关卡为「开启」状态，其余关卡将处于「未开启」状态。
- 小扣可以挑战处于「开启」状态且**满足最少积分要求**的关卡，若小扣挑战该关卡前积分为 `score`，挑战结束后，积分将增长为 `score|challenge[i]`（即位运算中的 `"OR"` 运算）
- 在挑战某个关卡后，该关卡两侧相邻的关卡将会开启（若之前未开启）

请帮助小扣进行计算，初始最少需要多少积分，可以挑战 **环形闯关游戏** 的所有关卡。

**示例1：**

> 输入：`challenge = [5,4,6,2,7]`
>
> 输出：`4`
> 
> 解释： 初始选择编号 3 的关卡开启，积分为 4
>挑战编号 3 的关卡，积分变为 $4 | 2 = 6$，开启 2、4 处的关卡
>挑战编号 2 的关卡，积分变为 $6 | 6 = 6$，开启 1 处的关卡
>挑战编号 1 的关卡，积分变为 $6 | 4 = 6$，开启 0 处的关卡
>挑战编号 0 的关卡，积分变为 $6 | 5 = 7$
>挑战编号 4 的关卡，顺利完成全部的关卡

**示例2：**

> 输入：`challenge = [12,7,11,3,9]`
>
> 输出：`8`
>
> 解释： 初始选择编号 3 的关卡开启，积分为 8
>挑战编号 3 的关卡，积分变为 $8 | 3 = 11$，开启 2、4 处的关卡
>挑战编号 2 的关卡，积分变为 $11 | 11 = 11$，开启 1 处的关卡
>挑战编号 4 的关卡，积分变为 $11 | 9 = 11$，开启 0 处的关卡
>挑战编号 1 的关卡，积分变为 $11 | 7 = 15$
>挑战编号 0 的关卡，顺利完成全部的关卡

**示例3：**

> 输入：`challenge = [1,1,1]`
>
> 输出：`1`

**提示：** 
- `1 <= challenge.length <= 5*10^4`
- `1 <= challenge[i] <= 10^14`

## 二、思考过程

先抓住题目的对象与目标：**环形闯关游戏**。它被标记为「位运算、并查集、数组、堆」，难度为「困难」。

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
from typing import List
class Solution:
    def ringGame(self, challenge: List[int]) -> int:
        def check(m):
            i=n
            while i<n+n:
                if challenge[i]>m:
                    i+=1;continue
                s,l,r=m|score_left[i]|score_right[i],idx_left[i],idx_right[i]
                while True:
                    if r-l>n:return True
                    if challenge[l]<=s:
                        s|=score_left[l];l=idx_left[l]
                    if challenge[r]<=s:
                        s|=score_right[r];r=idx_right[r]
                    else:break
                i=r
            return False
        n=len(challenge);challenge=challenge*3;n3=n*3
        score_left=[0]*n3;idx_left=[0]*n3
        for i in range(n3):
            score_left[i]=challenge[i];j=i-1
            while j>=0 and challenge[j]<=score_left[i]:
                score_left[i]|=score_left[j];j=idx_left[j]
            idx_left[i]=j
        score_right=[0]*n3;idx_right=[0]*n3
        for i in range(n3-1,-1,-1):
            score_right[i]=challenge[i];j=i+1
            while j<n3 and challenge[j]<=score_right[i]:
                score_right[i]|=score_right[j];j=idx_right[j]
            idx_right[i]=j
        bit=1<<(max(challenge).bit_length()-1)
        res=bit
        while bit:
            bit>>=1
            if not check(res|(bit-1)):res|=bit
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 6 行：`while i<n+n:` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 11 行 `if r-l>n:return True`；第 18 行 `return False` |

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
    A["读题：环形闯关游戏"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

