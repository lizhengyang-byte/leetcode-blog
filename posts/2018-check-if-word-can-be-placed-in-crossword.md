---
title: "2018. 判断单词是否能放入填字游戏内"
problem_id: "2018"
slug: "check-if-word-can-be-placed-in-crossword"
difficulty: "中等"
category: "回溯与搜索"
tags: ["数组", "枚举", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/check-if-word-can-be-placed-in-crossword/"
generated: "2026-12-04"
---

# 2018. 判断单词是否能放入填字游戏内

> **难度**：中等　**主题**：数组 · 枚举 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/check-if-word-can-be-placed-in-crossword/)

## 一、题意与约束

给你一个 `m x n` 的矩阵 `board` ，它代表一个填字游戏 <strong>当前</strong> 的状态。填字游戏格子中包含小写英文字母（已填入的单词），表示 <strong>空</strong> 格的 `' '` 和表示 <strong>障碍</strong> 格子的 `'#'` 。

如果满足以下条件，那么我们可以 <strong>水平</strong> （从左到右 <strong>或者</strong> 从右到左）或 <strong>竖直</strong> （从上到下 <strong>或者</strong> 从下到上）填入一个单词：

- 该单词不占据任何 `'#'` 对应的格子。

- 每个字母对应的格子要么是 `' '` （空格）要么与 `board` 中已有字母 <strong>匹配</strong> 。

- 如果单词是 <strong>水平</strong> 放置的，那么该单词左边和右边 <strong>相邻</strong> 格子不能为 `' '` 或小写英文字母。

- 如果单词是 <strong>竖直</strong> 放置的，那么该单词上边和下边 <strong>相邻</strong><strong></strong>格子不能为 `' '` 或小写英文字母。

给你一个字符串 `word` ，如果 `word` 可以被放入 `board` 中，请你返回 `true` ，否则请返回 `false` 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/09/18/crossword-1.png)

```
输入：board = [["#", " ", "#"], [" ", " ", "#"], ["#", "c", " "]], word = "abc"
输出：true
解释：单词 "abc" 可以如上图放置（从上往下）。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/09/18/c2.png)

```
输入：board = [[" ", "#", "a"], [" ", "#", "c"], [" ", "#", "a"]], word = "ac"
输出：false
解释：无法放置单词，因为放置该单词后上方或者下方相邻格会有空格。
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/09/18/crossword-2.png)

```
输入：board = [["#", " ", "#"], [" ", " ", "#"], ["#", " ", "c"]], word = "ca"
输出：true
解释：单词 "ca" 可以如上图放置（从右到左）。
```

<strong>提示：</strong>

- `m == board.length`

- `n == board[i].length`

- `1 <= m * n <= 2 * 10⁵`

- `board[i][j]` 可能为 `' '` ，`'#'` 或者一个小写英文字母。

- `1 <= word.length <= max(m, n)`

- `word` 只包含小写英文字母。

## 二、思考过程

先抓住题目的对象与目标：**判断单词是否能放入填字游戏内**。它被标记为「数组、枚举、矩阵」，难度为「中等」。

第一层思考：把解空间看成一棵决策树：每层做一个选择，进入下一层，失败则撤销选择。剪枝的本质是提前证明某个分支不可能产生更优解。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **回溯与搜索**。形式化建模如下：

解空间是一棵决策树，根为空选择，深度为决策步数。搜索复杂度为
$$O\left(\sum_{d=0}^{D} b_d\right),$$
其中 $b_d$ 是第 $d$ 层有效分支数。剪枝通过证明“该子树不可能优于当前界”来减少 $b_d$。

![回溯与搜索结构示意图](../assets/diagrams/backtrack.svg)

*图：决策树：进入分支、失败撤销、剪枝提前否定。*

## 四、算法设计

1. 确定每层决策
2. 尝试候选并递归
3. 失败撤销
4. 达到目标更新答案/剪枝

## 五、代码实现

```python3
class Solution:
    def placeWordInCrossword(self, board, word):
        m=len(board); n=len(board[0]); L=len(word)
        def fits(cells, start, w):
            if start+L>len(cells): return False
            if start>0 and cells[start-1]!='#': return False
            if start+L<len(cells) and cells[start+L]!='#': return False
            for i,ch in enumerate(w):
                c=cells[start+i]
                if c!=' ' and c!=ch: return False
            return True
        for r in range(m):
            cells=board[r]
            for d in (word, word[::-1]):
                for st in range(n):
                    if fits(cells, st, d): return True
        for c in range(n):
            cells=[board[r][c] for r in range(m)]
            for d in (word, word[::-1]):
                for st in range(m):
                    if fits(cells, st, d): return True
        return False
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 8 行：`for i,ch in enumerate(w):` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 5 行 `if start+L>len(cells): return False`；第 6 行 `if start>0 and cells[start-1]!='#': return False` |

代码的骨架是“维护 回溯与搜索 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

搜索树覆盖全部决策组合；撤销操作恢复现场，保证不同分支互不污染；剪枝只删除可证明不优的分支。

## 八、复杂度分析

- **时间**：O(搜索树节点数)，最坏指数级；需靠剪枝控制
- **空间**：O(递归深度) 及状态存储

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 撤销是否完整
- 重复分支剪枝
- 递归终止条件

## 十、算法地图

```mermaid
flowchart LR
    A["读题：判断单词是否能放入填字游戏内"] --> B["抽象：回溯与搜索"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **回溯与搜索** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

