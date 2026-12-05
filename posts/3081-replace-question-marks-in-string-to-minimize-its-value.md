---
title: "3081. 替换字符串中的问号使分数最小"
problem_id: "3081"
slug: "replace-question-marks-in-string-to-minimize-its-value"
difficulty: "中等"
category: "哈希表"
tags: ["贪心", "哈希表", "字符串", "计数", "排序", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/replace-question-marks-in-string-to-minimize-its-value/"
generated: "2026-12-05"
---

# 3081. 替换字符串中的问号使分数最小

> **难度**：中等　**主题**：贪心 · 哈希表 · 字符串 · 计数 · 排序 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/replace-question-marks-in-string-to-minimize-its-value/)

## 一、题意与约束

给你一个字符串 `s` 。`s[i]` 要么是小写英文字母，要么是问号 `'?'` 。

对于长度为 `m` 且 <strong>只</strong> 含有小写英文字母的字符串 `t` ，我们定义函数 `cost(i)` 为下标 `i` 之前（也就是范围 `[0, i - 1]` 中）出现过与 `t[i]` <strong>相同</strong> 字符出现的次数。

字符串 `t` 的 <strong>分数</strong> 为所有下标 `i` 的 `cost(i)` 之 <strong>和</strong> 。

比方说，字符串 `t = "aab"` ：

- `cost(0) = 0`

- `cost(1) = 1`

- `cost(2) = 0`

- 所以，字符串 `"aab"` 的分数为 `0 + 1 + 0 = 1` 。

你的任务是用小写英文字母 <strong>替换</strong> `s` 中 <strong>所有</strong> 问号，使 `s` 的 <strong>分数</strong><strong>最小</strong>。

请你返回替换所有问号<em></em>`'?'` 之后且分数最小的字符串。如果有多个字符串的 <strong>分数最小</strong> ，那么返回字典序最小的一个。

<strong>示例 1：</strong>

<strong>输入：</strong>s = "???" 

<strong>输出：</strong> "abc" 

<strong>解释：</strong>这个例子中，我们将 `s` 中的问号 `'?'` 替换得到 `"abc"` 。

对于字符串 `"abc"` ，`cost(0) = 0` ，`cost(1) = 0` 和 `cost(2) = 0` 。

`"abc"` 的分数为 `0` 。

其他修改 `s` 得到分数 `0` 的字符串为 `"cba"` ，`"abz"` 和 `"hey"` 。

这些字符串中，我们返回字典序最小的。

<strong>示例 2：</strong>

<strong>输入：</strong> s = "a?a?"

<strong>输出：</strong> "abac"

<strong>解释：</strong>这个例子中，我们将 `s` 中的问号 `'?'` 替换得到 `"abac"` 。

对于字符串 `"abac"` ，`cost(0) = 0` ，`cost(1) = 0` ，`cost(2) = 1` 和 `cost(3) = 0` 。

`"abac"` 的分数为 `1` 。

<strong>提示：</strong>

- `1 <= s.length <= 10⁵`

- `s[i]` 要么是小写英文字母，要么是 `'?'` 。

## 二、思考过程

先抓住题目的对象与目标：**替换字符串中的问号使分数最小**。它被标记为「贪心、哈希表、字符串、计数」，难度为「中等」。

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
    def minimizeStringValue(self, s: str) -> str:
        freq = [0] * 26
        for ch in s:
            if ch != "?":
                freq[ord(ch) - 97] += 1
        picked = []
        for ch in s:
            if ch == "?":
                x = min(range(26), key=lambda d: (freq[d], d))
                picked.append(chr(x + 97))
                freq[x] += 1
        picked.sort()
        res = list(s)
        p = 0
        for i, ch in enumerate(res):
            if ch == "?":
                res[i] = picked[p]
                p += 1
        return "".join(res)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 4 行：`for ch in s:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 20 行 `return "".join(res)` |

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
    A["读题：替换字符串中的问号使分数最小"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

