---
title: "3331. 修改后子树的大小"
problem_id: "3331"
slug: "find-subtree-sizes-after-changes"
difficulty: "中等"
category: "哈希表"
tags: ["树", "深度优先搜索", "数组", "哈希表", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-subtree-sizes-after-changes/"
generated: "2026-12-05"
---

# 3331. 修改后子树的大小

> **难度**：中等　**主题**：树 · 深度优先搜索 · 数组 · 哈希表 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-subtree-sizes-after-changes/)

## 一、题意与约束

给你一棵 `n` 个节点且根节点为编号 0 的树，节点编号为 `0` 到 `n - 1` 。这棵树用一个长度为 `n` 的数组 `parent` 表示，其中 `parent[i]` 是第 `i` 个节点的父亲节点的编号。由于节点 0 是根，`parent[0] == -1` 。

给你一个长度为 `n` 的字符串 `s` ，其中 `s[i]` 是节点 `i` 对应的字符。

对于节点编号从 `1` 到 `n - 1` 的每个节点 `x` ，我们 <strong>同时</strong> 执行以下操作 <strong>一次</strong> ：

- 找到距离节点 `x` <strong>最近</strong> 的祖先节点 `y` ，且 `s[x] == s[y]` 。

- 如果节点 `y` 不存在，那么不做任何修改。

- 否则，将节点 `x` 与它父亲节点之间的边 <strong>删除</strong> ，在 `x` 与 `y` 之间连接一条边，使 `y` 变为 `x` 新的父节点。

请你返回一个长度为 `n` 的数组 `answer` ，其中 `answer[i]` 是 <strong>最终</strong> 树中，节点 `i` 为根的 子树 的 <strong>大小</strong> 。

<strong>示例 1：</strong>

<strong>输入：</strong>parent = [-1,0,0,1,1,1], s = "abaabc"

<strong>输出：</strong>[6,3,1,1,1,1]

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/08/15/graphex1drawio.png)

节点 3 的父节点从节点 1 变为节点 0 。

<strong>示例 2：</strong>

<strong>输入：</strong>parent = [-1,0,4,0,1], s = "abbba"

<strong>输出：</strong>[5,2,1,1,1]

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/08/20/exgraph2drawio.png)

以下变化会同时发生：

- 节点 4 的父节点从节点 1 变为节点 0 。

- 节点 2 的父节点从节点 4 变为节点 1 。

<strong>提示：</strong>

- `n == parent.length == s.length`

- `1 <= n <= 10⁵`

- 对于所有的 `i >= 1` ，都有 `0 <= parent[i] <= n - 1` 。

- `parent[0] == -1`

- `parent` 表示一棵合法的树。

- `s` 只包含小写英文字母。

## 二、思考过程

先抓住题目的对象与目标：**修改后子树的大小**。它被标记为「树、深度优先搜索、数组、哈希表」，难度为「中等」。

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
    def findSubtreeSizes(self, parent: List[int], s: str) -> List[int]:
        n = len(parent)
        ch = [[] for _ in range(n)]
        for i in range(1, n):
            ch[parent[i]].append(i)
        np = [0] * n
        np[0] = -1
        last = {}
        st = [(0, 0, None)]
        while st:
            node, state, prev = st.pop()
            if state == 0:
                c = s[node]
                y = last.get(c)
                np[node] = y if y is not None else parent[node]
                st.append((node, 1, y))
                last[c] = node
                for x in reversed(ch[node]):
                    st.append((x, 0, None))
            else:
                c = s[node]
                if prev is None:
                    last.pop(c, None)
                else:
                    last[c] = prev
        ch2 = [[] for _ in range(n)]
        for i in range(1, n):
            ch2[np[i]].append(i)
        sz = [1] * n
        order = []
        st = [0]
        while st:
            v = st.pop()
            order.append(v)
            for x in ch2[v]:
                st.append(x)
        for v in reversed(order):
            if np[v] >= 0:
                sz[np[v]] += sz[v]
        return sz

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 9 处循环；首个循环在第 4 行：`ch = [[] for _ in range(n)]` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 41 行 `return sz` |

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
    A["读题：修改后子树的大小"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

