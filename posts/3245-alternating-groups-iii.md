---
title: "3245. 交替组 III"
problem_id: "3245"
slug: "alternating-groups-iii"
difficulty: "困难"
category: "树与递归"
tags: ["树状数组", "数组", "有序集合"]
language: "Python 3"
source: "https://leetcode.cn/problems/alternating-groups-iii/"
generated: "2026-12-04"
---

# 3245. 交替组 III

> **难度**：困难　**主题**：树状数组 · 数组 · 有序集合　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/alternating-groups-iii/)

## 一、题意与约束

给你一个整数数组 `colors` 和一个二维整数数组 `queries` 。`colors`表示一个由红色和蓝色瓷砖组成的环，第 `i` 块瓷砖的颜色为 `colors[i]` ：

- `colors[i] == 0` 表示第 `i` 块瓷砖的颜色是 <strong>红色</strong> 。

- `colors[i] == 1` 表示第 `i` 块瓷砖的颜色是 <strong>蓝色</strong> 。

环中连续若干块瓷砖的颜色如果是 <strong>交替</strong> 颜色（也就是说这组瓷砖中除了第一块和最后一块瓷砖以外，中间瓷砖的颜色与它<strong>左边</strong> 和 <strong>右边</strong> 的颜色都不同），那么它被称为一个 <strong>交替组</strong>。

你需要处理两种类型的查询：

- `queries[i] = [1, size<sub>i</sub>]`，确定大小为`size<sub>i</sub>`的<strong></strong><strong>交替组</strong> 的数量。

- `queries[i] = [2, index<sub>i</sub>, color<sub>i</sub>]`，将`colors[index<sub>i</sub>]`更改为`color<sub>i</sub>`。

返回数组 `answer`，数组中按顺序包含第一种类型查询的结果。

<strong>注意</strong> ，由于 `colors` 表示一个 <strong>环</strong> ，<strong>第一块</strong> 瓷砖和 <strong>最后一块</strong> 瓷砖是相邻的。

<strong>示例 1：</strong>

<strong>输入：</strong>colors = [0,1,1,0,1], queries = [[2,1,0],[1,4]]

<strong>输出：</strong>[2]

<strong>解释：</strong>

第一次查询：

将 `colors[1]` 改为 0。

