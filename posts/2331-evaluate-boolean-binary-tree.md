---
title: "2331. 计算布尔二叉树的值"
problem_id: "2331"
slug: "evaluate-boolean-binary-tree"
difficulty: "简单"
category: "树与递归"
tags: ["树", "深度优先搜索", "二叉树"]
language: "Python 3"
source: "https://leetcode.cn/problems/evaluate-boolean-binary-tree/"
generated: "2026-12-04"
---

# 2331. 计算布尔二叉树的值

> **难度**：简单　**主题**：树 · 深度优先搜索 · 二叉树　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/evaluate-boolean-binary-tree/)

## 一、题意与约束

给你一棵 <strong>完整二叉树</strong> 的根，这棵树有以下特征：

- <strong>叶子节点</strong> 要么值为 `0` 要么值为 `1` ，其中 `0` 表示 `False` ，`1` 表示 `True` 。

- <strong>非叶子节点</strong>要么值为 `2` 要么值为 `3` ，其中 `2` 表示逻辑或 `OR` ，`3` 表示逻辑与 `AND` 。

<strong>计算</strong> 一个节点的值方式如下：

- 如果节点是个叶子节点，那么节点的 <strong>值</strong> 为它本身，即 `True` 或者 `False` 。

- 否则，<strong>计算</strong> 两个孩子的节点值，然后将该节点的运算符对两个孩子值进行 <strong>运算</strong> 。

返回根节点<em></em>`root` 的布尔运算值。

<strong>完整二叉树</strong> 是每个节点有 `0` 个或者 `2` 个孩子的二叉树。

<strong>叶子节点</strong> 是没有孩子的节点。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/05/16/example1drawio1.png)

```
输入：root = [2,1,3,null,null,0,1]
输出：true
解释：上图展示了计算过程。
AND 与运算节点的值为 False AND True = False 。
OR 运算节点的值为 True OR False = True 。
根节点的值为 True ，所以我们返回 true 。
```

<strong>示例 2：</strong>

```
输入：root = [0]
输出：false
解释：根节点是叶子节点，且值为 false，所以我们返回 false 。
```

<strong>提示：</strong>

- 树中节点数目在 `[1, 1000]` 之间。

- `0 <= Node.val <= 3`

- 每个节点的孩子数为 `0` 或 `2` 。

- 叶子节点的值为 `0` 或 `1` 。

- 非叶子节点的值为 `2` 或 `3` 。

## 二、思考过程

先抓住题目的对象与目标：**计算布尔二叉树的值**。它被标记为「树、深度优先搜索、二叉树」，难度为「简单」。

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
    def evaluateTree(self, root):
        if not root.left and not root.right: return bool(root.val)
        l=self.evaluateTree(root.left); r=self.evaluateTree(root.right)
        return (l or r) if root.val==2 else (l and r)
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 3 行 `if not root.left and not root.right: return bool(root.val)`；第 5 行 `return (l or r) if root.val==2 else (l and r)` |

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
    A["读题：计算布尔二叉树的值"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

