---
title: "919. 完全二叉树插入器"
problem_id: "919"
slug: "complete-binary-tree-inserter"
difficulty: "中等"
category: "树与递归"
tags: ["树", "广度优先搜索", "设计", "二叉树"]
language: "Python 3"
source: "https://leetcode.cn/problems/complete-binary-tree-inserter/"
generated: "2026-12-04"
---

# 919. 完全二叉树插入器

> **难度**：中等　**主题**：树 · 广度优先搜索 · 设计 · 二叉树　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/complete-binary-tree-inserter/)

## 一、题意与约束

<strong>完全二叉树</strong> 是每一层（除最后一层外）都是完全填充（即，节点数达到最大）的，并且所有的节点都尽可能地集中在左侧。

设计一种算法，将一个新节点插入到一棵完全二叉树中，并在插入后保持其完整。

实现 `CBTInserter` 类:

- `CBTInserter(TreeNode root)` 使用头节点为 `root` 的给定树初始化该数据结构；

- `CBTInserter.insert(int v)` 向树中插入一个值为 `Node.val == val`的新节点 `TreeNode`。使树保持完全二叉树的状态，<strong>并返回插入节点</strong> `TreeNode` <strong>的父节点的值</strong>；

- `CBTInserter.get_root()` 将返回树的头节点。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/08/03/lc-treeinsert.jpg)

```
输入
["CBTInserter", "insert", "insert", "get_root"]
[[[1, 2]], [3], [4], []]
输出
[null, 1, 2, [1, 2, 3, 4]]

解释
CBTInserter cBTInserter = new CBTInserter([1, 2]);
cBTInserter.insert(3); // 返回 1
cBTInserter.insert(4); // 返回 2
cBTInserter.get_root(); // 返回 [1, 2, 3, 4]
```

<strong>提示：</strong>

- 树中节点数量范围为 `[1, 1000]` 

- `0 <= Node.val <= 5000`

- `root` 是完全二叉树

- `0 <= val <= 5000` 

- 每个测试用例最多调用 `insert` 和 `get_root` 操作 `10⁴` 次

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
class CBTInserter:
    def __init__(self, root):
        from collections import deque
        self.root = root
        self.q = []
        q = deque([root])
        while q:
            u = q.popleft()
            if u.left:
                q.append(u.left)
            if u.right:
                q.append(u.right)
            if not u.left or not u.right:
                self.q.append(u)
    def insert(self, v):
        parent = self.q[0]
        node = TreeNode(v)
        if not parent.left:
            parent.left = node
        else:
            parent.right = node
            self.q.pop(0)
        self.q.append(node)
        return parent.val
    def get_root(self):
        return self.root

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 7 行：`while q:` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 队列控制搜索顺序 |
| 返回 | 第 24 行 `return parent.val`；第 26 行 `return self.root` |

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

