---
title: "1932. 合并多棵二叉搜索树"
problem_id: "1932"
slug: "merge-bsts-to-create-single-bst"
difficulty: "困难"
category: "哈希表"
tags: ["树", "深度优先搜索", "Binary Search Tree", "数组", "哈希表", "二叉树"]
language: "Python 3"
source: "https://leetcode.cn/problems/merge-bsts-to-create-single-bst/"
generated: "2026-12-05"
---

# 1932. 合并多棵二叉搜索树

> **难度**：困难　**主题**：树 · 深度优先搜索 · Binary Search Tree · 数组 · 哈希表 · 二叉树　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/merge-bsts-to-create-single-bst/)

## 一、题意与约束

给你 `n` 个 <strong>二叉搜索树的根节点</strong> ，存储在数组 `trees` 中（<strong>下标从 0 开始</strong>），对应 `n` 棵不同的二叉搜索树。`trees` 中的每棵二叉搜索树 <strong>最多有 3 个节点</strong> ，且不存在值相同的两个根节点。在一步操作中，将会完成下述步骤：

- 选择两个 <strong>不同的</strong> 下标 `i` 和 `j` ，要求满足在 `trees[i]` 中的某个 <strong>叶节点</strong> 的值等于 `trees[j]` 的 <strong>根节点的值</strong> 。

- 用 `trees[j]` 替换 `trees[i]` 中的那个叶节点。

- 从 `trees` 中移除 `trees[j]` 。

如果在执行 `n - 1` 次操作后，能形成一棵有效的二叉搜索树，则返回结果二叉树的 <strong>根节点</strong> ；如果无法构造一棵有效的二叉搜索树<em>，</em>返回<em></em>`null` 。

二叉搜索树是一种二叉树，且树中每个节点均满足下述属性：

- 任意节点的左子树中的值都 <strong>严格小于</strong> 此节点的值。

- 任意节点的右子树中的值都 <strong>严格大于</strong> 此节点的值。

叶节点是不含子节点的节点。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/06/08/d1.png)

```
输入：trees = [[2,1],[3,2,5],[5,4]]
输出：[3,2,5,1,null,4]
解释：
第一步操作中，选出 i=1 和 j=0 ，并将 trees[0] 合并到 trees[1] 中。
删除 trees[0] ，trees = [[3,2,5,1],[5,4]] 。

在第二步操作中，选出 i=0 和 j=1 ，将 trees[1] 合并到 trees[0] 中。
删除 trees[1] ，trees = [[3,2,5,1,null,4]] 。

结果树如上图所示，为一棵有效的二叉搜索树，所以返回该树的根节点。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/06/08/d2.png)

```
输入：trees = [[5,3,8],[3,2,6]]
输出：[]
解释：
选出 i=0 和 j=1 ，然后将 trees[1] 合并到 trees[0] 中。
删除 trees[1] ，trees = [[5,3,8,2,6]] 。

结果树如上图所示。仅能执行一次有效的操作，但结果树不是一棵有效的二叉搜索树，所以返回 null 。
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/06/08/d3.png)

```
输入：trees = [[5,4],[3]]
输出：[]
解释：无法执行任何操作。
```

<strong>提示：</strong>

- `n == trees.length`

- `1 <= n <= 5 * 10⁴`

- 每棵树中节点数目在范围 `[1, 3]` 内。

- 输入数据的每个节点可能有子节点但不存在子节点的子节点

- `trees` 中不存在两棵树根节点值相同的情况。

- 输入中的所有树都是 <strong>有效的二叉树搜索树</strong> 。

- `1 <= TreeNode.val <= 5 * 10⁴`.

## 二、思考过程

先抓住题目的对象与目标：**合并多棵二叉搜索树**。它被标记为「树、深度优先搜索、Binary Search Tree、数组」，难度为「困难」。

第一层思考：需要频繁回答“这个值出现过吗/出现几次/上次在哪里”。哈希表把查询从线性比较降为期望常数时间，用空间换时间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **哈希表**。形式化建模如下：

把值域 $U$ 映射到桶数组 $B[0..m-1]$：
$$h:U\to\lbrace 0,\ldots,m-1\rbrace.$$
理想均匀假设下，单次查找的期望代价为 $O(1+\alpha)$，其中 $\alpha=n/m$ 为装载因子。若用链地址法，桶内比较次数服从参数很小的分布。

![哈希表结构示意图](../assets/diagrams/hash.svg)

*图：桶与链地址法：键经哈希进入桶，冲突串成链。*

## 四、算法设计

1. 选择键与值
2. 边扫描边插入/查询
3. 命中时更新答案
4. 处理重复键

## 五、代码实现

```python3

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def canMerge(self, trees: List[TreeNode]) -> Optional[TreeNode]:
        if len(trees) == 1:
            return trees[0]
        root_map = {t.val: t for t in trees}
        leaves = set()
        vals = set()

        def walk(n):
            if not n:
                return
            vals.add(n.val)
            if n.left:
                walk(n.left)
            if n.right:
                walk(n.right)
            if not n.left and not n.right:
                leaves.add(n.val)

        for t in trees:
            walk(t)

        not_leaf = [t.val for t in trees if t.val not in leaves]
        if len(not_leaf) != 1:
            return None
        head = root_map[not_leaf[0]]
        consumed = {head.val}

        stack = [head]
        visited = set()
        while stack:
            n = stack.pop()
            if id(n) in visited:
                continue
            visited.add(id(n))
            if n.left:
                leaf = n.left
                if (not leaf.left and not leaf.right and leaf.val in root_map
                        and leaf.val != head.val and leaf.val not in consumed):
                    consumed.add(leaf.val)
                    n.left = root_map[leaf.val]
                stack.append(n.left)
            if n.right:
                leaf = n.right
                if (not leaf.left and not leaf.right and leaf.val in root_map
                        and leaf.val != head.val and leaf.val not in consumed):
                    consumed.add(leaf.val)
                    n.right = root_map[leaf.val]
                stack.append(n.right)

        if len(consumed) != len(trees):
            return None

        count = 0
        seen = set()
        stack = [(head, -10**9, 10**9)]
        while stack:
            node, lo, hi = stack.pop()
            if not node:
                continue
            if not (lo < node.val < hi) or node.val in seen:
                return None
            seen.add(node.val)
            count += 1
            if node.left:
                stack.append((node.left, lo, node.val))
            if node.right:
                stack.append((node.right, node.val, hi))

        if count != len(vals):
            return None
        return head

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 2 行：`# Definition for a binary tree node.` |
| 分支 | 18 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引；栈保存待处理状态 |
| 返回 | 第 11 行 `return trees[0]`；第 18 行 `return` |

代码的骨架是“维护 哈希表 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

每个键经同一哈希函数落入唯一桶；插入与查询访问同一桶，故能找回全部同键记录。

## 八、复杂度分析

- **时间**：期望 O(n)，最坏 O(n²)（哈希退化时）
- **空间**：O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 键是否存在与键值为 0 的区分
- 重复元素计数
- 哈希冲突与最坏复杂度

## 十、算法地图

```mermaid
flowchart LR
    A["读题：合并多棵二叉搜索树"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

