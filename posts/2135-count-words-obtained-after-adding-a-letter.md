---
title: "2135. 统计追加字母可以获得的单词数"
problem_id: "2135"
slug: "count-words-obtained-after-adding-a-letter"
difficulty: "中等"
category: "哈希表"
tags: ["位运算", "数组", "哈希表", "字符串", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-words-obtained-after-adding-a-letter/"
generated: "2026-12-05"
---

# 2135. 统计追加字母可以获得的单词数

> **难度**：中等　**主题**：位运算 · 数组 · 哈希表 · 字符串 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-words-obtained-after-adding-a-letter/)

## 一、题意与约束

给你两个下标从 <strong>0</strong> 开始的字符串数组 `startWords` 和 `targetWords` 。每个字符串都仅由 <strong>小写英文字母</strong> 组成。

对于 `targetWords` 中的每个字符串，检查是否能够从 `startWords` 中选出一个字符串，执行一次 <strong>转换操作</strong> ，得到的结果与当前 `targetWords` 字符串相等。

<strong>转换操作</strong> 如下面两步所述：

- <strong>追加</strong> 任何 <strong>不存在</strong> 于当前字符串的任一小写字母到当前字符串的末尾。

- 例如，如果字符串为 `"abc"` ，那么字母 `'d'`、`'e'` 或 `'y'` 都可以加到该字符串末尾，但 `'a'` 就不行。如果追加的是 `'d'` ，那么结果字符串为 `"abcd"` 。

- <strong>重排</strong> 新字符串中的字母，可以按 <strong>任意</strong> 顺序重新排布字母。

- 例如，`"abcd"` 可以重排为 `"acbd"`、`"bacd"`、`"cbda"`，以此类推。注意，它也可以重排为 `"abcd"` 自身。

找出 `targetWords` 中有多少字符串能够由 `startWords` 中的 <strong>任一</strong> 字符串执行上述转换操作获得。返回<em></em>`targetWords`<em></em>中这类 <strong>字符串的数目</strong> 。

<strong>注意：</strong>你仅能验证 `targetWords` 中的字符串是否可以由 `startWords` 中的某个字符串经执行操作获得。`startWords` 中的字符串在这一过程中 <strong>不</strong> 发生实际变更。

<strong>示例 1：</strong>

```
输入：startWords = ["ant","act","tack"], targetWords = ["tack","act","acti"]
输出：2
解释：
- 为了形成 targetWords[0] = "tack" ，可以选用 startWords[1] = "act" ，追加字母 'k' ，并重排 "actk" 为 "tack" 。
- startWords 中不存在可以用于获得 targetWords[1] = "act" 的字符串。
 注意 "act" 确实存在于 startWords ，但是 必须 在重排前给这个字符串追加一个字母。
- 为了形成 targetWords[2] = "acti" ，可以选用 startWords[1] = "act" ，追加字母 'i' ，并重排 "acti" 为 "acti" 自身。
```

<strong>示例 2：</strong>

```
输入：startWords = ["ab","a"], targetWords = ["abc","abcd"]
输出：1
解释：
- 为了形成 targetWords[0] = "abc" ，可以选用 startWords[0] = "ab" ，追加字母 'c' ，并重排为 "abc" 。
- startWords 中不存在可以用于获得 targetWords[1] = "abcd" 的字符串。
```

<strong>提示：</strong>

- `1 <= startWords.length, targetWords.length <= 5 * 10⁴`

- `1 <= startWords[i].length, targetWords[j].length <= 26`

- `startWords` 和 `targetWords` 中的每个字符串都仅由小写英文字母组成

- 在 `startWords` 或 `targetWords` 的任一字符串中，每个字母至多出现一次

## 二、思考过程

先抓住题目的对象与目标：**统计追加字母可以获得的单词数**。它被标记为「位运算、数组、哈希表、字符串」，难度为「中等」。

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
    def wordCount(self, startWords, targetWords):
        def mask(w):
            m = 0
            for c in w: m |= 1 << (ord(c) - 97)
            return m
        st = {mask(w) for w in startWords}
        ans = 0
        for w in targetWords:
            m = mask(w)
            for c in set(w):
                if (m ^ (1 << (ord(c) - 97))) in st:
                    ans += 1; break
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 5 行：`for c in w: m |= 1 << (ord(c) - 97)` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 6 行 `return m`；第 14 行 `return ans` |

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
    A["读题：统计追加字母可以获得的单词数"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

