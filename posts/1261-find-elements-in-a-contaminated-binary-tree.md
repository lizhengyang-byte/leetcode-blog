---
title: "1261. 在受污染的二叉树中查找元素"
problem_id: "1261"
slug: "find-elements-in-a-contaminated-binary-tree"
difficulty: "中等"
category: "哈希表"
tags: ["树", "深度优先搜索", "广度优先搜索", "设计", "哈希表", "二叉树"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-elements-in-a-contaminated-binary-tree/"
generated: "2026-12-05"
---

# 1261. 在受污染的二叉树中查找元素

> **难度**：中等　**主题**：树 · 深度优先搜索 · 广度优先搜索 · 设计 · 哈希表 · 二叉树　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-elements-in-a-contaminated-binary-tree/)

## 一、题意与约束

给出一个满足下述规则的二叉树：

- `root.val == 0`

- 对于任意 `treeNode`：

- 如果 `treeNode.val` 为 `x` 且 `treeNode.left != null`，那么 `treeNode.left.val == 2 * x + 1`

- 如果 `treeNode.val` 为 `x` 且 `treeNode.right != null`，那么 `treeNode.right.val == 2 * x + 2`

现在这个二叉树受到「污染」，所有的 `treeNode.val` 都变成了 `-1`。

请你先还原二叉树，然后实现 `FindElements` 类：

- `FindElements(TreeNode* root)` 用受污染的二叉树初始化对象，你需要先把它还原。

- `bool find(int target)` 判断目标值 `target` 是否存在于还原后的二叉树中并返回结果。

<strong>示例 1：</strong>

<strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2019/11/16/untitled-diagram-4-1.jpg)

</strong>

```
输入：
["FindElements","find","find"]
[[[-1,null,-1]],[1],[2]]
输出：
[null,false,true]
解释：
FindElements findElements = new FindElements([-1,null,-1]); 
findElements.find(1); // return False 
findElements.find(2); // return True 
```

<strong>示例 2：</strong>

<strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2019/11/16/untitled-diagram-4.jpg)

</strong>

```
输入：
["FindElements","find","find","find"]
[[[-1,-1,-1,-1,-1]],[1],[3],[5]]
输出：
[null,true,true,false]
解释：
FindElements findElements = new FindElements([-1,-1,-1,-1,-1]);
findElements.find(1); // return True
findElements.find(3); // return True
findElements.find(5); // return False
```

<strong>示例 3：</strong>

<strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2019/11/16/untitled-diagram-4-1-1.jpg)

</strong>

```
输入：
["FindElements","find","find","find","find"]
[[[-1,null,-1,-1,null,-1]],[2],[3],[4],[5]]
输出：
[null,true,false,false,true]
解释：
FindElements findElements = new FindElements([-1,null,-1,-1,null,-1]);
findElements.find(2); // return True
findElements.find(3); // return False
findElements.find(4); // return False
findElements.find(5); // return True
```

<strong>提示：</strong>

- `TreeNode.val == -1`

- 二叉树的高度不超过 `20`

- 节点的总数在 `[1, 10⁴]` 之间

- 调用 `find()` 的总次数在 `[1, 10⁴]` 之间

- `0 <= target <= 10⁶`

## 二、思考过程

先抓住题目的对象与目标：**在受污染的二叉树中查找元素**。它被标记为「树、深度优先搜索、广度优先搜索、设计」，难度为「中等」。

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
class FindElements:
    def __init__(self, root):
        self.vals = set()
        def dfs(node, val):
            if not node:
                return
            node.val = val
            self.vals.add(val)
            dfs(node.left, 2 * val + 1)
            dfs(node.right, 2 * val + 2)
        dfs(root, 0)

    def find(self, target):
        return target in self.vals

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；搜索函数展开状态空间 |
| 返回 | 第 6 行 `return`；第 14 行 `return target in self.vals` |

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
    A["读题：在受污染的二叉树中查找元素"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

