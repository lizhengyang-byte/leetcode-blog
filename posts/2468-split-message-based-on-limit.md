---
title: "2468. 根据限制分割消息"
problem_id: "2468"
slug: "split-message-based-on-limit"
difficulty: "困难"
category: "字符串"
tags: ["字符串", "枚举"]
language: "Python 3"
source: "https://leetcode.cn/problems/split-message-based-on-limit/"
generated: "2026-12-05"
---

# 2468. 根据限制分割消息

> **难度**：困难　**主题**：字符串 · 枚举　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/split-message-based-on-limit/)

## 一、题意与约束

给你一个字符串 `message` 和一个正整数 `limit` 。

你需要根据 `limit` 将 `message` <strong>分割</strong> 成一个或多个 <strong>部分</strong> 。每个部分的结尾都是 `"<a/b>"` ，其中 `"b"` 用分割出来的总数 <strong>替换</strong>， `"a"` 用当前部分所在的编号 <strong>替换</strong> ，编号从 `1` 到 `b` 依次编号。除此以外，除了最后一部分长度 <strong>小于等于</strong> `limit` 以外，其他每一部分（包括结尾部分）的长度都应该 <strong>等于</strong> `limit` 。

你需要确保分割后的结果数组，删掉每部分的结尾并<strong>按顺序</strong>连起来后，能够得到 `message` 。同时，结果数组越短越好。

请你返回<em></em>`message` 分割后得到的结果数组。如果无法按要求分割 `message` ，返回一个空数组。

<strong>示例 1：</strong>

```
输入：message = "this is really a very awesome message", limit = 9
输出：["thi<1/14>","s i<2/14>","s r<3/14>","eal<4/14>","ly <5/14>","a v<6/14>","ery<7/14>"," aw<8/14>","eso<9/14>","me<10/14>"," m<11/14>","es<12/14>","sa<13/14>","ge<14/14>"]
解释：
前面 9 个部分分别从 message 中得到 3 个字符。
接下来的 5 个部分分别从 message 中得到 2 个字符。
这个例子中，包含最后一个部分在内，每个部分的长度都为 9 。
可以证明没有办法分割成少于 14 个部分。
```

<strong>示例 2：</strong>

```
输入：message = "short message", limit = 15
输出：["short mess<1/2>","age<2/2>"]
解释：
在给定限制下，字符串可以分成两个部分：
- 第一个部分包含 10 个字符，长度为 15 。
- 第二个部分包含 3 个字符，长度为 8 。
```

<strong>提示：</strong>

- `1 <= message.length <= 10⁴`

- `message` 只包含小写英文字母和 `' '` 。

- `1 <= limit <= 10⁴`

## 二、思考过程

先抓住题目的对象与目标：**根据限制分割消息**。它被标记为「字符串、枚举」，难度为「困难」。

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
    def splitMessage(self, message: str, limit: int) -> list[str]:
        n = len(message)
        D = [0] * (n + 2)
        for i in range(1, n + 1):
            D[i] = D[i - 1] + len(str(i))
        for b in range(1, n + 1):
            lb = len(str(b))
            capb = limit - 3 - lb - lb
            if capb < 1:
                continue
            P = (b - 1) * (limit - 3 - lb) - D[b - 1] if b > 1 else 0
            rem = n - P
            if rem < 1 or rem > capb:
                continue
            res = []
            idx = 0
            for a in range(1, b + 1):
                c = limit - 3 - len(str(a)) - lb
                take = c if a < b else rem
                res.append(message[idx:idx + take] + '<' + str(a) + '/' + str(b) + '>')
                idx += take
            return res
        return []

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 6 行：`for i in range(1, n + 1):` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 24 行 `return res`；第 25 行 `return []` |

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
    A["读题：根据限制分割消息"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

