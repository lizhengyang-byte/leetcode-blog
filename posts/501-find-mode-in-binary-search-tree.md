---
title: "501. 二叉搜索树中的众数"
problem_id: "501"
slug: "find-mode-in-binary-search-tree"
difficulty: "简单"
category: "树与递归"
tags: ["树", "深度优先搜索", "Binary Search Tree", "二叉树"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-mode-in-binary-search-tree/"
generated: "2026-12-04"
---

# 501. 二叉搜索树中的众数

> **难度**：简单　**主题**：树 · 深度优先搜索 · Binary Search Tree · 二叉树　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-mode-in-binary-search-tree/)

## 一、题意与约束

给你一个含重复值的二叉搜索树（BST）的根节点 `root` ，找出并返回 BST 中的所有 [众数](https://baike.baidu.com/item/%E4%BC%97%E6%95%B0/44796)（即，出现频率最高的元素）。

如果树中有不止一个众数，可以按 <strong>任意顺序</strong> 返回。

假定 BST 满足如下定义：

- 结点左子树中所含节点的值 <strong>小于等于</strong> 当前节点的值

- 结点右子树中所含节点的值 <strong>大于等于</strong> 当前节点的值

- 左子树和右子树都是二叉搜索树

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/03/11/mode-tree.jpg)

```
输入：root = [1,null,2,2]
输出：[2]
```

<strong>示例 2：</strong>

```
输入：root = [0]
输出：[0]
```

<strong>提示：</strong>

- 树中节点的数目在范围 `[1, 10⁴]` 内

- `-10⁵<= Node.val <= 10⁵`

<strong>进阶：</strong>你可以不使用额外的空间吗？（假设由递归产生的隐式调用栈的开销不被计算在内）

## 二、思考过程

先抓住题目的对象与目标：**二叉搜索树中的众数**。它被标记为「树、深度优先搜索、Binary Search Tree、二叉树」，难度为「简单」。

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
from collections import Counter
class Solution:
    def findMode(self, root) -> list:
        vals = []
        def go(n):
            if n:
                go(n.left)
                vals.append(n.val)
                go(n.right)
        go(root)
        c = Counter(vals)
        mx = max(c.values())
        return [k for k, v in c.items() if v == mx]
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 13 行：`return [k for k, v in c.items() if v == mx]` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 13 行 `return [k for k, v in c.items() if v == mx]` |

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
    A["读题：二叉搜索树中的众数"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

