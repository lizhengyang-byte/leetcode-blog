---
title: "2286. 以组为单位订音乐会的门票"
problem_id: "2286"
slug: "booking-concert-tickets-in-groups"
difficulty: "困难"
category: "二分查找"
tags: ["设计", "树状数组", "线段树", "二分查找"]
language: "Python 3"
source: "https://leetcode.cn/problems/booking-concert-tickets-in-groups/"
generated: "2026-12-05"
---

# 2286. 以组为单位订音乐会的门票

> **难度**：困难　**主题**：设计 · 树状数组 · 线段树 · 二分查找　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/booking-concert-tickets-in-groups/)

## 一、题意与约束

一个音乐会总共有 `n` 排座位，编号从 `0` 到 `n - 1` ，每一排有 `m` 个座椅，编号为 `0` 到 `m - 1` 。你需要设计一个买票系统，针对以下情况进行座位安排：

- 同一组的 `k` 位观众坐在<strong>同一排座位，且座位连续</strong>。

- `k` 位观众中 <strong>每一位</strong> 都有座位坐，但他们 <strong>不一定</strong> 坐在一起。

由于观众非常挑剔，所以：

- 只有当一个组里所有成员座位的排数都 <strong>小于等于</strong> `maxRow` ，这个组才能订座位。每一组的 `maxRow` 可能 <strong>不同</strong> 。

- 如果有多排座位可以选择，优先选择 <strong>最小</strong> 的排数。如果同一排中有多个座位可以坐，优先选择号码 <strong>最小</strong> 的。

请你实现 `BookMyShow` 类：

- `BookMyShow(int n, int m)` ，初始化对象，`n` 是排数，`m` 是每一排的座位数。

- `int[] gather(int k, int maxRow)` 返回长度为 `2` 的数组，表示 `k` 个成员中 <strong>第一个座位</strong> 的排数和座位编号，这 `k` 位成员必须坐在 <strong>同一排座位，且座位连续</strong>。换言之，返回最小可能的 `r` 和 `c` 满足第 `r` 排中 `[c, c + k - 1]` 的座位都是空的，且 `r <= maxRow` 。如果 <strong>无法</strong> 安排座位，返回 `[]` 。

- `boolean scatter(int k, int maxRow)` 如果组里所有 `k` 个成员 <strong>不一定</strong> 要坐在一起的前提下，都能在第 `0` 排到第 `maxRow` 排之间找到座位，那么请返回 `true` 。这种情况下，每个成员都优先找排数 <strong>最小</strong> ，然后是座位编号最小的座位。如果不能安排所有 `k` 个成员的座位，请返回 `false` 。

<strong>示例 1：</strong>

```
输入：
["BookMyShow", "gather", "gather", "scatter", "scatter"]
[[2, 5], [4, 0], [2, 0], [5, 1], [5, 1]]
输出：
[null, [0, 0], [], true, false]

解释：
BookMyShow bms = new BookMyShow(2, 5); // 总共有 2 排，每排 5 个座位。
bms.gather(4, 0); // 返回 [0, 0]
 // 这一组安排第 0 排 [0, 3] 的座位。
bms.gather(2, 0); // 返回 []
 // 第 0 排只剩下 1 个座位。
 // 所以无法安排 2 个连续座位。
bms.scatter(5, 1); // 返回 True
 // 这一组安排第 0 排第 4 个座位和第 1 排 [0, 3] 的座位。
bms.scatter(5, 1); // 返回 False
 // 总共只剩下 1 个座位。
```

<strong>提示：</strong>

- `1 <= n <= 5 * 10⁴`

- `1 <= m, k <= 10⁹`

- `0 <= maxRow <= n - 1`

- `gather` 和 `scatter` <strong>总</strong> 调用次数不超过 `5 * 10⁴` 次。

## 二、思考过程

先抓住题目的对象与目标：**以组为单位订音乐会的门票**。它被标记为「设计、树状数组、线段树、二分查找」，难度为「困难」。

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

class BookMyShow:

    def __init__(self, n: int, m: int):
        N = 1
        while N < n:
            N <<= 1
        self.n = n
        self.N = N
        self.m = m
        self.mx = [0] * (2 * N)
        for i in range(n):
            self.mx[N + i] = m
        for p in range(N - 1, 0, -1):
            a = self.mx[2 * p]
            b = self.mx[2 * p + 1]
            self.mx[p] = a if a > b else b
        self.rem = [m] * n
        self.tree = [0] + [m * (i & -i) for i in range(1, n + 1)]

    def _upd(self, row, val):
        delta = val - self.rem[row]
        self.rem[row] = val
        mx = self.mx
        p = self.N + row
        mx[p] = val
        p >>= 1
        while p:
            l = p << 1
            a = mx[l]
            b = mx[l + 1]
            mx[p] = a if a > b else b
            p >>= 1
        tree = self.tree
        i = row + 1
        n = self.n
        while i <= n:
            tree[i] += delta
            i += i & -i

    def _prefix(self, row):
        tree = self.tree
        i = row + 1
        s = 0
        while i > 0:
            s += tree[i]
            i -= i & -i
        return s

    def _find(self, qr, need):
        mx = self.mx
        N = self.N
        if mx[1] < need:
            return -1
        node = 1
        lo = 0
        hi = N - 1
        while lo < hi:
            mid = (lo + hi) >> 1
            l = node << 1
            if mid >= qr:
                if mx[l] >= need:
                    node = l
                    hi = mid
                else:
                    return -1
            else:
                if mx[l] >= need:
                    node = l
                    hi = mid
                else:
                    node = l + 1
                    lo = mid + 1
        return lo if lo <= qr else -1

    def gather(self, k: int, maxRow: int) -> List[int]:
        r = self._find(maxRow, k)
        if r < 0:
            return []
        before = self.rem[r]
        self._upd(r, before - k)
        return [r, self.m - before]

    def scatter(self, k: int, maxRow: int) -> bool:
        if self._prefix(maxRow) < k:
            return False
        while k > 0:
            r = self._find(maxRow, 1)
            if r < 0:
                break
            t = self.rem[r]
            if t <= k:
                self._upd(r, 0)
                k -= t
            else:
                self._upd(r, t - k)
                k = 0
        return True

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 9 处循环；首个循环在第 6 行：`while N < n:` |
| 分支 | 15 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 48 行 `return s`；第 54 行 `return -1` |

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
    A["读题：以组为单位订音乐会的门票"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

