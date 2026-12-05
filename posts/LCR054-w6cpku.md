---
title: "LCR 054. 把二叉搜索树转换为累加树"
problem_id: "LCR 054"
slug: "w6cpku"
difficulty: "中等"
category: "树与递归"
tags: ["树", "深度优先搜索", "Binary Search Tree", "二叉树"]
language: "Python 3"
source: "https://leetcode.cn/problems/w6cpku/"
generated: "2026-12-05"
---

# LCR 054. 把二叉搜索树转换为累加树

> **难度**：中等　**主题**：树 · 深度优先搜索 · Binary Search Tree · 二叉树　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/w6cpku/)

## 一、题意与约束

给定一个二叉搜索树，请将它的每个节点的值替换成树中大于或者等于该节点值的所有节点值之和。

提醒一下，二叉搜索树满足下列约束条件：

- 节点的左子树仅包含键<strong>小于</strong>节点键的节点。

- 节点的右子树仅包含键<strong>大于</strong> 节点键的节点。

- 左右子树也必须是二叉搜索树。

<strong>示例 1：</strong>

<strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2019/05/03/tree.png)

</strong>

```
输入：root = [4,1,6,0,2,5,7,null,null,null,3,null,null,null,8]
输出：[30,36,21,36,35,26,15,null,null,null,33,null,null,null,8]
```

<strong>示例 2：</strong>

```
输入：root = [0,null,1]
输出：[1,null,1]
```

<strong>示例 3：</strong>

```
输入：root = [1,0,2]
输出：[3,3,2]
```

<strong>示例 4：</strong>

```
输入：root = [3,2,4,1]
输出：[7,9,4,10]
```

<strong>提示：</strong>

- 树中的节点数介于 `0` 和 `10⁴`<sup></sup>之间。

- 每个节点的值介于 `-10⁴` 和 `10⁴` 之间。

- 树中的所有值 <strong>互不相同</strong> 。

- 给定的树为二叉搜索树。

注意：

- 本题与主站 538 题相同： [https://leetcode.cn/problems/convert-bst-to-greater-tree/](https://leetcode.cn/problems/convert-bst-to-greater-tree/)

- 本题与主站 1038 题相同：[https://leetcode.cn/problems/binary-search-tree-to-greater-sum-tree/](https://leetcode.cn/problems/binary-search-tree-to-greater-sum-tree/)

## 二、思考过程

先抓住题目的对象与目标：**把二叉搜索树转换为累加树**。它被标记为「树、深度优先搜索、Binary Search Tree、二叉树」，难度为「中等」。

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

class Solution:
    def convertBST(self, root: TreeNode) -> TreeNode:
        acc = 0
        def dfs(node):
            nonlocal acc
            if not node:
                return
            dfs(node.right)
            acc += node.val
            node.val = acc
            dfs(node.left)
        dfs(root)
        return root

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 1 行：`# Definition for a binary tree node.` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 搜索函数展开状态空间 |
| 返回 | 第 14 行 `return`；第 20 行 `return root` |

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
    A["读题：把二叉搜索树转换为累加树"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

