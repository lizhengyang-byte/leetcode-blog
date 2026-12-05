---
title: "LCR 064. 实现一个魔法字典"
problem_id: "LCR 064"
slug: "US1pGT"
difficulty: "中等"
category: "哈希表"
tags: ["深度优先搜索", "设计", "字典树", "哈希表", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/US1pGT/"
generated: "2026-12-05"
---

# LCR 064. 实现一个魔法字典

> **难度**：中等　**主题**：深度优先搜索 · 设计 · 字典树 · 哈希表 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/US1pGT/)

## 一、题意与约束

设计一个使用单词列表进行初始化的数据结构，单词列表中的单词 <strong>互不相同</strong> 。 如果给出一个单词，请判定能否只将这个单词中<strong>一个</strong>字母换成另一个字母，使得所形成的新单词存在于已构建的神奇字典中。

实现 `MagicDictionary` 类：

- `MagicDictionary()` 初始化对象

- `void buildDict(String[] dictionary)` 使用字符串数组 `dictionary` 设定该数据结构，`dictionary` 中的字符串互不相同

- `bool search(String searchWord)` 给定一个字符串 `searchWord` ，判定能否只将字符串中<strong>一个</strong>字母换成另一个字母，使得所形成的新字符串能够与字典中的任一字符串匹配。如果可以，返回 `true` ；否则，返回 `false` 。

<strong>示例：</strong>

```
输入
inputs = ["MagicDictionary", "buildDict", "search", "search", "search", "search"]
inputs = [[], [["hello", "leetcode"]], ["hello"], ["hhllo"], ["hell"], ["leetcoded"]]
输出
[null, null, false, true, false, false]

解释
MagicDictionary magicDictionary = new MagicDictionary();
magicDictionary.buildDict(["hello", "leetcode"]);
magicDictionary.search("hello"); // 返回 False
magicDictionary.search("hhllo"); // 将第二个 'h' 替换为 'e' 可以匹配 "hello" ，所以返回 True
magicDictionary.search("hell"); // 返回 False
magicDictionary.search("leetcoded"); // 返回 False
```

<strong>提示：</strong>

- `1 <= dictionary.length <= 100`

- `1 <= dictionary[i].length <= 100`

- `dictionary[i]` 仅由小写英文字母组成

- `dictionary` 中的所有字符串 <strong>互不相同</strong>

- `1 <= searchWord.length <= 100`

- `searchWord` 仅由小写英文字母组成

- `buildDict` 仅在 `search` 之前调用一次

- 最多调用 `100` 次 `search`

注意：本题与主站 676 题相同： [https://leetcode.cn/problems/implement-magic-dictionary/](https://leetcode.cn/problems/implement-magic-dictionary/)

## 二、思考过程

先抓住题目的对象与目标：**实现一个魔法字典**。它被标记为「深度优先搜索、设计、字典树、哈希表」，难度为「中等」。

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
class MagicDictionary:

    def __init__(self):
        self.by_len = {}

    def buildDict(self, dictionary: list) -> None:
        self.by_len = {}
        for w in dictionary:
            self.by_len.setdefault(len(w), []).append(w)

    def search(self, searchWord: str) -> bool:
        for cand in self.by_len.get(len(searchWord), []):
            diff = 0
            for a, b in zip(cand, searchWord):
                if a != b:
                    diff += 1
                    if diff > 1:
                        break
            if diff == 1:
                return True
        return False

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 8 行：`for w in dictionary:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 20 行 `return True`；第 21 行 `return False` |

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
    A["读题：实现一个魔法字典"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

