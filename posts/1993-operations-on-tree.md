---
title: "1993. 树上的操作"
problem_id: "1993"
slug: "operations-on-tree"
difficulty: "中等"
category: "哈希表"
tags: ["树", "深度优先搜索", "广度优先搜索", "设计", "数组", "哈希表"]
language: "Python 3"
source: "https://leetcode.cn/problems/operations-on-tree/"
generated: "2026-12-05"
---

# 1993. 树上的操作

> **难度**：中等　**主题**：树 · 深度优先搜索 · 广度优先搜索 · 设计 · 数组 · 哈希表　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/operations-on-tree/)

## 一、题意与约束

给你一棵 `n` 个节点的树，编号从 `0` 到 `n - 1` ，以父节点数组 `parent` 的形式给出，其中 `parent[i]` 是第 `i` 个节点的父节点。树的根节点为 `0` 号节点，所以 `parent[0] = -1` ，因为它没有父节点。你想要设计一个数据结构实现树里面对节点的加锁，解锁和升级操作。

数据结构需要支持如下函数：

- <strong>Lock：</strong>指定用户给指定节点 <strong>上锁</strong> ，上锁后其他用户将无法给同一节点上锁。只有当节点处于未上锁的状态下，才能进行上锁操作。

- <strong>Unlock：</strong>指定用户给指定节点 <strong>解锁</strong> ，只有当指定节点当前正被指定用户锁住时，才能执行该解锁操作。

- <strong>Upgrade：</strong>指定用户给指定节点 <strong>上锁</strong> ，并且将该节点的所有子孙节点 <strong>解锁</strong> 。只有如下 3 个条件 <strong>全部</strong> 满足时才能执行升级操作：

- 指定节点当前状态为未上锁。

- 指定节点至少有一个上锁状态的子孙节点（可以是 <strong>任意</strong> 用户上锁的）。

- 指定节点没有任何上锁的祖先节点。

请你实现 `LockingTree` 类：

- `LockingTree(int[] parent)` 用父节点数组初始化数据结构。

- `lock(int num, int user)` 如果 id 为 `user` 的用户可以给节点 `num` 上锁，那么返回 `true` ，否则返回 `false` 。如果可以执行此操作，节点 `num` 会被 id 为 `user` 的用户 <strong>上锁</strong> 。

- `unlock(int num, int user)` 如果 id 为 `user` 的用户可以给节点 `num` 解锁，那么返回 `true` ，否则返回 `false` 。如果可以执行此操作，节点 `num` 变为 <strong>未上锁</strong> 状态。

- `upgrade(int num, int user)` 如果 id 为 `user` 的用户可以给节点 `num` 升级，那么返回 `true` ，否则返回 `false` 。如果可以执行此操作，节点 `num` 会被 <strong>升级</strong>。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/07/29/untitled.png)

```
输入：
["LockingTree", "lock", "unlock", "unlock", "lock", "upgrade", "lock"]
[[[-1, 0, 0, 1, 1, 2, 2]], [2, 2], [2, 3], [2, 2], [4, 5], [0, 1], [0, 1]]
输出：
[null, true, false, true, true, true, false]

解释：
LockingTree lockingTree = new LockingTree([-1, 0, 0, 1, 1, 2, 2]);
lockingTree.lock(2, 2); // 返回 true ，因为节点 2 未上锁。
 // 节点 2 被用户 2 上锁。
lockingTree.unlock(2, 3); // 返回 false ，因为用户 3 无法解锁被用户 2 上锁的节点。
lockingTree.unlock(2, 2); // 返回 true ，因为节点 2 之前被用户 2 上锁。
 // 节点 2 现在变为未上锁状态。
lockingTree.lock(4, 5); // 返回 true ，因为节点 4 未上锁。
 // 节点 4 被用户 5 上锁。
lockingTree.upgrade(0, 1); // 返回 true ，因为节点 0 未上锁且至少有一个被上锁的子孙节点（节点 4）。
 // 节点 0 被用户 1 上锁，节点 4 变为未上锁。
lockingTree.lock(0, 1); // 返回 false ，因为节点 0 已经被上锁了。
```

<strong>提示：</strong>

- `n == parent.length`

- `2 <= n <= 2000`

- 对于 `i != 0` ，满足 `0 <= parent[i] <= n - 1`

- `parent[0] == -1`

- `0 <= num <= n - 1`

- `1 <= user <= 10⁴`

- `parent` 表示一棵合法的树。

- `lock` ，`unlock` 和 `upgrade` 的调用 <strong>总共</strong>不超过 `2000` 次。

## 二、思考过程

先抓住题目的对象与目标：**树上的操作**。它被标记为「树、深度优先搜索、广度优先搜索、设计」，难度为「中等」。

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
class LockingTree:
    def __init__(self, parent):
        self.p=parent; n=len(parent)
        self.ch=[[] for _ in range(n)]
        for i in range(1,n): self.ch[parent[i]].append(i)
        self.st=[-1]*n
    def lock(self, num, user):
        if self.st[num]==-1:
            self.st[num]=user; return True
        return False
    def unlock(self, num, user):
        if self.st[num]==user:
            self.st[num]=-1; return True
        return False
    def upgrade(self, num, user):
        if self.st[num]!=-1: return False
        x=self.p[num]
        while x!=-1:
            if self.st[x]!=-1: return False
            x=self.p[x]
        st=[num]; nodes=[]; has=False
        while st:
            u=st.pop()
            for v in self.ch[u]:
                if self.st[v]!=-1: has=True; nodes.append(v)
                st.append(v)
        if not has: return False
        for v in nodes: self.st[v]=-1
        self.st[num]=user
        return True
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 4 行：`self.ch=[[] for _ in range(n)]` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 9 行 `self.st[num]=user; return True`；第 10 行 `return False` |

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
    A["读题：树上的操作"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

