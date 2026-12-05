---
title: "2227. 加密解密字符串"
problem_id: "2227"
slug: "encrypt-and-decrypt-strings"
difficulty: "困难"
category: "哈希表"
tags: ["设计", "字典树", "数组", "哈希表", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/encrypt-and-decrypt-strings/"
generated: "2026-12-05"
---

# 2227. 加密解密字符串

> **难度**：困难　**主题**：设计 · 字典树 · 数组 · 哈希表 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/encrypt-and-decrypt-strings/)

## 一、题意与约束

给你一个字符数组 `keys` ，由若干 <strong>互不相同</strong> 的字符组成。还有一个字符串数组 `values` ，内含若干长度为 2 的字符串。另给你一个字符串数组 `dictionary` ，包含解密后所有允许的原字符串。请你设计并实现一个支持加密及解密下标从 <strong>0</strong> 开始字符串的数据结构。

字符串 <strong>加密</strong> 按下述步骤进行：

- 对字符串中的每个字符 `c` ，先从 `keys` 中找出满足 `keys[i] == c` 的下标 `i` 。

- 在字符串中，用 `values[i]` 替换字符 `c` 。

请注意，如果 `keys` 中不存在字符串中的字符，则无法执行加密过程，返回空字符串 `""`。

字符串 <strong>解密</strong> 按下述步骤进行：

- 将字符串每相邻 2 个字符划分为一个子字符串，对于每个子字符串 `s` ，找出满足 `values[i] == s` 的一个下标 `i` 。如果存在多个有效的 `i` ，从中选择 <strong>任意</strong> 一个。这意味着一个字符串解密可能得到多个解密字符串。

- 在字符串中，用 `keys[i]` 替换 `s` 。

实现 `Encrypter` 类：

- `Encrypter(char[] keys, String[] values, String[] dictionary)` 用 `keys`、`values` 和 `dictionary` 初始化 `Encrypter` 类。

- `String encrypt(String word1)` 按上述加密过程完成对 `word1` 的加密，并返回加密后的字符串。

- `int decrypt(String word2)` 统计并返回可以由 `word2` 解密得到且出现在 `dictionary` 中的字符串数目。

<strong>示例：</strong>

```
输入：
["Encrypter", "encrypt", "decrypt"]
[[['a', 'b', 'c', 'd'], ["ei", "zf", "ei", "am"], ["abcd", "acbd", "adbc", "badc", "dacb", "cadb", "cbda", "abad"]], ["abcd"], ["eizfeiam"]]
输出：
[null, "eizfeiam", 2]

解释：
Encrypter encrypter = new Encrypter([['a', 'b', 'c', 'd'], ["ei", "zf", "ei", "am"], ["abcd", "acbd", "adbc", "badc", "dacb", "cadb", "cbda", "abad"]);
encrypter.encrypt("abcd"); // 返回 "eizfeiam"。 
 // 'a' 映射为 "ei"，'b' 映射为 "zf"，'c' 映射为 "ei"，'d' 映射为 "am"。
encrypter.decrypt("eizfeiam"); // return 2. 
 // "ei" 可以映射为 'a' 或 'c'，"zf" 映射为 'b'，"am" 映射为 'd'。 
 // 因此，解密后可以得到的字符串是 "abad"，"cbad"，"abcd" 和 "cbcd"。 
 // 其中 2 个字符串，"abad" 和 "abcd"，在 dictionary 中出现，所以答案是 2 。
```

<strong>提示：</strong>

- `1 <= keys.length == values.length <= 26`

- `values[i].length == 2`

- `1 <= dictionary.length <= 100`

- `1 <= dictionary[i].length <= 100`

- 所有 `keys[i]` 和 `dictionary[i]` <strong>互不相同</strong>

- `1 <= word1.length <= 2000`

- `1 <= word2.length <= 200`

- 所有 `word1[i]` 都出现在 `keys` 中

- `word2.length` 是偶数

- `keys`、`values[i]`、`dictionary[i]`、`word1` 和 `word2` 只含小写英文字母

- 至多调用 `encrypt` 和 `decrypt` <strong>总计</strong> `200` 次

## 二、思考过程

先抓住题目的对象与目标：**加密解密字符串**。它被标记为「设计、字典树、数组、哈希表」，难度为「困难」。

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

class Encrypter:
    def __init__(self, keys: list[str], values: list[str], dictionary: list[str]):
        self.enc = {}
        for k, v in zip(keys, values):
            self.enc[k] = v
        self.cnt = {}
        for w in dictionary:
            parts = []
            ok = True
            for ch in w:
                e = self.enc.get(ch)
                if e is None:
                    ok = False
                    break
                parts.append(e)
            if ok:
                key = ''.join(parts)
                self.cnt[key] = self.cnt.get(key, 0) + 1

    def encrypt(self, word1: str) -> str:
        parts = []
        for ch in word1:
            e = self.enc.get(ch)
            if e is None:
                return ''
            parts.append(e)
        return ''.join(parts)

    def decrypt(self, word2: str) -> int:
        return self.cnt.get(word2, 0)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 5 行：`for k, v in zip(keys, values):` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 26 行 `return ''`；第 28 行 `return ''.join(parts)` |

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
    A["读题：加密解密字符串"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

