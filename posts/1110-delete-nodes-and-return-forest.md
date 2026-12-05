---
title: "1110. 删点成林"
problem_id: "1110"
slug: "delete-nodes-and-return-forest"
difficulty: "中等"
category: "哈希表"
tags: ["树", "深度优先搜索", "数组", "哈希表", "二叉树"]
language: "Python 3"
source: "https://leetcode.cn/problems/delete-nodes-and-return-forest/"
generated: "2026-12-05"
---

# 1110. 删点成林

> **难度**：中等　**主题**：树 · 深度优先搜索 · 数组 · 哈希表 · 二叉树　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/delete-nodes-and-return-forest/)

## 一、题意与约束

给出二叉树的根节点 `root`，树上每个节点都有一个不同的值。

如果节点值在 `to_delete` 中出现，我们就把该节点从树上删去，最后得到一个森林（一些不相交的树构成的集合）。

返回森林中的每棵树。你可以按任意顺序组织答案。

<strong>示例 1：</strong>

<strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2019/07/05/screen-shot-2019-07-01-at-53836-pm.png)

</strong>

```
输入：root = [1,2,3,4,5,6,7], to_delete = [3,5]
输出：[[1,2,null,4],[6],[7]]
```

<strong>示例 2：</strong>

```
输入：root = [1,2,4,null,3], to_delete = [3]
输出：[[1,2,4]]
```

<strong>提示：</strong>

- 树中的节点数最大为 `1000`。

- 每个节点都有一个介于 `1` 到 `1000` 之间的值，且各不相同。

- `to_delete.length <= 1000`

- `to_delete` 包含一些从 `1` 到 `1000`、各不相同的值。

## 二、思考过程

先抓住题目的对象与目标：**删点成林**。它被标记为「树、深度优先搜索、数组、哈希表」，难度为「中等」。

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
    def delNodes(self, root, to_delete):
        delete = set(to_delete)
        self.forest = []
        def dfs(node, is_root):
            if not node:
                return None
            if node.val in delete:
                dfs(node.left, True)
                dfs(node.right, True)
                return None
            node.left = dfs(node.left, False)
            node.right = dfs(node.right, False)
            if is_root:
                self.forest.append(node)
            return node
        dfs(root, True)
        return self.forest

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；搜索函数展开状态空间 |
| 返回 | 第 7 行 `return None`；第 11 行 `return None` |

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
    A["读题：删点成林"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

