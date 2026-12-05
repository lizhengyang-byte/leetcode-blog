---
title: "3337. 字符串转换后的长度 II"
problem_id: "3337"
slug: "total-characters-in-string-after-transformations-ii"
difficulty: "困难"
category: "动态规划"
tags: ["哈希表", "数学", "字符串", "动态规划", "计数"]
language: "Python 3"
source: "https://leetcode.cn/problems/total-characters-in-string-after-transformations-ii/"
generated: "2026-12-05"
---

# 3337. 字符串转换后的长度 II

> **难度**：困难　**主题**：哈希表 · 数学 · 字符串 · 动态规划 · 计数　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/total-characters-in-string-after-transformations-ii/)

## 一、题意与约束

给你一个由小写英文字母组成的字符串 `s`，一个整数 `t` 表示要执行的 <strong>转换</strong> 次数，以及一个长度为 26 的数组 `nums`。每次 <strong>转换</strong> 需要根据以下规则替换字符串 `s` 中的每个字符：

- 将 `s[i]` 替换为字母表中后续的 `nums[s[i] - 'a']` 个连续字符。例如，如果 `s[i] = 'a'` 且 `nums[0] = 3`，则字符 `'a'` 转换为它后面的 3 个连续字符，结果为 `"bcd"`。

- 如果转换超过了 `'z'`，则<strong>回绕</strong>到字母表的开头。例如，如果 `s[i] = 'y'` 且 `nums[24] = 3`，则字符 `'y'` 转换为它后面的 3 个连续字符，结果为 `"zab"`。

返回<strong>恰好</strong>执行 `t` 次转换后得到的字符串的 <strong>长度</strong>。

由于答案可能非常大，返回其对 `10⁹+ 7` 取余的结果。

<strong>示例 1：</strong>

<strong>输入：</strong> s = "abcyy", t = 2, nums = [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,2]

<strong>输出：</strong> 7

<strong>解释：</strong>

- 

<strong>第一次转换 (t = 1)</strong>

- `'a'` 变为 `'b'` 因为 `nums[0] == 1`

- `'b'` 变为 `'c'` 因为 `nums[1] == 1`

- `'c'` 变为 `'d'` 因为 `nums[2] == 1`

- `'y'` 变为 `'z'` 因为 `nums[24] == 1`

- `'y'` 变为 `'z'` 因为 `nums[24] == 1`

- 第一次转换后的字符串为: `"bcdzz"`

- 

<strong>第二次转换 (t = 2)</strong>

- `'b'` 变为 `'c'` 因为 `nums[1] == 1`

- `'c'` 变为 `'d'` 因为 `nums[2] == 1`

- `'d'` 变为 `'e'` 因为 `nums[3] == 1`

- `'z'` 变为 `'ab'` 因为 `nums[25] == 2`

- `'z'` 变为 `'ab'` 因为 `nums[25] == 2`

- 第二次转换后的字符串为: `"cdeabab"`

- 

<strong>字符串最终长度：</strong> 字符串为 `"cdeabab"`，长度为 7 个字符。

<strong>示例 2：</strong>

<strong>输入：</strong> s = "azbk", t = 1, nums = [2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]

<strong>输出：</strong> 8

<strong>解释：</strong>

- 

<strong>第一次转换 (t = 1)</strong>

- `'a'` 变为 `'bc'` 因为 `nums[0] == 2`

- `'z'` 变为 `'ab'` 因为 `nums[25] == 2`

- `'b'` 变为 `'cd'` 因为 `nums[1] == 2`

- `'k'` 变为 `'lm'` 因为 `nums[10] == 2`

- 第一次转换后的字符串为: `"bcabcdlm"`

- 

<strong>字符串最终长度：</strong> 字符串为 `"bcabcdlm"`，长度为 8 个字符。

<strong>提示：</strong>

- `1 <= s.length <= 10⁵`

- `s` 仅由小写英文字母组成。

- `1 <= t <= 10⁹`

- `nums.length == 26`

- `1 <= nums[i] <= 25`

## 二、思考过程

先抓住题目的对象与目标：**字符串转换后的长度 II**。它被标记为「哈希表、数学、字符串、动态规划」，难度为「困难」。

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
class Solution:
    def lengthAfterTransformations(self, s: str, t: int, nums: List[int]) -> int:
        M = 10**9 + 7
        mat = [[0] * 26 for _ in range(26)]
        for i in range(26):
            for d in range(1, nums[i] + 1):
                mat[(i + d) % 26][i] += 1
        def mul(A, B):
            n = 26
            C = [[0] * n for _ in range(n)]
            for i in range(n):
                Ai = A[i]
                Ci = C[i]
                for k in range(n):
                    a = Ai[k]
                    if a:
                        Bk = B[k]
                        for j in range(n):
                            Ci[j] = (Ci[j] + a * Bk[j]) % M
            return C
        res = [[1 if i == j else 0 for j in range(26)] for i in range(26)]
        base = mat
        while t:
            if t & 1:
                res = mul(res, base)
            base = mul(base, base)
            t >>= 1
        vec = [0] * 26
        for ch in s:
            vec[ord(ch) - 97] += 1
        out = [0] * 26
        for i in range(26):
            if vec[i]:
                for j in range(26):
                    out[j] = (out[j] + vec[i] * res[j][i]) % M
        return sum(out) % M

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 12 处循环；首个循环在第 4 行：`mat = [[0] * 26 for _ in range(26)]` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 20 行 `return C`；第 36 行 `return sum(out) % M` |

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
    A["读题：字符串转换后的长度 II"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

