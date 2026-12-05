---
title: "2301. 替换字符后匹配"
problem_id: "2301"
slug: "match-substring-after-replacement"
difficulty: "困难"
category: "哈希表"
tags: ["数组", "哈希表", "字符串", "String Matching"]
language: "Python 3"
source: "https://leetcode.cn/problems/match-substring-after-replacement/"
generated: "2026-12-05"
---

# 2301. 替换字符后匹配

> **难度**：困难　**主题**：数组 · 哈希表 · 字符串 · String Matching　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/match-substring-after-replacement/)

## 一、题意与约束

给你两个字符串 `s` 和 `sub` 。同时给你一个二维字符数组 `mappings` ，其中 `mappings[i] = [old<sub>i</sub>, new<sub>i</sub>]` 表示你可以将 `sub` 中任意数目的 `old<sub>i</sub>` 字符替换为 `new<sub>i</sub>` 。`sub` 中每个字符 <strong>不能</strong> 被替换超过一次。

如果使用 `mappings` 替换 0 个或者若干个字符，可以将 `sub` 变成 `s` 的一个子字符串，请你返回 `true`，否则返回 `false` 。

一个 <strong>子字符串</strong> 是字符串中连续非空的字符序列。

<strong>示例 1：</strong>

```
输入：s = "fool3e7bar", sub = "leet", mappings = [["e","3"],["t","7"],["t","8"]]
输出：true
解释：将 sub 中第一个 'e' 用 '3' 替换，将 't' 用 '7' 替换。
现在 sub = "l3e7" ，它是 s 的子字符串，所以我们返回 true 。
```

<strong>示例 2：</strong>

```
输入：s = "fooleetbar", sub = "f00l", mappings = [["o","0"]]
输出：false
解释：字符串 "f00l" 不是 s 的子串且没有可以进行的修改。
注意我们不能用 'o' 替换 '0' 。
```

<strong>示例 3：</strong>

```
输入：s = "Fool33tbaR", sub = "leetd", mappings = [["e","3"],["t","7"],["t","8"],["d","b"],["p","b"]]
输出：true
解释：将 sub 里第一个和第二个 'e' 用 '3' 替换，用 'b' 替换 sub 里的 'd' 。
得到 sub = "l33tb" ，它是 s 的子字符串，所以我们返回 true 。
```

<strong>提示：</strong>

- `1 <= sub.length <= s.length <= 5000`

- `0 <= mappings.length <= 1000`

- `mappings[i].length == 2`

- `old<sub>i</sub>!= new<sub>i</sub>`

- `s` 和 `sub` 只包含大写和小写英文字母和数字。

- `old<sub>i</sub>` 和 `new<sub>i</sub>` 是大写、小写字母或者是个数字。

## 二、思考过程

先抓住题目的对象与目标：**替换字符后匹配**。它被标记为「数组、哈希表、字符串、String Matching」，难度为「困难」。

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

import re

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        mp = {}
        for a, b in mappings:
            mp.setdefault(a, set()).add(b)
        parts = []
        for c in sub:
            st = mp.get(c)
            if st:
                cls = ''.join(sorted({c} | st))
                parts.append('[' + cls + ']')
            else:
                parts.append(c)
        pat = ''.join(parts)
        return re.search(pat, s) is not None

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 7 行：`for a, b in mappings:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 18 行 `return re.search(pat, s) is not None` |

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
    A["读题：替换字符后匹配"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

