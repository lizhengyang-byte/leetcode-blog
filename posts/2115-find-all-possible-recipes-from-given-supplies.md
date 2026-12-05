---
title: "2115. 从给定原材料中找到所有可以做出的菜"
problem_id: "2115"
slug: "find-all-possible-recipes-from-given-supplies"
difficulty: "中等"
category: "图论"
tags: ["图", "拓扑排序", "数组", "哈希表", "字符串", "有向无环图"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-all-possible-recipes-from-given-supplies/"
generated: "2026-12-05"
---

# 2115. 从给定原材料中找到所有可以做出的菜

> **难度**：中等　**主题**：图 · 拓扑排序 · 数组 · 哈希表 · 字符串 · 有向无环图　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-all-possible-recipes-from-given-supplies/)

## 一、题意与约束

你有 `n` 道不同菜的信息。给你一个字符串数组 `recipes` 和一个二维字符串数组 `ingredients` 。第 `i` 道菜的名字为 `recipes[i]` ，如果你有它 <strong>所有</strong> 的原材料 `ingredients[i]` ，那么你可以 <strong>做出</strong> 这道菜。一份食谱也可以是 <strong>其它</strong> 食谱的原料，也就是说 `ingredients[i]` 可能包含 `recipes` 中另一个字符串。

同时给你一个字符串数组 `supplies` ，它包含你初始时拥有的所有原材料，每一种原材料你都有无限多。

请你返回你可以做出的所有菜。你可以以 <strong>任意顺序</strong> 返回它们。

注意两道菜在它们的原材料中可能互相包含。

<strong>示例 1：</strong>

```
输入：recipes = ["bread"], ingredients = [["yeast","flour"]], supplies = ["yeast","flour","corn"]
输出：["bread"]
解释：
我们可以做出 "bread" ，因为我们有原材料 "yeast" 和 "flour" 。
```

<strong>示例 2：</strong>

```
输入：recipes = ["bread","sandwich"], ingredients = [["yeast","flour"],["bread","meat"]], supplies = ["yeast","flour","meat"]
输出：["bread","sandwich"]
解释：
我们可以做出 "bread" ，因为我们有原材料 "yeast" 和 "flour" 。
我们可以做出 "sandwich" ，因为我们有原材料 "meat" 且可以做出原材料 "bread" 。
```

<strong>示例 3：</strong>

```
输入：recipes = ["bread","sandwich","burger"], ingredients = [["yeast","flour"],["bread","meat"],["sandwich","meat","bread"]], supplies = ["yeast","flour","meat"]
输出：["bread","sandwich","burger"]
解释：
我们可以做出 "bread" ，因为我们有原材料 "yeast" 和 "flour" 。
我们可以做出 "sandwich" ，因为我们有原材料 "meat" 且可以做出原材料 "bread" 。
我们可以做出 "burger" ，因为我们有原材料 "meat" 且可以做出原材料 "bread" 和 "sandwich" 。
```

<strong>示例 4：</strong>

```
输入：recipes = ["bread"], ingredients = [["yeast","flour"]], supplies = ["yeast"]
输出：[]
解释：
我们没法做出任何菜，因为我们只有原材料 "yeast" 。
```

<strong>提示：</strong>

- `n == recipes.length == ingredients.length`

- `1 <= n <= 100`

- `1 <= ingredients[i].length, supplies.length <= 100`

- `1 <= recipes[i].length, ingredients[i][j].length, supplies[k].length <= 10`

- `recipes[i], ingredients[i][j]` 和 `supplies[k]` 只包含小写英文字母。

- 所有 `recipes` 和 `supplies` 中的值互不相同。

- `ingredients[i]` 中的字符串互不相同。

## 二、思考过程

先抓住题目的对象与目标：**从给定原材料中找到所有可以做出的菜**。它被标记为「图、拓扑排序、数组、哈希表」，难度为「中等」。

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
from collections import deque, defaultdict
class Solution:
    def findAllRecipes(self, recipes, ingredients, supplies):
        ready = set(supplies)
        indeg = defaultdict(int)
        rev = defaultdict(list)
        idx = {r: i for i, r in enumerate(recipes)}
        for i, r in enumerate(recipes):
            for ing in ingredients[i]:
                if ing not in ready:
                    indeg[r] += 1
                    if ing in idx:
                        rev[ing].append(r)
        q = deque(r for r in recipes if indeg[r] == 0)
        ans = []
        while q:
            r = q.popleft()
            ans.append(r); ready.add(r)
            for nxt in rev[r]:
                indeg[nxt] -= 1
                if indeg[nxt] == 0:
                    q.append(nxt)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 7 行：`idx = {r: i for i, r in enumerate(recipes)}` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；队列控制搜索顺序 |
| 返回 | 第 23 行 `return ans` |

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
    A["读题：从给定原材料中找到所有可以做出的菜"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

