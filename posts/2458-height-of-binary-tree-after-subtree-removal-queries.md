---
title: "2458. 移除子树后的二叉树高度"
problem_id: "2458"
slug: "height-of-binary-tree-after-subtree-removal-queries"
difficulty: "困难"
category: "树与递归"
tags: ["树", "深度优先搜索", "广度优先搜索", "数组", "二叉树"]
language: "Python 3"
source: "https://leetcode.cn/problems/height-of-binary-tree-after-subtree-removal-queries/"
generated: "2026-12-05"
---

# 2458. 移除子树后的二叉树高度

> **难度**：困难　**主题**：树 · 深度优先搜索 · 广度优先搜索 · 数组 · 二叉树　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/height-of-binary-tree-after-subtree-removal-queries/)

## 一、题意与约束

给你一棵 <strong>二叉树</strong> 的根节点 `root` ，树中有 `n` 个节点。每个节点都可以被分配一个从 `1` 到 `n` 且互不相同的值。另给你一个长度为 `m` 的数组 `queries` 。

你必须在树上执行 `m` 个 <strong>独立</strong> 的查询，其中第 `i` 个查询你需要执行以下操作：

- 从树中 <strong>移除</strong> 以 `queries[i]` 的值作为根节点的子树。题目所用测试用例保证 `queries[i]` <strong>不</strong> 等于根节点的值。

返回一个长度为 `m` 的数组<em></em>`answer`<em></em>，其中<em></em>`answer[i]`<em></em>是执行第 `i` 个查询后树的高度。

<strong>注意：</strong>

- 查询之间是独立的，所以在每个查询执行后，树会回到其 <strong>初始</strong> 状态。

- 树的高度是从根到树中某个节点的 <strong>最长简单路径中的边数</strong> 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/09/07/binaryytreeedrawio-1.png)

```
输入：root = [1,3,4,2,null,6,5,null,null,null,null,null,7], queries = [4]
输出：[2]
解释：上图展示了从树中移除以 4 为根节点的子树。
树的高度是 2（路径为 1 -> 3 -> 2）。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/09/07/binaryytreeedrawio-2.png)

```
输入：root = [5,8,9,2,1,3,7,4,6], queries = [3,2,4,8]
输出：[3,2,3,2]
解释：执行下述查询：
- 移除以 3 为根节点的子树。树的高度变为 3（路径为 5 -> 8 -> 2 -> 4）。
- 移除以 2 为根节点的子树。树的高度变为 2（路径为 5 -> 8 -> 1）。
- 移除以 4 为根节点的子树。树的高度变为 3（路径为 5 -> 8 -> 2 -> 6）。
- 移除以 8 为根节点的子树。树的高度变为 2（路径为 5 -> 9 -> 3）。
```

<strong>提示：</strong>

- 树中节点的数目是 `n`

- `2 <= n <= 10⁵`

- `1 <= Node.val <= n`

- 树中的所有值 <strong>互不相同</strong>

- `m == queries.length`

- `1 <= m <= min(n, 10⁴)`

- `1 <= queries[i] <= n`

- `queries[i] != root.val`

## 二、思考过程

先抓住题目的对象与目标：**移除子树后的二叉树高度**。它被标记为「树、深度优先搜索、广度优先搜索、数组」，难度为「困难」。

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
    def treeQueries(self, root, queries: list[int]) -> list[int]:
        import sys
        sys.setrecursionlimit(300000)
        lc = {}
        rc = {}
        depth = {}
        best = {}  # max depth in subtree

        def dfs1(u, d):
            depth[u.val] = d
            b = d
            if u.left:
                lc[u.val] = u.left.val
                b = max(b, dfs1(u.left, d + 1))
            if u.right:
                rc[u.val] = u.right.val
                b = max(b, dfs1(u.right, d + 1))
            best[u.val] = b
            return b

        dfs1(root, 0)

        out = {root.val: -1}

        def dfs2(u, o):
            v = u.val
            cand = o if o > depth[v] else depth[v]
            if u.left:
                nv = u.left.val
                alt = out[v]
                if u.right:
                    alt = max(alt, best[u.right.val])
                if cand > alt:
                    alt = cand
                out[nv] = alt
                dfs2(u.left, alt)
            if u.right:
                nv = u.right.val
                alt = out[v]
                if u.left:
                    alt = max(alt, best[u.left.val])
                if cand > alt:
                    alt = cand
                out[nv] = alt
                dfs2(u.right, alt)

        dfs2(root, -1)
        return [out[q] if out[q] > 0 else 0 for q in queries]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 50 行：`return [out[q] if out[q] > 0 else 0 for q in queries]` |
| 分支 | 10 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 21 行 `return b`；第 50 行 `return [out[q] if out[q] > 0 else 0 for q in queries]` |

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
    A["读题：移除子树后的二叉树高度"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

