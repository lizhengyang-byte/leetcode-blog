---
title: "655. 输出二叉树"
problem_id: "655"
slug: "print-binary-tree"
difficulty: "中等"
category: "树与递归"
tags: ["树", "深度优先搜索", "广度优先搜索", "二叉树"]
language: "Python 3"
source: "https://leetcode.cn/problems/print-binary-tree/"
generated: "2026-12-05"
---

# 655. 输出二叉树

> **难度**：中等　**主题**：树 · 深度优先搜索 · 广度优先搜索 · 二叉树　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/print-binary-tree/)

## 一、题意与约束

给你一棵二叉树的根节点 `root` ，请你构造一个下标从 <strong>0</strong> 开始、大小为 `m x n` 的字符串矩阵 `res` ，用以表示树的 <strong>格式化布局</strong> 。构造此格式化布局矩阵需要遵循以下规则：

- 树的 <strong>高度</strong> 为 `height` ，矩阵的行数 `m` 应该等于 `height + 1` 。

- 矩阵的列数 `n` 应该等于 `2<sup>height+1</sup>- 1` 。

- <strong>根节点</strong> 需要放置在 <strong>顶行</strong> 的 <strong>正中间</strong> ，对应位置为 `res[0][(n-1)/2]` 。

- 对于放置在矩阵中的每个节点，设对应位置为 `res[r][c]` ，将其左子节点放置在 `res[r+1][c-2<sup>height-r-1</sup>]` ，右子节点放置在 `res[r+1][c+2<sup>height-r-1</sup>]` 。

- 继续这一过程，直到树中的所有节点都妥善放置。

- 任意空单元格都应该包含空字符串 `""` 。

返回构造得到的矩阵<em></em>`res` 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/05/03/print1-tree.jpg)

```
输入：root = [1,2]
输出：
[["","1",""],
 ["2","",""]]
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/05/03/print2-tree.jpg)

```
输入：root = [1,2,3,null,4]
输出：
[["","","","1","","",""],
 ["","2","","","","3",""],
 ["","","4","","","",""]]
```

<strong>提示：</strong>

- 树中节点数在范围 `[1, 2¹⁰]` 内

- `-99 <= Node.val <= 99`

- 树的深度在范围 `[1, 10]` 内

## 二、思考过程

先抓住题目的对象与目标：**输出二叉树**。它被标记为「树、深度优先搜索、广度优先搜索、二叉树」，难度为「中等」。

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
    def printTree(self, root: Optional[TreeNode]) -> List[List[str]]:
        def h(node):
            if not node:
                return 0
            return 1 + max(h(node.left), h(node.right))
        H = h(root)
        W = (1 << H) - 1
        res = [['']*W for _ in range(H)]

        def fill(node, r, l, rr):
            if not node:
                return
            mid = (l + rr) // 2
            res[r][mid] = str(node.val)
            fill(node.left, r+1, l, mid-1)
            fill(node.right, r+1, mid+1, rr)

        fill(root, 0, 0, W-1)
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 9 行：`res = [['']*W for _ in range(H)]` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 5 行 `return 0`；第 6 行 `return 1 + max(h(node.left), h(node.right))` |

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
    A["读题：输出二叉树"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

