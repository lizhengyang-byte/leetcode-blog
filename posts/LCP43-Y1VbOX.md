---
title: "LCP 43. 十字路口的交通"
problem_id: "LCP 43"
slug: "Y1VbOX"
difficulty: "困难"
category: "动态规划"
tags: ["数组", "字符串", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/Y1VbOX/"
generated: "2026-12-05"
---

# LCP 43. 十字路口的交通

> **难度**：困难　**主题**：数组 · 字符串 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/Y1VbOX/)

## 一、题意与约束

前往「力扣挑战赛」场馆的道路上，有一个拥堵的十字路口，该十字路口由两条双向两车道的路交叉构成。由于信号灯故障，交警需要手动指挥拥堵车辆。假定路口没有新的来车且一辆车从一个车道驶入另一个车道所需的时间恰好为一秒钟，长度为 4 的一维字符串数组 `directions` 中按照 **东、南、西、北** 顺序记录了四个方向从最靠近路口到最远离路口的车辆计划开往的方向。其中：
- `"E"` 表示向东行驶；
- `"S"` 表示向南行驶；
- `"W"` 表示向西行驶；
- `"N"` 表示向北行驶。

交警每秒钟只能指挥各个车道距离路口最近的一辆车，且每次指挥需要满足如下规则：
- 同一秒钟内，一个方向的车道只允许驶出一辆车；
- 同一秒钟内，一个方向的车道只允许驶入一辆车；
- 同一秒钟内，车辆的行驶路线不可相交。

请返回最少需要几秒钟，该十字路口等候的车辆才能全部走完。

各个车道驶出的车辆可能的行驶路线如图所示：

![图片.png](https://pic.leetcode.cn/1630393755-gyPeMM-%E5%9B%BE%E7%89%87.png){:height="350px"}

**注意：**
- 测试数据保证不会出现掉头行驶指令，即某一方向的行驶车辆计划开往的方向不会是当前车辆所在的车道的方向;
- 表示堵塞车辆行驶方向的字符串仅用大写字母 `"E"`，`"N"`，`"W"`，`"S"` 表示。

**示例 1：**
>输入：`directions = ["W","N","ES","W"]`
>
>输出：`2`
>
>解释：
>第 1 秒：东西方向排在最前的车先行，剩余车辆状态 `["","N","S","W"]`；
>第 2 秒：南、西、北方向的车行驶，路口无等待车辆；
>因此最少需要 2 秒，返回 2。

**示例 2：**
>输入：`directions = ["NS","WE","SE","EW"]`
>
>输出：`3`
>
>解释：
>第 1 秒：四个方向排在最前的车均可驶出；
>第 2 秒：东南方向的车驶出，剩余车辆状态 `["","","E","W"]`；
>第 3 秒：西北方向的车驶出。

**提示：**
- `directions.length = 4`
- `0 <= directions[i].length <= 20`

## 二、思考过程

先抓住题目的对象与目标：**十字路口的交通**。它被标记为「数组、字符串、动态规划」，难度为「困难」。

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
class Solution:
    def trafficCommand(self, directions: list[str]) -> int:
        def ix(c):return 'ESWN'.index(c)
        ds=directions;n0,n1,n2,n3=(len(x) for x in ds)
        d0=[-1]*(n0+1);d1=[-1]*(n1+1);d2=[-1]*(n2+1);d3=[-1]*(n3+1)
        for i in range(1,n0+1):d0[i]=ix(ds[0][i-1])%4
        for i in range(1,n1+1):d1[i]=(ix(ds[1][i-1])+3)%4
        for i in range(1,n2+1):d2[i]=(ix(ds[2][i-1])+2)%4
        for i in range(1,n3+1):d3[i]=(ix(ds[3][i-1])+1)%4
        def c1(x,y):return ((x==1 or x==2) and (y==1 or y==2)) or (x==3 and y==2)
        def c2(x,y):return (x==1 and (y==2 or y==3)) or ((x==2 or x==3) and y==1)
        def check(a,b,c,d):return c1(a,b) or c1(b,c) or c1(c,d) or c1(d,a) or c2(a,c) or c2(b,d)
        pbits=[None]*16;valid=[None]*625
        for mask in range(1,16):pbits[mask]=[mask&1,(mask>>1)&1,(mask>>2)&1,(mask>>3)&1]
        for a in range(-1,4):
            for b in range(-1,4):
                for c in range(-1,4):
                    for d in range(-1,4):
                        code=((((a+1)*5+b+1)*5+c+1)*5+d+1)
                        lst=[]
                        for m in range(1,16):
                            p=pbits[m]
                            if not check(a if p[0] else -1,b if p[1] else -1,c if p[2] else -1,d if p[3] else -1):lst.append(m)
                        valid[code]=lst
        S1=(n1+1)*(n2+1)*(n3+1);S2=(n2+1)*(n3+1);S3=n3+1
        INF=10**9
        dp=[INF]*((n0+1)*S1);dp[0]=0
        for i in range(n0+1):
            ai=d0[i];basei=i*S1
            for j in range(n1+1):
                bj=d1[j];basej=basei+j*S2
                for k in range(n2+1):
                    ck=d2[k];basek=basej+k*S3
                    for l in range(n3+1):
                        dl=d3[l];pos=basek+l;best=dp[pos]
                        code=((((ai+1)*5+bj+1)*5+ck+1)*5+dl+1)
                        for mask in valid[code]:
                            p=pbits[mask]
                            if p[0]>i or p[1]>j or p[2]>k or p[3]>l:continue
                            v=dp[(i-p[0])*S1+(j-p[1])*S2+(k-p[2])*S3+(l-p[3])]+1
                            if v<best:best=v
                        dp[pos]=best
        return dp[n0*S1+n1*S2+n2*S3+n3]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 16 处循环；首个循环在第 4 行：`ds=directions;n0,n1,n2,n3=(len(x) for x in ds)` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 3 行 `def ix(c):return 'ESWN'.index(c)`；第 10 行 `def c1(x,y):return ((x==1 or x==2) and (y==1 or y==2)) or (x==3 ` |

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
    A["读题：十字路口的交通"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

