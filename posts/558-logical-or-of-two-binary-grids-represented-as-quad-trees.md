---
title: "558. 四叉树交集"
problem_id: "558"
slug: "logical-or-of-two-binary-grids-represented-as-quad-trees"
difficulty: "中等"
category: "二分查找"
tags: ["树", "分治"]
language: "Python 3"
source: "https://leetcode.cn/problems/logical-or-of-two-binary-grids-represented-as-quad-trees/"
generated: "2026-12-05"
---

# 558. 四叉树交集

> **难度**：中等　**主题**：树 · 分治　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/logical-or-of-two-binary-grids-represented-as-quad-trees/)

## 一、题意与约束

二进制矩阵中的所有元素不是 <strong>0</strong> 就是 <strong>1</strong>。

给你两个四叉树，`quadTree1` 和 `quadTree2`。其中 `quadTree1` 表示一个 `n * n` 二进制矩阵，而 `quadTree2` 表示另一个 `n * n` 二进制矩阵。

请你返回一个表示 `n * n` 二进制矩阵的四叉树，它是 `quadTree1` 和 `quadTree2` 所表示的两个二进制矩阵进行 <strong>按位逻辑或运算</strong> 的结果。

注意，当 `isLeaf` 为 <strong>False</strong>时，你可以把 <strong>True</strong> 或者 <strong>False</strong> 赋值给节点，两种值都会被判题机制 <strong>接受</strong> 。

四叉树数据结构中，每个内部节点只有四个子节点。此外，每个节点都有两个属性：

- `val`：储存叶子结点所代表的区域的值。1 对应 <strong>True</strong>，0 对应 <strong>False</strong>；

- `isLeaf`: 当这个节点是一个叶子结点时为 <strong>True</strong>，如果它有 4 个子节点则为 <strong>False</strong> 。

```
class Node {
 public boolean val;
 public boolean isLeaf;
 public Node topLeft;
 public Node topRight;
 public Node bottomLeft;
 public Node bottomRight;
}
```

我们可以按以下步骤为二维区域构建四叉树：

- 如果当前网格的值相同（即，全为 `0` 或者全为 `1`），将 `isLeaf` 设为 True ，将 `val` 设为网格相应的值，并将四个子节点都设为 Null 然后停止。

- 如果当前网格的值不同，将 `isLeaf` 设为 False， 将 `val` 设为任意值，然后如下图所示，将当前网格划分为四个子网格。

- 使用适当的子网格递归每个子节点。

![题面示意图](https://assets.leetcode.com/uploads/2020/02/11/new_top.png)

如果你想了解更多关于四叉树的内容，可以参考 [百科](https://baike.baidu.com/item/%E5%9B%9B%E5%8F%89%E6%A0%91/8557650)。

<strong>四叉树格式：</strong>

输出为使用层序遍历后四叉树的序列化形式，其中 `null` 表示路径终止符，其下面不存在节点。

它与二叉树的序列化非常相似。唯一的区别是节点以列表形式表示 `[isLeaf, val]` 。

如果 `isLeaf` 或者 `val` 的值为 True ，则表示它在列表 `[isLeaf, val]` 中的值为 <strong>1</strong> ；如果 `isLeaf` 或者 `val` 的值为 False ，则表示值为 <strong>0</strong>。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2020/02/11/qt1.png)

![题面示意图](https://assets.leetcode.com/uploads/2020/02/11/qt2.png)

```
输入：quadTree1 = [[0,1],[1,1],[1,1],[1,0],[1,0]]
, quadTree2 = [[0,1],[1,1],[0,1],[1,1],[1,0],null,null,null,null,[1,0],[1,0],[1,1],[1,1]]
输出：[[0,0],[1,1],[1,1],[1,1],[1,0]]
解释：quadTree1 和 quadTree2 如上所示。由四叉树所表示的二进制矩阵也已经给出。
如果我们对这两个矩阵进行按位逻辑或运算，则可以得到下面的二进制矩阵，由一个作为结果的四叉树表示。
注意，我们展示的二进制矩阵仅仅是为了更好地说明题意，你无需构造二进制矩阵来获得结果四叉树。
```

<strong>示例 2：</strong>

```
输入：quadTree1 = [[1,0]]
, quadTree2 = [[1,0]]
输出：[[1,0]]
解释：两个数所表示的矩阵大小都为 1*1，值全为 0 
结果矩阵大小为 1*1，值全为 0 。
```

<strong>提示：</strong>

- `quadTree1` 和 `quadTree2` 都是符合题目要求的四叉树，每个都代表一个 `n * n` 的矩阵。

- `n == 2<sup>x</sup>` ，其中 `0 <= x <= 9`.

## 二、思考过程

先抓住题目的对象与目标：**四叉树交集**。它被标记为「树、分治」，难度为「中等」。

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
class Solution:
    def intersect(self, q1: 'Node', q2: 'Node') -> 'Node':
        def leaf(val):
            return Node(val == 1, val == 1, None, None, None, None)
        if q1.isLeaf:
            return q1 if q1.val else q2
        if q2.isLeaf:
            return q2 if q2.val else q1
        t = Node(True, False, None, None, None, None)
        t.topLeft = self.intersect(q1.topLeft, q2.topLeft)
        t.topRight = self.intersect(q1.topRight, q2.topRight)
        t.bottomLeft = self.intersect(q1.bottomLeft, q2.bottomLeft)
        t.bottomRight = self.intersect(q1.bottomRight, q2.bottomRight)
        kids = [t.topLeft, t.topRight, t.bottomLeft, t.bottomRight]
        if all(k.isLeaf for k in kids) and all(k.val == kids[0].val for k in kids):
            return Node(kids[0].val, True, None, None, None, None)
        t.isLeaf = False
        return t

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 15 行：`if all(k.isLeaf for k in kids) and all(k.val == kids[0].val for k in kids):` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 4 行 `return Node(val == 1, val == 1, None, None, None, None)`；第 6 行 `return q1 if q1.val else q2` |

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
    A["读题：四叉树交集"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

