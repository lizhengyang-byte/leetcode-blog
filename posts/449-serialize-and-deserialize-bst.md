---
title: "449. 序列化和反序列化二叉搜索树"
problem_id: "449"
slug: "serialize-and-deserialize-bst"
difficulty: "中等"
category: "树与递归"
tags: ["树", "深度优先搜索", "广度优先搜索", "设计", "Binary Search Tree", "字符串", "二叉树"]
language: "Python 3"
source: "https://leetcode.cn/problems/serialize-and-deserialize-bst/"
generated: "2026-12-05"
---

# 449. 序列化和反序列化二叉搜索树

> **难度**：中等　**主题**：树 · 深度优先搜索 · 广度优先搜索 · 设计 · Binary Search Tree · 字符串 · 二叉树　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/serialize-and-deserialize-bst/)

## 一、题意与约束

序列化是将数据结构或对象转换为一系列位的过程，以便它可以存储在文件或内存缓冲区中，或通过网络连接链路传输，以便稍后在同一个或另一个计算机环境中重建。

设计一个算法来序列化和反序列化<strong>二叉搜索树</strong> 。 对序列化/反序列化算法的工作方式没有限制。 您只需确保二叉搜索树可以序列化为字符串，并且可以将该字符串反序列化为最初的二叉搜索树。

<strong>编码的字符串应尽可能紧凑。</strong>

<strong>示例 1：</strong>

```
输入：root = [2,1,3]
输出：[2,1,3]
```

<strong>示例 2：</strong>

```
输入：root = []
输出：[]
```

<strong>提示：</strong>

- 树中节点数范围是 `[0, 10⁴]`

- `0 <= Node.val <= 10⁴`

- 题目数据 <strong>保证</strong> 输入的树是一棵二叉搜索树。

## 二、思考过程

先抓住题目的对象与目标：**序列化和反序列化二叉搜索树**。它被标记为「树、深度优先搜索、广度优先搜索、设计」，难度为「中等」。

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
from typing import List, Optional
class Codec:

    def serialize(self, root: Optional[TreeNode]) -> str:
        out = []
        def dfs(node):
            if node:
                out.append(str(node.val))
                dfs(node.left)
                dfs(node.right)
        dfs(root)
        return ','.join(out)

    def deserialize(self, data: str) -> Optional[TreeNode]:
        if not data:
            return None
        vals = [int(x) for x in data.split(',')]
        idx = [0]
        def build(lo, hi):
            if idx[0] >= len(vals) or not (lo < vals[idx[0]] < hi):
                return None
            v = vals[idx[0]]
            idx[0] += 1
            node = TreeNode(v)
            node.left = build(lo, v)
            node.right = build(v, hi)
            return node
        return build(float('-inf'), float('inf'))

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 17 行：`vals = [int(x) for x in data.split(',')]` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 搜索函数展开状态空间 |
| 返回 | 第 12 行 `return ','.join(out)`；第 16 行 `return None` |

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
    A["读题：序列化和反序列化二叉搜索树"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

