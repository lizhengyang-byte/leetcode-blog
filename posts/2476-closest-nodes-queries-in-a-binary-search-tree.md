---
title: "2476. 二叉搜索树最近节点查询"
problem_id: "2476"
slug: "closest-nodes-queries-in-a-binary-search-tree"
difficulty: "中等"
category: "二分查找"
tags: ["树", "深度优先搜索", "Binary Search Tree", "数组", "二分查找", "二叉树"]
language: "Python 3"
source: "https://leetcode.cn/problems/closest-nodes-queries-in-a-binary-search-tree/"
generated: "2026-12-05"
---

# 2476. 二叉搜索树最近节点查询

> **难度**：中等　**主题**：树 · 深度优先搜索 · Binary Search Tree · 数组 · 二分查找 · 二叉树　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/closest-nodes-queries-in-a-binary-search-tree/)

## 一、题意与约束

给你一个 <strong>二叉搜索树</strong> 的根节点 `root` ，和一个由正整数组成、长度为 `n` 的数组 `queries` 。

请你找出一个长度为 `n` 的 <strong>二维</strong> 答案数组 `answer` ，其中 `answer[i] = [min<sub>i</sub>, max<sub>i</sub>]` ：

- `min<sub>i</sub>` 是树中小于等于 `queries[i]` 的 <strong>最大值</strong> 。如果不存在这样的值，则使用 `-1` 代替。

- `max<sub>i</sub>` 是树中大于等于 `queries[i]` 的 <strong>最小值</strong> 。如果不存在这样的值，则使用 `-1` 代替。

返回数组 `answer` 。

<strong>示例 1 ：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/09/28/bstreeedrawioo.png)

```
输入：root = [6,2,13,1,4,9,15,null,null,null,null,null,null,14], queries = [2,5,16]
输出：[[2,2],[4,6],[15,-1]]
解释：按下面的描述找出并返回查询的答案：
- 树中小于等于 2 的最大值是 2 ，且大于等于 2 的最小值也是 2 。所以第一个查询的答案是 [2,2] 。
- 树中小于等于 5 的最大值是 4 ，且大于等于 5 的最小值是 6 。所以第二个查询的答案是 [4,6] 。
- 树中小于等于 16 的最大值是 15 ，且大于等于 16 的最小值不存在。所以第三个查询的答案是 [15,-1] 。
```

<strong>示例 2 ：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/09/28/bstttreee.png)

```
输入：root = [4,null,9], queries = [3]
输出：[[-1,4]]
解释：树中不存在小于等于 3 的最大值，且大于等于 3 的最小值是 4 。所以查询的答案是 [-1,4] 。
```

<strong>提示：</strong>

- 树中节点的数目在范围 `[2, 10⁵]` 内

- `1 <= Node.val <= 10⁶`

- `n == queries.length`

- `1 <= n <= 10⁵`

- `1 <= queries[i] <= 10⁶`

## 二、思考过程

先抓住题目的对象与目标：**二叉搜索树最近节点查询**。它被标记为「树、深度优先搜索、Binary Search Tree、数组」，难度为「中等」。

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
import bisect

class Solution:
    def closestNodes(self, root: Optional[TreeNode], queries: List[int]) -> List[List[int]]:
        arr = []
        def ino(u):
            if u:
                ino(u.left)
                arr.append(u.val)
                ino(u.right)
        ino(root)
        res = []
        for q in queries:
            i = bisect.bisect_right(arr, q)
            lo = arr[i - 1] if i > 0 else -1
            j = bisect.bisect_left(arr, q)
            hi = arr[j] if j < len(arr) else -1
            res.append([lo, hi])
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 13 行：`for q in queries:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 19 行 `return res` |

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
    A["读题：二叉搜索树最近节点查询"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

