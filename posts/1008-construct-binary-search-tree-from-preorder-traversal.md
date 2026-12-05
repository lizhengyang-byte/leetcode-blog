---
title: "1008. 前序遍历构造二叉搜索树"
problem_id: "1008"
slug: "construct-binary-search-tree-from-preorder-traversal"
difficulty: "中等"
category: "树与递归"
tags: ["栈", "树", "Binary Search Tree", "数组", "二叉树", "单调栈"]
language: "Python 3"
source: "https://leetcode.cn/problems/construct-binary-search-tree-from-preorder-traversal/"
generated: "2026-12-05"
---

# 1008. 前序遍历构造二叉搜索树

> **难度**：中等　**主题**：栈 · 树 · Binary Search Tree · 数组 · 二叉树 · 单调栈　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/construct-binary-search-tree-from-preorder-traversal/)

## 一、题意与约束

给定一个整数数组，它表示BST(即 <strong>二叉搜索树</strong> )的 <strong>先</strong><strong>序遍历</strong> ，构造树并返回其根。

<strong>保证</strong> 对于给定的测试用例，总是有可能找到具有给定需求的二叉搜索树。

<strong>二叉搜索树</strong> 是一棵二叉树，其中每个节点， `Node.left` 的任何后代的值 <strong>严格小于</strong> `Node.val` , `Node.right` 的任何后代的值 <strong>严格大于</strong> `Node.val`。

二叉树的 <strong>前序遍历</strong> 首先显示节点的值，然后遍历`Node.left`，最后遍历`Node.right`。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2019/03/06/1266.png)

```
输入：preorder = [8,5,1,7,10,12]
输出：[8,5,10,1,7,null,12]
```

<strong>示例 2:</strong>

```
输入: preorder = [1,3]
输出: [1,null,3]
```

<strong>提示：</strong>

- `1 <= preorder.length <= 100`

- `1 <= preorder[i] <= 10^8`

- `preorder` 中的值 <strong>互不相同</strong>

## 二、思考过程

先抓住题目的对象与目标：**前序遍历构造二叉搜索树**。它被标记为「栈、树、Binary Search Tree、数组」，难度为「中等」。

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
    def bstFromPreorder(self, preorder):
        self.idx = 0
        def build(lo, hi):
            if self.idx >= len(preorder) or not (lo < preorder[self.idx] < hi):
                return None
            val = preorder[self.idx]
            self.idx += 1
            node = TreeNode(val)
            node.left = build(lo, val)
            node.right = build(val, hi)
            return node
        return build(float('-inf'), float('inf'))

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 6 行 `return None`；第 12 行 `return node` |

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
    A["读题：前序遍历构造二叉搜索树"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

