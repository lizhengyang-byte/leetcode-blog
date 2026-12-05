---
title: "460. LFU 缓存"
problem_id: "460"
slug: "lfu-cache"
difficulty: "困难"
category: "哈希表"
tags: ["设计", "哈希表", "链表", "双向链表"]
language: "Python 3"
source: "https://leetcode.cn/problems/lfu-cache/"
generated: "2026-12-05"
---

# 460. LFU 缓存

> **难度**：困难　**主题**：设计 · 哈希表 · 链表 · 双向链表　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/lfu-cache/)

## 一、题意与约束

请你为 [最不经常使用（LFU）](https://baike.baidu.com/item/%E7%BC%93%E5%AD%98%E7%AE%97%E6%B3%95)缓存算法设计并实现数据结构。

实现 `LFUCache` 类：

- `LFUCache(int capacity)` - 用数据结构的容量 `capacity` 初始化对象

- `int get(int key)` - 如果键 `key` 存在于缓存中，则获取键的值，否则返回 `-1` 。

- `void put(int key, int value)` - 如果键 `key` 已存在，则变更其值；如果键不存在，请插入键值对。当缓存达到其容量 `capacity` 时，则应该在插入新项之前，移除最不经常使用的项。在此问题中，当存在平局（即两个或更多个键具有相同使用频率）时，应该去除 <strong>最久未使用</strong> 的键。

为了确定最不常使用的键，可以为缓存中的每个键维护一个 <strong>使用计数器</strong> 。使用计数最小的键是最久未使用的键。

当一个键首次插入到缓存中时，它的使用计数器被设置为 `1` (由于 put 操作)。对缓存中的键执行 `get` 或 `put` 操作，使用计数器的值将会递增。

函数 `get` 和 `put` 必须以 `O(1)` 的平均时间复杂度运行。

<strong>示例：</strong>

```
输入：
["LFUCache", "put", "put", "get", "put", "get", "get", "put", "get", "get", "get"]
[[2], [1, 1], [2, 2], [1], [3, 3], [2], [3], [4, 4], [1], [3], [4]]
输出：
[null, null, null, 1, null, -1, 3, null, -1, 3, 4]

解释：
// cnt(x) = 键 x 的使用计数
// cache=[] 将显示最后一次使用的顺序（最左边的元素是最近的）
LFUCache lfu = new LFUCache(2);
lfu.put(1, 1); // cache=[1,_], cnt(1)=1
lfu.put(2, 2); // cache=[2,1], cnt(2)=1, cnt(1)=1
lfu.get(1); // 返回 1
 // cache=[1,2], cnt(2)=1, cnt(1)=2
lfu.put(3, 3); // 去除键 2 ，因为 cnt(2)=1 ，使用计数最小
 // cache=[3,1], cnt(3)=1, cnt(1)=2
lfu.get(2); // 返回 -1（未找到）
lfu.get(3); // 返回 3
 // cache=[3,1], cnt(3)=2, cnt(1)=2
lfu.put(4, 4); // 去除键 1 ，1 和 3 的 cnt 相同，但 1 最久未使用
 // cache=[4,3], cnt(4)=1, cnt(3)=2
lfu.get(1); // 返回 -1（未找到）
lfu.get(3); // 返回 3
 // cache=[3,4], cnt(4)=1, cnt(3)=3
lfu.get(4); // 返回 4
 // cache=[3,4], cnt(4)=2, cnt(3)=3
```

<strong>提示：</strong>

- `1 <= capacity <= 10⁴`

- `0 <= key <= 10⁵`

- `0 <= value <= 10⁹`

- 最多调用 `2 * 10⁵` 次 `get` 和 `put` 方法

## 二、思考过程

先抓住题目的对象与目标：**LFU 缓存**。它被标记为「设计、哈希表、链表、双向链表」，难度为「困难」。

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
from collections import OrderedDict

class LFUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.vals = {}
        self.freqs = {}
        self.buckets = {}
        self.minf = 0

    def get(self, key: int) -> int:
        if key not in self.vals:
            return -1
        self._touch(key)
        return self.vals[key]

    def _touch(self, key):
        f = self.freqs[key]
        self.buckets[f].pop(key)
        if not self.buckets[f]:
            del self.buckets[f]
            if self.minf == f:
                self.minf += 1
        f += 1
        self.freqs[key] = f
        self.buckets.setdefault(f, OrderedDict())[key] = None

    def put(self, key: int, value: int) -> None:
        if self.cap == 0:
            return
        if key in self.vals:
            self.vals[key] = value
            self._touch(key)
            return
        if len(self.vals) >= self.cap:
            f = self.minf
            old, _ = self.buckets[f].popitem(last=False)
            if not self.buckets[f]:
                del self.buckets[f]
            del self.vals[old]
            del self.freqs[old]
        self.vals[key] = value
        self.freqs[key] = 1
        self.buckets.setdefault(1, OrderedDict())[key] = None
        self.minf = 1

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引 |
| 返回 | 第 14 行 `return -1`；第 16 行 `return self.vals[key]` |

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
    A["读题：LFU 缓存"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

