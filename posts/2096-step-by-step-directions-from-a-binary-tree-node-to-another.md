---
title: "2096. 从二叉树一个节点到另一个节点每一步的方向"
problem_id: "2096"
slug: "step-by-step-directions-from-a-binary-tree-node-to-another"
difficulty: "中等"
category: "树与递归"
tags: ["树", "深度优先搜索", "字符串", "二叉树", "最近公共祖先", "Binary Lifting"]
language: "Python 3"
source: "https://leetcode.cn/problems/step-by-step-directions-from-a-binary-tree-node-to-another/"
generated: "2026-12-04"
---

# 2096. 从二叉树一个节点到另一个节点每一步的方向

> **难度**：中等　**主题**：树 · 深度优先搜索 · 字符串 · 二叉树 · 最近公共祖先 · Binary Lifting　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/step-by-step-directions-from-a-binary-tree-node-to-another/)

## 一、题意与约束

给你一棵 <strong>二叉树</strong> 的根节点 `root` ，这棵二叉树总共有 `n` 个节点。每个节点的值为 `1` 到 `n` 中的一个整数，且互不相同。给你一个整数 `startValue` ，表示起点节点 `s` 的值，和另一个不同的整数 `destValue` ，表示终点节点 `t` 的值。

请找到从节点 `s` 到节点 `t` 的 <strong>最短路径</strong> ，并以字符串的形式返回每一步的方向。每一步用 <strong>大写</strong> 字母 `'L'` ，`'R'` 和 `'U'` 分别表示一种方向：

- `'L'` 表示从一个节点前往它的 <strong>左孩子</strong> 节点。

- `'R'` 表示从一个节点前往它的 <strong>右孩子</strong> 节点。

- `'U'` 表示从一个节点前往它的 <strong>父</strong> 节点。

请你返回从 `s` 到 `t` <strong>最短路径</strong> 每一步的方向。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/11/15/eg1.png)

```
输入：root = [5,1,2,3,null,6,4], startValue = 3, destValue = 6
输出："UURL"
解释：最短路径为：3 → 1 → 5 → 2 → 6 。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/11/15/eg2.png)

```
输入：root = [2,1], startValue = 2, destValue = 1
输出："L"
解释：最短路径为：2 → 1 。
```

<strong>提示：</strong>

- 树中节点数目为 `n` 。

- `2 <= n <= 10⁵`

- `1 <= Node.val <= n`

- 树中所有节点的值 <strong>互不相同</strong> 。

- `1 <= startValue, destValue <= n`

- `startValue != destValue`

## 二、思考过程

先抓住题目的对象与目标：**从二叉树一个节点到另一个节点每一步的方向**。它被标记为「树、深度优先搜索、字符串、二叉树」，难度为「中等」。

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
    def getDirections(self, root, startValue, destValue):
        def collect(node, target, path):
            if not node: return False
            if node.val == target: return True
            path.append('L')
            if collect(node.left, target, path): return True
            path.pop()
            path.append('R')
            if collect(node.right, target, path): return True
            path.pop()
            return False
        p1, p2 = [], []
        collect(root, startValue, p1)
        collect(root, destValue, p2)
        i = 0
        while i < len(p1) and i < len(p2) and p1[i] == p2[i]:
            i += 1
        return 'U' * (len(p1) - i) + ''.join(p2[i:])

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 17 行：`while i < len(p1) and i < len(p2) and p1[i] == p2[i]:` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 4 行 `if not node: return False`；第 5 行 `if node.val == target: return True` |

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
    A["读题：从二叉树一个节点到另一个节点每一步的方向"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

