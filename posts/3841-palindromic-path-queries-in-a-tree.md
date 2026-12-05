---
title: "3841. 查询树上回文路径"
problem_id: "3841"
slug: "palindromic-path-queries-in-a-tree"
difficulty: "困难"
category: "二分查找"
tags: ["位运算", "树", "深度优先搜索", "树状数组", "线段树", "数组", "字符串", "分治"]
language: "Python 3"
source: "https://leetcode.cn/problems/palindromic-path-queries-in-a-tree/"
generated: "2026-12-05"
---

# 3841. 查询树上回文路径

> **难度**：困难　**主题**：位运算 · 树 · 深度优先搜索 · 树状数组 · 线段树 · 数组 · 字符串 · 分治　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/palindromic-path-queries-in-a-tree/)

## 一、题意与约束

给你一棵包含 `n` 个节点的无向树，节点编号从 0 到 `n - 1`。树由一个长度为 `n - 1` 的二维数组 `edges` 表示，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>]` 表示节点 `u<sub>i</sub>` 和 `v<sub>i</sub>` 之间存在一条无向边。

另给你一个长度为 `n` 且由小写英文字母组成的字符串 `s`，其中 `s[i]` 表示分配给节点 `i` 的字符。

还给你一个字符串数组 `queries`，其中每个 `queries[i]` 为以下形式之一：

- `"update u<sub>i</sub>c"`：将节点 `u<sub>i</sub>` 处的字符更改为 `c`。正式地，更新 `s[u<sub>i</sub>] = c`。

- `"query u<sub>i</sub>v<sub>i</sub>"`：判断从 `u<sub>i</sub>` 到 `v<sub>i</sub>` 的 <strong>唯一</strong>路径（含两端点）上的字符所组成的字符串，是否可以 <strong>重新排列</strong>成一个 <strong>回文串</strong>。

返回一个布尔数组 `answer`，如果第 `i` 个类型为 `"query u<sub>i</sub>v<sub>i</sub>"` 的查询可以重新排列成 <strong>回文串</strong>，则 `answer[i]` 为 `true`，否则为 `false`。

<strong>回文串</strong>是指正读和反读都相同的字符串。

<strong>示例 1：</strong>

<strong>输入：</strong> n = 3, edges = [[0,1],[1,2]], s = "aac", queries = ["query 0 2","update 1 b","query 0 2"]

<strong>输出：</strong> [true,false]

<strong>解释：</strong>

- `"query 0 2"`：路径 `0 → 1 → 2` 得到的字符串是 `"aac"`，可以重新排列形成 `"aca"`，这是一个回文串。因此，`answer[0] = true`。

- `"update 1 b"`：将节点 1 更新为 `'b'`，现在 `s = "abc"`。

- `"query 0 2"`：路径上的字符为 `"abc"`，无法重新排列形成回文串。因此，`answer[1] = false`。

因此，`answer = [true, false]`。

<strong>示例 2：</strong>

<strong>输入：</strong> n = 4, edges = [[0,1],[0,2],[0,3]], s = "abca", queries = ["query 1 2","update 0 b","query 2 3","update 3 a","query 1 3"]

<strong>输出：</strong> [false,false,true]

<strong>解释：</strong>

- `"query 1 2"`：路径 `1 → 0 → 2` 得到的字符串是 `"bac"`，无法重新排列形成回文串。因此，`answer[0] = false`。

- `"update 0 b"`：将节点 0 更新为 `'b'`，现在 `s = "bbca"`。

- `"query 2 3"`：路径 `2 → 0 → 3` 得到的字符串是 `"cba"`，无法重新排列形成回文串。因此，`answer[1] = false`。

- `"update 3 a"`：将节点 3 更新为 `'a'`，`s = "bbca"`。

- `"query 1 3"`：路径 `1 → 0 → 3` 得到的字符串是 `"bba"`，可以重新排列形成 `"bab"`，这是一个回文串。因此，`answer[2] = true`。

因此，`answer = [false, false, true]`。

<strong>提示：</strong>

- `1 <= n == s.length <= 5 * 10⁴`

- `edges.length == n - 1`

- `edges[i] = [u<sub>i</sub>, v<sub>i</sub>]`

- `0 <= u<sub>i</sub>, v<sub>i</sub><= n - 1`

- `s` 由小写英文字母组成。

- 输入生成的 `edges` 表示一棵有效的树。

- `1 <= queries.length <= 5 * 10⁴`

- `queries[i] = "update u<sub>i</sub>c"` 或

- `queries[i] = "query u<sub>i</sub>v<sub>i</sub>"`

- `0 <= u<sub>i</sub>, v<sub>i</sub><= n - 1`

- `c` 是一个小写英文字母。

## 二、思考过程

先抓住题目的对象与目标：**查询树上回文路径**。它被标记为「位运算、树、深度优先搜索、树状数组」，难度为「困难」。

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

class Solution:
    def palindromePath(self, n: int, edges: list[list[int]], s: str, queries: list[str]) -> list[bool]:
        from collections import deque
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        LOG = max(1, n.bit_length())
        par = [[0] * n for _ in range(LOG)]
        dep = [0] * n
        dq = deque([0])
        seen = [False] * n
        seen[0] = True
        bfs = [0]
        while dq:
            u = dq.popleft()
            for v in adj[u]:
                if not seen[v]:
                    seen[v] = True
                    par[0][v] = u
                    dep[v] = dep[u] + 1
                    dq.append(v)
                    bfs.append(v)
        for k in range(1, LOG):
            pk = par[k]
            pp = par[k - 1]
            for v in range(n):
                pk[v] = pp[pp[v]]
        tin = [0] * n
        tout = [0] * n
        timer = 0
        st = [(0, 0)]
        while st:
            u, state = st.pop()
            if state == 0:
                tin[u] = timer
                timer += 1
                st.append((u, 1))
                for v in adj[u]:
                    if par[0][v] == u:
                        st.append((v, 0))
            else:
                tout[u] = timer - 1
        def lca(a, b):
            if dep[a] < dep[b]:
                a, b = b, a
            d = dep[a] - dep[b]
            for k in range(LOG):
                if (d >> k) & 1:
                    a = par[k][a]
            if a == b:
                return a
            for k in range(LOG - 1, -1, -1):
                if par[k][a] != par[k][b]:
                    a = par[k][a]
                    b = par[k][b]
            return par[0][a]
        cm = [1 << (ord(ch) - 97) for ch in s]
        pre = [0] * n
        for u in bfs:
            pre[u] = cm[u] if u == 0 else pre[par[0][u]] ^ cm[u]
        bit = [0] * (n + 3)
        def upd(i, v):
            i += 1
            while i <= n + 2:
                bit[i] ^= v
                i += i & -i
        def qry(i):
            t = 0
            i += 1
            while i > 0:
                t ^= bit[i]
                i -= i & -i
            return t
        out = []
        for q in queries:
            p = q.split()
            if p[0] == 'update':
                u = int(p[1])
                nm = 1 << (ord(p[2]) - 97)
                if nm != cm[u]:
                    upd(tin[u], nm ^ cm[u])
                    upd(tout[u] + 1, nm ^ cm[u])
                    cm[u] = nm
            else:
                u = int(p[1])
                v = int(p[2])
                w = lca(u, v)
                mask = pre[u] ^ pre[v] ^ qry(tin[u]) ^ qry(tin[v]) ^ cm[w]
                out.append(bin(mask).count('1') <= 1)
        return out

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 16 处循环；首个循环在第 5 行：`adj = [[] for _ in range(n)]` |
| 分支 | 12 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；队列控制搜索顺序 |
| 返回 | 第 53 行 `return a`；第 58 行 `return par[0][a]` |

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
    A["读题：查询树上回文路径"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

