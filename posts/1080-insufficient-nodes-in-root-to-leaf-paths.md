---
title: "1080. 根到叶路径上的不足节点"
problem_id: "1080"
slug: "insufficient-nodes-in-root-to-leaf-paths"
difficulty: "中等"
category: "树与递归"
tags: ["树", "深度优先搜索", "二叉树"]
language: "Python 3"
source: "https://leetcode.cn/problems/insufficient-nodes-in-root-to-leaf-paths/"
generated: "2026-12-04"
---

# 1080. 根到叶路径上的不足节点

> **难度**：中等　**主题**：树 · 深度优先搜索 · 二叉树　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/insufficient-nodes-in-root-to-leaf-paths/)

## 一、题意与约束

给你二叉树的根节点 `root` 和一个整数 `limit` ，请你同时删除树中所有 <strong>不足节点</strong>，并返回最终二叉树的根节点。

假如通过节点 `node` 的每种可能的 “根-叶” 路径上值的总和全都小于给定的 `limit`，则该节点被称之为<strong>不足节点</strong>，需要被删除。

<strong>叶子节点</strong>，就是没有子节点的节点。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2019/06/05/insufficient-11.png)

```
输入：root = [1,2,3,4,-99,-99,7,8,9,-99,-99,12,13,-99,14], limit = 1
输出：[1,2,3,4,null,null,7,8,9,null,14]
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2019/06/05/insufficient-3.png)

```
输入：root = [5,4,8,11,null,17,4,7,1,null,null,5,3], limit = 22
输出：[5,4,8,11,null,17,4,7,null,null,null,5]
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2019/06/11/screen-shot-2019-06-11-at-83301-pm.png)

```
输入：root = [1,2,-3,-5,null,4,null], limit = -1
输出：[1,null,-3,4]
```

<strong>提示：</strong>

- 树中节点数目在范围 `[1, 5000]` 内

- `-10⁵<= Node.val <= 10⁵`

- `-10⁹<= limit <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**根到叶路径上的不足节点**。它被标记为「树、深度优先搜索、二叉树」，难度为「中等」。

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
    def sufficientSubset(self, root, limit):
        def dfs(node, acc):
            if not node:
                return None
            acc += node.val
            if not node.left and not node.right:
                return node if acc >= limit else None
            node.left = dfs(node.left, acc)
            node.right = dfs(node.right, acc)
            if not node.left and not node.right:
                return None
            return node
        return dfs(root, 0)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；搜索函数展开状态空间 |
| 返回 | 第 5 行 `return None`；第 8 行 `return node if acc >= limit else None` |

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
    A["读题：根到叶路径上的不足节点"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

