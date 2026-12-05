---
title: "106. 从中序与后序遍历序列构造二叉树"
problem_id: "106"
slug: "construct-binary-tree-from-inorder-and-postorder-traversal"
difficulty: "中等"
category: "二分查找"
tags: ["树", "数组", "哈希表", "分治", "二叉树"]
language: "Python 3"
source: "https://leetcode.cn/problems/construct-binary-tree-from-inorder-and-postorder-traversal/"
generated: "2026-12-05"
---

# 106. 从中序与后序遍历序列构造二叉树

> **难度**：中等　**主题**：树 · 数组 · 哈希表 · 分治 · 二叉树　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/construct-binary-tree-from-inorder-and-postorder-traversal/)

## 一、题意与约束

给定两个整数数组 `inorder` 和 `postorder` ，其中 `inorder` 是二叉树的中序遍历， `postorder` 是同一棵树的后序遍历，请你构造并返回这颗 <em>二叉树</em> 。

<strong>示例 1:</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/02/19/tree.jpg)

```
输入：inorder = [9,3,15,20,7], postorder = [9,15,7,20,3]
输出：[3,9,20,null,null,15,7]
```

<strong>示例 2:</strong>

```
输入：inorder = [-1], postorder = [-1]
输出：[-1]
```

<strong>提示:</strong>

- `1 <= inorder.length <= 3000`

- `postorder.length == inorder.length`

- `-3000 <= inorder[i], postorder[i] <= 3000`

- `inorder` 和 `postorder` 都由 <strong>不同</strong> 的值组成

- `postorder` 中每一个值都在 `inorder` 中

- `inorder` <strong>保证</strong>是树的中序遍历

- `postorder` <strong>保证</strong>是树的后序遍历

## 二、思考过程

先抓住题目的对象与目标：**从中序与后序遍历序列构造二叉树**。它被标记为「树、数组、哈希表、分治」，难度为「中等」。

第一层思考：答案空间具有单调性：若某个候选可行，则比它更保守的候选也可行（或反之）。于是不必逐项枚举，只需维护一个始终包含答案的区间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **二分查找**。形式化建模如下：

设候选域为有序集合 $A$，谓词 $P:A\to\lbrace 0,1\rbrace$ 单调：$P(x)=1\Rightarrow P(y)=1\ (y\ge x)$。二分维护区间 $[L,R]$，并保持“答案始终在区间内”的不变量：
$$L\le x^{*}<R,\qquad mid=\left\lfloor\frac{L+R}{2}\right\rfloor.$$
每轮排除一半，区间长度满足 $R-L\le 2^{-t}(R_0-L_0)$，故至多 $O(\log n)$ 轮。

![二分查找结构示意图](../assets/diagrams/binary.svg)

*图：区间折半：每轮排除一半候选。*

## 四、算法设计

1. 确定单调谓词
2. 设定闭/半开区间
3. 循环折半并保持不变量
4. 返回边界答案

## 五、代码实现

```python3
class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:
        idx = {v: i for i, v in enumerate(inorder)}

        def build(il, ir, pl, pr):
            if il > ir:
                return None
            root = TreeNode(postorder[pr])
            mid = idx[root.val]
            left_size = mid - il
            root.left = build(il, mid - 1, pl, pl + left_size - 1)
            root.right = build(mid + 1, ir, pl + left_size, pr - 1)
            return root

        return build(0, len(inorder) - 1, 0, len(postorder) - 1)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 3 行：`idx = {v: i for i, v in enumerate(inorder)}` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 7 行 `return None`；第 13 行 `return root` |

代码的骨架是“维护 二分查找 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

不变量：答案始终位于当前区间。折半时被排除的一半不可能含答案，归纳得区间收敛到唯一答案。

## 八、复杂度分析

- **时间**：O(log n) 量级（每次把候选区间折半）
- **空间**：O(1) 或 O(log n)（取决于是否保留辅助数组）

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 区间取闭还是半开
- `mid` 是否可能死循环
- 谓词等号边界

## 十、算法地图

```mermaid
flowchart LR
    A["读题：从中序与后序遍历序列构造二叉树"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

