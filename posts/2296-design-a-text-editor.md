---
title: "2296. 设计一个文本编辑器"
problem_id: "2296"
slug: "design-a-text-editor"
difficulty: "困难"
category: "字符串"
tags: ["栈", "设计", "链表", "字符串", "双向链表", "模拟"]
language: "Python 3"
source: "https://leetcode.cn/problems/design-a-text-editor/"
generated: "2026-12-05"
---

# 2296. 设计一个文本编辑器

> **难度**：困难　**主题**：栈 · 设计 · 链表 · 字符串 · 双向链表 · 模拟　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/design-a-text-editor/)

## 一、题意与约束

请你设计一个带光标的文本编辑器，它可以实现以下功能：

- <strong>添加：</strong>在光标所在处添加文本。

- <strong>删除：</strong>在光标所在处删除文本（模拟键盘的删除键）。

- <strong>移动：</strong>将光标往左或者往右移动。

当删除文本时，只有光标左边的字符会被删除。光标会留在文本内，也就是说任意时候 `0 <= cursor.position <= currentText.length` 都成立。

请你实现 `TextEditor` 类：

- `TextEditor()` 用空文本初始化对象。

- `void addText(string text)` 将 `text` 添加到光标所在位置。添加完后光标在 `text` 的右边。

- `int deleteText(int k)` 删除光标左边 `k` 个字符。返回实际删除的字符数目。

- `string cursorLeft(int k)` 将光标向左移动 `k` 次。返回移动后光标左边 `min(10, len)` 个字符，其中 `len` 是光标左边的字符数目。

- `string cursorRight(int k)` 将光标向右移动 `k` 次。返回移动后光标左边 `min(10, len)` 个字符，其中 `len` 是光标左边的字符数目。

<strong>示例 1：</strong>

```
输入：
["TextEditor", "addText", "deleteText", "addText", "cursorRight", "cursorLeft", "deleteText", "cursorLeft", "cursorRight"]
[[], ["leetcode"], [4], ["practice"], [3], [8], [10], [2], [6]]
输出：
[null, null, 4, null, "etpractice", "leet", 4, "", "practi"]

解释：
TextEditor textEditor = new TextEditor(); // 当前 text 为 "|" 。（'|' 字符表示光标）
textEditor.addText("leetcode"); // 当前文本为 "leetcode|" 。
textEditor.deleteText(4); // 返回 4
 // 当前文本为 "leet|" 。
 // 删除了 4 个字符。
textEditor.addText("practice"); // 当前文本为 "leetpractice|" 。
textEditor.cursorRight(3); // 返回 "etpractice"
 // 当前文本为 "leetpractice|". 
 // 光标无法移动到文本以外，所以无法移动。
 // "etpractice" 是光标左边的 10 个字符。
textEditor.cursorLeft(8); // 返回 "leet"
 // 当前文本为 "leet|practice" 。
 // "leet" 是光标左边的 min(10, 4) = 4 个字符。
textEditor.deleteText(10); // 返回 4
 // 当前文本为 "|practice" 。
 // 只有 4 个字符被删除了。
textEditor.cursorLeft(2); // 返回 ""
 // 当前文本为 "|practice" 。
 // 光标无法移动到文本以外，所以无法移动。
 // "" 是光标左边的 min(10, 0) = 0 个字符。
textEditor.cursorRight(6); // 返回 "practi"
 // 当前文本为 "practi|ce" 。
 // "practi" 是光标左边的 min(10, 6) = 6 个字符。
```

<strong>提示：</strong>

- `1 <= text.length, k <= 40`

- `text` 只含有小写英文字母。

- 调用 `addText` ，`deleteText` ，`cursorLeft` 和 `cursorRight` 的 <strong>总</strong> 次数不超过 `2 * 10⁴` 次。

<strong>进阶：</strong>你能设计并实现一个每次调用时间复杂度为 `O(k)` 的解决方案吗？

## 二、思考过程

先抓住题目的对象与目标：**设计一个文本编辑器**。它被标记为「栈、设计、链表、字符串」，难度为「困难」。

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

from collections import deque

class TextEditor:

    def __init__(self):
        self.left = deque()
        self.right = deque()

    def addText(self, text: str) -> None:
        self.left.extend(text)

    def deleteText(self, k: int) -> int:
        cnt = 0
        left = self.left
        while cnt < k and left:
            left.pop()
            cnt += 1
        return cnt

    def cursorLeft(self, k: int) -> str:
        left = self.left
        right = self.right
        cnt = 0
        while cnt < k and left:
            right.appendleft(left.pop())
            cnt += 1
        return self._tail()

    def cursorRight(self, k: int) -> str:
        left = self.left
        right = self.right
        cnt = 0
        while cnt < k and right:
            left.append(right.popleft())
            cnt += 1
        return self._tail()

    def _tail(self) -> str:
        left = self.left
        n = len(left)
        if n == 0:
            return ''
        k = 10 if n >= 10 else n
        return ''.join(left[-i] for i in range(k, 0, -1))

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 16 行：`while cnt < k and left:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 队列控制搜索顺序 |
| 返回 | 第 19 行 `return cnt`；第 28 行 `return self._tail()` |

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
    A["读题：设计一个文本编辑器"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

