---
title: "LCP 60. 力扣泡泡龙"
problem_id: "LCP 60"
slug: "WInSav"
difficulty: "困难"
category: "动态规划"
tags: ["树", "动态规划", "二叉树"]
language: "Python 3"
source: "https://leetcode.cn/problems/WInSav/"
generated: "2026-12-05"
---

# LCP 60. 力扣泡泡龙

> **难度**：困难　**主题**：树 · 动态规划 · 二叉树　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/WInSav/)

## 一、题意与约束

欢迎各位勇者来到力扣城，本次试炼主题为「力扣泡泡龙」。

游戏初始状态的泡泡形如二叉树 `root`，每个节点值对应了该泡泡的分值。勇者最多可以击破一个节点泡泡，要求满足：
- 被击破的节点泡泡 **至多** 只有一个子节点泡泡
- 当被击破的节点泡泡有子节点泡泡时，则子节点泡泡将取代被击破泡泡的位置
 > 注：即整棵子树泡泡上移

请问在击破一个节点泡泡操作或无击破操作后，二叉泡泡树的最大「层和」是多少。

**注意：**
- 「层和」为同一高度的所有节点的分值之和

**示例 1：**
> 输入：`root = [6,0,3,null,8]`
>
> 输出：`11`
>
> 解释：勇者的最佳方案如图所示
>![image.png](https://pic.leetcode.cn/1648180809-XSWPLu-image.png){:height="100px"}

**示例 2：**
> 输入：`root = [5,6,2,4,null,null,1,3,5]`
>
> 输出：`9`
>
> 解释：勇者击破 6 节点，此时「层和」最大为 3+5+1 = 9
>![image.png](https://pic.leetcode.cn/1648180769-TLpYop-image.png){:height="200px"}

**示例 3：**
> 输入：`root = [-5,1,7]`
>
> 输出：`8`
>
> 解释：勇者不击破节点，「层和」最大为 1+7 = 8

**提示**：
- `2 <= 树中节点个数 <= 10^5`
- `-10000 <= 树中节点的值 <= 10000`

## 二、思考过程

先抓住题目的对象与目标：**力扣泡泡龙**。它被标记为「树、动态规划、二叉树」，难度为「困难」。

第一层思考：把“求一个最优值/方案数”转成“求一组状态的值”。先确定最后一步从哪里来，再倒推状态转移；用表格保存重叠子问题的答案，避免重复搜索。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **动态规划**。形式化建模如下：

设状态集合为 $S$，$dp[s]$ 表示到达状态 $s$ 的最优值或方案数。转移写作
$$dp[s]=\operatorname*{opt}_{t\in \operatorname{pre}(s)}\lbrace dp[t]\oplus w(t,s)\rbrace,$$
其中 $\operatorname{pre}(s)$ 是前驱集合，$\oplus$ 依题意取加、取最小或计数相加。初始状态满足 $dp[s_0]=base$，最终答案是目标状态的值。

![动态规划结构示意图](../assets/diagrams/dp.svg)

*图：状态依赖图：先算前驱，再算当前状态。*

## 四、算法设计

1. 定义状态与答案的对应关系
2. 写出转移方程和初值
3. 按依赖顺序递推
4. 从目标状态取答案

## 五、代码实现

```python3
from typing import Optional
class Solution:
    def getMaxLayerSum(self, root: Optional['TreeNode']) -> int:
        def dfs(node):
            if node.left is None and node.right is None:
                return [node.val], [node.val], 0, True
            elif node.left is None or node.right is None:
                child = node.left or node.right
                nohit, hit, move_up_range, last_null = dfs(child)
                nohit.append(node.val)
                hit.append(node.val)
                for i in range(-1, -1 - move_up_range, -1):
                    hit[i] = max(hit[i], nohit[i - 1])
                if len(hit) - 1 - move_up_range > 0:
                    hit[len(hit) - 1 - move_up_range] = max(hit[len(hit) - 1 - move_up_range], nohit[len(hit) - 2 - move_up_range])
                return nohit, hit, 0, True
            else:
                left_result = dfs(node.left)
                right_result = dfs(node.right)
                if len(left_result[0]) < len(right_result[0]):
                    left_result, right_result = right_result, left_result
                nohit_left, hit_left, move_up_range_left, last_null_left = left_result
                nohit_right, hit_right, _, last_null_right = right_result
                for i in range(len(hit_right)):
                    hr = hit_right[i]
                    if i == 0 and last_null_right:
                        hr = max(hr, 0)
                    j = len(hit_left) - len(hit_right) + i
                    hl = hit_left[j]
                    if j == 0 and last_null_left:
                        hl = max(hl, 0)
                    hit_left[j] = max(hl + nohit_right[i], nohit_left[j] + hr)
                for i in range(len(nohit_right)):
                    j = len(hit_left) - len(hit_right) + i
                    nohit_left[j] += nohit_right[i]
                last_null = (len(hit_left) > len(hit_right)) and last_null_left
                nohit_left.append(node.val)
                hit_left.append(node.val)
                move_up_range = max(move_up_range_left, len(nohit_right)) + 1
                return nohit_left, hit_left, move_up_range, last_null
        _, hit, _, _ = dfs(root)
        return max(hit)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 12 行：`for i in range(-1, -1 - move_up_range, -1):` |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 搜索函数展开状态空间 |
| 返回 | 第 6 行 `return [node.val], [node.val], 0, True`；第 16 行 `return nohit, hit, 0, True` |

代码的骨架是“维护 动态规划 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

归纳假设：所有前驱状态的最优值已正确。转移枚举了到达当前状态的最后一步，故不漏解；取最优或计数相加保持最优性/计数完备性。

## 八、复杂度分析

- **时间**：O(状态数 × 单状态转移数)，常见为 O(n)、O(n²) 或 O(n·W)
- **空间**：O(状态数)，可用滚动数组压缩

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 初始化是否覆盖空状态/长度为 1 的状态
- 转移顺序是否保证前驱先算
- 答案取最大值还是计数相加

## 十、算法地图

```mermaid
flowchart LR
    A["读题：力扣泡泡龙"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。


## 十二、深读：从会写到写对

这道题适合作为 **动态规划** 的迁移训练。深读要追问“状态为什么这样定义”。把状态看作对历史信息的压缩：只要两个历史前缀在状态上等价，后续决策就完全一致。于是状态数决定时间下界，转移数决定每格代价；滚动数组不是技巧，而是证明某一维只被相邻层依赖。

把当前解法拆成三层：

1. **表示层**：输入被压缩成什么状态？状态必须足够小，且能区分不同答案。
2. **转移层**：每一步只改变常数个状态；若一次改变太多，说明状态定义还不够抽象。
3. **证明层**：用「初始成立 → 转移保持 → 终止给出答案」三段式检查，而不是只靠样例。

进一步追问：如果数据规模扩大十倍，当前最昂贵的操作是什么？能否用预处理、单调性、空间换时间或在线维护把它压掉？把答案写进代码注释，下一篇同类题就能直接复用这套骨架。
