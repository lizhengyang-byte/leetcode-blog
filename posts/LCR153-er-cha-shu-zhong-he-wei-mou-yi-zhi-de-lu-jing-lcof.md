---
title: "LCR 153. 二叉树中和为目标值的路径"
problem_id: "LCR 153"
slug: "er-cha-shu-zhong-he-wei-mou-yi-zhi-de-lu-jing-lcof"
difficulty: "中等"
category: "树与递归"
tags: ["树", "深度优先搜索", "回溯", "二叉树"]
language: "Python 3"
source: "https://leetcode.cn/problems/er-cha-shu-zhong-he-wei-mou-yi-zhi-de-lu-jing-lcof/"
generated: "2026-12-04"
---

# LCR 153. 二叉树中和为目标值的路径

> **难度**：中等　**主题**：树 · 深度优先搜索 · 回溯 · 二叉树　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/er-cha-shu-zhong-he-wei-mou-yi-zhi-de-lu-jing-lcof/)

## 一、题意与约束

给你二叉树的根节点 `root` 和一个整数目标和 `targetSum` ，找出所有 <strong>从根节点到叶子节点</strong> 路径总和等于给定目标和的路径。

<strong>叶子节点</strong> 是指没有子节点的节点。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/01/18/pathsumii1.jpg)

```
输入：root = [5,4,8,11,null,13,4,7,2,null,null,5,1], targetSum = 22
输出：[[5,4,11,2],[5,8,4,5]]
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/01/18/pathsum2.jpg)

```
输入：root = [1,2,3], targetSum = 5
输出：[]
```

<strong>示例 3：</strong>

```
输入：root = [1,2], targetSum = 0
输出：[]
```

<strong>提示：</strong>

- 树中节点总数在范围 `[0, 5000]` 内

- `-1000 <= Node.val <= 1000`

- `-1000 <= targetSum <= 1000`

注意：本题与主站 113 题相同：[https://leetcode.cn/problems/path-sum-ii/](https://leetcode.cn/problems/path-sum-ii/)

## 二、思考过程

先抓住题目的对象与目标：**二叉树中和为目标值的路径**。它被标记为「树、深度优先搜索、回溯、二叉树」，难度为「中等」。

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
    def pathTarget(self, root: Optional[TreeNode], target: int) -> List[List[int]]:
        res = []

        def dfs(node, cur, path):
            if not node:
                return
            cur += node.val
            path.append(node.val)
            if not node.left and not node.right:
                if cur == target:
                    res.append(path[:])
            else:
                dfs(node.left, cur, path)
                dfs(node.right, cur, path)
            path.pop()

        dfs(root, 0, [])
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 1 行：`# Definition for a binary tree node.` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 搜索函数展开状态空间 |
| 返回 | 第 13 行 `return`；第 25 行 `return res` |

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
    A["读题：二叉树中和为目标值的路径"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

