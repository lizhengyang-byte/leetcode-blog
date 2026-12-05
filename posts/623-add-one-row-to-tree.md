---
title: "623. 在二叉树中增加一行"
problem_id: "623"
slug: "add-one-row-to-tree"
difficulty: "中等"
category: "树与递归"
tags: ["树", "深度优先搜索", "广度优先搜索", "二叉树"]
language: "Python 3"
source: "https://leetcode.cn/problems/add-one-row-to-tree/"
generated: "2026-12-05"
---

# 623. 在二叉树中增加一行

> **难度**：中等　**主题**：树 · 深度优先搜索 · 广度优先搜索 · 二叉树　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/add-one-row-to-tree/)

## 一、题意与约束

给定一个二叉树的根 `root` 和两个整数 `val` 和 `depth` ，在给定的深度 `depth` 处添加一个值为 `val` 的节点行。

注意，根节点 `root` 位于深度 `1` 。

加法规则如下:

- 给定整数 `depth`，对于深度为 `depth - 1` 的每个非空树节点 `cur` ，创建两个值为 `val` 的树节点作为 `cur` 的左子树根和右子树根。

- `cur` 原来的左子树应该是新的左子树根的左子树。

- `cur` 原来的右子树应该是新的右子树根的右子树。

- 如果 `depth == 1`意味着 `depth - 1` 根本没有深度，那么创建一个树节点，值 `val`作为整个原始树的新根，而原始树就是新根的左子树。

<strong>示例 1:</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/03/15/addrow-tree.jpg)

```
输入: root = [4,2,6,3,1,5], val = 1, depth = 2
输出: [4,1,1,2,null,null,6,3,1,5]
```

<strong>示例 2:</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/03/11/add2-tree.jpg)

```
输入: root = [4,2,null,3,1], val = 1, depth = 3
输出: [4,2,null,1,1,3,null,null,1]
```

<strong>提示:</strong>

- 节点数在 `[1, 10⁴]` 范围内

- 树的深度在 `[1, 10⁴]`范围内

- `-100 <= Node.val <= 100`

- `-10⁵<= val <= 10⁵`

- `1 <= depth <= the depth of tree + 1`

## 二、思考过程

先抓住题目的对象与目标：**在二叉树中增加一行**。它被标记为「树、深度优先搜索、广度优先搜索、二叉树」，难度为「中等」。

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
    def addOneRow(self, root: Optional[TreeNode], val: int, depth: int) -> Optional[TreeNode]:
        if depth == 1:
            node = TreeNode(val)
            node.left = root
            return node
        st = [root]
        for _ in range(depth - 2):
            nxt = []
            for nd in st:
                if nd.left:
                    nxt.append(nd.left)
                if nd.right:
                    nxt.append(nd.right)
            st = nxt
        for nd in st:
            l, r = nd.left, nd.right
            nd.left = TreeNode(val)
            nd.left.left = l
            nd.right = TreeNode(val)
            nd.right.right = r
        return root

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 8 行：`for _ in range(depth - 2):` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 6 行 `return node`；第 22 行 `return root` |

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
    A["读题：在二叉树中增加一行"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

