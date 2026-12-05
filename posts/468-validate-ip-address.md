---
title: "468. 验证IP地址"
problem_id: "468"
slug: "validate-ip-address"
difficulty: "中等"
category: "字符串"
tags: ["字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/validate-ip-address/"
generated: "2026-12-05"
---

# 468. 验证IP地址

> **难度**：中等　**主题**：字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/validate-ip-address/)

## 一、题意与约束

给定一个字符串 `queryIP`。如果是有效的 IPv4 地址，返回 `"IPv4"` ；如果是有效的 IPv6 地址，返回 `"IPv6"` ；如果不是上述类型的 IP 地址，返回 `"Neither"` 。

<strong>有效的IPv4地址</strong> 是 `“x1.x2.x3.x4”` 形式的IP地址。 其中 `0 <= x<sub>i</sub><= 255` 且 `x<sub>i</sub>` <strong>不能包含</strong> 前导零。例如: `“192.168.1.1”` 、 `“192.168.1.0”` 为有效IPv4地址， `“192.168.01.1”` 为无效IPv4地址; `“192.168.1.00”` 、 `“192.168@1.1”` 为无效IPv4地址。

<strong>一个有效的IPv6地址</strong>是一个格式为`“x1:x2:x3:x4:x5:x6:x7:x8”` 的IP地址，其中:

- `1 <= x<sub>i</sub>.length <= 4`

- `x<sub>i</sub>` 是一个 <strong>十六进制字符串</strong> ，可以包含数字、小写英文字母( `'a'` 到 `'f'` )和大写英文字母( `'A'` 到 `'F'` )。

- 在 `x<sub>i</sub>` 中允许前导零。

例如 `"2001:0db8:85a3:0000:0000:8a2e:0370:7334"` 和 `"2001:db8:85a3:0:0:8A2E:0370:7334"` 是有效的 IPv6 地址，而 `"2001:0db8:85a3::8A2E:037j:7334"` 和 `"02001:0db8:85a3:0000:0000:8a2e:0370:7334"` 是无效的 IPv6 地址。

<strong>示例 1：</strong>

```
输入：queryIP = "172.16.254.1"
输出："IPv4"
解释：有效的 IPv4 地址，返回 "IPv4"
```

<strong>示例 2：</strong>

```
输入：queryIP = "2001:0db8:85a3:0:0:8A2E:0370:7334"
输出："IPv6"
解释：有效的 IPv6 地址，返回 "IPv6"
```

<strong>示例 3：</strong>

```
输入：queryIP = "256.256.256.256"
输出："Neither"
解释：既不是 IPv4 地址，又不是 IPv6 地址
```

<strong>提示：</strong>

- `queryIP` 仅由英文字母，数字，字符 `'.'` 和 `':'` 组成。

## 二、思考过程

先抓住题目的对象与目标：**验证IP地址**。它被标记为「字符串」，难度为「中等」。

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
    def validIPAddress(self, queryIP: str) -> str:
        def valid4(ip):
            parts = ip.split('.')
            if len(parts) != 4:
                return False
            for p in parts:
                if not p or not p.isdigit():
                    return False
                if len(p) > 1 and p[0] == '0':
                    return False
                if int(p) > 255:
                    return False
                if any(c not in '0123456789' for c in p):
                    return False
            return True
        def valid6(ip):
            parts = ip.split(':')
            if len(parts) != 8:
                return False
            hexd = set('0123456789abcdefABCDEF')
            for p in parts:
                if not 1 <= len(p) <= 4:
                    return False
                if any(c not in hexd for c in p):
                    return False
            return True
        if valid4(queryIP):
            return 'IPv4'
        if valid6(queryIP):
            return 'IPv6'
        return 'Neither'

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 7 行：`for p in parts:` |
| 分支 | 10 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 6 行 `return False`；第 9 行 `return False` |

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
    A["读题：验证IP地址"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

