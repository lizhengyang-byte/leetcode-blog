---
title: "3615. 图中的最长回文路径"
problem_id: "3615"
slug: "longest-palindromic-path-in-graph"
difficulty: "困难"
category: "动态规划"
tags: ["位运算", "图", "字符串", "动态规划", "位掩码"]
language: "Python 3"
source: "https://leetcode.cn/problems/longest-palindromic-path-in-graph/"
generated: "2026-12-05"
---

# 3615. 图中的最长回文路径

> **难度**：困难　**主题**：位运算 · 图 · 字符串 · 动态规划 · 位掩码　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/longest-palindromic-path-in-graph/)

## 一、题意与约束

给你一个整数 `n` 和一个包含 `n` 个节点的 <strong>无向图</strong>，节点编号从 0 到 `n - 1`，以及一个二维数组 `edges`，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>]` 表示节点 `u<sub>i</sub>` 和节点 `v<sub>i</sub>` 之间有一条边。

同时给你一个长度为 `n` 的字符串 `label`，其中 `label[i]` 是与节点 `i` 关联的字符。

你可以从任意节点开始，移动到任意相邻节点，每个节点 <strong>最多</strong>访问一次。

返回通过访问一条路径，路径中 <strong>不包含重复</strong>节点，所能形成的 <strong>最长回文串</strong>的长度。

<strong>回文串</strong>是指正着读和反着读相同的字符串。

<strong>示例 1：</strong>

<strong>输入：</strong> n = 3, edges = [[0,1],[1,2]], label = "aba"

<strong>输出：</strong> 3

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/06/13/screenshot-2025-06-13-at-230714.png)

- 最长的回文路径是从节点 0 到节点 2，经过节点 1，路径为 `0 → 1 → 2`，形成字符串 `"aba"`。

- 这是一个长度为 3 的回文串。

<strong>示例 2：</strong>

<strong>输入：</strong> n = 3, edges = [[0,1],[0,2]], label = "abc"

<strong>输出：</strong> 1

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/06/13/screenshot-2025-06-13-at-230017.png)

- 没有超过一个节点的路径可以形成回文串。

- 最好的选择是任意一个单独的节点，构成长度为 1 的回文串。

<strong>示例 3：</strong>

<strong>输入：</strong> n = 4, edges = [[0,2],[0,3],[3,1]], label = "bbac"

<strong>输出：</strong> 3

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/06/13/screenshot-2025-06-13-at-230508.png)

- 最长的回文路径是从节点 0 到节点 1，经过节点 3，路径为 `0 → 3 → 1`，形成字符串 `"bcb"`。

- 这是一个有效的回文串，长度为 3。

<strong>提示:</strong>

- `1 <= n <= 14`

- `n - 1 <= edges.length <= n * (n - 1) / 2`

- `edges[i] == [u<sub>i</sub>, v<sub>i</sub>]`

- `0 <= u<sub>i</sub>, v<sub>i</sub><= n - 1`

- `u<sub>i</sub>!= v<sub>i</sub>`

- `label.length == n`

- `label` 只包含小写英文字母。

- 不存在重复边。

## 二、思考过程

先抓住题目的对象与目标：**图中的最长回文路径**。它被标记为「位运算、图、字符串、动态规划」，难度为「困难」。

第一层思考：把“求一个最优值/方案数”转成“求一组状态的值”。先确定最后一步从哪里来，再倒推状态转移；用表格保存重叠子问题的答案，避免重复搜索。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **动态规划**。形式化建模如下：

设状态集合为 $S$，$dp[s]$ 表示到达状态 $s$ 的最优值或方案数。转移写作
$$dp[s]=\operatorname*{opt}_{t\in \operatorname{pre}(s)}\lbrace dp[t]\oplus w(t,s)\rbrace,$$
其中 $\operatorname{pre}(s)$ 是前驱集合，$\oplus$ 依题意取加、取最小或计数相加。初始状态满足 $dp[s_0]=base$，最终答案是目标状态的值。

![动态规划结构示意图](../assets/diagrams/dp.svg)

*图：状态依赖图：先算前驱，再算当前状态。*

## 四、算法设计

1. 定义状态与答案的对应关系
2. 写出转移方程和初值
3. 按依赖顺序递推
4. 从目标状态取答案

## 五、代码实现

```python3
from functools import lru_cache
class Solution:
    def maxLen(self, n: int, edges: list[list[int]], label: str) -> int:
        g=[[] for _ in range(n)]
        for a,b in edges:g[a].append(b);g[b].append(a)
        best=1
        @lru_cache(None)
        def f(mask,u,v):
            nonlocal best
            used=mask.bit_count()
            if used+2*( (n-used)//2 )<=best: return 0
            res=0
            for a in g[u]:
                if mask>>a&1: continue
                for b in g[v]:
                    if b==a or mask>>b&1: continue
                    if label[a]!=label[b]: continue
                    nm=mask|1<<a|1<<b
                    r=1+f(nm,a,b)
                    if r>res: res=r
                    if used+2*r>best: best=used+2*r
            return res
        for u in range(n):
            f(1<<u,u,u)
        for a,b in edges:
            if label[a]==label[b]:
                if 2>best: best=2
                f(1<<a|1<<b,a,b)
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 4 行：`g=[[] for _ in range(n)]` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 11 行 `if used+2*( (n-used)//2 )<=best: return 0`；第 22 行 `return res` |

代码的骨架是“维护 动态规划 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

归纳假设：所有前驱状态的最优值已正确。转移枚举了到达当前状态的最后一步，故不漏解；取最优或计数相加保持最优性/计数完备性。

## 八、复杂度分析

- **时间**：O(状态数 × 单状态转移数)，常见为 O(n)、O(n²) 或 O(n·W)
- **空间**：O(状态数)，可用滚动数组压缩

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 初始化是否覆盖空状态/长度为 1 的状态
- 转移顺序是否保证前驱先算
- 答案取最大值还是计数相加

## 十、算法地图

```mermaid
flowchart LR
    A["读题：图中的最长回文路径"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

