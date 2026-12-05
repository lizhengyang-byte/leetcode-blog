---
title: "222. 完全二叉树的节点个数"
problem_id: "222"
slug: "count-complete-tree-nodes"
difficulty: "中等"
category: "二分查找"
tags: ["位运算", "树", "二分查找", "二叉树"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-complete-tree-nodes/"
generated: "2026-12-05"
---

# 222. 完全二叉树的节点个数

> **难度**：中等　**主题**：位运算 · 树 · 二分查找 · 二叉树　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-complete-tree-nodes/)

## 一、题意与约束

给你一棵<strong>完全二叉树</strong> 的根节点 `root` ，求出该树的节点个数。

[完全二叉树](https://baike.baidu.com/item/%E5%AE%8C%E5%85%A8%E4%BA%8C%E5%8F%89%E6%A0%91/7773232?fr=aladdin) 的定义如下：在完全二叉树中，除了最底层节点可能没填满外，其余每层节点数都达到最大值，并且最下面一层的节点都集中在该层最左边的若干位置。若最底层为第 `h` 层（从第 0 层开始），则该层包含 `1~ 2<sup>h</sup>` 个节点。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/01/14/complete.jpg)

```
输入：root = [1,2,3,4,5,6]
输出：6
```

<strong>示例 2：</strong>

```
输入：root = []
输出：0
```

<strong>示例 3：</strong>

```
输入：root = [1]
输出：1
```

<strong>提示：</strong>

- 树中节点的数目范围是`[0, 5 * 10⁴]`

- `0 <= Node.val <= 5 * 10⁴`

- 题目数据保证输入的树是 <strong>完全二叉树</strong>

<strong>进阶：</strong>遍历树来统计节点是一种时间复杂度为 `O(n)` 的简单解决方案。你可以设计一个更快的算法吗？

## 二、思考过程

先抓住题目的对象与目标：**完全二叉树的节点个数**。它被标记为「位运算、树、二分查找、二叉树」，难度为「中等」。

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
from typing import List, Optional
class Solution:
    def countNodes(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        def depth(node):
            d = 0
            while node:
                d += 1
                node = node.left
            return d
        d = depth(root)
        if d == 1:
            return 1
        def exists(idx):
            node = root
            for bit in range(d - 2, -1, -1):
                node = node.right if (idx >> bit) & 1 else node.left
                if not node:
                    return False
            return True
        lo, hi = 0, (1 << (d - 1)) - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            if exists(mid):
                lo = mid + 1
            else:
                hi = mid - 1
        return (1 << (d - 1)) - 1 + lo

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 8 行：`while node:` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 5 行 `return 0`；第 11 行 `return d` |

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
    A["读题：完全二叉树的节点个数"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

