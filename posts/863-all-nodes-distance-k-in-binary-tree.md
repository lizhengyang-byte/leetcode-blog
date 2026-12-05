---
title: "863. 二叉树中所有距离为 K 的结点"
problem_id: "863"
slug: "all-nodes-distance-k-in-binary-tree"
difficulty: "中等"
category: "哈希表"
tags: ["树", "深度优先搜索", "广度优先搜索", "哈希表", "二叉树"]
language: "Python 3"
source: "https://leetcode.cn/problems/all-nodes-distance-k-in-binary-tree/"
generated: "2026-12-05"
---

# 863. 二叉树中所有距离为 K 的结点

> **难度**：中等　**主题**：树 · 深度优先搜索 · 广度优先搜索 · 哈希表 · 二叉树　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/all-nodes-distance-k-in-binary-tree/)

## 一、题意与约束

给定一个二叉树（具有根结点 `root`）， 一个目标结点 `target` ，和一个整数值 `k` ，返回到目标结点 `target` 距离为 `k` 的所有结点的值的数组。

答案可以以 <strong>任何顺序</strong> 返回。

<strong>示例 1：</strong>

![题面示意图](https://s3-lc-upload.s3.amazonaws.com/uploads/2018/06/28/sketch0.png)

```
输入：root = [3,5,1,6,2,0,8,null,null,7,4], target = 5, k = 2
输出：[7,4,1]
解释：所求结点为与目标结点（值为 5）距离为 2 的结点，值分别为 7，4，以及 1
```

<strong>示例 2:</strong>

```
输入: root = [1], target = 1, k = 3
输出: []
```

<strong>提示:</strong>

- 节点数在 `[1, 500]` 范围内

- `0 <= Node.val <= 500`

- `Node.val` 中所有值 <strong>不同</strong>

- 目标结点 `target` 是树上的结点。

- `0 <= k <= 1000`

## 二、思考过程

先抓住题目的对象与目标：**二叉树中所有距离为 K 的结点**。它被标记为「树、深度优先搜索、广度优先搜索、哈希表」，难度为「中等」。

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
class Solution:
    def distanceK(self, root, target, k):
        from collections import deque
        par = {}
        q = deque([root])
        while q:
            u = q.popleft()
            if u.left:
                par[u.left] = u; q.append(u.left)
            if u.right:
                par[u.right] = u; q.append(u.right)
        res = []
        q = deque([(target, 0)]); seen = {target}
        while q:
            u, d = q.popleft()
            if d == k:
                res.append(u.val); continue
            for v in (u.left, u.right, par.get(u)):
                if v and v not in seen:
                    seen.add(v); q.append((v, d + 1))
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 6 行：`while q:` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；队列控制搜索顺序 |
| 返回 | 第 21 行 `return res` |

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
    A["读题：二叉树中所有距离为 K 的结点"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

