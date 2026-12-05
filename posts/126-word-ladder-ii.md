---
title: "126. 单词接龙 II"
problem_id: "126"
slug: "word-ladder-ii"
difficulty: "困难"
category: "哈希表"
tags: ["广度优先搜索", "哈希表", "字符串", "回溯", "双向搜索"]
language: "Python 3"
source: "https://leetcode.cn/problems/word-ladder-ii/"
generated: "2026-12-05"
---

# 126. 单词接龙 II

> **难度**：困难　**主题**：广度优先搜索 · 哈希表 · 字符串 · 回溯 · 双向搜索　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/word-ladder-ii/)

## 一、题意与约束

按字典 `wordList` 完成从单词 `beginWord` 到单词 `endWord` 转化，一个表示此过程的 <strong>转换序列</strong> 是形式上像 `beginWord -> s<sub>1</sub>-> s<sub>2</sub>-> ... -> s<sub>k</sub>` 这样的单词序列，并满足：

- 每对相邻的单词之间仅有单个字母不同。

- 转换过程中的每个单词 `s<sub>i</sub>`（`1 <= i <= k`）必须是字典 `wordList` 中的单词。注意，`beginWord` 不必是字典 `wordList` 中的单词。

- `s<sub>k</sub>== endWord`

给你两个单词 `beginWord` 和 `endWord` ，以及一个字典 `wordList` 。请你找出并返回所有从 `beginWord` 到 `endWord` 的 <strong>最短转换序列</strong> ，如果不存在这样的转换序列，返回一个空列表。每个序列都应该以单词列表<em></em>`[beginWord, s<sub>1</sub>, s<sub>2</sub>, ..., s<sub>k</sub>]` 的形式返回。

<strong>示例 1：</strong>

```
输入：beginWord = "hit", endWord = "cog", wordList = ["hot","dot","dog","lot","log","cog"]
输出：[["hit","hot","dot","dog","cog"],["hit","hot","lot","log","cog"]]
解释：存在 2 种最短的转换序列：
"hit" -> "hot" -> "dot" -> "dog" -> "cog"
"hit" -> "hot" -> "lot" -> "log" -> "cog"
```

<strong>示例 2：</strong>

```
输入：beginWord = "hit", endWord = "cog", wordList = ["hot","dot","dog","lot","log"]
输出：[]
解释：endWord "cog" 不在字典 wordList 中，所以不存在符合要求的转换序列。
```

<strong>提示：</strong>

- `1 <= beginWord.length <= 5`

- `endWord.length == beginWord.length`

- `1 <= wordList.length <= 500`

- `wordList[i].length == beginWord.length`

- `beginWord`、`endWord` 和 `wordList[i]` 由小写英文字母组成

- `beginWord != endWord`

- `wordList` 中的所有单词 <strong>互不相同</strong>

## 二、思考过程

先抓住题目的对象与目标：**单词接龙 II**。它被标记为「广度优先搜索、哈希表、字符串、回溯」，难度为「困难」。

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
from collections import defaultdict, deque
from string import ascii_lowercase

class Solution:
    def findLadders(self, beginWord: str, endWord: str, wordList: list[str]) -> list[list[str]]:
        words = set(wordList)
        if endWord not in words:
            return []
        words.add(beginWord)
        parents = defaultdict(list)
        frontier = {beginWord}
        visited = {beginWord}
        found = False
        L = len(beginWord)
        while frontier and not found:
            nxt = set()
            for w in frontier:
                for i in range(L):
                    for c in ascii_lowercase:
                        nw = w[:i] + c + w[i + 1:]
                        if nw in words and nw not in visited:
                            parents[nw].append(w)
                            nxt.add(nw)
            if endWord in nxt:
                found = True
            visited |= nxt
            frontier = nxt

        res = []
        path = [endWord]

        def dfs(w):
            if w == beginWord:
                res.append(path[::-1])
                return
            for p in parents[w]:
                path.append(p)
                dfs(p)
                path.pop()

        dfs(endWord)
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 15 行：`while frontier and not found:` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引；队列控制搜索顺序；搜索函数展开状态空间 |
| 返回 | 第 8 行 `return []`；第 35 行 `return` |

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
    A["读题：单词接龙 II"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

