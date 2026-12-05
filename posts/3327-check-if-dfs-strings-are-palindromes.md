---
title: "3327. 判断 DFS 字符串是否是回文串"
problem_id: "3327"
slug: "check-if-dfs-strings-are-palindromes"
difficulty: "困难"
category: "哈希表"
tags: ["树", "深度优先搜索", "数组", "哈希表", "字符串", "哈希函数"]
language: "Python 3"
source: "https://leetcode.cn/problems/check-if-dfs-strings-are-palindromes/"
generated: "2026-12-05"
---

# 3327. 判断 DFS 字符串是否是回文串

> **难度**：困难　**主题**：树 · 深度优先搜索 · 数组 · 哈希表 · 字符串 · 哈希函数　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/check-if-dfs-strings-are-palindromes/)

## 一、题意与约束

给你一棵 `n` 个节点的树，树的根节点为 0 ，`n` 个节点的编号为 `0` 到 `n - 1` 。这棵树用一个长度为 `n` 的数组 `parent` 表示，其中 `parent[i]` 是节点 `i` 的父节点。由于节点 0 是根节点，所以 `parent[0] == -1` 。

给你一个长度为 `n` 的字符串 `s` ，其中 `s[i]` 是节点 `i` 对应的字符。

一开始你有一个空字符串 `dfsStr` ，定义一个递归函数 `dfs(int x)` ，它的输入是节点 `x` ，并依次执行以下操作：

- 按照 <strong>节点编号升序</strong> 遍历 `x` 的所有孩子节点 `y` ，并调用 `dfs(y)` 。

- 将 字符 `s[x]` 添加到字符串 `dfsStr` 的末尾。

<strong>注意，</strong>所有递归函数 `dfs` 都共享全局变量 `dfsStr` 。

你需要求出一个长度为 `n` 的布尔数组 `answer` ，对于 `0` 到 `n - 1` 的每一个下标 `i` ，你需要执行以下操作：

- 清空字符串 `dfsStr` 并调用 `dfs(i)` 。

- 如果结果字符串 `dfsStr` 是一个 回文串 ，`answer[i]` 为 `true` ，否则 `answer[i]` 为 `false` 。

请你返回数组 `answer` 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/09/01/tree1drawio.png)

<strong>输入：</strong>parent = [-1,0,0,1,1,2], s = "aababa"

<strong>输出：</strong>[true,true,false,true,true,true]

<strong>解释：</strong>

- 调用 `dfs(0)` ，得到字符串 `dfsStr = "abaaba"` ，是一个回文串。

- 调用 `dfs(1)` ，得到字符串`dfsStr = "aba"` ，是一个回文串。

- 调用 `dfs(2)` ，得到字符串`dfsStr = "ab"` ，<strong>不</strong> 是回文串。

- 调用 `dfs(3)` ，得到字符串`dfsStr = "a"` ，是一个回文串。

- 调用 `dfs(4)` ，得到字符串 `dfsStr = "b"` ，是一个回文串。

- 调用 `dfs(5)` ，得到字符串 `dfsStr = "a"` ，是一个回文串。

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/09/01/tree2drawio-1.png)

<strong>输入：</strong>parent = [-1,0,0,0,0], s = "aabcb"

<strong>输出：</strong>[true,true,true,true,true]

<strong>解释：</strong>

每一次调用 `dfs(x)` 都得到一个回文串。

<strong>提示：</strong>

- `n == parent.length == s.length`

- `1 <= n <= 10⁵`

- 对于所有 `i >= 1` ，都有 `0 <= parent[i] <= n - 1` 。

- `parent[0] == -1`

- `parent` 表示一棵合法的树。

- `s` 只包含小写英文字母。

## 二、思考过程

先抓住题目的对象与目标：**判断 DFS 字符串是否是回文串**。它被标记为「树、深度优先搜索、数组、哈希表」，难度为「困难」。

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
    def findAnswer(self, parent: List[int], s: str) -> List[bool]:
        n = len(parent)
        ch = [[] for _ in range(n)]
        for i in range(1, n):
            ch[parent[i]].append(i)
        e = []
        tin = [0] * n
        tout = [0] * n
        st = [(0, 0)]
        while st:
            node, state = st.pop()
            if state == 0:
                tin[node] = len(e)
                st.append((node, 1))
                for c in reversed(ch[node]):
                    st.append((c, 0))
            else:
                e.append(s[node])
                tout[node] = len(e) - 1
        t = ''.join(e)
        m = len(t)
        d1 = [0] * m
        l = 0
        r = -1
        for i in range(m):
            kk = 1 if i > r else min(d1[l + r - i], r - i + 1)
            while i - kk >= 0 and i + kk < m and t[i - kk] == t[i + kk]:
                kk += 1
            d1[i] = kk
            if i + kk - 1 > r:
                l = i - kk + 1
                r = i + kk - 1
        d2 = [0] * m
        l = 0
        r = -1
        for i in range(m):
            kk = 0 if i > r else min(d2[l + r - i + 1], r - i + 1)
            while i - kk - 1 >= 0 and i + kk < m and t[i - kk - 1] == t[i + kk]:
                kk += 1
            d2[i] = kk
            if i + kk - 1 > r:
                l = i - kk
                r = i + kk - 1
        ans = []
        for i in range(n):
            ln = tout[i] - tin[i] + 1
            if ln % 2 == 1:
                c = (tin[i] + tout[i]) // 2
                ans.append(d1[c] >= (ln + 1) // 2)
            else:
                c = (tin[i] + tout[i] + 1) // 2
                ans.append(d2[c] >= ln // 2)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 9 处循环；首个循环在第 4 行：`ch = [[] for _ in range(n)]` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 54 行 `return ans` |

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
    A["读题：判断 DFS 字符串是否是回文串"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。


## 十二、深读：从会写到写对

这道题适合作为 **哈希表** 的迁移训练。深读要算清“期望”与“最坏”。哈希把比较从 $O(n)$ 降到 $O(1+lpha)$，但最坏仍可退化；键的设计要保证等价关系与哈希一致。若需要顺序、前驱后继或范围查询，哈希不是正确容器，应换平衡树或有序结构。

把当前解法拆成三层：

1. **表示层**：输入被压缩成什么状态？状态必须足够小，且能区分不同答案。
2. **转移层**：每一步只改变常数个状态；若一次改变太多，说明状态定义还不够抽象。
3. **证明层**：用「初始成立 → 转移保持 → 终止给出答案」三段式检查，而不是只靠样例。

进一步追问：如果数据规模扩大十倍，当前最昂贵的操作是什么？能否用预处理、单调性、空间换时间或在线维护把它压掉？把答案写进代码注释，下一篇同类题就能直接复用这套骨架。
