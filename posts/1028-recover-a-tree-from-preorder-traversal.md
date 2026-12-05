---
title: "1028. 从先序遍历还原二叉树"
problem_id: "1028"
slug: "recover-a-tree-from-preorder-traversal"
difficulty: "困难"
category: "树与递归"
tags: ["树", "深度优先搜索", "字符串", "二叉树"]
language: "Python 3"
source: "https://leetcode.cn/problems/recover-a-tree-from-preorder-traversal/"
generated: "2026-12-05"
---

# 1028. 从先序遍历还原二叉树

> **难度**：困难　**主题**：树 · 深度优先搜索 · 字符串 · 二叉树　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/recover-a-tree-from-preorder-traversal/)

## 一、题意与约束

我们从二叉树的根节点 `root` 开始进行深度优先搜索。

在遍历中的每个节点处，我们输出 `D` 条短划线（其中 `D` 是该节点的深度），然后输出该节点的值。（<em>如果节点的深度为`D`，则其直接子节点的深度为`D + 1`。根节点的深度为`0`）。</em>

如果节点只有一个子节点，那么保证该子节点为左子节点。

给出遍历输出 `S`，还原树并返回其根节点 `root`。

<strong>示例 1：</strong>

<strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2019/04/12/recover-a-tree-from-preorder-traversal.png)

</strong>

```
输入："1-2--3--4-5--6--7"
输出：[1,2,5,3,4,6,7]
```

<strong>示例 2：</strong>

<strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2019/04/12/screen-shot-2019-04-10-at-114101-pm.png)

</strong>

```
输入："1-2--3---4-5--6---7"
输出：[1,2,5,3,null,6,null,4,null,7]
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2019/04/12/screen-shot-2019-04-10-at-114955-pm.png)

```
输入："1-401--349---90--88"
输出：[1,401,null,349,88,90]
```

<strong>提示：</strong>

- 原始树中的节点数介于 `1` 和 `1000` 之间。

- 每个节点的值介于 `1` 和 `10 ^ 9` 之间。

## 二、思考过程

先抓住题目的对象与目标：**从先序遍历还原二叉树**。它被标记为「树、深度优先搜索、字符串、二叉树」，难度为「困难」。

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
    def recoverFromPreorder(self, S):
        self.pos = 0
        def read_num():
            num = 0
            while self.pos < len(S) and S[self.pos].isdigit():
                num = num * 10 + int(S[self.pos])
                self.pos += 1
            return num
        def build(depth):
            if self.pos >= len(S):
                return None
            dashes = 0
            while self.pos < len(S) and S[self.pos] == '-':
                dashes += 1
                self.pos += 1
            if dashes != depth:
                self.pos -= dashes
                return None
            node = TreeNode(read_num())
            node.left = build(depth + 1)
            node.right = build(depth + 1)
            return node
        return build(0)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 6 行：`while self.pos < len(S) and S[self.pos].isdigit():` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 9 行 `return num`；第 12 行 `return None` |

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
    A["读题：从先序遍历还原二叉树"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

