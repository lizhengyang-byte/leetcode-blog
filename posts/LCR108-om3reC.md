---
title: "LCR 108. 单词接龙"
problem_id: "LCR 108"
slug: "om3reC"
difficulty: "困难"
category: "哈希表"
tags: ["广度优先搜索", "哈希表", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/om3reC/"
generated: "2026-12-05"
---

# LCR 108. 单词接龙

> **难度**：困难　**主题**：广度优先搜索 · 哈希表 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/om3reC/)

## 一、题意与约束

在字典（单词列表） `wordList` 中，从单词 `beginWord`<em></em>和 `endWord` 的 <strong>转换序列</strong>是一个按下述规格形成的序列：

- 序列中第一个单词是 `beginWord` 。

- 序列中最后一个单词是 `endWord` 。

- 每次转换只能改变一个字母。

- 转换过程中的中间单词必须是字典 `wordList` 中的单词。

给定两个长度相同但内容不同的单词<em></em>`beginWord`<em></em>和 `endWord` 和一个字典 `wordList` ，找到从 `beginWord` 到 `endWord` 的 <strong>最短转换序列</strong> 中的 <strong>单词数目</strong> 。如果不存在这样的转换序列，返回 0。

<strong>示例 1：</strong>

```
输入：beginWord = "hit", endWord = "cog", wordList = ["hot","dot","dog","lot","log","cog"]
输出：5
解释：一个最短转换序列是 "hit" -> "hot" -> "dot" -> "dog" -> "cog", 返回它的长度 5。
```

<strong>示例 2：</strong>

```
输入：beginWord = "hit", endWord = "cog", wordList = ["hot","dot","dog","lot","log"]
输出：0
解释：endWord "cog" 不在字典中，所以无法进行转换。
```

<strong>提示：</strong>

- `1 <= beginWord.length <= 10`

- `endWord.length == beginWord.length`

- `1 <= wordList.length <= 5000`

- `wordList[i].length == beginWord.length`

- `beginWord`、`endWord` 和 `wordList[i]` 由小写英文字母组成

- `beginWord != endWord`

- `wordList` 中的所有字符串 <strong>互不相同</strong>

注意：本题与主站 127 题相同： [https://leetcode.cn/problems/word-ladder/](https://leetcode.cn/problems/word-ladder/)

## 二、思考过程

先抓住题目的对象与目标：**单词接龙**。它被标记为「广度优先搜索、哈希表、字符串」，难度为「困难」。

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
import collections
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0
        L = len(beginWord)
        patterns = collections.defaultdict(list)
        for w in wordList:
            for i in range(L):
                patterns[w[:i] + '*' + w[i+1:]].append(w)
        q = collections.deque([(beginWord, 1)])
        vis = {beginWord}
        while q:
            w, d = q.popleft()
            if w == endWord:
                return d
            for i in range(L):
                pat = w[:i] + '*' + w[i+1:]
                nxt = patterns.get(pat)
                if not nxt:
                    continue
                for nw in nxt:
                    if nw not in vis:
                        vis.add(nw)
                        q.append((nw, d + 1))
        return 0

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 8 行：`for w in wordList:` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；队列控制搜索顺序 |
| 返回 | 第 5 行 `return 0`；第 16 行 `return d` |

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
    A["读题：单词接龙"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