![题面示意图](https://assets.leetcode.com/uploads/2024/06/03/screenshot-from-2024-06-03-20-20-25.png)

第二次查询：

统计大小为 4 的交替组的数量：

![题面示意图](https://assets.leetcode.com/uploads/2024/06/03/screenshot-from-2024-06-03-20-25-02-2.png)

![题面示意图](https://assets.leetcode.com/uploads/2024/06/03/screenshot-from-2024-06-03-20-24-12.png)

<strong>示例 2：</strong>

<strong>输入：</strong>colors = [0,0,1,0,1,1], queries = [[1,3],[2,3,0],[1,5]]

<strong>输出：</strong>[2,0]

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/06/03/screenshot-from-2024-06-03-20-35-50.png)

第一次查询：

统计大小为 3 的交替组的数量。

![题面示意图](https://assets.leetcode.com/uploads/2024/06/03/screenshot-from-2024-06-03-20-37-13.png)

![题面示意图](https://assets.leetcode.com/uploads/2024/06/03/screenshot-from-2024-06-03-20-36-40.png)

第二次查询：`colors`不变。

第三次查询：不存在大小为 5 的交替组。

<strong>提示：</strong>

- `4 <= colors.length <= 5 * 10⁴`

- `0 <= colors[i] <= 1`

- `1 <= queries.length <= 5 * 10⁴`

- `queries[i][0] == 1` 或 `queries[i][0] == 2`

- 对于所有的`i`：

- `queries[i][0] == 1`： `queries[i].length == 2`, `3 <= queries[i][1] <= colors.length - 1`

- `queries[i][0] == 2`： `queries[i].length == 3`, `0 <= queries[i][1] <= colors.length - 1`, `0 <= queries[i][2] <= 1`

## 二、思考过程

先抓住题目的对象与目标：**交替组 III**。它被标记为「树状数组、数组、有序集合」，难度为「困难」。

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
    def numberOfAlternatingGroups(self, colors: list[int], queries: list[list[int]]) -> list[int]:
        n = len(colors)
        bitc = [0] * (n + 1)
        bits = [0] * (n + 1)
        bitb = [0] * (n + 1)
        def add(bit, i, v):
            i += 1
            while i <= n:
                bit[i] += v
                i += i & -i
        def sum_(bit, i):
            # sum of [0, i)
            r = 0
            while i > 0:
                r += bit[i]
                i -= i & -i
            return r
        def kth(k):
            # 1-indexed kth, return 0-indexed pos
            idx = 0
            bitmask = 1 << (n.bit_length() - 1)
            while bitmask:
                nxt = idx + bitmask
                if nxt <= n and bitb[nxt] < k:
                    idx = nxt
                    k -= bitb[nxt]
                bitmask >>= 1
            return idx
        bad = [colors[i] == colors[(i + 1) % n] for i in range(n)]
        bc = 0
        for i in range(n):
            if bad[i]:
                add(bitb, i, 1)
                bc += 1
        def add_run(L, v):
            if L > 0:
                add(bitc, L, v)
                add(bits, L, v * L)
        if bc:
            badpos = [i for i in range(n) if bad[i]]
            if bc == 1:
                add_run(n - 1, 1)
            else:
                for j in range(bc):
                    p = badpos[j]
                    q = badpos[(j + 1) % bc]
                    L = (q - p - 1) % n
                    add_run(L, 1)
        def prev_bad(e):
            c = sum_(bitb, e)
            return kth(c) if c else kth(bc)
        def next_bad(e):
            c = sum_(bitb, e + 1)
            return kth(c + 1) if c < bc else kth(1)
        def set_bad(e, nb):
            nonlocal bc
            if bad[e] == nb:
                return
            if nb:
                # good -> bad
                if bc == 0:
                    add_run(n - 1, 1)
                else:
                    p = prev_bad(e)
                    q = next_bad(e)
                    add_run((q - p - 1) % n, -1)
                    add_run((e - p - 1) % n, 1)
                    add_run((q - e - 1) % n, 1)
                bad[e] = True
                add(bitb, e, 1)
                bc += 1
            else:
                # bad -> good
                add(bitb, e, -1)
                bc -= 1
                if bc == 0:
                    add_run(n - 1, -1)
                else:
                    p = prev_bad(e)
                    q = next_bad(e)
                    add_run((e - p - 1) % n, -1)
                    add_run((q - e - 1) % n, -1)
                    add_run((q - p - 1) % n, 1)
                bad[e] = False
        ans = []
        for q in queries:
            if q[0] == 1:
                L = q[1] - 1
                if bc == 0:
                    ans.append(n)
                else:
                    c = sum_(bitc, n) - sum_(bitc, L)
                    s = sum_(bits, n) - sum_(bits, L)
                    ans.append(s - (L - 1) * c)
            else:
                idx, col = q[1], q[2]
                if colors[idx] == col:
                    continue
                colors[idx] = col
                e1 = (idx - 1) % n
                e2 = idx % n
                nb1 = colors[(idx - 1) % n] == colors[idx]
                nb2 = colors[idx] == colors[(idx + 1) % n]
                set_bad(e1, nb1)
                set_bad(e2, nb2)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 9 行：`while i <= n:` |
| 分支 | 21 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 18 行 `return r`；第 20 行 `# 1-indexed kth, return 0-indexed pos` |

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
    A["读题：交替组 III"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。


## 十二、深读：从会写到写对

这道题适合作为 **树与递归** 的迁移训练。深读要区分“返回值”与“全局答案”。返回值用于向父节点汇报子问题的结果，全局答案用于跨子树组合。很多树题写错，不是递归不会，而是把两者混在一个变量里；先定义返回类型，再决定在哪里更新答案。

把当前解法拆成三层：

1. **表示层**：输入被压缩成什么状态？状态必须足够小，且能区分不同答案。
2. **转移层**：每一步只改变常数个状态；若一次改变太多，说明状态定义还不够抽象。
3. **证明层**：用「初始成立 → 转移保持 → 终止给出答案」三段式检查，而不是只靠样例。

进一步追问：如果数据规模扩大十倍，当前最昂贵的操作是什么？能否用预处理、单调性、空间换时间或在线维护把它压掉？把答案写进代码注释，下一篇同类题就能直接复用这套骨架。
