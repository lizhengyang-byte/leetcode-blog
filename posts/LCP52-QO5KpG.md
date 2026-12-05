---
title: "LCP 52. 二叉搜索树染色"
problem_id: "LCP 52"
slug: "QO5KpG"
difficulty: "中等"
category: "二分查找"
tags: ["树", "线段树", "Binary Search Tree", "数组", "二分查找", "二叉树", "有序集合"]
language: "Python 3"
source: "https://leetcode.cn/problems/QO5KpG/"
generated: "2026-12-05"
---

# LCP 52. 二叉搜索树染色

> **难度**：中等　**主题**：树 · 线段树 · Binary Search Tree · 数组 · 二分查找 · 二叉树 · 有序集合　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/QO5KpG/)

## 一、题意与约束

欢迎各位勇者来到力扣城，本次试炼主题为「二叉搜索树染色」。

每位勇士面前设有一个**二叉搜索树**的模型，模型的根节点为 `root`，树上的各个节点值均不重复。初始时，所有节点均为蓝色。现在按顺序对这棵二叉树进行若干次操作， `ops[i] = [type, x, y]` 表示第 `i` 次操作为：
+ `type` 等于 0 时，将节点值范围在 `[x, y]` 的节点均染蓝
+ `type` 等于 1 时，将节点值范围在 `[x, y]` 的节点均染红

请返回完成所有染色后，该二叉树中红色节点的数量。

**注意：**
+ 题目保证对于每个操作的 `x`、`y` 值定出现在二叉搜索树节点中

**示例 1：**
>输入：`root = [1,null,2,null,3,null,4,null,5], ops = [[1,2,4],[1,1,3],[0,3,5]]`
>
>输出：`2`
>
>解释：
>第 0 次操作，将值为 2、3、4 的节点染红；
>第 1 次操作，将值为 1、2、3 的节点染红；
>第 2 次操作，将值为 3、4、5 的节点染蓝；
>因此，最终值为 1、2 的节点为红色节点，返回数量 2
![image.png](https://pic.leetcode.cn/1649833948-arSlXd-image.png){:width=230px}

**示例 2：**
>输入：`root = [4,2,7,1,null,5,null,null,null,null,6]` 
>`ops = [[0,2,2],[1,1,5],[0,4,5],[1,5,7]]`
>
>输出：`5`
>
>解释：
>第 0 次操作，将值为 2 的节点染蓝；
>第 1 次操作，将值为 1、2、4、5 的节点染红；
>第 2 次操作，将值为 4、5 的节点染蓝；
>第 3 次操作，将值为 5、6、7 的节点染红；
>因此，最终值为 1、2、5、6、7 的节点为红色节点，返回数量 5
![image.png](https://pic.leetcode.cn/1649833763-BljEbP-image.png){:width=230px}

**提示：**
+ `1 <= 二叉树节点数量 <= 10^5`
+ `1 <= ops.length <= 10^5`
+ `ops[i].length == 3`
+ `ops[i][0]` 仅为 `0` or `1`
+ `0 <= ops[i][1] <= ops[i][2] <= 10^9`
+ `0 <= 节点值 <= 10^9`

## 二、思考过程

先抓住题目的对象与目标：**二叉搜索树染色**。它被标记为「树、线段树、Binary Search Tree、数组」，难度为「中等」。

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
from bisect import bisect_left, bisect_right

class Solution:
    def getNumber(self, root, ops: list) -> int:
        vals = []
        def inorder(node):
            if not node:
                return
            inorder(node.left)
            vals.append(node.val)
            inorder(node.right)
        inorder(root)
        m = len(vals)
        parent = list(range(m + 1))

        def find(i):
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i

        ans = 0
        for typ, x, y in reversed(ops):
            lo = bisect_left(vals, x)
            hi = bisect_right(vals, y) - 1
            i = find(lo)
            while i <= hi:
                if typ == 1:
                    ans += 1
                parent[i] = find(i + 1)
                i = find(i)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 17 行：`while parent[i] != i:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 8 行 `return`；第 20 行 `return i` |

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
    A["读题：二叉搜索树染色"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

