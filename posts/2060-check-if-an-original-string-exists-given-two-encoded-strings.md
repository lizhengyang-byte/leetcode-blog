---
title: "2060. 同源字符串检测"
problem_id: "2060"
slug: "check-if-an-original-string-exists-given-two-encoded-strings"
difficulty: "困难"
category: "动态规划"
tags: ["字符串", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/check-if-an-original-string-exists-given-two-encoded-strings/"
generated: "2026-12-05"
---

# 2060. 同源字符串检测

> **难度**：困难　**主题**：字符串 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/check-if-an-original-string-exists-given-two-encoded-strings/)

## 一、题意与约束

原字符串由小写字母组成，可以按下述步骤编码：

- 任意将其 <strong>分割</strong> 为由若干 <strong>非空</strong> 子字符串组成的一个 <strong>序列</strong> 。

- 任意选择序列中的一些元素（也可能不选择），然后将这些元素替换为元素各自的长度（作为一个数字型的字符串）。

- 重新 <strong>顺次连接</strong> 序列，得到编码后的字符串。

例如，编码 `"abcdefghijklmnop"` 的一种方法可以描述为：

- 将原字符串分割得到一个序列：`["ab", "cdefghijklmn", "o", "p"]` 。

- 选出其中第二个和第三个元素并分别替换为它们自身的长度。序列变为 `["ab", "12", "1", "p"]` 。

- 重新顺次连接序列中的元素，得到编码后的字符串：`"ab121p"` 。

给你两个编码后的字符串 `s1` 和 `s2` ，由小写英文字母和数字 `1-9` 组成。如果存在能够同时编码得到 `s1` 和 `s2` 原字符串，返回 `true` ；否则，返回 `false`。

<strong>注意：</strong>生成的测试用例满足 `s1` 和 `s2` 中连续数字数不超过 `3` 。

<strong>示例 1：</strong>

```
输入：s1 = "internationalization", s2 = "i18n"
输出：true
解释："internationalization" 可以作为原字符串
- "internationalization" 
 -> 分割： ["internationalization"]
 -> 不替换任何元素
 -> 连接： "internationalization"，得到 s1
- "internationalization"
 -> 分割： ["i", "nternationalizatio", "n"]
 -> 替换： ["i", "18", "n"]
 -> 连接： "i18n"，得到 s2
```

<strong>示例 2：</strong>

```
输入：s1 = "l123e", s2 = "44"
输出：true
解释："leetcode" 可以作为原字符串
- "leetcode" 
 -> 分割： ["l", "e", "et", "cod", "e"]
 -> 替换： ["l", "1", "2", "3", "e"]
 -> 连接： "l123e"，得到 s1
- "leetcode" 
 -> 分割： ["leet", "code"]
 -> 替换： ["4", "4"]
 -> 连接： "44"，得到 s2
```

<strong>示例 3：</strong>

```
输入：s1 = "a5b", s2 = "c5b"
输出：false
解释：不存在这样的原字符串
- 编码为 s1 的字符串必须以字母 'a' 开头
- 编码为 s2 的字符串必须以字母 'c' 开头
```

<strong>示例 4：</strong>

```
输入：s1 = "112s", s2 = "g841"
输出：true
解释："gaaaaaaaaaaaas" 可以作为原字符串
- "gaaaaaaaaaaaas"
 -> 分割： ["g", "aaaaaaaaaaaa", "s"]
 -> 替换： ["1", "12", "s"]
 -> 连接： "112s"，得到 s1
- "gaaaaaaaaaaaas"
 -> 分割： ["g", "aaaaaaaa", "aaaa", "s"]
 -> 替换： ["g", "8", "4", "1"]
 -> 连接 "g841"，得到 s2
```

<strong>示例 5：</strong>

```
输入：s1 = "ab", s2 = "a2"
输出：false
解释：不存在这样的原字符串
- 编码为 s1 的字符串由两个字母组成
- 编码为 s2 的字符串由三个字母组成
```

<strong>提示：</strong>

- `1 <= s1.length, s2.length <= 40`

- `s1` 和 `s2` 仅由数字 `1-9` 和小写英文字母组成

- `s1` 和 `s2` 中连续数字数不超过 `3`

## 二、思考过程

先抓住题目的对象与目标：**同源字符串检测**。它被标记为「字符串、动态规划」，难度为「困难」。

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
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        @lru_cache(maxsize=None)
        def dfs(i, j, d):
            # d = surplus expanded length of s1 over s2
            if i == n and j == m:
                return d == 0
            if d > 0:
                if j == m:
                    return False
                if s2[j].isalpha():
                    return dfs(i, j + 1, d - 1)
                k = 0
                jj = j
                while jj < m and s2[jj].isdigit():
                    k = k * 10 + int(s2[jj])
                    jj += 1
                    if dfs(i, jj, d - k):
                        return True
                return False
            if d < 0:
                if i == n:
                    return False
                if s1[i].isalpha():
                    return dfs(i + 1, j, d + 1)
                k = 0
                ii = i
                while ii < n and s1[ii].isdigit():
                    k = k * 10 + int(s1[ii])
                    ii += 1
                    if dfs(ii, j, d + k):
                        return True
                return False
            # d == 0
            if i == n or j == m:
                return i == n and j == m
            if s1[i].isalpha() and s2[j].isalpha():
                return s1[i] == s2[j] and dfs(i + 1, j + 1, 0)
            if s1[i].isdigit():
                k = 0
                ii = i
                while ii < n and s1[ii].isdigit():
                    k = k * 10 + int(s1[ii])
                    ii += 1
                    if dfs(ii, j, k):
                        return True
            if s2[j].isdigit():
                k = 0
                jj = j
                while jj < m and s2[jj].isdigit():
                    k = k * 10 + int(s2[jj])
                    jj += 1
                    if dfs(i, jj, -k):
                        return True
            return False

        return dfs(0, 0, 0)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 5 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 21 行：`while jj < m and s2[jj].isdigit():` |
| 分支 | 15 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 搜索函数展开状态空间 |
| 返回 | 第 13 行 `return d == 0`；第 16 行 `return False` |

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
    A["读题：同源字符串检测"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

