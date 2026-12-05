---
title: "420. 强密码检验器"
problem_id: "420"
slug: "strong-password-checker"
difficulty: "困难"
category: "字符串"
tags: ["贪心", "字符串", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/strong-password-checker/"
generated: "2026-12-05"
---

# 420. 强密码检验器

> **难度**：困难　**主题**：贪心 · 字符串 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/strong-password-checker/)

## 一、题意与约束

满足以下条件的密码被认为是强密码：

- 由至少 `6` 个，至多 `20` 个字符组成。

- 包含至少 <strong>一个小写</strong>字母，至少 <strong>一个大写</strong> 字母，和至少 <strong>一个数字</strong> 。

- 不包含连续三个重复字符 (比如 `"Baaabb0"` 是弱密码, 但是 `"Baaba0"` 是强密码)。

给你一个字符串 `password` ，返回 <em>将`password`修改到满足强密码条件需要的最少修改步数。如果`password`已经是强密码，则返回`0`。</em>

在一步修改操作中，你可以：

- 插入一个字符到 `password` ，

- 从 `password` 中删除一个字符，或

- 用另一个字符来替换 `password` 中的某个字符。

<strong>示例 1：</strong>

```
输入：password = "a"
输出：5
```

<strong>示例 2：</strong>

```
输入：password = "aA1"
输出：3
```

<strong>示例 3：</strong>

```
输入：password = "1337C0d3"
输出：0
```

<strong>提示：</strong>

- `1 <= password.length <= 50`

- `password` 由字母、数字、点 `'.'` 或者感叹号 `'!'` 组成

## 二、思考过程

先抓住题目的对象与目标：**强密码检验器**。它被标记为「贪心、字符串、堆」，难度为「困难」。

第一层思考：字符串问题的核心是“前缀/后缀/模式”的复用。哈希、KMP、字典树或后缀结构都是把重复比较压缩成可复用的信息。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **字符串**。形式化建模如下：

字符串 $s=s_0s_1\cdots s_{n-1}$ 的前缀函数定义为
$$\pi[i]=\max\lbrace k<i: s[0..k-1]=s[i-k+1..i]\rbrace.$$
它刻画“既是前缀又是后缀”的最长长度，使模式匹配在均摊 $O(n)$ 内完成。

![字符串结构示意图](../assets/diagrams/string.svg)

*图：前缀复用：预处理模式，文本指针不回溯。*

## 四、算法设计

1. 确定前缀/模式结构
2. 预处理哈希或前缀函数
3. 线性扫描匹配
4. 汇总匹配位置

## 五、代码实现

```python3

class Solution:
    def strongPasswordChecker(self, password: str) -> int:
        n = len(password)
        missing = 3 - (any(c.islower() for c in password)
                        + any(c.isupper() for c in password)
                        + any(c.isdigit() for c in password))
        repeats = []
        i = 0
        while i < n:
            j = i
            while j < n and password[j] == password[i]:
                j += 1
            if j - i >= 3:
                repeats.append(j - i)
            i = j
        if n < 6:
            return max(6 - n, missing)
        replace = sum(L // 3 for L in repeats)
        if n <= 20:
            return max(replace, missing)
        delete = n - 20
        remain = delete
        mod0 = sum(1 for L in repeats if L % 3 == 0)
        mod1 = sum(1 for L in repeats if L % 3 == 1)
        used = min(remain, mod0)
        replace -= used
        remain -= used
        used = min(remain, mod1 * 2)
        replace -= used // 2
        remain -= used
        replace -= remain // 3
        return delete + max(replace, missing)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 5 行：`missing = 3 - (any(c.islower() for c in password)` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 18 行 `return max(6 - n, missing)`；第 21 行 `return max(replace, missing)` |

代码的骨架是“维护 字符串 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

前缀函数保持“最长真前缀等于后缀”的定义；失配时沿 border 链回退不会跳过可行长度。

## 八、复杂度分析

- **时间**：O(n)（一次扫描）或 O(n log n)
- **空间**：O(n)（前缀/后缀结构）

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空串
- 大小写与字符集
- 前缀函数下标偏移

## 十、算法地图

```mermaid
flowchart LR
    A["读题：强密码检验器"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

