---
title: "2583. 二叉树中的第 K 大层和"
problem_id: "2583"
slug: "kth-largest-sum-in-a-binary-tree"
difficulty: "中等"
category: "树与递归"
tags: ["树", "广度优先搜索", "二叉树", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/kth-largest-sum-in-a-binary-tree/"
generated: "2026-12-04"
---

# 2583. 二叉树中的第 K 大层和

> **难度**：中等　**主题**：树 · 广度优先搜索 · 二叉树 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/kth-largest-sum-in-a-binary-tree/)

## 一、题意与约束

给你一棵二叉树的根节点 `root` 和一个正整数 `k` 。

树中的 <strong>层和</strong> 是指 <strong>同一层</strong> 上节点值的总和。

返回树中第 `k` 大的层和（不一定不同）。如果树少于 `k` 层，则返回 `-1` 。

<strong>注意</strong>，如果两个节点与根节点的距离相同，则认为它们在同一层。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/12/14/binaryytreeedrawio-2.png)

```
输入：root = [5,8,9,2,1,3,7,4,6], k = 2
输出：13
解释：树中每一层的层和分别是：
- Level 1: 5
- Level 2: 8 + 9 = 17
- Level 3: 2 + 1 + 3 + 7 = 13
- Level 4: 4 + 6 = 10
第 2 大的层和等于 13 。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/12/14/treedrawio-3.png)

```
输入：root = [1,2,null,3], k = 1
输出：3
解释：最大的层和是 3 。
```

<strong>提示：</strong>

- 树中的节点数为 `n`

- `2 <= n <= 10⁵`

- `1 <= Node.val <= 10⁶`

- `1 <= k <= n`

## 二、思考过程

先抓住题目的对象与目标：**二叉树中的第 K 大层和**。它被标记为「树、广度优先搜索、二叉树、排序」，难度为「中等」。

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
    def kthLargestLevelSum(self, root: Optional[TreeNode], k: int) -> int:
        if not root:
            return -1
        q = [root]
        sums = []
        while q:
            s = 0
            nxt = []
            for node in q:
                s += node.val
                if node.left:
                    nxt.append(node.left)
                if node.right:
                    nxt.append(node.right)
            sums.append(s)
            q = nxt
        if len(sums) < k:
            return -1
        sums.sort(reverse=True)
        return sums[k - 1]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 7 行：`while q:` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 4 行 `return -1`；第 19 行 `return -1` |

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
    A["读题：二叉树中的第 K 大层和"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

