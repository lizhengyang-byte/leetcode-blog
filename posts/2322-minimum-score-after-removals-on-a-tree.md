---
title: "2322. 从树中删除边的最小分数"
problem_id: "2322"
slug: "minimum-score-after-removals-on-a-tree"
difficulty: "困难"
category: "树与递归"
tags: ["位运算", "树", "深度优先搜索", "数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-score-after-removals-on-a-tree/"
generated: "2026-12-04"
---

# 2322. 从树中删除边的最小分数

> **难度**：困难　**主题**：位运算 · 树 · 深度优先搜索 · 数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-score-after-removals-on-a-tree/)

## 一、题意与约束

存在一棵无向连通树，树中有编号从 `0` 到 `n - 1` 的 `n` 个节点， 以及 `n - 1` 条边。

给你一个下标从 <strong>0</strong> 开始的整数数组 `nums` ，长度为 `n` ，其中 `nums[i]` 表示第 `i` 个节点的值。另给你一个二维整数数组 `edges` ，长度为 `n - 1` ，其中 `edges[i] = [a<sub>i</sub>, b<sub>i</sub>]` 表示树中存在一条位于节点 `a<sub>i</sub>` 和 `b<sub>i</sub>` 之间的边。

删除树中两条 <strong>不同</strong> 的边以形成三个连通组件。对于一种删除边方案，定义如下步骤以计算其分数：

- 分别获取三个组件 <strong>每个</strong> 组件中所有节点值的异或值。

- <strong>最大</strong> 异或值和 <strong>最小</strong> 异或值的 <strong>差值</strong> 就是这一种删除边方案的分数。

- 例如，三个组件的节点值分别是：`[4,5,7]`、`[1,9]` 和 `[3,3,3]` 。三个异或值分别是 `4 ^ 5 ^ 7 =6`、`1 ^ 9 =8` 和 `3 ^ 3 ^ 3 =3` 。最大异或值是 `8` ，最小异或值是 `3` ，分数是 `8 - 3 = 5` 。

返回在给定树上执行任意删除边方案可能的 <strong>最小</strong> 分数。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/05/03/ex1drawio.png)

```
输入：nums = [1,5,5,4,11], edges = [[0,1],[1,2],[1,3],[3,4]]
输出：9
解释：上图展示了一种删除边方案。
- 第 1 个组件的节点是 [1,3,4] ，值是 [5,4,11] 。异或值是 5 ^ 4 ^ 11 = 10 。
- 第 2 个组件的节点是 [0] ，值是 [1] 。异或值是 1 = 1 。
- 第 3 个组件的节点是 [2] ，值是 [5] 。异或值是 5 = 5 。
分数是最大异或值和最小异或值的差值，10 - 1 = 9 。
可以证明不存在分数比 9 小的删除边方案。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/05/03/ex2drawio.png)

```
输入：nums = [5,5,2,4,4,2], edges = [[0,1],[1,2],[5,2],[4,3],[1,3]]
输出：0
解释：上图展示了一种删除边方案。
- 第 1 个组件的节点是 [3,4] ，值是 [4,4] 。异或值是 4 ^ 4 = 0 。
- 第 2 个组件的节点是 [1,0] ，值是 [5,5] 。异或值是 5 ^ 5 = 0 。
- 第 3 个组件的节点是 [2,5] ，值是 [2,2] 。异或值是 2 ^ 2 = 0 。
分数是最大异或值和最小异或值的差值，0 - 0 = 0 。
无法获得比 0 更小的分数 0 。
```

<strong>提示：</strong>

- `n == nums.length`

- `3 <= n <= 1000`

- `1 <= nums[i] <= 10⁸`

- `edges.length == n - 1`

- `edges[i].length == 2`

- `0 <= a<sub>i</sub>, b<sub>i</sub>< n`

- `a<sub>i</sub>!= b<sub>i</sub>`

- `edges` 表示一棵有效的树

## 二、思考过程

先抓住题目的对象与目标：**从树中删除边的最小分数**。它被标记为「位运算、树、深度优先搜索、数组」，难度为「困难」。

第一层思考：树的结构天然递归：整棵树的答案由若干子树的答案组合而成。先定义子问题返回什么，再决定先序、后序或层序合并。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **树与递归**。形式化建模如下：

以 $u$ 为根的子树记为 $T(u)$。若子问题的解为 $F(u)$，常见合并式为
$$F(u)=\bigoplus_{v\in child(u)} F(v)\ \oplus\ val(u),$$
其中 $\oplus$ 依题意取和、最值或计数。递归深度等于树高 $h$，最坏 $h=n$。

![树与递归结构示意图](../assets/diagrams/tree.svg)

*图：子树分解：递归返回值合并为父节点答案。*

## 四、算法设计

1. 定义递归函数返回值
2. 处理空节点
3. 递归子树并合并
4. 返回当前子树答案

## 五、代码实现

```python3

class Solution:
    def minimumScore(self, nums: list[int], edges: list[list[int]]) -> int:
        n = len(nums)
        g = [[] for _ in range(n)]
        for u, v in edges:
            g[u].append(v)
            g[v].append(u)
        parent = [-1] * n
        order = [0]
        parent[0] = 0
        tin = [0] * n
        tout = [0] * n
        for u in order:
            for v in g[u]:
                if parent[v] == -1 and v != 0:
                    parent[v] = u
                    order.append(v)
        children = [[] for _ in range(n)]
        for v in order[1:]:
            children[parent[v]].append(v)
        subxor = [0] * n
        timer = 0
        st = [(0, 0)]
        while st:
            u, state = st.pop()
            if state == 0:
                tin[u] = timer
                timer += 1
                st.append((u, 1))
                for v in children[u]:
                    st.append((v, 0))
            else:
                tout[u] = timer
                val = nums[u]
                for v in children[u]:
                    val ^= subxor[v]
                subxor[u] = val
        total = subxor[0]
        childs = order[1:]
        best = float('inf')
        for i in range(len(childs)):
            a = childs[i]
            sa = subxor[a]
            for j in range(i + 1, len(childs)):
                b = childs[j]
                sb = subxor[b]
                if tin[a] <= tin[b] and tout[b] <= tout[a]:
                    x, y, z = sb, sa ^ sb, total ^ sa
                elif tin[b] <= tin[a] and tout[a] <= tout[b]:
                    x, y, z = sa, sa ^ sb, total ^ sb
                else:
                    x, y, z = sa, sb, total ^ sa ^ sb
                s = max(x, y, z) - min(x, y, z)
                if s < best:
                    best = s
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 11 处循环；首个循环在第 5 行：`g = [[] for _ in range(n)]` |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 57 行 `return best` |

代码的骨架是“维护 树与递归 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对树高归纳：叶子直接成立；若所有子树答案正确，则父节点按定义合并后正确。

## 八、复杂度分析

- **时间**：O(n)（每个节点访问常数次）或 O(n log n)
- **空间**：O(h) 递归栈，h 为树高

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空节点
- 单节点
- 递归深度与栈溢出

## 十、算法地图

```mermaid
flowchart LR
    A["读题：从树中删除边的最小分数"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

