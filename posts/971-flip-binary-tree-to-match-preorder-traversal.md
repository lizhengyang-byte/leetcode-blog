---
title: "971. 翻转二叉树以匹配先序遍历"
problem_id: "971"
slug: "flip-binary-tree-to-match-preorder-traversal"
difficulty: "中等"
category: "树与递归"
tags: ["树", "深度优先搜索", "二叉树"]
language: "Python 3"
source: "https://leetcode.cn/problems/flip-binary-tree-to-match-preorder-traversal/"
generated: "2026-12-05"
---

# 971. 翻转二叉树以匹配先序遍历

> **难度**：中等　**主题**：树 · 深度优先搜索 · 二叉树　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/flip-binary-tree-to-match-preorder-traversal/)

## 一、题意与约束

给你一棵二叉树的根节点 `root` ，树中有 `n` 个节点，每个节点都有一个不同于其他节点且处于 `1` 到 `n` 之间的值。

另给你一个由 `n` 个值组成的行程序列 `voyage` ，表示 <strong>预期</strong> 的二叉树 [先序遍历](https://baike.baidu.com/item/%E5%85%88%E5%BA%8F%E9%81%8D%E5%8E%86/6442839?fr=aladdin) 结果。

通过交换节点的左右子树，可以 <strong>翻转</strong> 该二叉树中的任意节点。例，翻转节点 1 的效果如下：

![题面示意图](https://assets.leetcode.com/uploads/2021/02/15/fliptree.jpg)

请翻转 <strong>最少</strong>的树中节点，使二叉树的 <strong>先序遍历</strong> 与预期的遍历行程 `voyage` <strong>相匹配</strong> 。 

如果可以，则返回 <strong>翻转的</strong> 所有节点的值的列表。你可以按任何顺序返回答案。如果不能，则返回列表 `[-1]`。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2019/01/02/1219-01.png)

```
输入：root = [1,2], voyage = [2,1]
输出：[-1]
解释：翻转节点无法令先序遍历匹配预期行程。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2019/01/02/1219-02.png)

```
输入：root = [1,2,3], voyage = [1,3,2]
输出：[1]
解释：交换节点 2 和 3 来翻转节点 1 ，先序遍历可以匹配预期行程。
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2019/01/02/1219-02.png)

```
输入：root = [1,2,3], voyage = [1,2,3]
输出：[]
解释：先序遍历已经匹配预期行程，所以不需要翻转节点。
```

<strong>提示：</strong>

- 树中的节点数目为 `n`

- `n == voyage.length`

- `1 <= n <= 100`

- `1 <= Node.val, voyage[i] <= n`

- 树中的所有值 <strong>互不相同</strong>

- `voyage` 中的所有值 <strong>互不相同</strong>

## 二、思考过程

先抓住题目的对象与目标：**翻转二叉树以匹配先序遍历**。它被标记为「树、深度优先搜索、二叉树」，难度为「中等」。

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
    def flipMatchVoyage(self, root, voyage):
        self.idx = 0
        self.flips = []
        self.ok = True
        def dfs(node):
            if not node or not self.ok:
                return
            if node.val != voyage[self.idx]:
                self.ok = False
                return
            self.idx += 1
            if node.left and node.left.val != voyage[self.idx] if self.idx < len(voyage) else False:
                self.flips.append(node.val)
                node.left, node.right = node.right, node.left
            dfs(node.left)
            dfs(node.right)
        dfs(root)
        return self.flips if self.ok else [-1]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 搜索函数展开状态空间 |
| 返回 | 第 8 行 `return`；第 11 行 `return` |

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
    A["读题：翻转二叉树以匹配先序遍历"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

