---
title: "3485. 删除元素后 K 个字符串的最长公共前缀"
problem_id: "3485"
slug: "longest-common-prefix-of-k-strings-after-removal"
difficulty: "困难"
category: "树与递归"
tags: ["字典树", "数组", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/longest-common-prefix-of-k-strings-after-removal/"
generated: "2026-12-05"
---

# 3485. 删除元素后 K 个字符串的最长公共前缀

> **难度**：困难　**主题**：字典树 · 数组 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/longest-common-prefix-of-k-strings-after-removal/)

## 一、题意与约束

给你一个字符串数组 `words` 和一个整数 `k`。

对于范围 `[0, words.length - 1]` 中的每个下标 `i`，在移除第 `i` 个元素后的剩余数组中，找到任意 `k` 个字符串（`k` 个下标 <strong>互不相同</strong>）的 <strong>最长公共前缀</strong> 的 <strong>长度</strong>。

返回一个数组 `answer`，其中 `answer[i]` 是 `i` 个元素的答案。如果移除第 `i` 个元素后，数组中的字符串少于 `k` 个，`answer[i]` 为 0。

一个字符串的 <strong>前缀</strong> 是一个从字符串的开头开始并延伸到字符串内任何位置的子字符串。

一个 <strong>子字符串</strong> 是字符串中一段连续的字符序列。

<strong>示例 1：</strong>

<strong>输入：</strong> words = ["jump","run","run","jump","run"], k = 2

<strong>输出：</strong> [3,4,4,3,4]

<strong>解释：</strong>

- 移除下标 0 处的元素 `"jump"` ：

- `words` 变为： `["run", "run", "jump", "run"]`。 `"run"` 出现了 3 次。选择任意两个得到的最长公共前缀是 `"run"` （长度为 3）。

- 移除下标 1 处的元素 `"run"` ：

- `words` 变为： `["jump", "run", "jump", "run"]`。 `"jump"` 出现了 2 次。选择这两个得到的最长公共前缀是 `"jump"` （长度为 4）。

- 移除下标 2 处的元素 `"run"` ：

- `words` 变为： `["jump", "run", "jump", "run"]`。 `"jump"` 出现了 2 次。选择这两个得到的最长公共前缀是 `"jump"` （长度为 4）。

- 移除下标 3 处的元素 `"jump"` ：

- `words` 变为： `["jump", "run", "run", "run"]`。 `"run"` 出现了 3 次。选择任意两个得到的最长公共前缀是 `"run"` （长度为 3）。

- 移除下标 4 处的元素 `"run"` ：

- `words` 变为： `["jump", "run", "run", "jump"]`。 `"jump"` 出现了 2 次。选择这两个得到的最长公共前缀是 `"jump"` （长度为 4）。

<strong>示例 2：</strong>

<strong>输入：</strong> words = ["dog","racer","car"], k = 2

<strong>输出：</strong> [0,0,0]

<strong>解释：</strong>

- 移除任何元素的结果都是 0。

<strong>提示：</strong>

- `1 <= k <= words.length <= 10⁵`

- `1 <= words[i].length <= 10⁴`

- `words[i]` 由小写英文字母组成。

- `words[i].length` 的总和小于等于 `10⁵`。

## 二、思考过程

先抓住题目的对象与目标：**删除元素后 K 个字符串的最长公共前缀**。它被标记为「字典树、数组、字符串」，难度为「困难」。

第一层思考：树的结构天然递归：整棵树的答案由若干子树的答案组合而成。先定义子问题返回什么，再决定先序、后序或层序合并。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **树与递归**。形式化建模如下：

以 $u$ 为根的子树记为 $T(u)$。若子问题的解为 $F(u)$，常见合并式为
$$F(u)=\bigoplus_{v\in child(u)} F(v)\ \oplus\ val(u),$$
其中 $\oplus$ 依题意取和、最值或计数。递归深度等于树高 $h$，最坏 $h=n$。

![树与递归结构示意图](../assets/diagrams/tree.svg)

*图：子树分解：递归返回值合并为父节点答案。*

## 四、算法设计

1. 定义递归函数返回值
2. 处理空节点
3. 递归子树并合并
4. 返回当前子树答案

## 五、代码实现

```python3
class Solution:
    def longestCommonPrefix(self, words: list[str], k: int) -> list[int]:
        n=len(words)
        if n<=k: return [0]*n
        ch=[{}];cnt=[0];best=[0]
        # build trie
        for w in words:
            u=0
            for c in w:
                if c not in ch[u]:
                    ch[u][c]=len(ch);ch.append({});cnt.append(0);best.append(0)
                u=ch[u][c];cnt[u]+=1
        L=len(ch)
        for u in range(L-1,0,-1):
            d=best[u]
            for v in ch[u].values():
                if best[v]>d: d=best[v]
            best[u]=d
        # compute depths and recompute best including self if cnt>=k
        depth=[0]*L
        # BFS
        st=[0]
        while st:
            u=st.pop()
            d=depth[u]+1
            for v in ch[u].values():
                depth[v]=d;st.append(v)
        for u in range(L-1,-1,-1):
            d=depth[u] if cnt[u]>=k else 0
            for v in ch[u].values():
                if best[v]>d: d=best[v]
            best[u]=d
        ans=[]
        for w in words:
            u=0;off=0;pathbest=0
            for j,c in enumerate(w,1):
                # siblings at current node
                for v in ch[u].values():
                    if v!=ch[u].get(c): 
                        if best[v]>off: off=best[v]
                u=ch[u][c]
                if cnt[u]>=k+1 and j>pathbest: pathbest=j
            for v in ch[u].values():
                if best[v]>off: off=best[v]
            if off>pathbest: ans.append(off)
            else: ans.append(pathbest)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 12 处循环；首个循环在第 7 行：`for w in words:` |
| 分支 | 12 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 4 行 `if n<=k: return [0]*n`；第 47 行 `return ans` |

代码的骨架是“维护 树与递归 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对树高归纳：叶子直接成立；若所有子树答案正确，则父节点按定义合并后正确。

## 八、复杂度分析

- **时间**：O(n)（每个节点访问常数次）或 O(n log n)
- **空间**：O(h) 递归栈，h 为树高

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空节点
- 单节点
- 递归深度与栈溢出

## 十、算法地图

```mermaid
flowchart LR
    A["读题：删除元素后 K 个字符串的最长公共前缀"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

