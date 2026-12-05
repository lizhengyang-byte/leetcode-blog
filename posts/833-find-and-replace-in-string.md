---
title: "833. 字符串中的查找与替换"
problem_id: "833"
slug: "find-and-replace-in-string"
difficulty: "中等"
category: "哈希表"
tags: ["数组", "哈希表", "字符串", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-and-replace-in-string/"
generated: "2026-12-05"
---

# 833. 字符串中的查找与替换

> **难度**：中等　**主题**：数组 · 哈希表 · 字符串 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-and-replace-in-string/)

## 一、题意与约束

你会得到一个字符串 `s` (索引从 0 开始)，你必须对它执行 `k` 个替换操作。替换操作以三个长度均为 `k` 的并行数组给出：`indices`, `sources`, `targets`。

要完成第 `i` 个替换操作:

- 检查 <strong>子字符串</strong> `sources[i]` 是否出现在 <strong>原字符串</strong> `s` 的索引 `indices[i]` 处。

- 如果没有出现， <strong>什么也不做</strong> 。

- 如果出现，则用 `targets[i]` <strong>替换</strong> 该子字符串。

例如，如果 `s = "abcd"` ， `indices[i] = 0` , `sources[i] = "ab"`， `targets[i] = "eee"` ，那么替换的结果将是 `"eeecd"` 。

所有替换操作必须 <strong>同时</strong> 发生，这意味着替换操作不应该影响彼此的索引。测试用例保证元素间<strong>不会重叠</strong>。

- 例如，一个 `s = "abc"` ， `indices = [0,1]` ， `sources = ["ab"，"bc"]` 的测试用例将不会生成，因为 `"ab"` 和 `"bc"` 替换重叠。

<em>在对`s`执行所有替换操作后返回<strong>结果字符串</strong>。</em>

<strong>子字符串</strong> 是字符串中连续的字符序列。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/06/12/833-ex1.png)

```
输入：s = "abcd", indices = [0,2], sources = ["a","cd"], targets = ["eee","ffff"]
输出："eeebffff"
解释：
"a" 从 s 中的索引 0 开始，所以它被替换为 "eee"。
"cd" 从 s 中的索引 2 开始，所以它被替换为 "ffff"。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/06/12/833-ex2-1.png)

```
输入：s = "abcd", indices = [0,2], sources = ["ab","ec"], targets = ["eee","ffff"]
输出："eeecd"
解释：
"ab" 从 s 中的索引 0 开始，所以它被替换为 "eee"。
"ec" 没有从原始的 S 中的索引 2 开始，所以它没有被替换。
```

<strong>提示：</strong>

- `1 <= s.length <= 1000`

- `k == indices.length == sources.length == targets.length`

- `1 <= k <= 100`

- `0 <= indices[i] < s.length`

- `1 <= sources[i].length, targets[i].length <= 50`

- `s` 仅由小写英文字母组成

- `sources[i]` 和 `targets[i]` 仅由小写英文字母组成

## 二、思考过程

先抓住题目的对象与目标：**字符串中的查找与替换**。它被标记为「数组、哈希表、字符串、排序」，难度为「中等」。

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
    def findReplaceString(self, s: str, indices: List[int], sources: List[str], targets: List[str]) -> str:
        ops = sorted(zip(indices, sources, targets))
        res = []
        i = 0
        for idx, src, tgt in ops:
            if idx < i:
                continue
            if s[idx:idx+len(src)] == src:
                res.append(s[i:idx])
                res.append(tgt)
                i = idx + len(src)
        res.append(s[i:])
        return ''.join(res)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 6 行：`for idx, src, tgt in ops:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 14 行 `return ''.join(res)` |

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
    A["读题：字符串中的查找与替换"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

