---
title: "2385. 感染二叉树需要的总时间"
problem_id: "2385"
slug: "amount-of-time-for-binary-tree-to-be-infected"
difficulty: "中等"
category: "哈希表"
tags: ["树", "深度优先搜索", "广度优先搜索", "哈希表", "二叉树"]
language: "Python 3"
source: "https://leetcode.cn/problems/amount-of-time-for-binary-tree-to-be-infected/"
generated: "2026-12-05"
---

# 2385. 感染二叉树需要的总时间

> **难度**：中等　**主题**：树 · 深度优先搜索 · 广度优先搜索 · 哈希表 · 二叉树　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/amount-of-time-for-binary-tree-to-be-infected/)

## 一、题意与约束

给你一棵二叉树的根节点 `root` ，二叉树中节点的值 <strong>互不相同</strong> 。另给你一个整数 `start` 。在第 `0` 分钟，<strong>感染</strong> 将会从值为 `start` 的节点开始爆发。

每分钟，如果节点满足以下全部条件，就会被感染：

- 节点此前还没有感染。

- 节点与一个已感染节点相邻。

返回感染整棵树需要的分钟数<em>。</em>

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/06/25/image-20220625231744-1.png)

```
输入：root = [1,5,3,null,4,10,6,9,2], start = 3
输出：4
解释：节点按以下过程被感染：
- 第 0 分钟：节点 3
- 第 1 分钟：节点 1、10、6
- 第 2 分钟：节点5
- 第 3 分钟：节点 4
- 第 4 分钟：节点 9 和 2
感染整棵树需要 4 分钟，所以返回 4 。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/06/25/image-20220625231812-2.png)

```
输入：root = [1], start = 1
输出：0
解释：第 0 分钟，树中唯一一个节点处于感染状态，返回 0 。
```

<strong>提示：</strong>

- 树中节点的数目在范围 `[1, 10⁵]` 内

- `1 <= Node.val <= 10⁵`

- 每个节点的值 <strong>互不相同</strong>

- 树中必定存在值为 `start` 的节点

## 二、思考过程

先抓住题目的对象与目标：**感染二叉树需要的总时间**。它被标记为「树、深度优先搜索、广度优先搜索、哈希表」，难度为「中等」。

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
from collections import defaultdict

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def amountOfTime(self, root, start):
        graph = defaultdict(list)

        def build(node, parent):
            if not node:
                return
            if parent is not None:
                graph[node.val].append(parent)
            if node.left:
                graph[node.val].append(node.left.val)
                build(node.left, node.val)
            if node.right:
                graph[node.val].append(node.right.val)
                build(node.right, node.val)

        build(root, None)
        q = [(start, 0)]
        seen = {start}
        ans = 0
        while q:
            u, d = q.pop(0)
            ans = max(ans, d)
            for v in graph[u]:
                if v not in seen:
                    seen.add(v)
                    q.append((v, d + 1))
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 3 行：`# Definition for a binary tree node.` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 16 行 `return`；第 37 行 `return ans` |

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
    A["读题：感染二叉树需要的总时间"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

