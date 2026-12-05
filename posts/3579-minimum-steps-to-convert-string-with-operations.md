---
title: "3579. 字符串转换需要的最小操作数"
problem_id: "3579"
slug: "minimum-steps-to-convert-string-with-operations"
difficulty: "困难"
category: "动态规划"
tags: ["字符串", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-steps-to-convert-string-with-operations/"
generated: "2026-12-05"
---

# 3579. 字符串转换需要的最小操作数

> **难度**：困难　**主题**：字符串 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-steps-to-convert-string-with-operations/)

## 一、题意与约束

给你两个长度相等的字符串 `word1` 和 `word2`。你的任务是将 `word1` 转换成 `word2`。

为此，可以将 `word1` 分割成一个或多个<strong>连续子字符串</strong>。对于每个子字符串 `substr`，可以执行以下操作：

- 

<strong>替换：</strong>将 `substr` 中任意一个索引处的字符替换为另一个小写字母。

- 

<strong>交换：</strong>交换 `substr` 中任意两个字符的位置。

- 

<strong>反转子串：</strong>将 `substr` 进行反转。

每种操作计为 <strong>一次</strong>，并且每个子串中的每个字符在每种操作中最多只能使用一次（即任何字符的下标不能参与超过一次替换、交换或反转操作）。

返回将 `word1` 转换为 `word2` 所需的 <strong>最小操作数</strong>。

<strong>子串</strong>是字符串中任意一个连续且非空的字符序列。

<strong>示例 1：</strong>

<strong>输入：</strong> word1 = "abcdf", word2 = "dacbe"

<strong>输出：</strong> 4

<strong>解释：</strong>

将 `word1` 分割为 `"ab"`、`"c"` 和 `"df"`。操作如下：

- 对于子串 `"ab"`：

- 执行类型 3 的操作：`"ab" -> "ba"`。

- 执行类型 1 的操作：`"ba" -> "da"`。

- 对于子串 `"c"`：无需操作。

- 对于子串 `"df"`：

- 执行类型 1 的操作：`"df" -> "bf"`。

- 执行类型 1 的操作：`"bf" -> "be"`。

<strong>示例 2：</strong>

<strong>输入：</strong> word1 = "abceded", word2 = "baecfef"

<strong>输出：</strong> 4

<strong>解释：</strong>

将 `word1` 分割为 `"ab"`、`"ce"` 和 `"ded"`。操作如下：

- 对于子串 `"ab"`：

- 执行类型 2 的操作：`"ab" -> "ba"`。

- 对于子串 `"ce"`：

- 执行类型 2 的操作：`"ce" -> "ec"`。

- 对于子串 `"ded"`：

- 执行类型 1 的操作：`"ded" -> "fed"`。

- 执行类型 1 的操作：`"fed" -> "fef"`。

<strong>示例 3：</strong>

<strong>输入：</strong> word1 = "abcdef", word2 = "fedabc"

<strong>输出：</strong> 2

<strong>解释：</strong>

将 `word1` 分割为 `"abcdef"`。操作如下：

- 对于子串 `"abcdef"`：

- 执行类型 3 的操作：`"abcdef" -> "fedcba"`。

- 执行类型 2 的操作：`"fedcba" -> "fedabc"`。

<strong>提示：</strong>

- `1 <= word1.length == word2.length <= 100`

- `word1` 和 `word2` 仅由小写英文字母组成。

## 二、思考过程

先抓住题目的对象与目标：**字符串转换需要的最小操作数**。它被标记为「字符串、动态规划」，难度为「困难」。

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
    def minOperations(self, word1: str, word2: str) -> int:
        n = len(word1)

        def cost(l, r, rev):
            a = word1[l:r]
            b = word2[l:r]
            if rev:
                a = a[::-1]
            pairs = {}
            mm = 0
            for x, y in zip(a, b):
                if x != y:
                    mm += 1
                    key = (x, y)
                    pairs[key] = pairs.get(key, 0) + 1
            save = 0
            for (x, y), c in pairs.items():
                if x < y and (y, x) in pairs:
                    save += min(c, pairs[(y, x)])
            return mm - save + (1 if rev else 0)

        dp = [10**9] * (n + 1)
        dp[0] = 0
        for i in range(n):
            if dp[i] >= 10**9:
                continue
            for j in range(i + 1, n + 1):
                c = min(cost(i, j, False), cost(i, j, True))
                if dp[i] + c < dp[j]:
                    dp[j] = dp[i] + c
        return dp[n]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 12 行：`for x, y in zip(a, b):` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引 |
| 返回 | 第 21 行 `return mm - save + (1 if rev else 0)`；第 32 行 `return dp[n]` |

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
    A["读题：字符串转换需要的最小操作数"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

