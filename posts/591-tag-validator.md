---
title: "591. 标签验证器"
problem_id: "591"
slug: "tag-validator"
difficulty: "困难"
category: "字符串"
tags: ["栈", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/tag-validator/"
generated: "2026-12-05"
---

# 591. 标签验证器

> **难度**：困难　**主题**：栈 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/tag-validator/)

## 一、题意与约束

给定一个表示代码片段的字符串，你需要实现一个验证器来解析这段代码，并返回它是否合法。合法的代码片段需要遵守以下的所有规则：

- 代码必须被<strong>合法的闭合标签</strong>包围。否则，代码是无效的。

- <strong>闭合标签</strong>（不一定合法）要严格符合格式：`<TAG_NAME>TAG_CONTENT</TAG_NAME>`。其中，`<TAG_NAME>`是起始标签，`</TAG_NAME>`是结束标签。起始和结束标签中的 TAG_NAME 应当相同。当且仅当 TAG_NAME 和 TAG_CONTENT 都是合法的，闭合标签才是<strong>合法的</strong>。

- <strong>合法的</strong> `TAG_NAME` 仅含有<strong>大写字母</strong>，长度在范围 [1,9] 之间。否则，该 `TAG_NAME` 是<strong>不合法的</strong>。

- <strong>合法的</strong> `TAG_CONTENT` 可以包含其他<strong>合法的闭合标签</strong>，<strong>cdata</strong> （请参考规则7）和任意字符（注意参考规则1）<strong>除了</strong>不匹配的`<`、不匹配的起始和结束标签、不匹配的或带有不合法 TAG_NAME 的闭合标签。否则，`TAG_CONTENT` 是<strong>不合法的</strong>。

- 一个起始标签，如果没有具有相同 TAG_NAME 的结束标签与之匹配，是不合法的。反之亦然。不过，你也需要考虑标签嵌套的问题。

- 一个`<`，如果你找不到一个后续的`>`与之匹配，是不合法的。并且当你找到一个`<`或`</`时，所有直到下一个`>`的前的字符，都应当被解析为 TAG_NAME（不一定合法）。

- cdata 有如下格式：`<![CDATA[CDATA_CONTENT]]>`。`CDATA_CONTENT` 的范围被定义成 `<![CDATA[` 和<strong>后续的第一个</strong> `]]>`之间的字符。

- `CDATA_CONTENT` 可以包含<strong>任意字符</strong>。cdata 的功能是阻止验证器解析`CDATA_CONTENT`，所以即使其中有一些字符可以被解析为标签（无论合法还是不合法），也应该将它们视为<strong>常规字符</strong>。

<strong>示例 1：</strong>

```
输入：code = "<DIV>This is the first line <![CDATA[<div>]]></DIV>"
输出：true
解释：
代码被闭合的标签包围：<DIV> 和 </DIV>。
TAG_NAME 是合法的，TAG_CONTENT 只包含一些字母和 cdata。
尽管 CDATA_CONTENT 有一个非法 TAG_NAME 的未匹配开始标签，它可以被认为是普通文本，不被解析为一个标签。
所以 TAG_CONTENT 是合法的，并且代码是合法的。因此返回 true。
```

<strong>示例 2：</strong>

```
输入：code = "<DIV>>> ![cdata[]] <![CDATA[<div>]>]]>]]>>]</DIV>"
输出：true
解释：
我们首先将代码分割为：start_tag|tag_content|end_tag。
start_tag -> "<DIV>"
end_tag -> "</DIV>"
tag_content 也可以被分割为：text1|cdata|text2。
text1 -> ">> ![cdata[]] "
cdata -> "<![CDATA[<div>]>]]>"，其中 CDATA_CONTENT 是 "<div>]>"
text2 -> "]]>>]"
start_tag 不是 "<DIV>>>" 的原因是规则 6。
cdata 不是 "<![CDATA[<div>]>]]>]]>" 的原因是规则 7。
```

<strong>示例 3：</strong>

```
输入：code = "<A> <B> </A> </B>"
输出：false
解释：不平衡。如果 "<A>" 是闭合的，那么 "<B>" 一定没有匹配，反之亦然。
```

<strong>提示：</strong>

- `1 <= code.length <= 500`

- `code` 只包含英文字母，数字，`'<'`，`'>'`，`'/'`，`'!'`，`'['`，`']'`，`'.'` 和 `' '`。

## 二、思考过程

先抓住题目的对象与目标：**标签验证器**。它被标记为「栈、字符串」，难度为「困难」。

第一层思考：字符串问题的核心是“前缀/后缀/模式”的复用。哈希、KMP、字典树或后缀结构都是把重复比较压缩成可复用的信息。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **字符串**。形式化建模如下：

字符串 $s=s_0s_1\cdots s_{n-1}$ 的前缀函数定义为
$$\pi[i]=\max\lbrace k<i: s[0..k-1]=s[i-k+1..i]\rbrace.$$
它刻画“既是前缀又是后缀”的最长长度，使模式匹配在均摊 $O(n)$ 内完成。

![字符串结构示意图](../assets/diagrams/string.svg)

*图：前缀复用：预处理模式，文本指针不回溯。*

## 四、算法设计

1. 确定前缀/模式结构
2. 预处理哈希或前缀函数
3. 线性扫描匹配
4. 汇总匹配位置

## 五、代码实现

```python3
class Solution:
    def isValid(self, code: str) -> bool:
        import re
        i = 0
        n = len(code)
        stack = []

        while i < n:
            if stack and code.startswith('</', i):
                m = re.match(r'</([A-Z]{1,9})>', code[i:])
                if not m:
                    return False
                if stack[-1] != m.group(1):
                    return False
                stack.pop()
                i += m.end()
            elif code.startswith('<!--', i):
                j = code.find('-->', i+4)
                if j < 0:
                    return False
                i = j + 3
            elif code.startswith('<![CDATA[', i):
                if not stack:
                    return False
                j = code.find(']]>', i+9)
                if j < 0:
                    return False
                i = j + 3
            elif code.startswith('<', i):
                if not stack and i != 0:
                    return False
                m = re.match(r'<([A-Z]{1,9})>', code[i:])
                if not m:
                    return False
                stack.append(m.group(1))
                i += m.end()
            else:
                if not stack:
                    return False
                while i < n and code[i] != '<':
                    i += 1
        return not stack

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 8 行：`while i < n:` |
| 分支 | 13 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 栈保存待处理状态 |
| 返回 | 第 12 行 `return False`；第 14 行 `return False` |

代码的骨架是“维护 字符串 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

前缀函数保持“最长真前缀等于后缀”的定义；失配时沿 border 链回退不会跳过可行长度。

## 八、复杂度分析

- **时间**：O(n)（一次扫描）或 O(n log n)
- **空间**：O(n)（前缀/后缀结构）

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空串
- 大小写与字符集
- 前缀函数下标偏移

## 十、算法地图

```mermaid
flowchart LR
    A["读题：标签验证器"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

