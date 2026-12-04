---
title: "2471. 逐层排序二叉树所需的最少操作数目"
problem_id: "2471"
slug: "minimum-number-of-operations-to-sort-a-binary-tree-by-level"
difficulty: "中等"
category: "树与递归"
tags: ["树", "广度优先搜索", "二叉树"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-number-of-operations-to-sort-a-binary-tree-by-level/"
generated: "2026-12-04"
---

# 2471. 逐层排序二叉树所需的最少操作数目

> **难度**：中等　**主题**：树 · 广度优先搜索 · 二叉树　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-number-of-operations-to-sort-a-binary-tree-by-level/)

## 一、题意与约束

给你一个 <strong>值互不相同</strong> 的二叉树的根节点 `root` 。

在一步操作中，你可以选择 <strong>同一层</strong> 上任意两个节点，交换这两个节点的值。

返回每一层按 <strong>严格递增顺序</strong> 排序所需的最少操作数目。

节点的 <strong>层数</strong> 是该节点和根节点之间的路径的边数。

<strong>示例 1 ：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/09/18/image-20220918174006-2.png)

```
输入：root = [1,4,3,7,6,8,5,null,null,null,null,9,null,10]
输出：3
解释：
- 交换 4 和 3 。第 2 层变为 [3,4] 。
- 交换 7 和 5 。第 3 层变为 [5,6,8,7] 。
- 交换 8 和 7 。第 3 层变为 [5,6,7,8] 。
共计用了 3 步操作，所以返回 3 。
可以证明 3 是需要的最少操作数目。
```

<strong>示例 2 ：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/09/18/image-20220918174026-3.png)

```
输入：root = [1,3,2,7,6,5,4]
输出：3
解释：
- 交换 3 和 2 。第 2 层变为 [2,3] 。 
- 交换 7 和 4 。第 3 层变为 [4,6,5,7] 。 
- 交换 6 和 5 。第 3 层变为 [4,5,6,7] 。
共计用了 3 步操作，所以返回 3 。 
可以证明 3 是需要的最少操作数目。
```

<strong>示例 3 ：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/09/18/image-20220918174052-4.png)

```
输入：root = [1,2,3,4,5,6]
输出：0
解释：每一层已经按递增顺序排序，所以返回 0 。
```

<strong>提示：</strong>

- 树中节点的数目在范围 `[1, 10⁵]` 。

- `1 <= Node.val <= 10⁵`

- 树中的所有值 <strong>互不相同</strong> 。

## 二、思考过程

先抓住题目的对象与目标：**逐层排序二叉树所需的最少操作数目**。它被标记为「树、广度优先搜索、二叉树」，难度为「中等」。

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
    def minimumOperations(self, root):
        from collections import deque
        q=deque([root]); tot=0
        while q:
            vals=[]
            for _ in range(len(q)):
                node=q.popleft(); vals.append(node.val)
                if node.left: q.append(node.left)
                if node.right: q.append(node.right)
            target=sorted(vals)
            idx={v:i for i,v in enumerate(target)}
            cur=vals[:]
            seen=[False]*len(cur); ops=0
            for i in range(len(cur)):
                if seen[i] or cur[i]==target[i]: continue
                j=i; size=0
                while not seen[j]:
                    seen[j]=True; j=idx[cur[j]]; size+=1
                ops+=size-1
            tot+=ops
        return tot
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 5 行：`while q:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；队列控制搜索顺序 |
| 返回 | 第 22 行 `return tot` |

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
    A["读题：逐层排序二叉树所需的最少操作数目"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

