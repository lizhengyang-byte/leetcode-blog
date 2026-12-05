---
title: "LCR 043. 完全二叉树插入器"
problem_id: "LCR 043"
slug: "NaqhDT"
difficulty: "中等"
category: "树与递归"
tags: ["树", "广度优先搜索", "设计", "二叉树"]
language: "Python 3"
source: "https://leetcode.cn/problems/NaqhDT/"
generated: "2026-12-05"
---

# LCR 043. 完全二叉树插入器

> **难度**：中等　**主题**：树 · 广度优先搜索 · 设计 · 二叉树　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/NaqhDT/)

## 一、题意与约束

完全二叉树是每一层（除最后一层外）都是完全填充（即，节点数达到最大，第 `n` 层有 `2ⁿ⁻¹` 个节点）的，并且所有的节点都尽可能地集中在左侧。

设计一个用完全二叉树初始化的数据结构 `CBTInserter`，它支持以下几种操作：

- `CBTInserter(TreeNode root)` 使用根节点为 `root` 的给定树初始化该数据结构；

- `CBTInserter.insert(int v)` 向树中插入一个新节点，节点类型为 `TreeNode`，值为 `v` 。使树保持完全二叉树的状态，<strong>并返回插入的新节点的父节点的值</strong>；

- `CBTInserter.get_root()` 将返回树的根节点。

<strong>示例 1：</strong>

```
输入：inputs = ["CBTInserter","insert","get_root"], inputs = [[[1]],[2],[]]
输出：[null,1,[1,2]]
```

<strong>示例 2：</strong>

```
输入：inputs = ["CBTInserter","insert","insert","get_root"], inputs = [[[1,2,3,4,5,6]],[7],[8],[]]
输出：[null,3,4,[1,2,3,4,5,6,7,8]]
```

<strong>提示：</strong>

- 最初给定的树是完全二叉树，且包含 `1` 到 `1000` 个节点。

- 每个测试用例最多调用 `CBTInserter.insert` 操作 `10000` 次。

- 给定节点或插入节点的每个值都在 `0` 到 `5000` 之间。

注意：本题与主站 919 题相同： [https://leetcode.cn/problems/complete-binary-tree-inserter/](https://leetcode.cn/problems/complete-binary-tree-inserter/)

## 二、思考过程

先抓住题目的对象与目标：**完全二叉树插入器**。它被标记为「树、广度优先搜索、设计、二叉树」，难度为「中等」。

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
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class CBTInserter:

    def __init__(self, root: TreeNode):
        self.root = root
        self.queue = []
        q = [root]
        while q:
            node = q.pop(0)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
            if not node.left or not node.right:
                self.queue.append(node)

    def insert(self, v: int) -> int:
        node = self.queue[0]
        child = TreeNode(v)
        if not node.left:
            node.left = child
        else:
            node.right = child
            self.queue.pop(0)
        self.queue.append(child)
        return node.val

    def get_root(self) -> TreeNode:
        return self.root

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 1 行：`# Definition for a binary tree node.` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 队列控制搜索顺序 |
| 返回 | 第 32 行 `return node.val`；第 35 行 `return self.root` |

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
    A["读题：完全二叉树插入器"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

