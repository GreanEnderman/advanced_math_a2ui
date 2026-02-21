# 高等数学 (下册)

# 第8章 多元函数微分学及其应用

上册讨论的函数都只有一个自变量, 这种函数称为一元函数. 在实际问题中, 还会遇到一个变量依赖于多个变量的情况, 这就产生了多元函数的概念. 本章讨论多元函数的微分学及其应用, 在讨论中以二元函数为主, 这是因为从一元函数到二元函数会产生新的问题, 可以类推到二元以上的多元函数. 在学习中应重点掌握一元函数与二元函数在许多知识点上的相同点和不同点.

# 8.1 多元函数的基本概念

# 8.1.1 点集知识简介

讨论一元函数时, 经常用到邻域和区间的概念. 由于讨论多元函数的需要, 需将邻域和区间的概念加以推广.

# 1.邻域

定义8.1.1 设  $P(a, b)$  是  $xOy$  平面上的一个点， $\delta$  是某一正数。与点  $P(a, b)$  距离小于  $\delta$  的点  $Q(x, y)$  的全体，称为点  $P$  的  $\delta$  邻域，记为  $U(P, \delta)$ ，即

$$
U (P, \delta) = \left\{\left(x, y\right) | \sqrt {\left(x - a\right) ^ {2} + \left(y - b\right) ^ {2}} <   \delta \right\}.
$$

在邻域  $U(P, \delta)$  中除去点  $P$  得到的平面点集，称为点  $P$  的  $\delta$  去心邻域，记为  $U^{\circ}(P, \delta)$ ，即

$$
U ^ {\circ} (P, \delta) = \left\{(x, y) | 0 <   \sqrt {(x - a) ^ {2} + (y - b) ^ {2}} <   \delta \right\}.
$$

当不需要强调邻域半径  $\delta$  时，点  $P$  的邻域和去心邻域可分别记为  $U(P)$  和  $U^{\circ}(P)$

2. 内点、外点、边界点和聚点

定义8.1.2 设  $E$  是  $xOy$  平面上的点集, 点  $P_0$  是  $xOy$  平面上的点

(1) 若存在  $\delta > 0$ , 使得  $U(P_0, \delta) \subset E$ , 则称点  $P_0$  为点集  $E$  的内点.

(2) 若存在  $\eta > 0$ , 使得  $U(P_0, \eta) \cap E = \emptyset$ , 则称点  $P_0$  为  $E$  的外点.

(3) 若对任意  $\varepsilon > 0$ , 在  $U(P_0, \varepsilon)$  内既有  $E$  的点又有不属于  $E$  的点, 则称点  $P_0$  为  $E$  的边界点.

边界点可能属于  $E$ , 也可能不属于  $E$ .  $E$  的边界点的全体称为  $E$  的边界, 记为  $\partial E$ .

(4) 若对于任意  $\varepsilon > 0$ , 总有  $U^{\circ}(P_0, \varepsilon) \cap E \neq \emptyset$ ; 则称点  $P_0$  为  $E$  的聚点.

显然, 点集  $E$  的内点一定是  $E$  的聚点, 外点一定不是聚点, 边界点可能是聚点,也可能不是聚点.

例8.1.1  $E = \{(x,y)|x^2 +y^2 = 0$  或  $1 <   x^{2} + y^{2}\leqslant 4\}$

如图8.1,  $P_0(1,1)$  是  $\pmb{E}$  的内点，  $P_{1}(2,2)$  是  $\pmb{E}$  的外点，  $P_{2}(1,0), P_{3}(2,0)$  及  $P_{4}(0,0)$  都是  $\pmb{E}$  的边界点，其中  $P_{3}, P_{4}$  是  $\pmb{E}$  中的点，  $P_{2}$  不是  $\pmb{E}$  中的点；  $P_{2}, P_{3}$  是  $\pmb{E}$  的聚点，  $P_{4}$  不是  $\pmb{E}$  的聚点.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/a2191a3cd6f4116d0c9193b681df8dbe36e592180b81c290606b22bb03c6c0b6.jpg)



图8.1


# 3. 开集与区域

定义8.1.3  $E$  是  $xOy$  平面上的点集, 若  $E$  中每一点都是  $E$  的内点, 则称  $E$  为开集.

定义8.1.4  $E$  是  $xOy$  平面上的点集, 若对  $E$  中任意两点, 都可以用若干条含于  $E$  内的直线段组成的折线相连接, 则称  $E$  是连通的.

定义8.1.5 若  $xOy$  平面上的点集  $E$  是连通的开集, 则称  $E$  为开区域, 简称区域. 开区域连同它的边界一起称为闭区域.

例如，  $E_{1} = \{(x,y)|1 < x^{2} + y^{2} < 4\}$  和  $E_{2} = \{(x,y)|x + y - 1 > 0\}$  是区域， $E_{3} = \{(x,y)|x^{2} + y^{2} < 1$  或  $x^{2} + y^{2} > 4\}$  是开集但不是区域，  $E_{4} = \{(x,y)|1\leqslant$

$x^{2} + y^{2}\leqslant 4\}$  是闭区域

定义8.1.6  $E$  是  $xOy$  平面上的点集, 若存在  $k > 0$ , 使得  $E \subseteq U(O,k)$ , 其中  $O$  为原点, 则称点集  $E$  为有界集, 否则称为无界集.

上面给出的  $E_{1}, E_{4}$  为有界集,  $E_{2}, E_{3}$  为无界集

# 4.  $n$  维空间

我们知道  $\mathbb{R},\mathbb{R}^2$  和  $\mathbb{R}^3$  分别表示实数、二元有序实数组  $(x,y)$  和三元有序实数组  $(x,y,z)$  的全体. 它们分别对应于直线、平面和空间. 一般对确定的自然数  $n$ , 我们称  $n$  元有序实数组  $(x_1,x_2,\dots ,x_n)$  的全体为  $n$  维空间, 记作  $\mathbb{R}^n$ . 称  $n$  元有序实数组  $(x_{1},x_{2},\dots ,x_{n})$  为  $\mathbb{R}^n$  中的一个点, 数  $x_{i}$  为该点的第  $i$  个分量.

$\mathbb{R}^n$  中两点  $P(x_{1},x_{2},\dots ,x_{n})$  与  $Q(y_{1},y_{2},\dots ,y_{n})$  之间的距离定义为

$$
\| P Q \| = \sqrt {\left(y _ {1} - x _ {1}\right) ^ {2} + \left(y _ {2} - x _ {2}\right) ^ {2} + \cdots + \left(y _ {n} - x _ {n}\right) ^ {2}},
$$

当  $n = 1,2,3$  时上式就是直线、平面、空间两点间的距离

前面针对平面点集引入的概念可推广到  $n$  维空间中, 如对  $P \in \mathbb{R}^n$  和  $\delta > 0$ ,  $n$  维空间中的点集

$$
U (P, \delta) = \left\{Q \mid \| P Q \| <   \delta , Q \in \mathbb {R} ^ {n} \right\}
$$

就定义为点  $P$  的  $\delta$  邻域. 以邻域为基础, 可定义点集的内点、外点、边界点和聚点, 并进一步建立区域等概念.

# 8.1.2 多元函数的概念

# 1. 二元函数的概念

定义8.1.7 设有三个变量  $x, y, z$ , 其中  $x, y$  在平面点集  $D$  中取值. 对每一个有序实数对  $(x, y) \in D$ , 按着某个确定的对应法则  $f$ , 变量  $z$  总有唯一确定的值与之对应, 则称对应法则  $f$  是定义在点集  $D$  上的函数, 记作  $z = f(x, y)$ , 其中  $x, y$  为函数  $f$  的自变量,  $z$  为函数  $f$  的因变量,  $D$  为函数  $f$  的定义域. 与点  $(x_0, y_0) \in D$  对应的值  $z_0 = f(x_0, y_0)$  称为函数  $f$  在点  $(x_0, y_0)$  处的函数值. 函数值的全体

$$
W = \left\{z \mid z = f (x, y), \quad (x, y) \in D \right\}
$$

称为函数  $f$  的值域

与一元函数一样, 要求对定义域中每一个有序实数对  $(x, y)$ , 只有唯一确定的值  $z$  与之对应, 这样定义的函数称为单值函数. 如果不只一个  $z$  值与之对应, 则为多值函数. 本书不作特别说明时, 讨论的函数均为单值函数.

我们常常会遇到二元函数的例子, 如圆柱体的体积  $V$  是它的底面半径  $r$  和高  $h$  的函数:  $V = \pi r^2 h$ , 定义域  $D = \{(r,h) | r > 0, h > 0\}$ .

又如电阻  $R_{1}, R_{2}$  并联后的总电阻  $R$  是  $R_{1}$  和  $R_{2}$  的函数:  $R = \frac{R_{1}R_{2}}{R_{1} + R_{2}}$ , 定义域  $D = \{(R_{1}, R_{2}) | R_{1} > 0, R_{2} > 0\}$ .

与一元函数一样, 二元函数的两个基本要素也是定义域与对应法则.

实际问题中定义域由问题的实际意义所确定，如上面刚刚提到的两个例子。对于一般用解析式表示的二元函数，约定使解析表达式有意义的所有  $(x, y)$  组成的集合为函数的自然定义域。例如，函数  $z = \ln (x + y)$  的定义域为  $D = \{(x, y) | x + y > 0\}$ ，这是一个无界区域。又如函数  $z = \arcsin (x^2 + y^2)$  的定义域是  $D = \{(x, y) | x^2 + y^2 \leqslant 1\}$ ，这是一个有界的闭区域。

# 2. 二元函数的图形

设  $f$  是定义域为  $D$  的二元函数, 空间点集

$$
S = \{(x, y, z) | z = f (x, y), (x, y) \in D \}
$$

为  $f$  的图形. 二元函数的图形是具有方程  $z = f(x, y)$  的曲面 (图8.2). 这个曲面在坐标平面  $xOy$  上的投影就是函数的定义域  $D$ .

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/ac75d2744f015a0319795f387f40b597109bd96fe48e0721485b0e18bd3cd4ff.jpg)



图8.2


二元函数的例子:  $z = \sqrt{1 - x^2 - y^2} (x^2 +y^2\leqslant 1)$  是以原点为球心, 半径为1的球的上半球面;  $z = \sqrt{x^{2} + y^{2}}$  是以原点为顶点, 开口向上的圆锥面.

# 3. 多元函数的概念

将定义8.1.7中三个变量改成  $n + 1$  个变量  $u, x_1, x_2, \dots, x_n$ , 平面点集  $D$  改成  $n$  维空间点集  $D$ , 可类似定义  $n$  元函数  $u = f(x_1, x_2, \dots, x_n)$ , 也可简记为  $u = f(P), P(x_1, x_2, \dots, x_n) \in D$ .

与前面类似, 当函数用解析式表示时, 定义域为使解析式有意义的所有自变量取值的集合. 当  $n \geqslant 3$  时, 无法画出函数的图形.

# 8.1.3 多元函数的极限

考虑二元函数  $z = f(x,y)$  ，当  $(x,y)$  无限接近于  $(x_0,y_0)$  时，如果函数值  $z$  无限接近于  $A$  ，则称当  $(x,y)$  趋向于  $(x_0,y_0)$  时，函数值  $f(x,y)$  以  $A$  为极限.

定义8.1.8 设函数  $z = f(x,y)$  在点集  $D$  上有定义,  $P_{0}(x_{0},y_{0})$  是  $D$  的聚点,  $A$  为常数. 若对任意的  $\varepsilon >0$ , 总存在  $\delta >0$ , 使得当

$$
0 <   \sqrt {(x - x _ {0}) ^ {2} + (y - y _ {0}) ^ {2}} <   \delta \quad \text {且} \quad P (x, y) \in D
$$

时, 有

$$
\left| f (x, y) - A \right| <   \varepsilon ,
$$

则称常数  $A$  为函数  $f(x,y)$  在  $D$  上当  $P(x,y)\to P_0(x_0,\dot{y}_0)$  时的极限,记作

$$
\lim_{\substack{P(x,y)\to P_{0}(x_{0},y_{0})\\ P\in D}}\quad f(x,y) = A.
$$

在对  $P(x,y)\in D$  不会产生误解时，也可简单地记作

$$
\lim  _ {\stackrel {x \to x _ {0}} {y \to y _ {0}}} f (x, y) = A \text {或} \lim  _ {\stackrel {} {(x, y) \to (x _ {0}, y _ {0})}} f (x, y) = A \text {或} f (x, y) \to A (\rho \to 0),
$$

其中  $\rho = \sqrt{(x - x_0)^2 + (y - y_0)^2}$

为了区别于一元函数的极限, 我们把上述二元函数的极限称为二重极限.

例8.1.2 证明  $\lim_{\substack{x\to 0\\ y\to 0}}\frac{3x^2y}{x^2 + y^2} = 0.$

证 因为  $\left|\frac{3x^2y}{x^2 + y^2} - 0\right| \leqslant 3|y| \leqslant 3\sqrt{x^2 + y^2}$ , 所以, 对任意的  $\varepsilon > 0$ , 可取  $\delta = \frac{\varepsilon}{3}$ , 当  $0 < \sqrt{(x - 0)^2 + (y - 0)^2} = \sqrt{x^2 + y^2} < \delta$  时, 总有  $\left|\frac{3x^2y}{x^2 + y^2} - 0\right| < \varepsilon$  成立, 因此  $\lim_{\substack{x \to 0 \\ y \to 0}} \frac{3x^2y}{x^2 + y^2} = 0$ .

这里需要特别强调指出, 二重极限  $\lim_{\substack{x \to x_0 \\ y \to y_0}} f(x,y) = A$  是指无论动点  $(x,y)$  以何种方式趋于定点  $(x_0,y_0)$ , 函数值  $f(x,y)$  都趋于  $A$ . 如果  $(x,y)$  仅以某种特殊的方式,

如沿着一条固定的直线或曲线趋于  $(x_0, y_0)$  时, 即使  $f(x, y)$  无限接近某一定值, 也不能断定函数的二重极限存在. 但是反过来, 如果  $(x, y)$  以不同的方式趋于  $(x_0, y_0)$  时,  $f(x, y)$  趋于不同的值, 则可以肯定函数的二重极限不存在.

例8.1.3 设  $f(x,y) = \frac{xy}{x^2 + y^2}$ , 讨论  $\lim_{\substack{x \to 0 \\ y \to 0}} f(x,y)$  是否存在.

解 当  $(x, y)$  沿  $x$  轴趋于  $(0, 0)$  时,  $\lim_{\substack{x \to 0 \\ y = 0}} \frac{xy}{x^2 + y^2} = \lim_{x \to 0} 0 = 0$ ;

当  $(x,y)$  沿  $y$  轴趋于  $(0,0)$  时，  $\lim_{\substack{x = 0\\ y\to 0}}\frac{xy}{x^2 + y^2} = \lim_{y\to 0}0 = 0.$

虽然  $(x, y)$  以上述两种特殊方式趋于原点时，函数的极限存在且相等，但这并不能断定函数的二重极限存在。因为当  $(x, y)$  沿直线  $y = kx$  趋于  $(0, 0)$  时，

$$
\lim _ {\stackrel {x \to 0} {y = k x}} \frac {x y}{x ^ {2} + y ^ {2}} = \lim _ {x \to 0} \frac {x \cdot k x}{x ^ {2} + (k x) ^ {2}} = \frac {k}{1 + k ^ {2}},
$$

它随  $k$  的值不同而改变, 所以极限不存在.

例8.1.4 设  $f(x,y) = \frac{x^2y}{x^4 + y^2}$ , 讨论  $\lim_{\substack{x\to 0\\ y\to 0}}\frac{x^2y}{x^4 + y^2}$  是否存在.

解 仿照例8.1.3的方法, 让  $(x,y)$  沿直线  $y = kx$  趋于定点  $(0,0)$ , 有

$$
\lim_{\substack{x\to 0\\ y = kx}}\frac{x^{2}y}{x^{4} + y^{2}} = \lim_{x\to 0}\frac{kx^{3}}{x^{4} + k^{2}x^{2}} = 0.
$$

但仍然不能断定  $\lim_{\substack{x\to 0\\ y\to 0}}\frac{x^2y}{x^4 + y^2}$  存在.因为当  $(x,y)$  沿着曲线  $y = kx^{2}$  趋于  $(0,0)$  时，有

$$
\operatorname * {l i m} _ {\stackrel {x \to 0} {y = k x ^ {2}}} \frac {x ^ {2} y}{x ^ {4} + y ^ {2}} = \operatorname * {l i m} _ {x \to 0} \frac {k x ^ {4}}{x ^ {4} + k ^ {2} x ^ {4}} = \frac {k}{1 + k ^ {2}},
$$

它随  $k$  值的不同而变化, 所以  $\lim_{\substack{x \to 0 \\ y \to 0}} \frac{x^2y}{x^4 + y^2}$  不存在.

以上关于二元函数极限的概念可相应地推广到  $n$  元函数  $u = f(x_{1},x_{2},\dots ,x_{n})$  的情形.

多元函数极限的定义与一元函数的定义有完全相同的形式, 因此一元函数极限的性质, 如极限的唯一性、局部有界性、局部保号性及夹逼定理等都可以推广到多元函数时的情形.

关于多元函数的极限运算, 有与一元函数类似的极限运算法则

例8.1.5 求  $\lim_{\substack{x\to 3\\ y\to 0}}\frac{\sin(xy)}{y}$

解 函数的定义域  $D = \{(x,y)|y\neq 0\}$  ，  $P(3,0)$  是  $D$  的聚点.因为

$$
\lim_{\substack{x\to 3\\ y\to 0}}xy = 3\times 0 = 0,\quad \lim_{\substack{x\to 3\\ y\to 0}}\frac{\sin(xy)}{xy} = 1,
$$

所以

$$
\lim  _ {\substack {x \to 3 \\ y \to 0}} \frac {\sin (x y)}{y} = \lim  _ {\substack {x \to 3 \\ y \to 0}} \frac {\sin (x y)}{x y} \cdot x = 3.
$$

# 8.1.4 多元函数的连续性

定义8.1.9 设二元函数在点集  $D$  内有定义,  $P_{0}(x_{0},y_{0})$  是  $D$  的聚点且点  $P_0\in D$ . 如果

$$
\lim_{\substack{x\to x_{0}\\ y\to y_{0}}}f(x,y) = f(x_{0},y_{0}),
$$

则称函数  $f(x,y)$  在点  $P_0$  处连续,  $P_0$  称为函数  $f(x,y)$  的连续点; 否则称  $f(x,y)$  在  $P_0$  点不连续或间断,  $P_0$  称为  $f(x,y)$  的间断点.

如果函数  $f(x,y)$  在开区域 (或闭区域)  $D$  的每一点都连续, 则称函数  $f(x,y)$  在  $D$  内连续, 或称函数  $f(x,y)$  是  $D$  内的连续函数.

以上关于二元函数连续性的概念可以推广到  $n$  元函数  $f(P)$

可以看出, 多元函数的连续性的定义与一元函数的连续性的定义本质上是一致的.

因为一元函数中关于极限的运算法则对于多元函数仍然适用，因此多元连续函数的和、差、积仍是连续函数。在分母不为零处连续函数的商仍是连续函数。多元连续函数的复合函数也是连续函数。

多元初等函数是指由常数及具有不同自变量的一元基本初等函数经过有限次四则运算和复合运算得到的，并且能用一个公式表达的多元函数。例如：

$$
z = x ^ {2} + y ^ {2}, \quad z = \frac {x - y}{x + y}, \qquad z = \mathrm {e} ^ {x ^ {2} y}, \quad u = \sin (x ^ {2} + y ^ {2} + z ^ {2})
$$

等都是多元初等函数

由上面指出的连续函数的和、差、积、商的连续性及连续函数的复合函数的连续性, 可知一切多元初等函数在其定义区域内是连续的.

设  $f(P)$  是初等多元函数, 定义域为  $D$ . 由多元初等函数的连续性, 若  $P_0 \in D$ , 且点  $P_0$  是  $D$  的聚点, 则  $\lim_{P \to P_0} f(P) = f(P_0)$ .

例8.1.6 求极限  $\lim_{\substack{x\to 0\\ y\to 0}}\frac{\sqrt{xy + 1} - 1}{xy}$

解  $\lim_{\substack{x\to 0\\ y\to 0}}\frac{\sqrt{xy + 1} - 1}{xy} = \lim_{\substack{x\to 0\\ y\to 0}}\frac{xy + 1 - 1}{xy(\sqrt{xy + 1} + 1)} = \lim_{\substack{x\to 0\\ y\to 0}}\frac{1}{\sqrt{xy + 1} + 1} = \frac{1}{2}.$

与闭区间上连续一元函数一样, 闭区域上连续多元函数也有一些很好的性质.

定理8.1.1(最值定理）若函数  $f(P)$  在有界闭区域  $D$  上连续, 则它在  $D$  上必有最大值和最小值, 即存在两点  $P_{1}, P_{2} \in D$ , 使得对于任意  $P \in D$ , 有

$$
f (P _ {1}) \leqslant f (P) \leqslant f (P _ {2}).
$$

定理8.1.2(介值定理）若函数  $f(P)$  在有界闭区域  $D$  上连续, 并且  $f(P)$  在 $D$  上取得两个不同的函数值  $f(P_{1})$  和  $f(P_{2})$  (无妨设  $f(P_{1}) <   f(P_{2}))$  ，则对任何满足 $f(P_1) <   \mu <  f(P_2)$  的值  $\mu ,$  都至少存在一点  $P_0\in D$  ，使得  $f(P_0) = \mu$

* 定理 8.1.3 (一致连续性定理) 若函数  $f(P)$  在有界闭区域  $D$  上连续, 则它在  $D$  上一致连续, 即对于任意  $\varepsilon > 0$ , 总存在  $\delta > 0$ , 使得对  $D$  内任意两点  $P_1, P_2$ , 只要  $\| P_1P_2 \| < \delta$ , 就有  $|f(P_1) - f(P_2)| < \varepsilon$ .

# 习题 8.1

1. 求下列函数的定义域：

(1)  $z = \sqrt{x - \sqrt{y}}$

(2)  $z = \ln (y - x) + \frac{\sqrt{x}}{\sqrt{1 - x^2 - y^2}};$

(3)  $u = \sqrt{R^2 - x^2 - y^2 - z^2} +\frac{1}{\sqrt{x^2 + y^2 + z^2 - r^2}} (R > r > 0);$

(4)  $u = \arccos \frac{z}{\sqrt{x^2 + y^2}}.$

2. 求下列多元函数的极限：

(1)  $\lim_{\substack{x\to 1\\ y\to 0}}\frac{\ln(x + \mathrm{e}^y)}{\sqrt{x^2 + y^2}};$

(2)  $\lim_{\substack{x\to 0\\ y\to 0}}\frac{2 - \sqrt{xy + 4}}{xy}$ ;

(3)  $\lim_{\substack{x\to 0\\ y\to 5}}\frac{\sin xy}{x};$

(4)  $\lim_{\substack{x\to 0\\ y\to 0}}\frac{1 - \cos(x^2 + y^2)}{(x^2 + y^2)\mathrm{e}^{x^2y^2}};$

(5)  $\lim_{\substack{x\to 0\\ y\to 0}}(x^2 +y^2)^{xy}.$

3. 证明下列极限不存在：

(1)  $\lim_{\substack{x\to 0\\ y\to 0}}\frac{x + y}{x - y};$

(2)  $\lim_{\substack{x\to 0\\ y\to 0}}\frac{x^2y^2}{x^2y^2 + (x - y)^2}.$

4. 讨论下列函数在点  $(0,0)$  处的连续性：

(1)  $f(x,y) = \left\{ \begin{array}{ll}(x^{2} + y^{2})\ln (x^{2} + y^{2}), & x^{2} + y^{2}\neq 0,\\ 0, & x^{2} + y^{2} = 0; \end{array} \right.$

(2)  $f(x,y) = \left\{ \begin{array}{ll}(x + y)\cos \frac{1}{x}, & x\neq 0,\\ 0, & x = 0; \end{array} \right.$

$$
f (x, y) = \left\{ \begin{array}{l l} \frac {2 x y}{x ^ {2} + y ^ {2}}, & x ^ {2} + y ^ {2} \neq 0, \\ 0, & x ^ {2} + y ^ {2} = 0. \end{array} \right. \tag {3}
$$

# 8.2 偏导数

# 8.2.1 偏导数

# 1. 偏导数的定义

一元函数导数的定义为  $f^{\prime}(x) = \lim_{\Delta x \to 0} \frac{\Delta y}{\Delta x}$ ，是否可以直接推广到二元函数呢？二元函数  $z = f(x, y)$  有两个自变量  $x, y$ ，当它们分别有增量  $\Delta x$ ， $\Delta y$  时，函数值  $z$  有相应的增量， $\Delta z = f(x + \Delta x, y + \Delta y) - f(x, y)$ 。若用  $\Delta z$  替换一元函数导数定义中的  $\Delta y$ ，那么用什么来替换一元函数导数定义中的  $\Delta x$  呢？在一元函数中， $\Delta x$  是自变量变动的“距离”，能否用  $\rho = \sqrt{\Delta x^{2} + \Delta y^{2}}$  来替换一元函数中的  $\Delta x$ ？由于二元函数比一元函数情况要复杂得多（这在二元函数极限的讨论中已经看到），并且  $\lim_{\substack{\Delta x \to 0 \\ \Delta y \to 0}} \frac{\Delta z}{\sqrt{\Delta x^{2} + \Delta y^{2}}}$  一般也是不存在的。因此首先考虑二元函数  $z = f(x, y)$  关于其中一个变量的变化率。如在两个变量中固定一个变量： $y = y_0$ ，这时  $z = f(x, y_0)$  是  $x$  的函数，记为  $g(x)$ ，如果  $g(x)$  在  $x_0$  处的导数  $g'(x_0)$  存在，就称  $g'(x_0)$  是二元函数  $z = f(x, y)$  在  $(x_0, y_0)$  处对  $x$  的偏导数，记为  $f_x(x_0, y_0)$ 。

根据一元函数导数的定义, 有

$$
g ^ {\prime} (x) = \lim  _ {\Delta x \rightarrow 0} \frac {g \left(x _ {0} + \Delta x\right) - g \left(x _ {0}\right)}{\Delta x}.
$$

因为  $g(x) = f(x,y_0), g'(x_0) = f_x(x_0,y_0)$ ，可得

$$
f _ {x} \left(x _ {0}, y _ {0}\right) = \lim  _ {\Delta x \rightarrow 0} \frac {f \left(x _ {0} + \Delta x , y _ {0}\right) - f \left(x _ {0} , y _ {0}\right)}{\Delta x}.
$$

类似地可定义  $z = f(x,y)$  在  $(x_0,y_0)$  处对  $y$  的偏导数

$$
f _ {y} \left(x _ {0}, y _ {0}\right) = \lim  _ {\Delta y \rightarrow 0} \frac {f \left(x _ {0} , y _ {0} + \Delta y\right) - f \left(x _ {0} , y _ {0}\right)}{\Delta y}.
$$

当  $z = f(x,y)$  在区域内每一点都有偏导数时，就得到新的二元函数

$$
f _ {x} (x, y) = \lim  _ {\Delta x \rightarrow 0} \frac {f (x + \Delta x , y) - f (x , y)}{\Delta x};
$$

$$
f _ {y} (x, y) = \lim  _ {\Delta y \to 0} \frac {f (x , y + \Delta y) - f (x , y)}{\Delta y}.
$$

分别称以上两式为  $z = f(x,y)$  对自变量  $x$  和  $y$  的偏导函数. 显然偏导函数在  $(x_0,y_0)$  的值就是  $\dot{z} = f(x,y)$  在  $(x_0,y_0)$  的偏导数. 以后在不会引起混淆的地方也把偏导函数简称为偏导数.

与导数一样, 偏导数也有许多可供选择的符号, 如

$$
\frac {\partial z}{\partial x}, \quad \frac {\partial f}{\partial x}, \quad z _ {x}, \quad f _ {x}, \quad f _ {x} (x, y)
$$

都表示二元函数  $z = f(x,y)$  对自变量  $\pmb{x}$  的偏导函数，用

$$
\frac{\partial z}{\partial x}\left| \begin{array}{c}x = x_{0}\\ y = y_{0} \end{array} \right.,\quad \left.\frac{\partial f}{\partial x}\right| \begin{array}{c}x = x_{0}\\ y = y_{0} \end{array} ,\quad z_{x}\left| \begin{array}{c}x = x_{0}\\ y = y_{0} \end{array} \right.,\quad f_{x}(x_{0},y_{0})
$$

表示函数对  $x$  的偏导函数在  $(x_0,y_0)$  的值

$$
\frac {\partial z}{\partial y}, \quad \frac {\partial f}{\partial y}, \quad z _ {y}, \quad f _ {y}, \quad f _ {y} (x, y)
$$

都表示二元函数  $z = f(x,y)$  对自变量  $\mathcal{V}$  的偏导函数，用

$$
\frac {\partial z}{\partial y} \left| _ { \begin{array}{c} x = x _ {0} \\ y = y _ {0} \end{array} } \right., \quad \frac {\partial f}{\partial y} \left| _ { \begin{array}{c} x = x _ {0} \\ y = y _ {0} \end{array} } \right., \quad z _ {y} \left| _ { \begin{array}{c} x = x _ {0} \\ y = y _ {0} \end{array} } \right., \quad f _ {y} (x _ {0}, y _ {0})
$$

表示函数对  $y$  偏导函数在  $(x_0,y_0)$  的值

求  $z = f(x,y)$  的偏导数不需要新的方法, 如求  $f_{x}(x,y)$  时, 只需把  $y$  看成常数而对  $x$  求导即可; 同样, 求  $f_{y}(x,y)$  时只需把  $x$  看成常数而对  $y$  求导.

偏导数的概念可以推广到二元以上的函数，如三元函数  $u = f(x,y,z)$  在点  $(x,y,z)$  处对  $x$  的偏导数定义为

$$
f _ {x} (x, y, z) = \lim  _ {\Delta x \rightarrow 0} \frac {f (x + \Delta x , y , z) - f (x , y , z)}{\Delta x}.
$$

在具体求对某一个自变量的偏导数时，只需把其余自变量看成常数，然后引用一元函数求导法就可以了.

例8.2.1 求  $f(x,y) = x^{3} + 2xy + y^{2}$  在点(1,2)处的偏导数

解 将  $y$  看成常数,  $f_{x} = 3x^{2} + 2y$ ,  $f_{x}(1,2) = 7$ .

将  $x$  看成常数,  $f_{y} = 2x + 2y$ ,  $f_{y}(1,2) = 6$ .

例8.2.2 设  $z = x^{y}$ $(x > 0, x \neq 1)$ , 求证  $\frac{x}{y} \frac{\partial z}{\partial x} + \frac{1}{\ln x} \frac{\partial z}{\partial y} = 2z$ .

证 将  $y$  看成常数,  $z = x^{y}$  是幂函数,  $\frac{\partial z}{\partial x} = iyx^{y - 1}$ ;

将  $x$  看成常数,  $z = x^{y}$  是指数函数,  $\frac{\partial z}{\partial y} = x^{y}\ln x,$

$$
{\frac {x}{y}} {\frac {\partial z}{\partial x}} + {\frac {1}{\ln x}} {\frac {\partial z}{\partial y}} = {\frac {x}{y}} \cdot y x ^ {y - 1} + {\frac {1}{\ln x}} \cdot x ^ {y} \ln x = x ^ {y} + x ^ {y} = 2 z.
$$

例8.2.3 求  $r = \sqrt{x^2 + y^2 + z^2}$  的偏导数

解 因为  $\frac{\partial r}{\partial x} = \frac{2x}{2\sqrt{x^2 + y^2 + z^2}} = \frac{x}{r}$ , 根据所给函数关于自变量的对称性, 可得

$$
\frac {\partial r}{\partial y} = \frac {y}{r}, \quad \frac {\partial r}{\partial z} = \frac {z}{r}.
$$

例8.2.4 已知理想气体的状态方程为  $PV = RT$  (  $R$  为常数), 求证:

$$
\frac {\partial P}{\partial V} \cdot \frac {\partial V}{\partial T} \cdot \frac {\partial T}{\partial P} = - 1.
$$

证 因为  $P = \frac{RT}{V}$ , 所以  $\frac{\partial P}{\partial V} = -\frac{RT}{V^2}$ . 类似有

$$
V = \frac {R T}{P}, \quad \frac {\partial V}{\partial T} = \frac {R}{P}, \quad T = \frac {P V}{R}, \quad \frac {\partial T}{\partial P} = \frac {V}{R}.
$$

所以

$$
\frac {\partial P}{\partial V} \cdot \frac {\partial V}{\partial T} \cdot \frac {\partial T}{\partial P} = - \frac {R T}{V ^ {2}} \cdot \frac {R}{P} \cdot \frac {V}{R} = - 1.
$$

这个例子表明偏导数的符号  $\frac{\partial P}{\partial V}, \frac{\partial V}{\partial T}, \frac{\partial T}{\partial P}$  都是一个整体符号，不能看成是分式.

# 2. 偏导数的几何意义

如图8.3, 设  $M_0(x_0, y_0, f(x_0, y_0))$  为曲面  $z = f(x, y)$  上一点, 过  $M_0$  作平面  $y = y_0$  与曲面相交得一曲线  $C_1$ , 此曲线在  $y = y_0$  上方程为  $\left\{ \begin{array}{ll} z = f(x, y_0), \\ y = y_0. \end{array} \right.$  偏导数  $f_x(x_0, y_0)$  就是曲线  $C_1$  在  $M_0$  处的切线  $M_0T_x$  对  $x$  轴的斜率.

同样, 偏导数  $f_{y}(x_{0}, y_{0})$  是曲面  $z = f(x, y)$  与平面  $x = x_{0}$  相交得到的曲线  $C_{2}$  在  $M_{0}$  处的切线  $M_{0}T_{y}$  对  $y$  轴的斜率.

# 3. 函数的连续性与偏导数存在的关系

我们知道一元函数若在某一点可导, 则它在该点必定连续. 对于二元函数  $z = f(x,y)$ , 如果它在点  $(x_0,y_0)$  的两个偏导数都存在, 也不能保证该二元函数在点  $(x_0,y_0)$  处连续. 由偏导数定义知道,  $f_x(x_0,y_0)$  存在只能保证  $f(x,y_0)$  在点  $x_0$  处连续, 即  $(x,y)$  沿着直线  $y = y_0$  趋于  $(x_0,y_0)$  时,  $f(x,y)$  的极限是  $f(x_0,y_0)$ . 同样,  $f_y(x_0,y_0)$  存在只能保证  $(x,y)$  沿着直线  $x = x_0$  趋于  $(x_0,y_0)$  时,  $f(x,y)$  的极限是  $f(x_0,y_0)$ . 例如函数

$$
z = f (x, y) = \left\{ \begin{array}{l l} \dot {\frac {x y}{x ^ {2} + y ^ {2}}}, & x ^ {2} + y ^ {2} \neq 0, \\ 0, & x ^ {2} + y ^ {2} = 0, \end{array} \right.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/7336104f119a36aab610ca5f4a006c4894e680e8050ddbc5565cb1ed3f0061ca.jpg)



图8.3


在点  $(0,0)$  处对  $x$  和  $y$  的偏导数分别为

$$
f _ {x} (0, 0) = \lim  _ {\Delta x \rightarrow 0} \frac {f (0 + \Delta x , 0) - f (0 , 0)}{\Delta x} = \lim  _ {\Delta x \rightarrow 0} \frac {0 - 0}{\Delta x} = 0,
$$

$$
f _ {y} (0, 0) = \lim  _ {\Delta y \rightarrow 0} \frac {f (0 , 0 + \Delta y) - f (0 , 0)}{\Delta y} = \lim  _ {\Delta y \rightarrow 0} \frac {0 - 0}{\Delta y} = 0,
$$

不仅存在且相等. 但由例8.1.3知  $\lim_{\substack{x \to 0 \\ y \to 0}} f(x, y)$  并不存在, 因此  $f(x, y)$  在点  $(0,0)$  处不连续.

这个例子说明, 二元函数在某一点处偏导数存在不能保证它在该点连续, 这说明偏导数与导数有着本质的区别. 同样, 多元函数在某一点连续也不能保证它在该点的偏导数存在. 例如函数  $f(x,y) = \sqrt{x^2 + y^2}$  是初等函数, 在定义域中是连续的, 所以在点 (0,0) 连续. 但  $f_x(0,0) = \lim_{\Delta x \to 0} \frac{f(0 + \Delta x, 0) - f(0,0)}{\Delta x} = \lim_{\Delta x \to 0} \frac{\sqrt{\Delta x^2} - 0}{\Delta x} = \lim_{\Delta x \to 0} \frac{|\Delta x|}{\Delta x}$  不存在, 同理可得  $f_y(0,0)$  也不存在.

# 8.2.2 高阶偏导数

设函数  $z = f(x,y)$  在区域  $D$  内有偏导函数  $f_{x}(x,y),f_{y}(x,y)$  ，如果这两个二元函数在  $D$  内的偏导函数也存在，就称偏导函数的偏导函数为函数  $z = f(x,y)$  的二

阶偏导函数. 二阶偏导函数共有4种, 分别记作

$$
\begin{array}{l} \frac {\partial}{\partial x} \left(\frac {\partial z}{\partial x}\right) = \frac {\partial^ {2} z}{\partial x ^ {2}} = \frac {\partial^ {2} f}{\partial x ^ {2}} = z _ {x x} = f _ {x x} = f _ {x x} (x, y), \\ \frac {\partial}{\partial y} \left(\frac {\partial z}{\partial x}\right) = \frac {\partial^ {2} z}{\partial x \partial y} = \frac {\partial^ {2} f}{\partial x \partial y} = z _ {x y} = f _ {x y} = f _ {x y} (x, y), \\ \frac {\partial}{\partial x} \left(\frac {\partial z}{\partial y}\right) = \frac {\partial^ {2} z}{\partial y \partial x} = \frac {\partial^ {2} f}{\partial y \partial x} = z _ {y x} = f _ {y x} = f _ {y x} (x, y), \\ \frac {\partial}{\partial y} \left(\frac {\partial z}{\partial y}\right) = \frac {\partial^ {2} z}{\partial y ^ {2}} = \frac {\partial^ {2} f}{\partial y ^ {2}} = z _ {y y} = f _ {y y} = f _ {y y} (x, y), \\ \end{array}
$$

其中  $\frac{\partial^2z}{\partial x^2}$  称为  $z$  对  $x$  的二阶偏导数， $\frac{\partial^2z}{\partial y^2}$  称为  $z$  对  $y$  的二阶偏导数， $\frac{\partial^2z}{\partial x\partial y}$  称为  $z$  先对  $x$  后对  $y$  的二阶混合偏导数（请注意记号的先后次序）， $\frac{\partial^2z}{\partial y\partial x}$  称为  $z$  先对  $y$  后对  $x$  的二阶混合偏导数.

可类似定义多元函数的更高阶偏导数. 二阶及二阶以上的偏导数统称为高阶偏导数.

例8.2.5 求  $z = x^{2}y^{3} - 2xy^{2} + xy + 2$  的所有二阶偏导数及三阶偏导数  $\frac{\partial^3z}{\partial y^2\partial x}$

解  $\frac{\partial z}{\partial x} = 2xy^3 - 2y^2 + y, \frac{\partial z}{\partial y} = 3x^2y^2 - 4xy + x.$

$$
\begin{array}{l} \frac {\partial^ {2} z}{\partial x ^ {2}} = 2 y ^ {3}, \quad \frac {\partial^ {2} z}{\partial y ^ {2}} = 6 x ^ {2} y - 4 x, \\ \frac {\partial^ {2} z}{\partial x \partial y} = 6 x y ^ {2} - 4 y + 1, \quad \frac {\partial^ {2} z}{\partial y \partial x} = 6 x y ^ {2} - 4 y + 1. \\ \frac {\partial^ {3} z}{\partial y ^ {2} \partial x} = \frac {\partial}{\partial x} \left(\frac {\partial^ {2} z}{\partial y ^ {2}}\right) = 1 2 x y - 4. \\ \end{array}
$$

例8.2.6 设函数  $f(x,y) = \left\{ \begin{array}{ll} \frac{x^3y - xy^3}{x^2 + y^2}, & x^2 +y^2\neq 0,\\ 0, & x^2 +y^2 = 0. \end{array} \right.$  求  $f_{xy}(0,0)$  和 $f_{yx}(0,0).$

解 当  $(x,y)\neq (0,0)$  时，

$$
f _ {x} (x, y) = \frac {x ^ {4} y + 4 x ^ {2} y ^ {3} - y ^ {5}}{(x ^ {2} + y ^ {2}) ^ {2}}, \quad f _ {y} (x, y) = \frac {x ^ {5} - 4 x ^ {3} y ^ {2} - x y ^ {4}}{(x ^ {2} + y ^ {2}) ^ {2}};
$$

当  $(x,y) = (0,0)$  时，

$$
f _ {x} (0, 0) = \lim  _ {\Delta x \rightarrow 0} \frac {f (0 + \Delta x , 0) - f (0 , 0)}{\Delta x} = \lim  _ {\Delta x \rightarrow 0} \frac {0 - 0}{\Delta x} = 0,
$$

$$
f _ {y} (0, 0) = \lim  _ {\Delta y \to 0} \frac {f (0 , 0 + \Delta y) - f (0 , 0)}{\Delta y} = \lim  _ {\Delta y \to 0} \frac {0 - 0}{\Delta y} = 0.
$$

再根据二阶偏导数定义，有

$$
f _ {x y} (0, 0) = \lim  _ {\Delta y \rightarrow 0} \frac {f _ {x} (0 , 0 + \Delta y) - f _ {x} (0 , 0)}{\Delta y} = \frac {\frac {- \Delta y ^ {5}}{\Delta y ^ {4}} - 0}{\Delta y} = - 1,
$$

$$
f _ {y x} (0, 0) = \lim  _ {\Delta x \rightarrow 0} \frac {f _ {y} (0 + \Delta x , 0) - f _ {y} (0 , 0)}{\Delta x} = \lim  _ {\Delta x \rightarrow 0} \frac {\frac {\Delta x ^ {5}}{\Delta x ^ {4}} - 0}{\Delta x} = 1.
$$

在例8.2.4中, 混合偏导数  $\frac{\partial^2z}{\partial x\partial y} = \frac{\partial^2z}{\partial y\partial x}$ ; 在例8.2.5中,  $f_{xy}(0,0) \neq f_{yx}(0,0)$ . 这其中的规律是什么呢? 下面的定理给出了二阶混合偏导数相等的一个充分条件.

定理8.2.1 若函数  $f(x,y)$  的两个二阶混合偏导数  $f_{xy}(x,y)$  和  $f_{yx}(x,y)$  都在点  $(x_0,y_0)$  处连续, 则

$$
f _ {x y} (x _ {0}, y _ {0}) = f _ {y x} (x _ {0}, y _ {0}).
$$

对多元函数的高阶混合偏导数也有类似定理, 即在连续的条件下, 混合偏导数与求导次序无关.

定理证明从略

例8.2.7 设  $f(x,y,z) = \sin (3x + yz)$ , 求四阶混合偏导数  $f_{xyz}$ .

解  $f_{x} = 3\cos (3x + yz), f_{xx} = -9\sin (3x + yz), f_{xxy} = -9z\cos (3x + yz),$  故

$$
f _ {x x y z} = - 9 \cos (3 x + y z) + 9 y z \sin (3 x + y z).
$$

例8.2.8 验证函数  $z = \ln \sqrt{x^2 + y^2}$  满足拉普拉斯方程

$$
\frac {\partial^ {2} z}{\partial x ^ {2}} + \frac {\partial^ {2} z}{\partial y ^ {2}} = 0.
$$

解 由于  $\ln \sqrt{x^2 + y^2} = \frac{1}{2}\ln (x^2 +y^2),\frac{\partial z}{\partial x} = \frac{x}{x^2 + y^2},\frac{\partial z}{\partial y} = \frac{y}{x^2 + y^2},$

$$
\frac {\partial^ {2} z}{\partial x ^ {2}} = \frac {x ^ {2} + y ^ {2} - 2 x ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}} = \frac {y ^ {2} - x ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}},
$$

$$
\frac {\partial^ {2} z}{\partial y ^ {2}} = \frac {x ^ {2} + y ^ {2} - 2 y ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}} = \frac {x ^ {2} - y ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}},
$$

因此

$$
\frac {\partial^ {2} z}{\partial x ^ {2}} + \frac {\partial^ {2} z}{\partial y ^ {2}} = \frac {y ^ {2} - x ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}} + \frac {x ^ {2} - y ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}} = 0.
$$

例8.2.9 验证函数  $u(x,t) = \sin (x - at)$  满足波动方程

$$
\frac {\partial^ {2} u}{\partial t ^ {2}} = a ^ {2} \frac {\partial^ {2} u}{\partial x ^ {2}}.
$$

解  $u_{x} = \cos (x - at), u_{xx} = -\sin (x - at), u_{t} = -a\cos (x - at), u_{tt} = -a^{2}\sin (x - at)$  ，因此

$$
u _ {t t} = a ^ {2} u _ {x x}.
$$

# 习题 8.2

1. 求下列函数的一阶偏导数：

(1)  $z = xy + \frac{x}{y}$ ;

(2)  $z = \arcsin{\frac{x}{\sqrt{x^2 + y^2}}}$ ;

(3)  $z = (x^{2} + y^{2})\mathrm{e}^{-\arctan \left(\frac{y}{x}\right)}$

(4)  $z = x^{y}\cdot y^{x};$

(5)  $f(u,v) = \ln (u + \ln v)$

(6)  $f(x,y) = \int_{x}^{y}\mathrm{e}^{t^2}\mathrm{d}t;$

(7)  $u = x^{y^z}$ ;

(8)  $u = \sin (x_{1} + 2x_{2} + \dots +nx_{n})$

2. 求下列函数在指定点处的一阶偏导数：

(1)  $z = x + (y - 1)\arcsin \sqrt{\frac{x}{y}}$ , 点  $(0,1)$ ;

(2)  $z = x^{2}\mathrm{e}^{y} + (x - 1)\arctan \frac{y}{x}$ , 点  $(1,0)$ .

3. 求曲线  $\left\{ \begin{array}{l} z = \frac{x^2 + y^2}{4}, \\ y = 4 \end{array} \right.$  在点 (2,4,5) 处的切线对于  $x$  轴的倾斜角.

4. 设  $f(x, y) = \left\{ \begin{array}{ll} \frac{xy}{\sqrt{x^2 + y^2}}, & x^2 + y^2 \neq 0, \\ 0, & x^2 + y^2 = 0, \end{array} \right.$  证明  $f(x, y)$  在点 (0,0) 处连续且偏导数存在.

5. 求下列函数所有的二阶偏导数：

(1)  $f(x,y) = x^{y}$

(2)  $f(x,y) = \arctan {\frac{y}{x}};$

(3)  $z = x^{\ln t}$

6. 求下列函数指定的高阶偏导数：

(1)  $z = x\ln (xy),\frac{\partial^3z}{\partial x^2\partial y},\frac{\partial^3z}{\partial x\partial y^2};$

(2)  $u = x^{a}y^{b}z^{c},\frac{\partial^{6}u}{\partial x\partial y^{2}\partial z^{3}}.$

7. 证明  $r = \sqrt{x^2 + y^2 + z^2}$  满足方程  $\frac{\partial^2 r}{\partial x^2} + \frac{\partial^2 r}{\partial y^2} + \frac{\partial^2 r}{\partial z^2} = \frac{2}{r}$ .

# 8.3 全微分

# 8.3.1 全微分的定义

对于一元函数  $y = f(x)$  ，如果在点  $x_0$  处函数值的增量可表示成

$$
\Delta y = f \left(x _ {0} + \Delta x\right) - f \left(x _ {0}\right) = A \Delta x + o (\Delta x),
$$

则称  $y = f(x)$  在点  $x_0$  可微, 并称  $A\Delta x$  为  $y = f(x)$  在点  $x_0$  处的微分, 记作  $\left. \mathrm{d}f(x) \right|_{x = x_0}$ . 一元函数的微分是自变量增量的线性函数, 是函数增量的线性主部. 对于二元函数  $z = f(x,y)$ , 也有类似的概念.

定义8.3.1 设函数  $z = f(x,y)$  在点  $P_{0}(x_{0},y_{0})$  的某个邻域  $U(P_0)$  内有定义如果函数在点  $P_{0}$  处的全增量可表示成

$$
\begin{array}{l} \Delta z = f \left(x _ {0} + \Delta x, y _ {0} + \Delta y\right) - f \left(x _ {0}, y _ {0}\right) \\ = A \Delta x + B \Delta y + o (\rho), \\ \end{array}
$$

其中  $A, B$  是不依赖于  $\Delta x, \Delta y$  的常数 (一般与  $x_0, y_0$  有关),  $\rho = \sqrt{\Delta x^2 + \Delta y^2}$ , 则称函数  $z = f(x, y)$  在点  $(x_0, y_0)$  处可微, 并称  $A\Delta x + B\Delta y$  为函数在点  $(x_0, y_0)$  处的全微分, 记作  $\mathrm{d}z|_{\substack{x = x_0 \\ y = y_0}}$  或  $\mathrm{d}f(x, y)|_{\substack{x = x_0 \\ y = y_0}}$ . 函数  $z = f(x, y)$  在任意点  $(x, y)$  的微分, 称为函数的全微分, 记作  $\mathrm{d}z$  或  $\mathrm{d}f(x, y)$ .

对比一元函数的微分，二元函数的微分也是其自变量增量的线性函数，是函数全增量的线性主要部分.

如果函数  $z = f(x,y)$  在区域  $D$  内每一点都可微, 则称  $z = f(x,y)$  为  $D$  内的可微函数.

# 8.3.2 函数可微的条件

下面讨论多元函数可微与连续、可微与偏导数存在的关系

定理8.3.1(可微的必要条件）若函数  $z = f(x,y)$  在点  $(x_0,y_0)$  可微，则

(1)  $f(x,y)$  在点  $(x_0,y_0)$  处连续;

(2)  $f(x,y)$  在点  $(x_0,y_0)$  处偏导数存在，且有  $A = f_{x}(x_{0},y_{0}),B = f_{y}(x_{0},y_{0})$  ，即

$$
\mathrm {d} f (x _ {0}, y _ {0}) = f _ {x} (x _ {0}, y _ {0}) \Delta x + f _ {y} (x _ {0}, y _ {0}) \Delta y.
$$

证 由  $z = f(x,y)$  在点  $(x_0,y_0)$  处可微的定义, 得

$$
\Delta z = f (x _ {0} + \Delta x, y _ {0} + \Delta y) - f (x _ {0}, y _ {0}) = A \Delta x + B \Delta y + o (\rho). \tag {8.3.1}
$$

(1) 因为  $\lim_{\substack{\Delta x \to 0 \\ \Delta y \to 0}} \Delta z = \lim_{\substack{\Delta x \to 0 \\ \Delta y \to 0}} A \Delta x + B \Delta y + o(\rho) = 0,$  所以

$$
\lim  _ {\substack {\Delta x \to 0 \\ \Delta y \to 0}} f (x_{0} + \Delta x, y_{0} + \Delta y) = f (x_{0}, y_{0});
$$

(2) 在 (8.3.1) 式中取  $\Delta y = 0$ ，有

$$
f \left(x _ {0} + \Delta x, y _ {0}\right) - f \left(x _ {0}, y _ {0}\right) = A \Delta x + o (| \Delta x |),
$$

所以

$$
\begin{array}{l} f _ {x} \left(x _ {0}, y _ {0}\right) = \lim  _ {\Delta x \rightarrow 0} \frac {f \left(x _ {0} + \Delta x , y _ {0}\right) - f \left(x _ {0} , y _ {0}\right)}{\Delta x} \\ = \lim  _ {\Delta x \rightarrow 0} \frac {A \Delta x + o (| \Delta x |)}{\Delta x} = A. \\ \end{array}
$$

同理可证  $f_{y}(x_{0},y_{0}) = B$  ，所以，  $f(x,y)$  在点  $(x_0,y_0)$  处的偏导数存在，而且 $A = f_{x}(x_{0},y_{0}),B = f_{y}(x_{0},y_{0}).$

考虑函数  $z = x$  ，有  $\mathrm{d}z = \mathrm{d}x = \Delta x$  ，即自变量的微分等于自变量的增量.同样可得，  $\mathrm{dy} = \Delta y$  故在任意点  $(x,y)$  的全微分可以写成

$$
\mathrm {d} f (x, y) = f _ {x} (x, y) \mathrm {d} x + f _ {y} (x, y) \mathrm {d} y,
$$

或

$$
\mathrm {d} z = \frac {\partial z}{\partial x} \mathrm {d} x + \frac {\partial z}{\partial y} \mathrm {d} y,
$$

这就是二元函数全微分的计算公式

与一元函数一样, 二元函数在一点连续是它在该点可微的必要条件, 不是充分条件. 但值得注意的是, 一元函数在一点可导是它在该点可微的充要条件, 而二元函数在一点偏导数存在连该点连续性也不能保证, 更不要说可微性了. 请看下面例子.

由习题8.2第4题知，函数

$$
z = f (x, y) = \left\{ \begin{array}{l l} \frac {x y}{\sqrt {x ^ {2} + y ^ {2}}}, & x ^ {2} + y ^ {2} \neq 0, \\ 0, & x ^ {2} + y ^ {2} = 0 \end{array} \right.
$$

在点  $(0,0)$  处连续且偏导数存在，即  $f_{x}(0,0) = f_{y}(0,0) = 0$  但

$$
\Delta z - (f _ {x} (0, 0) \Delta x + f _ {y} (0, 0) \Delta y) = \frac {\Delta x \Delta y}{\sqrt {\Delta x ^ {2} + \Delta y ^ {2}}},
$$

而

$$
\left. \frac {\Delta x \Delta y}{\sqrt {\Delta x ^ {2} + \Delta y ^ {2}}} \right/ \rho = \frac {\Delta x \Delta y}{\Delta x ^ {2} + \Delta y ^ {2}}.
$$

由例8.1.3知，  $\lim_{\substack{\Delta x\to 0\\ \Delta y\to 0}}\frac{\Delta x\Delta y}{\Delta x^2 + \Delta y^2}$  不存在,所以  $\Delta z - (f_x(0,0)\Delta x + f_y(0,0)\Delta y)$  不是  $\rho$  的高阶无穷小量,故  $f(x,y)$  在(0,0)处不可微.

定理8.3.2（可微的充分条件）如果函数  $z = f(x,y)$  在点  $P_{0}(x_{0},y_{0})$  的某个邻域  $U(P_0)$  内偏导数存在，且偏导数  $f_{x}(x,y),f_{y}(x,y)$  在  $P_{0}$  点连续，则  $f(x,y)$  在点  $P_{0}$  处可微.

证  $\Delta z = f(x_0 + \Delta x, y_0 + \Delta y) - f(x_0, y_0)$

$$
= f \left(x _ {0} + \Delta x, y _ {0} + \Delta y\right) - f \left(x _ {0}, y _ {0} + \Delta y\right) + f \left(x _ {0}, y _ {0} + \Delta y\right) - f \left(x _ {0}, y _ {0}\right).
$$

因为  $f(x_0 + \Delta x, y_0 + \Delta y) - f(x_0, y_0 + \Delta y)$  是一元函数  $g(x) = f(x, y_0 + \Delta y)$  在  $x_0$  处的增量 (称为  $f(x, y)$  对  $x$  的偏增量), 由一元函数拉格朗日中值定理, 有  $f(x_0 + \Delta x, y_0 + \Delta y) - f(x_0, y_0 + \Delta y) = f_x(x_0 + \theta_1 \Delta x, y_0 + \Delta y) \cdot \Delta x$ $(0 < \theta_1 < 1)$ . 又  $f_x(x, y)$  在  $(x_0, y_0)$  连续, 所以  $f_x(x_0 + \theta_1 \Delta x, y_0 + \Delta y) = f_x(x_0, y_0) + \alpha$ , 这里  $\alpha$  是  $\Delta x, \Delta y$  的函数, 且  $\lim_{\substack{\Delta x \to 0 \\ \Delta y \to 0}} \alpha = 0$ . 所以

$$
f \left(x _ {0} + \Delta x, y _ {0} + \Delta y\right) - f \left(x _ {0}, y _ {0} + \Delta y\right) = f _ {x} \left(x _ {0}, y _ {0}\right) \Delta x + \alpha \Delta x.
$$

同理有  $f(x_0, y_0 + \Delta y) - f(x_0, y_0) = f_y(x_0, y_0)\Delta y + \beta \Delta y,$  这里  $\beta$  是  $\Delta y$  的函数且  $\lim_{\Delta y \to 0} \beta = 0.$  于是得到

$$
\Delta z = f _ {x} \left(x _ {0}, y _ {0}\right) \Delta x + f _ {y} \left(x _ {0}, y _ {0}\right) \Delta y + \alpha \Delta x + \beta \Delta y.
$$

而

$$
\left| \frac {\alpha \Delta x + \beta \Delta y}{\rho} \right| \leqslant | \alpha | \left| \frac {\Delta x}{\rho} \right| + | \beta | \left| \frac {\Delta y}{\rho} \right| \leqslant | \alpha | + | \beta |.
$$

当  $\rho \to 0$  时,  $\Delta x \to 0, \Delta y \to 0$ , 从而  $\lim_{\rho \to 0}(|\alpha| + |\beta|) = 0$ , 即  $\alpha \Delta x + \beta \Delta y = o(\rho)$ , 所以  $z = f(x, y)$  在  $P_0(x_0, y_0)$  可微.

偏导数连续是可微的充分条件, 但不是必要条件, 习题8.3第3题表明了这一点.

以上关于二元函数全微分的定义、可微的必要条件及可微的充分条件可以类似地推广到三元及三元以上的函数.

例8.3.1 求函数  $z = x^{2}y + xy^{2}$  在点(1,2)的全微分

解 因为  $\frac{\partial z}{\partial x} = 2xy + y^2, \left.\frac{\partial z}{\partial y} = x^2 + 2xy, \frac{\partial z}{\partial x}\right|_{\substack{x=1 \\ y=2}} = 8, \left.\frac{\partial z}{\partial y}\right|_{\substack{x=1 \\ y=2}} = 5,$  所以

$$
\mathrm {d} z \big | _ {\substack {x = 1 \\ y = 2}} = 8 \mathrm {d} x + 5 \mathrm {d} y.
$$

例8.3.2 求函数  $u = \mathrm{e}^{x + z}\sin (x + y)$  的全微分

解 因为

$$
\frac {\partial u}{\partial x} = \mathrm {e} ^ {x + z} \sin (x + y) + \mathrm {e} ^ {x + z} \cos (x + y),
$$

$$
\frac {\partial u}{\partial y} = \mathrm {e} ^ {x + z} \cos (x + y), \quad \frac {\partial u}{\partial z} = \mathrm {e} ^ {x + z} \sin (x + y),
$$

所以

$$
\begin{array}{l} \mathrm {d} u = \frac {\partial u}{\partial x} \mathrm {d} x + \frac {\partial u}{\partial y} \mathrm {d} y + \frac {\partial u}{\partial z} \mathrm {d} z \\ = \mathrm {e} ^ {x + z} [ (\sin (x + y) + \cos (x + y)) \mathrm {d} x + \cos (x + y) \mathrm {d} y + \sin (x + y) \mathrm {d} z ]. \\ \end{array}
$$

# *8.3.3 全微分在近似计算中的应用

由全微分定义知, 若函数  $z = f(x,y)$  在  $(x_0,y_0)$  可微, 并且  $|\Delta x|, |\Delta y|$  较小时, 有近似公式

$$
f (x _ {0} + \Delta x, y _ {0} + \Delta y) - f (x _ {0}, y _ {0}) \approx f _ {x} (x _ {0}, y _ {0}) \Delta x + f _ {y} (x _ {0}, y _ {0}) \Delta y,
$$

或

$$
f (x _ {0} + \Delta x, y _ {0} + \Delta y) \approx f (x _ {0}, y _ {0}) + f _ {x} (x _ {0}, y _ {0}) \Delta x + f _ {y} (x _ {0}, y _ {0}) \Delta y.
$$

与一元函数情形类似, 可以用上述两个式子作近似计算和误差估计.

例8.3.3 有一圆柱体受压后变形, 半径由  $20\mathrm{cm}$  增大到  $20.05\mathrm{cm}$ , 高由  $100\mathrm{cm}$  减小到  $99\mathrm{cm}$ , 求此圆柱体体积变化的近似值.

解 圆柱体体积  $V = \pi r^2 h$ , 现在  $r$  由  $20\mathrm{cm}$  变化到  $20.05\mathrm{cm}, h$  由  $100\mathrm{cm}$  变化到  $99\mathrm{cm}$ , 即  $r = 20, \Delta r = 0.05, h = 100, \Delta h = -1$ . 于是

$$
\begin{array}{l} \Delta V \approx \mathrm {d} V = \frac {\partial V}{\partial r} \Delta r + \frac {\partial V}{\partial h} \Delta h = 2 \pi r h \Delta r + \pi r ^ {2} \Delta h \\ = 2 \pi \times 2 0 \times 1 0 0 \times 0. 0 5 - \pi \times 2 0 ^ {2} = - 2 0 0 \pi (\mathrm {c m} ^ {3}), \\ \end{array}
$$

即圆柱体的体积因受压而减少了大约  $200\pi \mathrm{cm}^3$

例8.3.4 计算  $\ln \left(\sqrt[3]{1.03} +\sqrt[4]{0.98} -1\right)$  的近似值

解 设  $f(x, y) = \ln \left( \sqrt[3]{x} + \sqrt[3]{y} - 1 \right)$ ，则

$$
f _ {x} (x, y) = \frac {1}{3 \sqrt [ 3 ]{x ^ {2}} \left(\sqrt [ 3 ]{x} + \sqrt [ 4 ]{y} - 1\right)}, \quad f _ {y} (x, y) = \frac {1}{4 \sqrt [ 4 ]{y ^ {3}} \left(\sqrt [ 3 ]{x} + \sqrt [ 4 ]{y} - 1\right)}.
$$

现在要计算  $f(1.03, 0.98)$ , 取  $x_0 = 1$ ,  $\Delta x = 0.03$ ,  $y_0 = 1$ ,  $\Delta y = -0.02$ , 则

$$
f (x _ {0}, y _ {0}) = 0, \quad f _ {x} (x _ {0}, y _ {0}) = \frac {1}{3}, \quad f _ {y} (x _ {0}, y _ {0}) = \frac {1}{4},
$$

于是

$$
\begin{array}{l} f (1. 0 3, 0. 9 8) \approx f \left(x _ {0}, y _ {0}\right) + f _ {x} \left(x _ {0}, y _ {0}\right) \Delta x + f _ {y} \left(x _ {0}, y _ {0}\right) \Delta y \\ = 0 + \frac {1}{3} \times 0. 0 3 + \frac {1}{4} \times (- 0. 0 2) = 0. 0 0 5. \\ \end{array}
$$

对于一般二元函数  $z = f(x,y)$  ，如果测得  $x,y$  的近似值为  $x_0,y_0$  ，如同3.5节讨论的绝对误差限为  $\delta x,\delta y,$  由于

$$
\left| \Delta z \right| \approx \left| \mathrm {d} z \right| = \left| f _ {x} (x _ {0}, y _ {0}) \Delta x + f _ {y} (x _ {0}, y _ {0}) \Delta y \right| \leqslant \left| f _ {x} (x _ {0}, y _ {0}) \right| \delta x + \left| f _ {y} (x _ {0}, y _ {0}) \right| \delta y,
$$

则  $z$  的绝对误差限  $\delta z$  为

$$
\delta z = \left| f _ {x} \left(x _ {0}, y _ {0}\right) \right| \delta x + \left| f _ {y} \left(x _ {0}, y _ {0}\right) \right| \delta y;
$$

$z$  的相对误差限

$$
\frac {\delta z}{| z |} = \left| \frac {f _ {x} (x _ {0} , y _ {0})}{f (x _ {0} , y _ {0})} \right| \delta x + \left| \frac {f _ {y} (x _ {0} , y _ {0})}{f (x _ {0} , y _ {0})} \right| \delta y.
$$

例8.3.5 测得一圆锥的底半径与高分别为  $10\mathrm{cm}$  和  $25\mathrm{cm}$ , 测量误差为  $0.1\mathrm{cm}$ , 试求由于测定半径和高的测量误差而引起的体积的绝对误差和相对误差.

解 半径为  $r$ , 高为  $h$  的圆锥体积为  $V = \frac{1}{3}\pi r^2 h$ ,  $\frac{\partial V}{\partial r} = \frac{2}{3}\pi rh$ ,  $\frac{\partial V}{\partial h} = \frac{1}{3}\pi r^2$ , 而  $r_0 = 10$ ,  $h_0 = 25$ ,  $\delta r = 0.1$ ,  $\delta h = 0.1$ , 所以绝对误差为

$$
\begin{array}{l} \delta V = \left| \frac {2}{3} \pi r _ {0} h _ {0} \right| \delta r + \left| \frac {1}{3} \pi r _ {0} ^ {2} \right| \delta h = \frac {2}{3} \pi \times 1 0 \times 2 5 \times 0. 1 + \frac {1}{3} \pi \times 1 0 ^ {2} \times 0. 1 \\ = 2 0 \pi \approx 6 2. 8 (\mathrm {c m} ^ {3}); \\ \end{array}
$$

相对误差为

$$
\frac{\delta V}{V} = \frac{20\pi}{\frac{1}{3}\pi\times 10^{2}\times 25} = \frac{6}{250} = 2.4\%.
$$

# 习题 8.3

1. 求下列函数在指定点的全微分：

(1)  $z = \ln (1 + x^{2} + y^{2}),\quad P_{0}(1,2);$

(2)  $z = x\sin (x + y) + \mathrm{e}^{x + y},$ $P_0\left(\frac{\pi}{4},\frac{\pi}{4}\right).$

2. 求下列函数的全微分：

(1)  $z = \cos (x + y) + \sin (xy)$

(2)  $z = \arctan{\frac{x + y}{x - y}}$ ;

(3)  $u = \ln \sqrt{x^2 + y^2 + z^2}$ ;

(4)  $u = x^{yz}$

3. 证明函数

$$
f (x, y) = \left\{ \begin{array}{l l} (x ^ {2} + y ^ {2}) \sin \frac {1}{x ^ {2} + y ^ {2}}, & x ^ {2} + y ^ {2} \neq 0, \\ 0, & x ^ {2} + y ^ {2} = 0 \end{array} \right.
$$

在点  $(0,0)$  处可微，但偏导数在  $(0,0)$  处不连续

*4. 利用全微分计算下列函数的近似值：

(1)  $\sqrt{(1.02)^3 + (1.97)^3}$ ;

(2)  $\sin 29^{\circ}\tan 46^{\circ}$

# 8.4 多元复合函数的求导法则

# 8.4.1 链法则

现在将一元函数微分学中复合函数的求导法则推广到多元复合函数的情形.

定理8.4.1 如果函数  $x = \varphi(t)$  和  $y = \psi(t)$  都在点  $t$  可导, 函数  $z = f(x,y)$  在对应点  $(x,y)$  可微, 则复合函数  $z = f(\varphi(t),\psi(t))$  在点  $t$  可导, 且

$$
{\frac {\mathrm {d} z}{\mathrm {d} t}} = {\frac {\partial f}{\partial x}} {\frac {\mathrm {d} x}{\mathrm {d} t}} + {\frac {\partial f}{\partial y}} {\frac {\mathrm {d} y}{\mathrm {d} t}}.
$$

证 设  $\Delta t$  是  $t$  的一个增量, 相应地  $x$  和  $y$  有增量  $\Delta x$  和  $\Delta y$ , 进而  $z$  有增量  $\Delta z$ . 由于  $z = f(x, y)$  在  $(x, y)$  可微, 所以

$$
\Delta z = \frac {\partial f}{\partial x} \Delta x + \frac {\partial f}{\partial y} \Delta y + o (\rho),
$$

其中  $\rho = \sqrt{\Delta x^2 + \Delta y^2}$ . 将上式两端同时除以  $\Delta t$ , 得到

$$
{\frac {\Delta z}{\Delta t}} = {\frac {\partial f}{\partial x}} {\frac {\Delta x}{\Delta t}} + {\frac {\partial f}{\partial y}} {\frac {\Delta y}{\Delta t}} + {\frac {o (\rho)}{\Delta t}}.
$$

由于  $\varphi(t), \psi(t)$  在点  $t$  可导, 当  $\Delta t \to 0$  时, 有  $\Delta x \to 0, \Delta y \to 0$ . 此时若  $\rho = 0$ , 则  $\frac{o(\rho)}{\Delta t} = 0$ ; 若  $\rho \neq 0$ , 则  $\frac{o(\rho)}{\Delta t} = \frac{o(\rho)}{\rho} \cdot \sqrt{\left(\frac{\Delta x}{\Delta t}\right)^2 + \left(\frac{\Delta y}{\Delta t}\right)^2} \cdot \frac{|\Delta t|}{\Delta t}$ . 当  $\Delta t \to 0$  时,  $\rho \to 0$ , 从而  $\frac{o(\rho)}{\rho} \to 0$ , 而  $\sqrt{\left(\frac{\Delta x}{\Delta t}\right)^2 + \left(\frac{\Delta y}{\Delta t}\right)^2} \cdot \frac{|\Delta t|}{\Delta t}$  是有界量, 所以  $\lim_{\Delta t \to 0} \frac{o(\rho)}{\Delta t} = 0$ . 于是得到

$$
\frac {\mathrm {d} z}{\mathrm {d} t} = \lim  _ {\Delta t \rightarrow 0} \frac {\Delta z}{\Delta t} = \lim  _ {\Delta t \rightarrow 0} \frac {\partial f}{\partial x} \frac {\Delta x}{\Delta t} + \frac {\partial f}{\partial y} \frac {\Delta y}{\Delta t} + \frac {o (\rho)}{\Delta t} = \frac {\partial f}{\partial x} \frac {\mathrm {d} x}{\mathrm {d} t} + \frac {\partial f}{\partial y} \frac {\mathrm {d} y}{\mathrm {d} t}.
$$

这里  $z$  是  $t$  的一元函数, 为了和偏导数加以区别, 称  $\frac{\mathrm{d}z}{\mathrm{d}t}$  为全导数.

可以用  $\frac{\partial z}{\partial x}, \frac{\partial z}{\partial y}$  代替  $\frac{\partial f}{\partial x}, \frac{\partial f}{\partial y}$ , 由此全导数公式也可写成

$$
{\frac {\mathrm {d} z}{\mathrm {d} t}} = {\frac {\partial z}{\partial x}} {\frac {\mathrm {d} x}{\mathrm {d} t}} + {\frac {\partial z}{\partial y}} {\frac {\mathrm {d} y}{\mathrm {d} t}}.
$$

当  $x, y$  是  $s, t$  的二元函数, 即  $x = \varphi(s, t), y = \psi(s, t)$  时, 函数  $z = f(x, y)$  经过复合得到  $z = f(\varphi(s, t), \psi(s, t))$  也是变量  $s, t$  的二元函数, 在计算  $\frac{\partial z}{\partial t}$  时, 将  $s$  看成常量, 于是  $\varphi(s, t), \psi(s, t)$  是  $t$  的一元函数, 它们对  $t$  的导数就是  $\frac{\partial x}{\partial t}, \frac{\partial y}{\partial t}$ . 将定理8.4.1中的  $\frac{\mathrm{d}x}{\mathrm{d}t}, \frac{\mathrm{d}y}{\mathrm{d}t}$  换成  $\frac{\partial x}{\partial t}, \frac{\partial y}{\partial t}$  就可得到  $\frac{\partial z}{\partial t}$ .

定理8.4.2 设  $x = \varphi(s, t), y = \psi(s, t)$  在点  $(s, t)$  的偏导数  $\frac{\partial x}{\partial s}, \frac{\partial x}{\partial t}, \frac{\partial y}{\partial s}, \frac{\partial y}{\partial t}$  都存在，函数  $z = f(x, y)$  在对应点  $(x, y)$  可微，则复合函数  $z = f(\varphi(s, t), \psi(s, t))$  在点  $(s, t)$  处的偏导数存在，且有

$$
\frac {\partial z}{\partial s} = \frac {\partial f}{\partial x} \frac {\partial x}{\partial s} + \frac {\partial f}{\partial y} \frac {\partial y}{\partial s}, \quad \frac {\partial z}{\partial t} = \frac {\partial f}{\partial x} \frac {\partial x}{\partial t} + \frac {\partial f}{\partial y} \frac {\partial y}{\partial t}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/69caa22ab49c2e66a7806dbc034d844f72f04fbe6ce4c89d1bd457918ee08136.jpg)



图8.4


为了便于记忆，可以按照各变量间的复合关系，画成图8.4那样的树形图．首先从因变量  $z$  向中间变量  $x,y$  画两个分枝，然后再分别从中间变量  $x,y$  向自变量  $s,t$  画分枝，并在每个分枝旁写上对应的偏导数．求  $\frac{\partial z}{\partial s}$  时，只要把从  $z$  到  $s$  的每条路径上的各个偏导数相乘，然后再将这些乘积相加即得

$$
\frac {\partial z}{\partial s} = \frac {\partial z}{\partial x} \frac {\partial x}{\partial s} + \frac {\partial z}{\partial y} \frac {\partial y}{\partial s}.
$$

类似地, 考察从  $z$  到  $t$  的路径可写出  $\frac{\partial z}{\partial t}$ .

二元函数求导的链法则可以推广为一般的多元复合函数求导的链法则.

定理8.4.3 设  $u$  是  $x_{1}, x_{2}, \cdots, x_{n}$  的  $n$  元可微函数, 每个  $x_{j}$  都是  $t_{1}, t_{2}, \cdots, t_{m}$  的  $m$  元函数且各个偏导数  $\frac{\partial x_{j}}{\partial t_{i}}$  都存在  $(1 \leqslant j \leqslant n, 1 \leqslant i \leqslant m)$ , 则  $u$  作为  $t_{1}, t_{2}, \cdots, t_{m}$  的复合函数有下列偏导数公式:

$$
\frac {\partial u}{\partial t _ {i}} = \frac {\partial u}{\partial x _ {1}} \frac {\partial x _ {1}}{\partial t _ {i}} + \frac {\partial u}{\partial x _ {2}} \frac {\partial x _ {2}}{\partial t _ {i}} + \dots + \frac {\partial u}{\partial x _ {n}} \frac {\partial x _ {n}}{\partial t _ {i}} \quad (i = 1, 2, \dots , m).
$$

当  $m = 1$  时,  $u$  是  $t_1$  的一元函数, 应将  $\frac{\partial u}{\partial t_1}$  改成  $\frac{\mathrm{d}u}{\mathrm{d}t_1}$ , 将公式中所有的  $\frac{\partial x_j}{\partial t_1}$  改为  $\frac{\mathrm{d}x_j}{\mathrm{d}t_1}$ . 定理8.4.1和定理8.4.2分别是定理8.4.3中  $n = 2, m = 1$  和  $n = 2, m = 2$  时的特殊情形.

例8.4.1 设  $z = x^{2}y + 3xy^{4}$ , 其中  $x = \mathrm{e}^{t}, y = \sin t$ , 求  $\frac{\mathrm{d}z}{\mathrm{d}t}$ .

解法一  $\frac{\mathrm{d}z}{\mathrm{d}t} = \frac{\partial z}{\partial x}\frac{\mathrm{d}x}{\mathrm{d}t} +\frac{\partial z}{\partial y}\frac{\mathrm{d}y}{\mathrm{d}t}$

$$
\begin{array}{l} = (2 x y + 3 y ^ {4}) \mathrm {e} ^ {t} + \left(x ^ {2} + 1 2 x y ^ {3}\right) \cos t \\ = \left(2 e ^ {t} \sin t + 3 \sin^ {4} t\right) e ^ {t} + \left(e ^ {2 t} + 1 2 e ^ {t} \sin^ {3} t\right) \cos t. \\ \end{array}
$$

这里答案已全部用  $t$  表示. 在某些情况下, 同时使用  $x, y, t$  表示结果可能更方便.

本题因为  $z = f(x,y),x = \varphi (s,t),y = \psi (s,t)$  均已给出确定的解析式，所以也可先求出复合函数的解析式，然后直接求导，此即解法二.

解法二 因为  $z = \mathrm{e}^{2t}\sin t + 3\mathrm{e}^t\sin^4 t,$  所以

$$
\frac {\mathrm {d} z}{\mathrm {d} t} = 2 \mathrm {e} ^ {2 t} \sin t + \mathrm {e} ^ {2 t} \cos t + 3 \mathrm {e} ^ {t} \sin^ {4} t + 1 2 \mathrm {e} ^ {t} \sin t \cos t.
$$

例8.4.2 求  $z = (x^{2} + y^{2})^{xy}$  的偏导数

解 这是一个幂指函数, 有了多元函数的链法则, 就不需要用对数求导法了. 可以将  $z = (x^{2} + y^{2})^{xy}$  看成由  $z = u^{v}, u = x^{2} + y^{2}, v = xy$  复合而成, 于是

$$
\begin{array}{l} \frac {\partial z}{\partial x} = \frac {\partial z}{\partial u} \frac {\partial u}{\partial x} + \frac {\partial z}{\partial v} \frac {\partial v}{\partial x} = v u ^ {v - 1} \cdot 2 x + u ^ {v} \ln u \cdot y \\ = (x ^ {2} + y ^ {2}) ^ {x y} \left(\frac {2 x ^ {2} y}{x ^ {2} + y ^ {2}} + y \ln (x ^ {2} + y ^ {2})\right). \\ \end{array}
$$

同理可得  $\frac{\partial z}{\partial y} = vu^{v - 1}\cdot 2y + u^v\ln u\cdot x = (x^2 +y^2)^{xy}\left(\frac{2xy^2}{x^2 + y^2} +x\ln (x^2 +y^2)\right).$

有时会遇到中间变量既有一元函数又有多元函数的情况, 此时只要将一元函数部分的偏导数改为导数即可.

例8.4.3 设  $x = \varphi(s, t)$  在点  $(s, t)$  偏导数存在,  $y = \psi(t)$  在点  $t$  处可导,  $z = f(x, y)$  在对应点  $(x, y)$  处可微, 求复合函数  $z = f(\varphi(s, t), \psi(t))$  的偏导数.

解 由图8.5,

$$
\begin{array}{l} \frac {\partial z}{\partial s} = \frac {\partial z}{\partial x} \frac {\partial x}{\partial s}, \\ \frac {\partial z}{\partial t} = \frac {\partial z}{\partial x} \frac {\partial x}{\partial t} + \frac {\partial z}{\partial y} \frac {\mathrm {d} y}{\mathrm {d} t}. \\ \end{array}
$$

在应用链式法则时, 有时会出现复合函数的某些中间变量本身又是复合函数的自变量的情况, 这时要注意防止记号的混淆.

例8.4.4 设  $x = \varphi(s, t)$  在  $(s, t)$  的偏导数存在， $z = f(x, t)$  在相应的点  $(x, t)$  可微，求复合函数  $z = f(\varphi(s, t), t)$  的偏导数。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/8776c2fd878794ec0ebf16ade7c668f78c9b3f17330aa6a699e8afe11f0209e3.jpg)



图8.5


![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/b8acba1b1f48ba7ee41b829a9e616da4c7668bd4951772e763d6bd18c56ed06a.jpg)



图8.6


解这里  $\frac{\partial z}{\partial t} = \frac{\partial z}{\partial x}\frac{\partial x}{\partial t} +\left\langle \frac{\partial z}{\partial t}\right\rangle$  后面一个偏导数加括号是为了与前面的  $\frac{\partial z}{\partial t}$  加以区别：  $\left\langle \frac{\partial z}{\partial t}\right\rangle$  是在 $z = f(x,t)$  中将  $x$  看成常量而对  $t$  求导，前面的  $\frac{\partial z}{\partial t}$  是在  $z = f(\varphi (s,t),t)$  中将  $s$  看成常量而对  $t$  求导．以后遇到这种情况时，用  $\frac{\partial f}{\partial t}$  来表示  $\left\langle \frac{\partial z}{\partial t}\right\rangle$  ，就不会与  $\frac{\partial z}{\partial t}$  混淆了，由图8.6,所以本题答案为

$$
\frac {\partial z}{\partial t} = \frac {\partial f}{\partial x} \frac {\partial x}{\partial t} + \frac {\partial f}{\partial t}, \quad \frac {\partial z}{\partial s} = \frac {\partial f}{\partial x} \frac {\partial x}{\partial s}.
$$

例8.4.5 设  $z = f\left(x^{2}y, \frac{y}{x}\right)$ , 其中  $f$  有二阶连续偏导数, 求  $\frac{\partial^2 z}{\partial x \partial y}$ .

解  $z = f\left(x^{2}y,\frac{y}{x}\right)$  是复合函数的一种记法，它由  $z = f(u,v),u = x^{2}y,v = \frac{y}{x}$  复合而成.根据复合函数求导法则，得

$$
{\frac {\partial z}{\partial x}} = {\frac {\partial f}{\partial u}} {\frac {\partial u}{\partial x}} + {\frac {\partial f}{\partial v}} {\frac {\partial v}{\partial x}} = 2 x y f _ {1} - {\frac {y}{x ^ {2}}} f _ {2}.
$$

此处将  $\frac{\partial f}{\partial u}, \frac{\partial f}{\partial v}$  分别记作  $f_{1}, f_{2}$ , 用于表示  $f$  对其第一个和第二个变量的偏导数, 可把这种简化的记号推广到高阶偏导数上. 于是有

$$
{\frac {\partial^ {2} z}{\partial x \partial y}} = {\frac {\partial}{\partial y}} \left({\frac {\partial z}{\partial x}}\right) = 2 x f _ {1} + 2 x y {\frac {\partial f _ {1}}{\partial y}} - {\frac {1}{x ^ {2}}} f _ {2} - {\frac {y}{x ^ {2}}} {\frac {\partial f _ {2}}{\partial y}}.
$$

计算  $\frac{\partial f_1}{\partial y}, \frac{\partial f_2}{\partial y}$  时应注意,  $f_1, f_2$  仍是与  $f$  有类似结构的复合函数, 故有

$$
\frac {\partial f _ {1}}{\partial y} = \frac {\partial f _ {1}}{\partial u} \frac {\partial u}{\partial y} + \frac {\partial f _ {1}}{\partial v} \frac {\partial v}{\partial y} = x ^ {2} f _ {1 1} + \frac {1}{x} f _ {1 2},
$$

$$
{\frac {\partial f _ {2}}{\partial y}} = {\frac {\partial f _ {2}}{\partial u}} {\frac {\partial u}{\partial y}} + {\frac {\partial f _ {2}}{\partial v}} {\frac {\partial v}{\partial y}} = x ^ {2} f _ {2 1} + {\frac {1}{x}} f _ {2 2}.
$$

因为  $f$  有二阶连续偏导数, 所以  $f_{12} = f_{21}$ , 于是

$$
\begin{array}{l} \frac {\partial^ {2} z}{\partial x \partial y} = 2 x f _ {1} + 2 x y \left(x ^ {2} f _ {1 1} + \frac {1}{x} f _ {1 2}\right) - \frac {1}{x ^ {2}} f _ {2} - \frac {y}{x ^ {2}} \left(x ^ {2} f _ {2 1} + \frac {1}{x} f _ {2 2}\right) \\ = 2 x f _ {1} - \frac {1}{x ^ {2}} f _ {2} + 2 x ^ {3} y f _ {1 1} + y f _ {1 2} - \frac {y}{x ^ {3}} f _ {2 2}. \\ \end{array}
$$

例8.4.6 设  $u = f(x,y,z),y = \varphi (x,t),t\neq$ $\psi (x,z)$  都有一阶连续偏导数，求  $\frac{\partial u}{\partial x},\frac{\partial u}{\partial z}.$

解 代入中间变量，得到复合函数  $u = f(x, \varphi(x, \psi(x, z)), z)$  为  $x, z$  的函数，参见图8.7得到

$$
\frac {\partial u}{\partial x} = \frac {\partial f}{\partial x} + \frac {\partial f}{\partial y} \frac {\partial \varphi}{\partial x} + \frac {\partial f}{\partial y} \frac {\partial \varphi}{\partial t} \frac {\partial \psi}{\partial x},
$$

$$
\frac {\partial u}{\partial z} = \frac {\partial f}{\partial y} \frac {\partial \varphi}{\partial t} \frac {\partial \psi}{\partial z} + \frac {\partial f}{\partial z}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/b41ce0052dedf6a4cc05972e4a4e318f3d00218606f5458322aaa7a0b91e7a0a.jpg)



图8.7


# 8.4.2 一阶全微分形式不变性

设函数  $z = f(u,v)$  在点  $(u,v)$  可微，则其全微分为

$$
\mathrm {d} z = \frac {\partial z}{\partial u} \mathrm {d} u + \frac {\partial z}{\partial v} \mathrm {d} v.
$$

如果  $u, v$  又是  $x, y$  的函数， $u = \varphi(x, y), v = \psi(x, y)$  在点  $(x, y)$  可微，则复合函数  $z = f(\varphi(x, y), \psi(x, y))$  在点  $(x, y)$  可微，其全微分为

$$
\mathrm {d} z = \frac {\partial z}{\partial x} \mathrm {d} x + \frac {\partial z}{\partial y} \mathrm {d} y.
$$

如果利用复合函数求导法则, 则有

$$
\begin{array}{l} \mathrm {d} z = \left(\frac {\partial z}{\partial u} \frac {\partial u}{\partial x} + \frac {\partial z}{\partial v} \frac {\partial v}{\partial x}\right) \mathrm {d} x + \left(\frac {\partial z}{\partial u} \frac {\partial u}{\partial y} + \frac {\partial z}{\partial v} \frac {\partial v}{\partial y}\right) \mathrm {d} y \\ = \frac {\partial z}{\partial u} \left(\frac {\partial u}{\partial x} \mathrm {d} x + \frac {\partial u}{\partial y} \mathrm {d} y\right) + \frac {\partial z}{\partial v} \left(\frac {\partial v}{\partial x} \mathrm {d} x + \frac {\partial v}{\partial y} \mathrm {d} y\right) \\ = \frac {\partial z}{\partial u} \mathrm {d} u + \frac {\partial z}{\partial v} \mathrm {d} v. \\ \end{array}
$$

由上可见, 与一元函数一样, 在多元函数  $z = f(u,v)$  中, 无论  $u,v$  是自变量还是中间变量, 全微分的形式是一样的, 这个性质称为一阶全微分形式不变性.

利用这个性质, 容易证明, 无论  $u, v$  是自变量还是中间变量, 都有如下微分法则:

(1)  $\mathrm{d}(u\pm v) = \mathrm{d}u\pm \mathrm{d}v;$

(2)  $\mathrm{d}(uv) = v\mathrm{d}u + u\mathrm{d}v;$

(3)  $\mathrm{d}\left(\frac{u}{v}\right) = \frac{v\mathrm{d}u - u\mathrm{d}v}{v^2}$ .

用链式法则求复合函数偏导数时，首先要分清自变量和中间变量。有了一阶全微分形式不变性，可以不再考虑这种区别，使计算变得方便。

例8.4.7 求  $z = \left(x^{2} + y^{2}\right)^{xy}$  的全微分

解 设  $u = x^{2} + y^{2}, v = xy,$  则  $z = u^{v}$

$$
\begin{array}{l} \mathrm {d} z = \frac {\partial z}{\partial u} \mathrm {d} u + \frac {\partial z}{\partial v} \mathrm {d} v \\ = v u ^ {v - 1} \mathrm {d} u + (u ^ {v} \ln v) \mathrm {d} v \\ = x y \left(x ^ {2} + y ^ {2}\right) ^ {x y - 1} (2 x \mathrm {d} x + 2 y \mathrm {d} y) + \left(x ^ {2} + y ^ {2}\right) ^ {x y} \ln \left(x ^ {2} + y ^ {2}\right) (y \mathrm {d} x + x \mathrm {d} y) \\ = \left(x ^ {2} + y ^ {2}\right) ^ {x y} \left(\frac {2 x ^ {2} y}{x ^ {2} + y ^ {2}} + y \ln \left(x ^ {2} + y ^ {2}\right)\right) d x \\ + \left(x ^ {2} + y ^ {2}\right) ^ {x y} \left(\frac {2 x y ^ {2}}{x ^ {2} + y ^ {2}} + x \ln \left(x ^ {2} + y ^ {2}\right)\right) d y. \\ \end{array}
$$

由此可得

$$
\begin{array}{l} \frac {\partial z}{\partial x} = \left(x ^ {2} + y ^ {2}\right) ^ {x y} \left(\frac {2 x ^ {2} y}{x ^ {2} + y ^ {2}} + y \ln \left(x ^ {2} + y ^ {2}\right)\right), \\ \frac {\partial z}{\partial y} = \left(x ^ {2} + y ^ {2}\right) ^ {x y} \left(\frac {2 x y ^ {2}}{x ^ {2} + y ^ {2}} + x \ln \left(x ^ {2} + y ^ {2}\right)\right). \\ \end{array}
$$

可将此方法与例8.4.2作一比较

例8.4.8 设  $u = f(x,y,z),y = \varphi (x,t),t = \psi (x,z)$  都有一阶连续偏导数，求  $\mathrm{du}$

解  $\mathrm{d}u = \frac{\partial f}{\partial x}\mathrm{d}x + \frac{\partial f}{\partial y}\mathrm{d}y + \frac{\partial f}{\partial z}\mathrm{d}z$

$$
\begin{array}{l} = \frac {\partial f}{\partial x} d x + \frac {\partial f}{\partial y} \left(\frac {\partial \varphi}{\partial x} d x + \frac {\partial \varphi}{\partial t} d t\right) + \frac {\partial f}{\partial z} d z \\ = \frac {\partial f}{\partial x} d x + \frac {\partial f}{\partial y} \frac {\partial \varphi}{\partial x} d x + \frac {\partial f}{\partial y} \frac {\partial \varphi}{\partial t} \left(\frac {\partial \psi}{\partial x} d x + \frac {\partial \psi}{\partial z} d z\right) + \frac {\partial f}{\partial z} d z \\ = \left(\frac {\partial f}{\partial x} + \frac {\partial f}{\partial y} \frac {\partial \varphi}{\partial x} + \frac {\partial f}{\partial y} \frac {\partial \varphi}{\partial t} \frac {\partial \psi}{\partial x}\right) d x + \left(\frac {\partial f}{\partial y} \frac {\partial \varphi}{\partial t} \frac {\partial \psi}{\partial z} + \frac {\partial f}{\partial z}\right) d z. \\ \end{array}
$$

# 习题 8.4

1. 求下列函数的导数或偏导数：

(1)  $z = \ln (x + y^2)$ ,  $x = \sqrt{1 + t}$ ,  $y = 1 + \sqrt{t}$ , 求  $\frac{\mathrm{d}z}{\mathrm{d}t}$ ;

(2)  $u = \frac{y}{x}, y = \sqrt{1 - x^2}$ , 求  $\frac{\mathrm{d}u}{\mathrm{d}x}$ ;

(3)  $z = x^{2}y - xy^{2},x = r\cos \theta ,y = r\sin \theta$  ，求  $\frac{\partial z}{\partial r},\frac{\partial z}{\partial\theta};$

(4)  $t = z\sec (xy), x = uv, y = vw, z = wu,$  求  $\frac{\partial t}{\partial u},\frac{\partial t}{\partial v},\frac{\partial t}{\partial w}.$

2. 求下列函数的一阶偏导数 (其中  $f$  为可微函数):

(1)  $z = f\left(xy, \frac{x}{y}\right)$ ;

(2)  $z = f\left(x^{2} - y^{2}, \mathrm{e}^{xy}\right)$ ;

(3)  $u = f\left(x^{2} + y^{2} - z^{2}\right)$

(4)  $u = f(x, xy, xyz)$ .

3. 设  $z = \int_{2u}^{v^2 + u} \mathrm{e}^{-t^2} \, \mathrm{d}t$ ,  $u = \sin x$ ,  $v = e^x$ , 求  $\frac{\mathrm{d}z}{\mathrm{d}x}$ .

4. 设  $z = xy + xF(u)$ ，而  $u = \frac{y}{x}$ ， $F(u)$  为可微函数，证明：

$$
x \frac {\partial z}{\partial x} + y \frac {\partial z}{\partial y} = z + x y.
$$

5. 设  $z = \frac{y}{f(x^2 - y^2)}$ ，其中  $f(u)$  为可导函数，证明：

$$
\frac {1}{x} \frac {\partial z}{\partial x} + \frac {1}{y} \frac {\partial z}{\partial y} = \frac {z}{y ^ {2}}.
$$

6. 设  $z = f(x^{2} + y^{2})$ ，其中  $f$  有二阶导数，求  $\frac{\partial^2 z}{\partial x^2}, \frac{\partial^2 z}{\partial x \partial y}, \frac{\partial^2 z}{\partial y^2}$ .

7. 设  $f$  有二阶连续偏导数, 求下列函数的二阶偏导数:

(1)  $z = f\left(x^{2} - y^{2}, \mathrm{e}^{xy}\right)$ ;

(2)  $z = f\left(\sin x, \cos y, \mathrm{e}^{x + y}\right)$ .

# 8.5 隐函数的求导法则

# 8.5.1 一个方程的情况

在3.3节中, 已经提出了隐函数的概念, 并给出了直接由方程  $F(x,y) = 0$  求它所确定的隐函数的导数的方法.

实际上由方程  $F(x, y) = 0$  并不一定能确定隐函数  $y = f(x)$ ，如方程  $x^{2} + y^{2} = 1$ ，这里  $y = \sqrt{1 - x^2}$  或  $y = -\sqrt{1 - x^2}$ ，究竟是哪一个呢？在点 (0,1) 附近，可以确定函数是  $y = \sqrt{1 - x^2}$ ，在点 (0,-1) 附近可以确定函数是  $y = -\sqrt{1 - x^2}$ 。但是在点 (1,0) 附近就无法由  $x^{2} + y^{2} = 1$  确定一个单值函数  $y = f(x)$ ，从这个例子看到一个方程  $F(x, y) = 0$  能否唯一地确定一个隐函数和点  $(x_0, y_0)$  邻近的性质有关。

定理8.5.1 设函数  $F(x,y)$  在点  $P_{0}(x_{0},y_{0})$  的某一个邻域内有一阶连续偏导数, 且  $F(x_{0},y_{0}) = 0$ ,  $F_{y}(x_{0},y_{0}) \neq 0$ , 则方程  $F(x,y) = 0$  在点  $P_{0}$  的某一个邻域内能唯一确定一个单值的有一阶连续导数的函数  $y = f(x)$ , 满足  $y_{0} = f(x_{0})$ , 且  $F(x,f(x)) \equiv 0$ , 并有

$$
\frac {\mathrm {d} y}{\mathrm {d} x} = - \frac {F _ {x}}{F _ {y}}.
$$

定理证明较繁, 不再给出. 仅对求导公式推导如下:

在  $F(x, f(x)) \equiv 0$  两边对  $x$  求导, 由复合函数求导公式, 有

$$
\frac {\partial F}{\partial x} + \frac {\partial F}{\partial y} \frac {\mathrm {d} y}{\mathrm {d} x} = 0.
$$

因为  $F_{y}$  连续, 且  $F_{y}(x_{0}, y_{0}) \neq 0$ , 所以存在  $(x_{0}, y_{0})$  的一个邻域, 在这个邻域内  $F_{y}(x, y) \neq 0$ , 从而

$$
\frac {\mathrm {d} y}{\mathrm {d} x} = - \frac {\frac {\partial F}{\partial x}}{\frac {\partial F}{\partial y}} = - \frac {F _ {x}}{F _ {y}}.
$$

在这个定理中, 条件  $F_{y}(x_{0}, y_{0}) \neq 0$  保证了隐函数在  $P_{0}(x_{0}, y_{0})$  邻域内存在, 是一个非常重要的条件. 从几何意义上看,  $F(x, y) = 0$  是由曲面  $z = F(x, y)$  与平面  $z = 0$  相交而得的曲线. 条件  $F_{y}(x_{0}, y_{0}) \neq 0$  说明这条曲线在点  $P_{0}(x_{0}, y_{0})$  邻域内关于  $y$  严格单调, 所以对于邻域内的任一  $x$  有唯一确定的值  $y$  与之对应. 当然这个条件仅是一个充分条件而非必要条件.

如果  $F(x,y)$  的二阶偏导数也连续, 则可求隐函数的二阶导数 (在求导过程中要注意  $F_{x}, F_{y}$  仍是  $x,y$  的函数):

$$
\begin{array}{l} \frac {\mathrm {d} ^ {2} y}{\mathrm {d} x ^ {2}} = \frac {\mathrm {d}}{\mathrm {d} x} \left(- \frac {F _ {x}}{F _ {y}}\right) = \frac {\partial}{\partial x} \left(- \frac {F _ {x}}{F _ {y}}\right) + \frac {\partial}{\partial y} \left(- \frac {F _ {x}}{F _ {y}}\right) \frac {\mathrm {d} y}{\mathrm {d} x} \\ = - \frac {F _ {x x} F _ {y} - F _ {x} F _ {y x}}{F _ {y} ^ {2}} - \frac {F _ {x y} F _ {y} - F _ {x} F _ {y y}}{F _ {y} ^ {2}} \left(- \frac {F _ {x}}{F _ {y}}\right). \\ = - \frac {F _ {x x} F _ {y} ^ {2} - 2 F _ {x y} F _ {x} F _ {y} + F _ {y y} F _ {x} ^ {2}}{F _ {y} ^ {3}}. \\ \end{array}
$$

实际上我们不必记忆这个公式, 只要掌握这个公式的推导过程, 在具体问题中按照这个推导方法做就可以了.

例8.5.1 验证方程  $x^{2} + y^{2} = 1$  在点  $(0,1)$  的某一邻域内能唯一确定一个单值有连续一阶导数的隐函数  $y = f(x)$ , 并求  $f^{\prime}(x)$  和  $f^{\prime \prime}(x)$ .

解 设  $F(x, y) = x^{2} + y^{2} - 1$ , 则  $F_{x} = 2x, F_{y} = 2y$ , 所以  $F(x, y)$  有连续偏导数. 又  $F(0, 1) = 0, F_{y}(0, 1) = 2 \neq 0$ , 由定理8.5.1, 方程  $x^{2} + y^{2} = 1$  可以在  $(0, 1)$  的某一邻域内确定一个单值有连续一阶导数的隐函数  $y = f(x)$ , 满足  $f(0) = 1$ , 且

$$
\begin{array}{l} f ^ {\prime} (x) = - \frac {F _ {x}}{F _ {y}} = - \frac {2 x}{2 y} = - \frac {x}{y}, \\ f ^ {\prime \prime} (x) = - \frac {1}{y} + \frac {x}{y ^ {2}} \frac {\mathrm {d} y}{\mathrm {d} x} = - \frac {1}{y} + \frac {x}{y ^ {2}} \left(- \frac {x}{y}\right) = - \frac {x ^ {2} + y ^ {2}}{y ^ {3}} = - \frac {1}{y ^ {3}}. \\ \end{array}
$$

在实际应用中, 常常将验证隐函数存在定理的步骤加以简化或省略.

隐函数存在定理可以推广到多元函数。既然一个二元方程可以确定一个一元隐函数，那么一个三元方程  $F(x, y, z) = 0$  可以确定一个二元隐函数。

定理8.5.2 设函数  $F(x,y,z)$  在点  $P_0(x_0,y_0,z_0)$  的某一邻域内有一阶连续偏导数, 且  $F(x_0,y_0,z_0) = 0, F_z(x_0,y_0,z_0) \neq 0$ , 则方程  $F(x,y,z) = 0$  在点  $P_0$  的某一邻域内能唯一确定一个单值有连续偏导数的二元函数  $z = f(x,y)$ , 满足  $z_0 = f(x_0,y_0)$ , 且  $F(x,y,f(x,y)) \equiv 0$ , 并有

$$
\frac {\partial z}{\partial x} = - \frac {F _ {x}}{F _ {z}}, \quad \frac {\partial z}{\partial y} = - \frac {F _ {y}}{F _ {z}}.
$$

与定理8.5.1类似, 对定理8.5.2也不加以证明, 只推导求导公式. 对  $F(x,y,f(x,y)) = 0$  两边分别求对  $x$  和  $y$  的偏导数, 得到  $F_{x} + F_{z}\frac{\partial z}{\partial x} = 0$ ,  $F_{y} + F_{z}\frac{\partial z}{\partial y} = 0$ . 因为  $F_{z}(x,y,z)$  连续, 且  $F_{z}(x_{0},y_{0},z_{0}) \neq 0$ , 所以

$$
\frac {\partial z}{\partial x} = - \frac {F _ {x}}{F _ {z}}, \quad \frac {\partial z}{\partial y} = - \frac {F _ {y}}{F _ {z}}.
$$

例8.5.2 设  $x^{2} + y^{2} + z^{2} - 4z = 0$  求  $\frac{\partial^2z}{\partial x\partial y}$

解 设  $F(x,y,z) = x^{2} + y^{2} + z^{2} - 4z = 0$  则  $F_{x} = 2x,F_{y} = 2y,F_{z} = 2z - 4,$

$$
\frac {\partial z}{\partial x} = - \frac {F _ {x}}{F _ {z}} = \frac {x}{2 - z}, \quad \frac {\partial z}{\partial y} = \frac {y}{2 - z},
$$

$$
\frac {\partial^ {2} z}{\partial x \partial y} = \frac {x}{(2 - z) ^ {2}} \frac {\partial z}{\partial y} = \frac {x y}{(2 - z) ^ {3}}.
$$

定理8.5.2可以推广到三元以上的函数：一般  $F(x_{1},x_{2},\dots ,x_{n}) = 0$  可以确定其中一个变量是其余  $n - 1$  个变量的函数，不再叙述其内容，由读者自己给出相应定理

例8.5.3 设  $F(x,y,x - z,y^2 -u) = 0,F$  有连续二阶偏导数且  $F_{4}\neq 0,$  求  $\frac{\partial^2u}{\partial y^2}.$

解 方程两边对  $y$  求导, 得  $F_{2} + F_{4}\left(2y - \frac{\partial u}{\partial y}\right) = 0$ , 所以

$$
\frac {\partial u}{\partial y} = \frac {2 y F _ {4} + F _ {2}}{F _ {4}} = 2 y + \frac {F _ {2}}{F _ {4}}.
$$

注意到  $F_{2}, F_{4}$  仍是  $x, y, x - z, y^{2} - u$  的函数, 于是有

$$
\frac {\partial^ {2} u}{\partial y ^ {2}} = 2 + \frac {F _ {4} \left[ F _ {2 2} + F _ {2 4} \left(2 y - \frac {\partial u}{\partial y}\right) \right] - F _ {2} \left[ F _ {4 2} + F _ {4 4} \left(2 y - \frac {\partial u}{\partial y}\right) \right]}{F _ {4} ^ {2}}
$$

$$
\begin{array}{l} = 2 + \frac {F _ {4} \left[ F _ {2 2} + F _ {2 4} \left(- \frac {F _ {2}}{F _ {4}}\right) \right] - F _ {2} \left[ F _ {4 2} + F _ {4 4} \left(- \frac {F _ {2}}{F _ {4}}\right) \right]}{F _ {4} ^ {2}} \\ = 2 + \frac {F _ {2 2}}{F _ {4}} - \frac {2 F _ {2} F _ {2 4}}{F _ {4} ^ {2}} + \frac {F _ {2} ^ {2} F _ {4 4}}{F _ {4} ^ {3}}. \\ \end{array}
$$

# 8.5.2 方程组的情形

下面将隐函数存在定理作另一方面的推广，不仅增加方程中变量的个数，而且增加方程的个数。例如，考虑方程组

$$
\left\{ \begin{array}{l} F (x, y, z) = 0, \\ G (x, y, z) = 0. \end{array} \right.
$$

这三个变量只有一个变量独立变化, 可以确定两个一元函数

定理8.5.3 设三元函数  $F(x,y,x), G(x,y,z)$  在点  $P_{0}(x_{0},y_{0},z_{0})$  的某个邻域内有一阶连续偏导数, 又  $F(x_{0},y_{0},z_{0}) = 0, G(x_{0},y_{0},z_{0}) = 0$  且偏导数组成的函数行列式 (或称雅可比 (Jacobi) 行列式)

$$
J = \frac {\partial (F , G)}{\partial (y , z)} = \left| \begin{array}{c c} F _ {y} & F _ {z} \\ G _ {y} & G _ {z} \end{array} \right|
$$

在点  $P_0$  处不为零, 则方程组  $\left\{ \begin{array}{l} F(x,y,z) = 0, \\ G(x,y,z) = 0 \end{array} \right.$  在  $P_0$  的某一邻域内唯一确定一组单值有连续一阶导数的函数  $y = f(x)$  及  $z = g(x)$ , 满足  $f(x_0) = y_0$ ,  $g(x_0) = z_0$ ,  $F(x,f(x);g(x)) \equiv 0$ ,  $G(x,f(x),g(x)) \equiv 0$ , 并且有

$$
\frac {\mathrm {d} y}{\mathrm {d} x} = - \frac {1}{J} \frac {\partial (F , G)}{\partial (x , z)}, \quad \frac {\mathrm {d} z}{\mathrm {d} x} = - \frac {1}{J} \frac {\partial (F , G)}{\partial (y , x)}.
$$

通常将  $\left| \begin{array}{ll}f_u & f_v\\ g_u & g_v \end{array} \right| = f_ug_v - f_vg_u$  记作  $\frac{\partial(f,g)}{\partial(u,v)}$  ，上面就使用了这种记号.

同样, 这里不对定理加以证明, 只推导求导公式. 对方程组

$$
\left\{ \begin{array}{l l} F (x, f (x), g (x)) \equiv 0, \\ G (x, f (x), g (x)) \equiv 0 \end{array} \right.
$$

中两个方程两边分别对  $x$  求导，得到

$$
\left\{ \begin{array}{l} F _ {x} + F _ {y} \frac {\mathrm {d} y}{\mathrm {d} x} + F _ {z} \frac {\mathrm {d} z}{\mathrm {d} x} = 0, \\ G _ {x} + G _ {y} \frac {\mathrm {d} y}{\mathrm {d} x} + G _ {z} \frac {\mathrm {d} z}{\mathrm {d} x} = 0, \end{array} \right.
$$

用消元法解得

$$
\frac {\mathrm {d} y}{\mathrm {d} x} = \frac {- F _ {x} G _ {z} + F _ {z} G _ {x}}{F _ {y} G _ {z} - F _ {z} G _ {y}} = - \frac {\left| \begin{array}{l l} F _ {x} & F _ {z} \\ G _ {x} & G _ {z} \end{array} \right|}{\left| \begin{array}{l l} F _ {y} & F _ {z} \\ G _ {y} & G _ {z} \end{array} \right|} = - \frac {1}{J} \frac {\partial (F , G)}{\partial (x , z)}.
$$

同理可得

$$
\frac {\mathrm {d} z}{\mathrm {d} x} = - \frac {1}{J} \frac {\partial (F , G)}{\partial (y , x)}.
$$

若把隐函数定理推广到四个变量、两个方程的情况, 则是确定其中两个变量为另外两个变量的函数.

定理8.5.4 设四元函数  $F(x,y,u,v)$  和  $G(x,y,u,v)$  在点  $P_0(x_0,y_0,u_0,v_0)$  的某个邻域内有一阶连续偏导数, 它们满足  $F(x_0,y_0,u_0,v_0) = 0$  和  $G(x_0,y_0,u_0,v_0) = 0$ , 并且在点  $P_0$  处的雅可比行列式

$$
\stackrel {.} {J} = \frac {\partial (F , G)}{\partial (u , v)}
$$

不为零, 则方程组  $\left\{ \begin{array}{l} F(x,y,u,v) = 0, \\ G(x,y,u,v) = 0 \end{array} \right.$  在点  $P_0$  的某一个邻域内唯一确定一对单值有一阶连续偏导数的两个二元函数  $u = u(x,y)$  和  $v = v(x,y)$ , 满足条件  $u_0 = u(x_0,y_0)$  和  $v_0 = v(x_0,y_0)$ , 并有

$$
\frac {\partial u}{\partial x} = - \frac {1}{J} \frac {\partial (F , G)}{\partial (x , v)}, \quad \frac {\partial v}{\partial x} = - \frac {1}{J} \frac {\partial (F , G)}{\partial (u , x)},
$$

$$
\frac {\partial u}{\partial y} = - \frac {1}{J} \frac {\partial (F , G)}{\partial (y , v)}, \quad \frac {\partial v}{\partial y} = - \frac {1}{J} \frac {\partial (F , G)}{\partial (u , y)}.
$$

不再证明这个定理, 偏导数的推导过程也留给读者.

例8.5.4 设  $\left\{ \begin{array}{ll} xu - yv = 0, \\ yu + xv = 1, \end{array} \right.$  求  $\frac{\partial u}{\partial x}, \frac{\partial u}{\partial y}, \frac{\partial v}{\partial x}, \frac{\partial v}{\partial y}$ .

解法一 本题可以直接套用定理8.5.4给出的公式，但在一般情况下，用推导公式的方法计算更为简捷。将公式两边同时对  $x$  求偏导数，得

$$
\left\{ \begin{array}{l l} u + x \frac {\partial u}{\partial x} - y \frac {\partial v}{\partial x} = 0, \\ y \frac {\partial u}{\partial x} + v + x \frac {\partial v}{\partial x} = 0, \end{array} \right.
$$

即

$$
\left\{ \begin{array}{l l} x \frac {\partial u}{\partial x} - y \frac {\partial v}{\partial x} = - u, \\ y \frac {\partial u}{\partial x} + x \frac {\partial v}{\partial x} = - v. \end{array} \right.
$$

解这个关于  $\frac{\partial u}{\partial x}, \frac{\partial v}{\partial x}$  的二元一次方程组可得

$$
\frac {\partial u}{\partial x} = \frac {- u x - v y}{x ^ {2} + y ^ {2}} = - \frac {u x + v y}{x ^ {2} + y ^ {2}}, \quad \frac {\partial v}{\partial x} = \frac {- v x + u y}{x ^ {2} + y ^ {2}} = \frac {u y - v x}{x ^ {2} + y ^ {2}}.
$$

同理可得

$$
\frac {\partial u}{\partial y} = \frac {v x - u y}{x ^ {2} + y ^ {2}}, \quad \frac {\partial v}{\partial y} = - \frac {u x + v y}{x ^ {2} + y ^ {2}}.
$$

解法二 用全微分形式不变性求解, 有时会更简捷. 对方程组中的两个方程的两端求微分, 得

$$
\begin{array}{l} \left\{ \begin{array}{l} u \mathrm {d} x + x \mathrm {d} u - v \mathrm {d} y - y \mathrm {d} v = 0, \\ u \mathrm {d} y + y \mathrm {d} u + v \mathrm {d} x + x \mathrm {d} v = 0, \end{array} \right. \\ \left\{ \begin{array}{l} x \mathrm {d} u - y \mathrm {d} v = - u \mathrm {d} x + v \mathrm {d} y, \\ y \mathrm {d} u + x \mathrm {d} v = - v \mathrm {d} x - u \mathrm {d} y. \end{array} \right. \\ \end{array}
$$

解关于  $\mathrm{du},\mathrm{dv}$  的二元一次方程组，得

$$
\begin{array}{l} \mathrm {d} u = \frac {(- u x - v y) \mathrm {d} x + (v x - u y) \mathrm {d} y}{x ^ {2} + y ^ {2}}, \\ \mathrm {d} v = \frac {(- v x + u y) \mathrm {d} x + (- u x - v y) \mathrm {d} y}{x ^ {2} + y ^ {2}} \\ \end{array}
$$

所以

$$
\begin{array}{l} \frac {\partial u}{\partial x} = - \frac {u x + v y}{x ^ {2} + y ^ {2}}, \quad \frac {\partial u}{\partial y} = \frac {v x - u y}{x ^ {2} + y ^ {2}}, \\ \frac {\partial v}{\partial x} = \frac {u y - v x}{x ^ {2} + y ^ {2}}, \quad \frac {\partial v}{\partial y} = - \frac {u x + v y}{x ^ {2} + y ^ {2}}. \\ \end{array}
$$

例8.5.5 设函数  $x = x(u,v), y = y(u,v)$  在点  $(u,v)$  的某一邻域内有连续偏导数, 且  $\frac{\partial(x,y)}{\partial(u,v)} \neq 0$ .

(1) 证明方程组  $\left\{ \begin{array}{ll} x = x(u,v), \\ y = y(u,v) \end{array} \right.$  在点  $(x,y,u,v)$  的某一邻域内唯一确定有连续一阶偏导数的反函数  $u = u(x,y), v = v(x,y)$ .

(2) 求反函数  $u = u(x, y), v = v(x, y)$  对  $x, y$  的偏导数，并证明

$$
\frac {\partial (u , v)}{\partial (x , y)} \cdot \frac {\partial (x , y)}{\partial (u , v)} = 1.
$$

解 为书写方便, 记  $J = \frac{\partial(x,y)}{\partial(u,v)}$ .

(1) 将方程组写成如下形式：

$$
\left\{ \begin{array}{l l} F (x, y, u, v) = x - x (u, v) = 0, \\ G (x, y, u, v) = y - y (u, v) = 0. \end{array} \right.
$$

因为  $\frac{\partial(F,G)}{\partial(u,v)} = \left| \begin{array}{cc} -\frac{\partial x}{\partial u} & -\frac{\partial x}{\partial v}\\ -\frac{\partial y}{\partial u} & -\frac{\partial y}{\partial v} \end{array} \right| = \frac{\partial(x,y)}{\partial(u,v)} = J\neq 0,$  由定理8.5.4即得所要证明的结论.

$$
\frac {\partial u}{\partial x} = - \frac {1}{J} \frac {\partial (F , G)}{\partial (x , v)} = - \frac {1}{J} \left| \begin{array}{l l} 1 & - \frac {\partial x}{\partial v} \\ 0 & - \frac {\partial y}{\partial v} \end{array} \right| = \frac {1}{J} \frac {\partial y}{\partial v}, \tag {2}
$$

$$
\frac {\partial u}{\partial y} = - \frac {1}{J} \frac {\partial (F , G)}{\partial (y , v)} = - \frac {1}{J} \left| \begin{array}{c c} 0 & - \frac {\partial x}{\partial v} \\ 1 & - \frac {\partial y}{\partial v} \end{array} \right| = - \frac {1}{J} \frac {\partial x}{\partial v}.
$$

同理可得

$$
\frac {\partial v}{\partial x} = - \frac {1}{J} \frac {\partial y}{\partial u}, \quad \frac {\partial v}{\partial y} = \frac {1}{J} \frac {\partial x}{\partial u},
$$

$$
\frac {\partial (u , v)}{\partial (x , y)} = \left| \begin{array}{c c} \frac {1}{J} \frac {\partial y}{\partial v} & - \frac {1}{J} \frac {\partial x}{\partial v} \\ - \frac {1}{J} \frac {\partial y}{\partial u} & \frac {1}{J} \frac {\partial x}{\partial u} \end{array} \right| = \frac {1}{J ^ {2}} \left(\frac {\partial x}{\partial u} \frac {\partial y}{\partial v} - \frac {\partial x}{\partial v} \frac {\partial y}{\partial u}\right) = \frac {1}{J ^ {2}} J = \frac {1}{J}.
$$

所以

$$
\frac {\partial (u , v)}{\partial (x , y)} \cdot \frac {\partial (x , y)}{\partial (u , v)} = 1.
$$

隐函数存在定理可以推广到更一般的由  $m$  个  $n + m$  元方程组成的方程组的情形, 此时在一定条件下可以确定  $m$  个  $n$  元函数.

例8.5.6 设  $\left\{ \begin{array}{l}x = -u^2 +v + z,\\ y = u + vz, \end{array} \right.$  求  $\frac{\partial u}{\partial x},\frac{\partial v}{\partial x},\frac{\partial u}{\partial z}.$

解 本题两个方程五个变量, 题目隐含要求确定  $u, v$  是  $x, y, z$  的函数. 利用全微分一阶形式的不变性, 每个方程两边求全微分, 得

$$
\left\{ \begin{array}{l} \mathrm {d} x = - 2 u \mathrm {d} u + \mathrm {d} v + \mathrm {d} z, \\ \mathrm {d} y = \mathrm {d} u + v \mathrm {d} z + z \mathrm {d} v; \end{array} \right.
$$

整理得

$$
\left\{ \begin{array}{l} 2 u \mathrm {d} u - \mathrm {d} v = - \mathrm {d} x + \mathrm {d} z, \\ \mathrm {d} u + z \mathrm {d} v = \mathrm {d} y - v \mathrm {d} z, \end{array} \right.
$$

解得

$$
\mathrm {d} u = \frac {- z \mathrm {d} x + \mathrm {d} y + (z - v) \mathrm {d} z}{2 u z + 1},
$$

$$
\mathrm {d} v = \frac {\mathrm {d} x + 2 u \mathrm {d} y + (- 2 u v - 1) \mathrm {d} z}{2 u z + 1},
$$

所以

$$
\frac {\partial u}{\partial x} = \frac {- z}{2 u z + 1}, \quad \frac {\partial v}{\partial x} = \frac {1}{2 u z + 1}, \quad \frac {\partial u}{\partial z} = \frac {z - v}{2 u z + 1}.
$$

# 习题 8.5

1. 求下列方程所确定的隐函数的导数或偏导数：

(1)  $\sin y - \mathrm{e}^x - xy^2 = 0$ , 求  $\frac{\mathrm{d}y}{\mathrm{d}x}$ ;

(2)  $\ln \sqrt{x^2 + y^2} = \arctan \frac{y}{x}$ , 求  $\frac{\mathrm{d}^2y}{\mathrm{d}^2x}$ ;

(3)  $z = \mathrm{e}^{xyz}$ , 求  $\frac{\partial z}{\partial x}, \frac{\partial z}{\partial y}$ ;

(4)  $z + \mathrm{e}^z = xy$  ，求  $\frac{\partial^2z}{\partial x\partial y}$

2. 设  $x = x(y, z), y = y(x, z), z = z(x, y)$  都是由方程  $F(x, y, z) = 0$  所确定的具有连续偏导数的函数，证明

$$
\frac {\partial x}{\partial y} \cdot \frac {\partial y}{\partial z} \cdot \frac {\partial z}{\partial x} = - 1.
$$

3. 设函数  $z = z(x, y)$  由方程  $F\left(x + \frac{z}{y}, y + \frac{z}{x}\right) = 0$  所确定，证明

$$
x \frac {\partial z}{\partial x} + y \frac {\partial z}{\partial y} = z - x y.
$$

4. 求由下列方程组所确定的函数的导数或偏导数：

(1)  $\left\{ \begin{array}{ll}z = x^2 +y^2,\\ x^2 +2y^2 +3z^2 = 20, \end{array} \right.$  求  $\frac{\mathrm{d}y}{\mathrm{d}x},\frac{\mathrm{d}z}{\mathrm{d}x};$

(2)  $\left\{ \begin{array}{l} x^2 + y^2 - uv = 0, \\ xy^2 - u^2 + v^2 = 0, \end{array} \right.$  求  $\frac{\partial u}{\partial x}, \frac{\partial u}{\partial y}, \frac{\partial v}{\partial x}, \frac{\partial v}{\partial y};$

(3)  $\left\{ \begin{array}{ll}u = f(u x,v + y),\\ v = g(u - x,v^{2}y), \end{array} \right.$  其中  $f,g$  有一阶连续偏导数，求  $\frac{\partial u}{\partial x},\frac{\partial v}{\partial x}$

5. 设  $y = f(x, t)$ ,  $F(x, y, t) = 0$ , 其中  $f, F$  有连续一阶偏导数, 证明

$$
\frac {\mathrm {d} y}{\mathrm {d} x} = \frac {f _ {x} F _ {t} - f _ {t} F _ {x}}{F _ {t} + f _ {t} F _ {y}}.
$$

# 8.6 方向导数和梯度

# 8.6.1 方向导数

我们知道二元函数  $z = f(x,y)$  的偏导数是函数对自变量的变化率, 变化发生在与坐标轴平行的直线上. 但在实际问题中, 有时要讨论函数沿某一方向或任意方向的变化率, 例如预报某地的风向或风力就必须知道气压在该处沿各方向的变化率.

设  $z = f(x,y)$  在点  $P_0(x_0,y_0)$  的某一邻域内有定义, 过  $P_0$  有一条射线, 其方向是  $l$  (设从  $x$  轴正向到  $l$  的转角是  $\alpha$ ), 在射线上任取一点  $P$ . 一般变化率是函数增量与自变量增量之比的极限, 自然想到沿  $l$  方向的变化率应当是比值  $\frac{f(P) - f(P_0)}{P_0P}$  当  $P$  趋于  $P_0$  时的极限 (其中  $P_0P$  是两点间的距离). 设射线的参数方程为

$$
\left\{ \begin{array}{l} x = x _ {0} + t \cos \alpha , \\ y = y _ {0} + t \sin \alpha \end{array} \right. (t > 0),
$$

则  $PP_0 = t$  ，所以

$$
\frac {f (P) - f \left(P _ {0}\right)}{P _ {0} P} = \frac {f \left(x _ {0} + t \cos \alpha , y _ {0} + t \sin \alpha\right) - f \left(x _ {0} , y _ {0}\right)}{t}.
$$

如果当  $t \to 0^+$  时, 上式极限存在, 就称此极限值为  $z = f(x,y)$  在  $P_0$  处沿  $l$  的方向导数, 记作  $\left.\frac{\partial z}{\partial l}\right|_{\substack{x = x_0 \\ y = y_0}}$  (或记作  $\left.\frac{\partial z}{\partial l}\right|_{(x_0,y_0)}$ ,  $\left.\frac{\partial f(x_0,y_0)}{\partial l}\right)$ , 即

$$
\left. \frac {\partial z}{\partial l} \right| _ {x = x _ {0}} = \lim  _ {y = y _ {0}} \frac {f (x _ {0} + t \cos \alpha , y _ {0} + t \sin \alpha) - f (x _ {0} , y _ {0})}{t}.
$$

当  $(x_0,y_0)$  为区域内任意点  $(x,y)$  时，有

$$
\frac {\partial z}{\partial l} = \frac {\partial f}{\partial l} = \lim  _ {t \rightarrow 0 ^ {+}} \frac {f (x + t \cos \alpha , y + t \sin \alpha) - f (x , y)}{t}.
$$

注意这里是单侧极限, 与偏导数有所区别. 当偏导数存在时, 若取  $l_{1} = (1,0)$  是  $\pmb{x}$  轴正方向, 则有

$$
\frac {\partial f}{\partial l _ {1}} = \lim  _ {t \rightarrow 0 ^ {+}} \frac {f (x + t , y) - f (x , y)}{t} = \frac {\partial f}{\partial x};
$$

当取  $l_{2} = (-1,0)$  为  $x$  轴负方向，有

$$
\frac {\partial f}{\partial l _ {2}} = \lim _ {t \to 0 ^ {+}} \frac {f (x - t , y) - f (x , y)}{t} = - \frac {\partial f}{\partial x}.
$$

同样, 沿  $y$  轴正方向的方向导数为  $\frac{\partial f}{\partial y}$ , 沿  $y$  轴负方向的方向导数为  $-\frac{\partial f}{\partial y}$ .

注意一个函数的方向导数存在时, 偏导数不一定存在. 例如函数  $z = \sqrt{x^2 + y^2}$ , 不难验证在  $(0,0)$  点沿任何方向的方向导数都是 1, 但该函数在  $(0,0)$  点的偏导数不存在 (该函数的图像是顶点在原点圆锥面, 从几何上看单侧的方向导数可以有, 但偏导数却不存在. 见 8.2 节中例子).

# 8.6.2 方向导数的计算

上述例子说明, 方向导数存在时偏导数不一定存在, 更不能保证可微. 可见, 可微不是方向导数存在的必要条件, 而下面定理指出, 可微是方向导数存在的充分条件.

定理8.6.1 设函数  $z = f(x,y)$  在点  $P_{0}(x_{0},y_{0})$  可微,  $\pmb{l}$  为一非零向量,  $\pmb{e}_{l} = (\cos \alpha ,\sin \alpha)$  是与  $\pmb{l}$  同方向的单位向量, 则函数  $f(x,y)$  在点  $P_{0}$  沿方向  $\pmb{l}$  的方向导数存在, 且有

$$
\frac{\partial f}{\partial l}\bigg|_{\substack{x = x_{0}\\ y = y_{0}}} = f_{x}(x_{0},y_{0})\cos \alpha +f_{y}(x_{0}  ,y_{0})\sin \alpha .
$$

证 因为  $f(x, y)$  在  $P_{0}$  可微, 所以

$$
f (x _ {0} + \Delta x, y _ {0} + \Delta y) - f (x _ {0}, y _ {0}) = f _ {x} (x _ {0}, y _ {0}) \Delta x + f _ {y} (x _ {0}, y _ {0}) \Delta y + o (\rho).
$$

取  $\Delta x = t\cos \alpha, \Delta y = t\sin \alpha,$  则

$$
\begin{array}{l} \lim  _ {t \rightarrow 0 ^ {+}} \frac {f (x _ {0} + t \cos \alpha , y _ {0} + t \sin \alpha) - f (x _ {0} , y _ {0})}{t} \\ = \lim  _ {t \rightarrow 0 ^ {+}} \frac {f _ {x} \left(x _ {0} , y _ {0}\right) t \cos \alpha + f _ {y} \left(x _ {0} , y _ {0}\right) t \sin \alpha + o (t)}{t} \\ = f _ {x} \left(x _ {0}, y _ {0}\right) \cos \alpha + f _ {y} \left(x _ {0}, y _ {0}\right) \sin \alpha , \\ \end{array}
$$

即  $f(x,y)$  在点  $P_0$  沿  $\pmb{l}$  的方向导数存在，且

$$
\frac{\partial f}{\partial l}\bigg|_{\substack{x = x_{0}\\ y = y_{0}}} = f_{x}(x_{0},y_{0})\cos \alpha +f_{y}(x_{0},y_{0})\sin \alpha .
$$

方向导数的定义和计算公式可以推广到三元及三元以上的函数, 下面以三元函数为例.

设  $\pmb{l}$  为空间的非零向量，  $\pmb{e_l} = (\cos \alpha ,\cos \beta ,\cos \gamma)$  是与  $\pmb{l}$  同方向的单位向量， $u = f(x,y,z)$  在点  $P(x,y,z)$  处沿  $\pmb{l}$  的方向导数为

$$
\frac {\partial u}{\partial l} = \lim  _ {t \rightarrow 0 ^ {+}} \frac {f (x + t \cos \alpha , y + t \cos \beta , z + t \cos \beta) - f (x , y , z)}{t}.
$$

如果  $u = f(x,y,z)$  在点  $P$  可微, 则

$$
\frac {\partial u}{\partial l} = f _ {x} (x, y, z) \cos \alpha + f _ {y} (x, y, z) \cos \beta + f _ {z} (x, y, z) \cos \gamma .
$$

例8.6.1 求  $z = f(x, y) = xy^2 - 4y$  在点  $P(2, -1)$  处沿从点  $P$  到点  $Q(3,1)$  的方向的方向导数.

解  $f_{x} = y^{2},\quad f_{y} = 2xy - 4,\quad f_{x}(2, - 1) = 1,\quad f_{y}(2, - 1) = -8,$

$$
l = \overrightarrow {P Q} \dot {=} (1, 2), \quad e _ {l} = \left(\frac {1}{\sqrt {5}}, \frac {2}{\sqrt {5}}\right),
$$

$$
\begin{array}{l} \left. \frac {\partial z}{\partial l} \right| _ {(2, - 1)} = \left. \frac {\partial f}{\partial x} \right| _ {(2, - 1)} \cos \alpha + \left. \frac {\partial f}{\partial y} \right| _ {(2, - 1)} \sin \alpha = 1 \times \frac {1}{\sqrt {5}} + (- 8) \times \frac {2}{\sqrt {5}} \\ = - \frac {1 5}{\sqrt {5}} = - 3 \sqrt {5}. \\ \end{array}
$$

例8.6.2 求  $u = x^{2}y + y^{2}z + z^{2}x$  在点  $M(1,1,1)$  处沿方向  $\pmb{l} = (1, - 2,1)$  的方向导数.

解  $u_{x} = 2xy + z^{2},\quad u_{y} = x^{2} + 2yz,\quad u_{z} = y^{2} + 2zx,$

$$
u _ {x} (1, 1, 1) = 3, \quad u _ {y} (1, 1, 1) = 3, \quad u _ {z} (1, 1, 1) = 3, \quad e _ {l} = \left(\frac {1}{\sqrt {6}}, - \frac {2}{\sqrt {6}}, \frac {1}{\sqrt {6}}\right),
$$

$$
\begin{array}{l} \left. \frac {\partial u}{\partial l} \right| _ {(1, 1, 1)} = \left. \frac {\partial f}{\partial x} \right| _ {(1, 1, 1)} \cos \alpha + \left. \frac {\partial f}{\partial y} \right| _ {(1, 1, 1)} \cos \beta + \left. \frac {\partial f}{\partial z} \right| _ {(1, 1, 1)} \cos \gamma \\ = 3 \times \frac {1}{\sqrt {6}} + 3 \times \left(- \frac {2}{\sqrt {6}}\right) + 3 \times \frac {1}{\sqrt {6}} = 0. \\ \end{array}
$$

# 8.6.3 梯度

函数在给定处沿不同方向的方向导数一般来说是不一样的, 那么沿什么方向的方向导数最大呢?

事实上，二元函数方向导数的计算公式可以表示成两个向量的数量积的形式：

$$
\begin{array}{l} \frac {\partial f}{\partial l} = f _ {x} (x, y) \cos \alpha + f _ {y} (x, y) \sin \alpha \\ = \left(f _ {x} (x, y), f _ {y} (x, y)\right) \cdot (\cos \alpha , \sin \alpha) = \left(f _ {x} (x, y), f _ {y} (x, y)\right) \cdot e _ {l} \\ = \left| \left(f _ {x} (x, y), f _ {y} (x, y)\right) \right| \cdot \left| e _ {l} \right| \cdot \cos \left\langle \left(f _ {x} (x, y), f _ {y} (x, y)\right), e _ {l} \right\rangle . \\ \end{array}
$$

显然当  $\langle (f_x(x,y),f_y(x,y)),e_l\rangle = 0$  时方向导数的值最大，即  $\pmb{l}$  与向量  $(f_{x}(x,y)$ $f_{y}(x,y))$  的方向一致时值最大.称向量  $(f_{x}(x,y),f_{y}(x,y))$  为函数  $f(x,y)$  在点  $P(x,y)$  处的梯度，记作grad  $f(x,y)$  或  $\nabla f(x,y)$  (也可简记为grad或  $\nabla f$  )，即

$$
\operatorname {g r a d} f (x, y) = \nabla f (x, y) = f _ {x} (x, y) \mathbf {i} + f _ {y} (x, y) \mathbf {j}.
$$

利用梯度的记号, 方向导数的计算公式可以写成

$$
\frac {\partial f}{\partial l} = \nabla f (x, y) \cdot e _ {l} = | \nabla f (x, y) | | e _ {l} | \cos \langle \nabla f (x, y), e _ {l} \rangle .
$$

当  $l$  与梯度方向一致时, 相应的方向导数值最大, 为梯度的模  $|\nabla f(x,y)|$ , 梯度方向是在点  $(x,y)$  函数值增长最快的方向; 当  $l$  与梯度方向相反时, 相应的方向导数值最小, 为梯度模的相反数  $-|\nabla f(x,y)|$ , 负梯度方向是在点  $(x,y)$  函数值下降最快的方向.

对三元或更多个变量的多元函数, 也可引入梯度向量的概念. 例如对三元函数  $u = f(x,y,z)$ , 可把向量  $(f_x(x,y,z),f_y(x,y,z),f_z(x,y,z))$  称为这个三元函数的梯度, 记为  $\operatorname{grad} f$  或  $\nabla f$ , 即

$$
\nabla f (x, y, z) = \frac {\partial f}{\partial x} \boldsymbol {i} + \frac {\partial f}{\partial y} \boldsymbol {j} + \frac {\partial f}{\partial z} \boldsymbol {k}.
$$

也可将  $f$  的方向导数计算写成向量形式：

$$
\frac {\partial f}{\partial \boldsymbol {l}} = \nabla \dot {f} \cdot \boldsymbol {e} _ {l}.
$$

例8.6.3 计算  $\operatorname{grad} \frac{1}{x^2 + y^2}$ .

解 令  $f(x, y) = \frac{1}{x^2 + y^2}$ ，则  $f_x = -\frac{2x}{(x^2 + y^2)^2}, f_y = -\frac{2y}{(x^2 + y^2)^2}$ ，所以

$$
\operatorname {g r a d} f = - \frac {2 x}{(x ^ {2} + y ^ {2}) ^ {2}} i - \frac {2 y}{(x ^ {2} + y ^ {2}) ^ {2}} j.
$$

例8.6.4 设  $f(x,y,z) = x\sin (yz)$  ，求：

(1)  $f$  的梯度；(2) 在点  $(1,3,0)$  沿方向  $\pmb{l} = \pmb{i} + 2\pmb{j} - \pmb{k}$  的方向导数

解 (1) 因为  $f_{x} = \sin(yz)$ ,  $f_{y} = xz\cos(yz)$ ,  $f_{z} = xy\cos(yz)$ , 所以

$$
\operatorname {g r a d} f = (\sin (y z), x z \cos (y z), x y \cos (y z));
$$

(2) 在点  $(1,3,0)$  处,  $\nabla f(1,3,0) = (0,0,3)$ ,  $e_l = \left(\frac{1}{\sqrt{6}}, \frac{2}{\sqrt{6}}, -\frac{1}{\sqrt{6}}\right)$ , 所以

$$
\begin{array}{l} \frac {\partial f (1 , 3 , 0)}{\partial l} = \nabla f (1, 3, 0) \cdot \boldsymbol {e} _ {l} = (0, 0, 3) \cdot \left(\frac {1}{\sqrt {6}}, \frac {2}{\sqrt {6}}, - \frac {1}{\sqrt {6}}\right) \\ = 3 \left(- \frac {1}{\sqrt {6}}\right) = - \frac {\sqrt {6}}{2}. \\ \end{array}
$$

一般来说, 二元函数  $z = f(x,y)$  在空间是一个曲面, 这个曲面被平面  $z = c$  所截得的曲线  $L$  的方程为

$$
\left\{ \begin{array}{l l} z = f (x, y), \\ z = c. \end{array} \right.
$$

这条曲线在  $xOy$  平面上的投影是一条平面曲线  $L^{*}$ , 它在  $xOy$  平面直角坐标系上的方程是

$$
f (x, y) = c.
$$

曲线  $L^{*}$  上任一点的函数值都是  $c$ , 因此称平面曲线  $L^{*}$  是函数  $z = f(x, y)$  的等高线.

在等高线  $f(x,y) = c$  上任一点  $P(x,y)$  处的法线斜率为

$$
- \frac {1}{\frac {\mathrm {d} y}{\mathrm {d} x}} = - \frac {1}{\left(- \frac {f _ {x}}{f _ {y}}\right)} = \frac {f _ {y}}{f _ {x}},
$$

因此  $(f_{x},f_{y})$  为法线的方向．由此可见，  $z = f(x,y)$  在点  $(x,y)$  的梯度方向与过点  $P$  的等高线  $f(x,y) = c$  在这点的法线方向的一个方向相同，并且梯度方向是从数值较低的等高线指向数值较高的等高线(图8.8).

对于三元函数  $u = f(x,y,z)$  ，如果引进曲面  $f(x,y,z) = c$  为函数  $u = f(x,y,z)$  的等量面的概念，可得  $u = f(x,y,z)$  在点  $P(x,y,z)$  的梯度方向与过点  $P$  的等量面  $f(x,y,z) = c$  上这点的法线的一个方向相同，是从数值较低的等量面指向数值较高的等量面.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/4239961443fa523c835d65e88ebfb5d38fa5dbea1436f30a12c7beeca719cee3.jpg)



图8.8


# 习题 8.6

1. 求函数  $z = \ln (x + y)$  在点 (1,2) 处沿从点 (1,2) 到点  $(2, 2 + \sqrt{3})$  的方向导数.

2. 求下列函数在指定点沿指定方向  $l$  的方向导数：

(1)  $z = x\arctan \frac{y}{x}, P(1,1), l = (2,1)$ ;

(2)  $u = \mathrm{e}^x\cos yz,\quad P(0,1,0),\quad l = (2,1, - 2);$

(3)  $u = \ln r$  ，其中  $r = \sqrt{x^2 + y^2 + z^2}$  ，  $P(3,4,12)$  ，  $\pmb {l} = (3,6, - 2)$

3. 求下列函数在指定点的梯度：

(1)  $f(x,y) = \ln \left(x^{2} + xy + y^{2}\right)$ ,  $P(1, - 1)$ ;

(2)  $f(x,y,z) = x^{2} + 2y^{2} + 3z^{2} + xy + 3x - 2y - 6z,\quad P(1,1,1).$

4. 求函数  $f(x, y) = x^{2} - xy + y^{2}$  在点  $P_{0}(1, 1)$  处的最大方向导数

# 8.7 多元函数微分学的几何应用

# 8.7.1 空间曲线的切线和法平面

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/c72471e81b2797578280834bef13c9671d79f6f20f6e60cd2d0e2ce1ef8d1dfc.jpg)



图8.9


设  $\Gamma$  是空间一条曲线,  $M_0$  是  $\Gamma$  上的一个定点,  $M$  是  $\Gamma$  上任意一点, 过  $M_0$  和  $M$  的直线  $M_0M$  称为曲线  $\Gamma$  的割线. 当动点  $M$  沿曲线  $\Gamma$  趋于定点  $M_0$  时, 如果割线  $M_0M$  存在极限位置  $M_0T$ , 则称直线  $M_0T$  为曲线  $\Gamma$  在点  $M_0$  处的切线, 过点  $M_0$  且与切线  $M_0T$  垂直的平面  $\pi$  称为曲线  $\Gamma$  在点  $M_0$  的法平面 (图8.9).

下面就不同形式的曲线方程来建立切线与法平面的方程.

1. 空间曲线  $\Gamma$  为参数方程  $x = x(t)$ ,  $y = y(t)$ ,  $z = z(t)$

假设这三个函数都可导, 点  $M_0(x_0,y_0,z_0) \in \Gamma$  对应于参数  $t = t_0$ , 动点  $M(x,y,z)$  对应于参数  $t = t_0 + \Delta t$ , 则

$$
\overrightarrow {M _ {0} M} = (x - x _ {0}, y - y _ {0}, z - z _ {0}) = (\Delta x, \Delta y, \Delta z),
$$

$\Delta t \neq 0$ , 故  $\left(\frac{\Delta x}{\Delta t}, \frac{\Delta y}{\Delta t}, \frac{\Delta z}{\Delta t}\right)$  也是割线  $M_0M$  的方向向量. 当  $M$  沿曲线  $\Gamma$  趋于  $M_0$  时,  $\Delta t \to 0$ , 割线  $M_0M$  方向向量的极限为直线  $M_0T$  的方向向量, 称为切向量, 记为  $\pmb{s}$ , 即

$$
s = \left(x ^ {\prime} \left(t _ {0}\right), y ^ {\prime} \left(t _ {0}\right), z ^ {\prime} \left(t _ {0}\right)\right).
$$

由第7章知识得到，曲线  $\Gamma$  在点  $M_0$  的切线  $M_0T$  的方程为

$$
\frac {x - x _ {0}}{x ^ {\prime} (t _ {0})} = \frac {y - y _ {0}}{y ^ {\prime} (t _ {0})} = \frac {z - z _ {0}}{z ^ {\prime} (t _ {0})};
$$

曲线  $\Gamma$  在点  $M_0$  的法平面的方程为

$$
x ^ {\prime} (t _ {0}) (x - x _ {0}) + y ^ {\prime} (t _ {0}) (y - y _ {0}) + z ^ {\prime} (t _ {0}) (z - z _ {0}) = 0.
$$

例8.7.1 求曲线  $x = t, y = t^2, z = t^3$  在点  $(1, 1, 1)$  处的切线及法平面方程

解 因为  $x_{t}^{\prime} = 1, y_{t}^{\prime} = 2t, z_{t}^{\prime} = 3t^{2}$ , 点  $(1,1,1)$  对应的参数  $t = 1$ , 所以  $s = (1,2,3)$ , 切线方程为

$$
\frac {x - 1}{1} = \frac {y - 1}{2} = \frac {z - 1}{3},
$$

法平面方程为  $(x - 1) + 2(y - 1) + 3(z - 1) = 0$  ，即

$$
x + 2 y + 3 z - 6 = 0.
$$

2. 空间曲线  $\Gamma$  的方程为  $y = y(x)$ ,  $z = z(x)$

假设这两个函数都可导，点  $M_0(x_0,y_0,z_0)\in \Gamma$  对应于  $x = x_0$  .取  $\pmb{x}$  为参数，则曲线的参数方程为

$$
x = x, \quad y = y (x), \quad z = z (x).
$$

由情形1的结论, 曲线在点  $M_0$  的切向量为  $(1,y'(x_0),z'(x_0))$ , 切线方程为

$$
\frac {x - x _ {0}}{1} = \frac {y - y _ {0}}{y ^ {\prime} (x _ {0})} = \frac {z - z _ {0}}{z ^ {\prime} (x _ {0})},
$$

法平面方程为

$$
(x - x _ {0}) + y ^ {\prime} (x _ {0}) (y - y _ {0}) + z ^ {\prime} (x _ {0}) (z - z _ {0}) = 0.
$$

3. 空间曲线  $\Gamma$  的方程为  $\left\{ \begin{array}{ll} F(x,y,z) = 0 \\ G(x,y,z) = 0 \end{array} \right.$

设函数  $F(x,y,z)$  ，  $G(x,y,z)$  都有一阶连续偏导数，点  $M_0(x_0,y_0,z_0)\in \Gamma$  ，在点 $M_0$  处雅可比行列式

$$
m = \frac {\partial (F , G)}{\partial (y , z)} \left| _ {M _ {0}} \right., \quad n = \frac {\partial (F , G)}{\partial (z , x)} \left| _ {M _ {0}} \right., \quad p = \frac {\partial (F , G)}{\partial (x , y)} \left| _ {M _ {0}} \right.
$$

不全为零.此处用  $\frac{\partial(F,G)}{\partial(y,z)}\bigg|_{M_0}$  表示雅可比行列式  $\left| \begin{array}{ll}F_y & F_z\\ G_y & G_z \end{array} \right|$  在点  $M_0$  处的值，后两个类似.

不妨设  $m = \frac{\partial(F,G)}{\partial(y,z)}\neq 0,$  ，由隐函数存在定理，所给方程组在  $M_0$  的某一个邻域内唯一确定一对单值有连续一阶导数的函数  $y = y(x)$  和  $z = z(x)$  ，且有

$$
y ^ {\prime} (x _ {0}) = - \frac {\left. \frac {\partial (F , G)}{\partial (x , z)} \right| _ {M _ {0}}}{\left. \frac {\partial (F , G)}{\partial (y , z)} \right| _ {M _ {0}}} = \frac {\left. \frac {\partial (F , G)}{\partial (z , x)} \right| _ {M _ {0}}}{\left. \frac {\partial (F , G)}{\partial (y , z)} \right| _ {M _ {0}}} = \frac {n}{m},
$$

$$
z ^ {\prime} (x _ {0}) = - \frac {\left. \frac {\partial (F , G)}{\partial (y , x)} \right| _ {M _ {0}}}{\left. \frac {\partial (F , G)}{\partial (y , z)} \right| _ {M _ {0}}} = \frac {\left. \frac {\partial (F , G)}{\partial (x , y)} \right| _ {M _ {0}}}{\left. \frac {\partial (F , G)}{\partial (y , z)} \right| _ {M _ {0}}} = \frac {p}{m}.
$$

将曲线看成参数方程  $x = x, y = y(x), z = z(x)$ ，则曲线  $\Gamma$  在  $M_0$  处的切向量为

$$
\left(1, y ^ {\prime} \left(x _ {0}\right), z ^ {\prime} \left(x _ {0}\right)\right) = \left(1, \frac {n}{m}, \frac {p}{m}\right).
$$

一般取切向量  $\pmb{s} = (m,n,p)$ , 可得切线方程为

$$
{\frac {x - x _ {0}}{m}} = {\frac {y - y _ {0}}{n}} = {\frac {z - z _ {0}}{p}},
$$

法平面方程为

$$
m (x - x _ {0}) + n (y - y _ {0}) + p (z - z _ {0}) = 0.
$$

$m, n, p$  中任何一个不为零都可得到同样结论

例8.7.2 求曲线  $x^{2} + y^{2} + z^{2} = 6$  ，  $x + y + z = 0$  在点  $(1, -2, 1)$  处的切线和法平面方程

解  $F(x,y,z) = x^{2} + y^{2} + z^{2} - 6,\quad G(x,y,z) = x + y + z,\quad M_{0}(1, - 2,1),$

$$
\begin{array}{l} m = \left| \begin{array}{c c} 2 y & 2 z \\ 1 & 1 \end{array} \right| _ {M _ {0}} = 2 \times (- 2) - 2 = - 6, \quad n = \left| \begin{array}{c c} 2 z & 2 x \\ 1 & 1 \end{array} \right| _ {M _ {0}} = 2 - 2 = 0, \\ p = \left| \begin{array}{c c} 2 x & 2 y \\ 1 & 1 \end{array} \right| _ {M _ {0}} = 2 - 2 \times (- 2) = 6, (m, n, p) = (- 6, 0, 6). \\ \end{array}
$$

取切向量  $s = (1,0, - 1)$  ，得切线方程为

$$
\frac {x - 1}{1} = \frac {y + 2}{0} = \frac {z - 1}{- 1};
$$

法平面方程为  $(x - 1) - (z - 1) = 0$ ，即  $x - z = 0$

# 8.7.2 曲面的切平面与法线

我们就不同形式的曲面方程来讨论曲面的切平面与法线

1. 曲面  $\Sigma$  的方程为  $F(x, y, z) = 0$

设点  $M_0(x_0,y_0,z_0)\in \Sigma$  ，函数  $F(x,y,z)$  的一阶偏导数在该点连续且不同时为零.在曲面  $\boldsymbol{\Sigma}$  上，过点  $M_0$  作一条曲线  $\Gamma$  .设  $\Gamma$  的参数方程为

$$
x = x (t), \quad y = y (t), \quad z = z (t).
$$

$M_0(x_0,y_0,z_0)$  对应参数  $t = t_0$  ，并且  $x^{\prime}(t_0),y^{\prime}(t_0),z^{\prime}(t_0)$  不全为零，则这条曲线的切线方程为

$$
\frac {x - x _ {0}}{x ^ {\prime} (t _ {0})} = \frac {y - y _ {0}}{y ^ {\prime} (t _ {0})} = \frac {z - z _ {0}}{z ^ {\prime} (t _ {0})}.
$$

因为曲线  $\Gamma$  在曲面  $\Sigma$  上, 有

$$
f (x (t), y (t), z (t)) \equiv 0.
$$

在恒等式两边对  $t$  求导, 得  $F_{x}x_{t}^{\prime} + F_{y}y_{t}^{\prime} + F_{z}z_{t}^{\prime} = 0$ . 在点  $M_0$  有

$$
F _ {x} \left(x _ {0}, y _ {0}, z _ {0}\right) x _ {t} ^ {\prime} \left(t _ {0}\right) + F _ {y} \left(x _ {0}, y _ {0}, z _ {0}\right) y _ {t} ^ {\prime} \left(t _ {0}\right) + F _ {z} \left(x _ {0}, y _ {0}, z _ {0}\right) z _ {t} ^ {\prime} \left(t _ {0}\right) = 0.
$$

记  $\pmb{n} = (F_{x}(x_{0},y_{0},z_{0}),F_{y}(x_{0},y_{0},z_{0}),F_{z}(x_{0},y_{0},z_{0}))$ $\pmb {s} = (x^{\prime}(t_0),y^{\prime}(t_0),z^{\prime}(t_0))$  ，上式可写成

$$
\boldsymbol {n} \cdot \boldsymbol {s} = 0.
$$

$\pmb{s}$  是曲线  $\Gamma$  的切向量, 曲线  $\Gamma$  可以是曲面上经过  $M_0$  的任一条曲线, 由此可得曲面上所有经过  $M_0$  的曲线的切向量都与  $\pmb{n}$  垂直, 这些切向量在同一个平面上, 称这个平面为曲面  $\Sigma$  在点  $M_0$  的切平面, 平面法向量为  $\pmb{n}$  (图8.10). 过点  $M_0$  垂直于切平面的直线称为曲面  $\Sigma$  在点  $M_0$  的法线. 由此可得曲面  $\Sigma$  的切平面方程是

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/8808d73b01d1fb976ca4450246353ab5517d35baeb94336f59f984746ad62895.jpg)



图8.10


$$
F _ {x} \left(x _ {0}, y _ {0}, z _ {0}\right) \left(x - x _ {0}\right) + F _ {y} \left(x _ {0}, y _ {0}, z _ {0}\right) \left(y - y _ {0}\right) + F _ {z} \left(x _ {0}, y _ {0}, z _ {0}\right) \left(z - z _ {0}\right) = 0;
$$

法线方程是

$$
\frac {x - x _ {0}}{F _ {x} \left(x _ {0} , y _ {0} , z _ {0}\right)} = \frac {y - y _ {0}}{F _ {y} \left(x _ {0} , y _ {0} , z _ {0}\right)} = \frac {z - z _ {0}}{F _ {z} \left(x _ {0} , y _ {0} , z _ {0}\right)}.
$$

可以看出曲面  $F(x,y,z) = 0$  在点  $M_0$  的法向量  $\pmb{n}$  就是函数  $F(x,y,z)$  在点  $M_0$  的梯度方向.

例8.7.3 求椭球面  $\frac{x^2}{a^2} + \frac{y^2}{b^2} + \frac{z^2}{c^2} = 1$  在其上一点  $M_0(x_0, y_0, z_0)$  处的切平面方程和法线方程.

解  $F(x,y,z) = \frac{x^2}{a^2} +\frac{y^2}{b^2} +\frac{z^2}{c^2} -1,\nabla F(x,y,z) = \left(\frac{2x}{a^2},\frac{2y}{b^2},\frac{2z}{c^2}\right),$  在点  $M_0$  处取法向量  $\pmb {n} = \left(\frac{x_0}{a^2},\frac{y_0}{b^2},\frac{z_0}{c^2}\right)$  ，切平面方程为

$$
\frac {x _ {0}}{a ^ {2}} (x - x _ {0}) + \frac {y _ {0}}{b ^ {2}} (y - y _ {0}) + \frac {z _ {0}}{c ^ {2}} (z - z _ {0}) = 0.
$$

注意到  $\frac{x_0^2}{a^2} +\frac{y_0^2}{b^2} +\frac{z_0^2}{c^2} = 1,$  上式可化简为

$$
\frac {x _ {0} x}{a ^ {2}} + \frac {y _ {0} y}{b ^ {2}} + \frac {z _ {0} z}{c ^ {2}} = 1.
$$

法线方程为

$$
\frac {x - x _ {0}}{\frac {x _ {0}}{a ^ {2}}} = \frac {y - y _ {0}}{\frac {y _ {0}}{b ^ {2}}} = \frac {z - z _ {0}}{\frac {\tilde {z} _ {0}}{c ^ {2}}}.
$$

# 2. 曲面  $\Sigma$  方程为  $z = f(x, y)$

设点  $M_0(x_0, y_0, z_0) \in \Sigma$ , 其中  $z_0 = f(x_0, y_0)$ , 函数  $f(x, y)$  在  $(x_0, y_0)$  有连续一阶偏导数.

我们把方程写成  $F(x,y,z) = f(x,y) - z = 0,$  根据情形1的结论知，曲面  $\Sigma$  在点  $(x_0,y_0)$  处的法向量为

$$
\boldsymbol {n} = \left(f _ {x} \left(x _ {0}, y _ {0}\right), f _ {y} \left(x _ {0}, y _ {0}\right), - 1\right),
$$

切平面方程为

$$
f _ {x} \left(x _ {0}, y _ {0}\right) \left(x - x _ {0}\right) + f _ {y} \left(x _ {0}, y _ {0}\right) \left(y - y _ {0}\right) - \left(z - z _ {0}\right) = 0,
$$

法线方程为

$$
\frac {x - x _ {0}}{f _ {x} (x _ {0} , y _ {0})} = \frac {y - y _ {0}}{f _ {y} (x _ {0} , \dot {y} _ {0})} = \frac {z - z _ {0}}{- 1}.
$$

例8.7.4 求旋转抛物面  $z = x^{2} + y^{2} - 1$  在点(2,1,4)处的切平面与法线方程

解  $f(x,y) = x^{2} + y^{2} - 1, f_{x} = 2x, f_{y} = 2y,$  在点  $M_0(2,1,4)$  处法向量  $\pmb{n} = (4,2, - 1)$  ，切平面方程为  $4(x - 2) + 2(y - 1) - (z - 4) = 0$  ，即

$$
4 x + 2 y - z - 6 = 0;
$$

法线方程为

$$
\frac {x - 2}{4} = \frac {y - 1}{2} = \frac {z - 4}{- 1}.
$$

# 习题 8.7

1. 求下列曲线在指定点处的切线与法平面方程：

(1)  $x = (t + 1)^2, y = t^3, z = \sqrt{1 + t^2}, (1,0,1)$ ;

(2)  $y^{2} = 2mx, z^{2} = m - x$ ,  $(x_{0}, y_{0}, z_{0})$ ;

(3)  $\left\{ \begin{array}{l}x^{2} + y^{2} + z^{2} = a^{2},\\ x^{2} + y^{2} = ax, \end{array} \right.$  (0,0,a).

2. 求曲线  $x = t, y = t^2, z = t^3$  上的点，使曲线在该点的切线与平面  $x + 2y + z = 4$  平行.

3. 求下列曲面在指定点处的切平面和法线方程：

(1)  $\mathrm{e}^x + xy + z = 3$ , (0,1,2);

(2)  $z = \arctan \frac{y}{x},\cdot \left(1,1,\frac{\pi}{4}\right);$

(3)  $x = \mathrm{e}^{2y - z}$ , (1, 1, 2).

4. 求曲面  $z = \frac{x^2}{2} + y^2$  平行于平面  $2x + 2y - z = 6$  的切平面方程

# 8.8 多元函数的极值及其求法

# 8.8.1 多元函数的极值及最大值、最小值

# 1. 极值

将一元函数的极值的定义推广到多元函数时, 只要将  $x_0$  改为  $P_0$  即可.

定义8.8.1 设多元函数  $f(P)$  在点  $P_0$  的某个邻域  $U(P_0)$  内有定义, 若对任意  $P \in U(P_0)$  有

$$
f (P) \leqslant f (P _ {0}) \quad (\text {或} f (P) \geqslant f (P _ {0})),
$$

则称  $f(P_0)$  为多元函数  $f(P)$  的一个极大值 (或极小值), 并称点  $P_0$  为  $f(P)$  的一个极大值点 (或极小值点).

例如函数  $z = \sqrt{x^2 + y^2}$  在点  $(0,0)$  取到极小值  $z(0,0) = 0$ ，函数  $z = 1 - x^2 - y^2$  在  $(0,0)$  取到极大值  $z(0,0) = 1$ ；函数  $z = xy$  在点  $(0,0)$  既取不到极大值又取不到极小值， $(0,0)$  不是  $z = xy$  的极值点.

在一元函数中, 如果  $y = f(x)$  在  $x = x_0$  取到极值并且  $f'(x)$  存在, 则必有  $f'(x_0) = 0$ , 推广到多元函数则是偏导数为零.

定理8.8.1(必要条件）设函数  $z = f(x,y)$  在点  $(x_0,y_0)$  存在一阶偏导数，且函数在点  $(x_0,y_0)$  处有极值，则

$$
f _ {x} (x _ {0}, y _ {0}) = 0, \quad f _ {y} (x _ {0}, y _ {0}) = 0.
$$

证 函数  $f(x, y)$  在  $(x_0, y_0)$  取到极值, 固定  $y_0$ , 则一元函数  $g(x) = f(x, y_0)$  在  $x = x_0$  也取到极值. 当  $f(x, y)$  在  $(x_0, y_0)$  有一阶偏导数时,  $g(x)$  在  $x = x_0$  可导, 由一元函数取到极值的必要条件, 有

$$
g ^ {\prime} \left(x _ {0}\right) = \frac {\mathrm {d} f (x , y _ {0})}{\mathrm {d} x} \Big | _ {x = x _ {0}} = f _ {x} \left(x _ {0}, y _ {0}\right) = 0.
$$

同理有

$$
f _ {y} (x _ {0}, y _ {0}) = 0.
$$

可将此结论推广到三元及三元以上函数的情况，一般多元函数  $f(P)$  若在点  $P_0$  存在一阶偏导数，并且在  $P_0$  取得极值，则  $f(P)$  在  $P_0$  的一阶偏导数均为零， $\left.\frac{\partial f(P)}{\partial x_i}\right|_{P = P_0} = 0 (i = 1,2,\dots ,n)$ ，即在该点梯度为零， $\nabla f(P_0) = 0$ 。我们称梯度是零的点为驻点。

与一元函数一样, 偏导数存在的极值点一定是驻点, 但驻点不一定是极值点. 例如对于函数  $z = xy$ , 易见  $(0,0)$  是它的驻点, 但不是它的极值点. 如何判别驻点是否为极值点呢?

定理8.8.2(充分条件）设函数  $z = f(x,y)$  在点  $(x_0,y_0)$  的某个邻域内有二阶连续偏导数，又  $f_{x}(x_{0},y_{0}) = 0$  ，  $f_{y}(x_{0},y_{0}) = 0$  记

$$
f _ {x x} \left(x _ {0}, y _ {0}\right) = A, \quad f _ {x y} \left(x _ {0}, y _ {0}\right) = B, \quad f _ {y y} \left(x _ {0}, y _ {0}\right) = C,
$$

则

(1)  $AC - B^2 > 0$  时, 函数有极值, 且  $A < 0$  时有极大值,  $A > 0$  时有极小值;

(2)  $AC - B^2 < 0$  时没有极值;

(3)  $AC - B^2 = 0$  时可能有极值，也可能没有极值

定理的证明放在下一节. 此定理启示人们求二元函数极值时, 可分两步进行:

第一步 利用一阶偏导数等于零求出所有驻点；

第二步 求出驻点的二阶偏导数值, 根据定理8.8.2进行判断

例8.8.1 求函数  $f(x,y) = x^{3} - y^{3} + 3x^{2} + 3y^{2} - 9x$  的极值

解 先解方程组

$$
\left\{ \begin{array}{l} f _ {x} (x, y) = 3 x ^ {2} + 6 x - 9 = 0, \\ f _ {y} (x, y) = - 3 y ^ {2} + 6 y = 0, \end{array} \right.
$$

求出全部驻点为  $(1,0)$ ， $(1,2)$ ， $(-3,0)$ ， $(-3,2)$ 。再求二阶偏导数：

$$
f _ {x x} (x, y) = 6 x + 6, \quad f _ {x y} (x, y) = 0, \quad f _ {y y} (x, y) = - 6 y + 6.
$$

在点  $(1,0)$  处，  $AC - B^2 = 12\times 6 - 0 > 0$  ，  $A = 12 > 0,$  所以函数在  $(1,0)$  有极小值  $f(1,0) = -5;$

在点 (1, 2) 处,  $AC - B^2 = 12 \times (-6) - 0 < 0$ , 所以 (1, 2) 不是极值点;

在点  $(-3,0)$  处，  $AC - B^2 = (-12)\times 6 - 0 <   0$  ，所以  $(-3,0)$  不是极值点；

在点  $(-3,2)$  处， $AC - B^2 = (-12) \times (-6) - 0 > 0$ ， $A = -12 < 0$ ，函数在  $(-3,2)$  有极大值  $f(-3,2) = 31$ .

在偏导数不存在的点, 函数也有可能取得极值, 如函数  $f(x,y) = \sqrt{x^2 + y^2}$  在点 (0,0) 取得极小值, 但在 (0,0) 点偏导数不存在. 故在求函数极值时, 除了考虑驻点外, 还要考虑偏导数不存在的点.

# 2. 最大值与最小值

与一元函数类似, 可以利用函数的极值来求函数的最大值和最小值. 如果多元函数  $f(P)$  在有界闭区域  $\Omega$  上连续, 则在  $\Omega$  上一定有最大值和最小值. 如果  $f(P)$  在

区域  $\Omega$  内部的点  $P$  取到最值, 则该点一定是极值点, 所以可以用下述方法求  $f(P)$  在  $\Omega$  上的最大值与最小值:

(1) 求出  $f(P)$  在  $\Omega$  内部所有的驻点及偏导数不存在的点, 计算这些点上的函数值;

(2) 求出  $f(P)$  在  $\Omega$  边界上的最大值和最小值；

(3) 将上述这些函数值进行比较, 其中最大的就是  $f(P)$  在  $\Omega$  上的最大值, 最小的就是  $f(P)$  在  $\Omega$  上的最小值.

在实际问题中, 区域  $\Omega$  不一定是闭区域, 也不一定有界, 无法利用连续函数在有界闭区域上的性质来判定函数一定有最值. 但是根据实际问题, 如果知道在区域  $\Omega$  上存在最大值 (或最小值), 并且可以判断这个最值在  $\Omega$  内部取到, 那么当  $f(P)$  在  $\Omega$  内部只有唯一驻点时, 就可以肯定该驻点就是函数在  $\Omega$  上的最大值 (或最小值).

例8.8.2 设区域  $D$  由  $x$  轴、 $y$  轴及直线  $x + y = 6$  围成的三角形区域, 求函数  $z = f(x,y) = x^{2}y(4 - x - y)$  在  $D$  上的最大值和最小值.

解 解方程组

$$
\left\{ \begin{array}{l l} f _ {x} (x, y) = 2 x y (4 - x - y) - x ^ {2} y = 0, \\ f _ {y} (x, y) = x ^ {2} (4 - x - y) - x ^ {2} y = 0, \end{array} \right.
$$

得  $f(x,y)$  在  $D$  内的唯一驻点  $(2,1), f(2,1) = 4.$

$D$  的边界如图8.11所示由三条线段  $L_{1}, L_{2}$  和  $L_{3}$  组成.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/53a3edf43c315d1745203cdf035b6771192cfef1059bfa8589ef0bf401ae63a2.jpg)



图8.11


在  $L_{1}$  上，  $y = 0$  ，  $0\leqslant x\leqslant 6,\quad f(x,y)\equiv 0;$

在  $L_{2}$  上，  $x = 0$  ，  $0\leqslant y\leqslant 6,\quad f(x,y)\equiv 0;$

在  $L_{3}$  上， $y = 6 - x, \quad 0 \leqslant x \leqslant 6, \quad z = \varphi(x) = 2x^{3} - 12x^{2},$

$\varphi'(x) = 6x^2 - 24x.$  令  $\varphi'(x) = 0$  得  $x = 0$  或  $x = 4$ .  $\varphi(0) = 0$ ,  $\varphi(4) = -64$ ,  $\varphi(6) = 0$ , 所以  $f(x, y)$  在  $L_3$  上最大值为 0, 最小值为 -64.

所以  $f(x,y)$  在  $D$  上最大值为4，在(2,1)点取到，最小值为-64，在(4,2)取到

例8.8.3 设某工厂要用钢板做一体积为  $V$  的无盖长方形水箱, 怎样选取长、宽、高的尺寸才能使用料最省?

解 设水箱的长、宽、高分别为  $x, y, z$ ，则高  $z = \frac{V}{xy}$ ，水箱的表面积

$$
S (x, y) = x y + 2 (x + y) \frac {V}{x y} = x y + 2 V \left(\frac {1}{y} + \frac {1}{x}\right) \quad (x > 0, y > 0),
$$

问题变为求函数  $S(x,y)$  在区域  $D: x > 0, y > 0$  上的最小值问题. 解方程组

$$
\left\{ \begin{array}{l} S _ {x} = y - \frac {2 V}{x ^ {2}} = 0, \\ S _ {y} = x - \frac {2 V}{y ^ {2}} = 0, \end{array} \right.
$$

得  $D$  内唯一驻点  $x_0 = y_0 = \sqrt[3]{2V}$ . 根据问题的实际意义,  $S(x,y)$  在  $D$  内一定存在最小值, 故可断定  $S(x_0,y_0)$  就是最小值. 所以当长宽都是  $\sqrt[3]{2V}$ , 高为  $\sqrt[3]{\frac{V}{4}}$  时, 水箱用料最省.

# 8.8.2 条件极值与拉格朗日乘数法

上面讨论的极值问题，对于自变量除了限制在定义域内取值外没有其他要求，这种极值称为无条件极值。

在实际问题中, 经常会遇到对自变量增加其他要求的情况, 即自变量除了必须限制在定义域内, 还要受到其他条件的约束, 这种带有约束条件的函数极值称为条件极值. 例如前面的例 8.8.3 可以看成是求  $f(x, y, z) = xy + 2(x + y)z$  在定义域  $x > 0, y > 0, z > 0$  内满足约束条件  $xyz = V$  的条件极值问题.

解决这类问题的基本思想是将条件极值转化为无条件极值来处理

前面例8.8.3的做法是从  $xyz = V$  解出  $z = \frac{V}{xy}$ , 代入  $f(x,y,z)$ , 再求  $s(x,y) = f\left(x,y,\frac{V}{xy}\right) = xy + 2V\left(\frac{1}{x} +\frac{1}{y}\right)$  在定义域  $x > 0, y > 0$  内的无条件极值. 这种方法的实质是将约束条件所确定的隐函数求出来, 但这并非总是可行的. 下面介绍一种有效的求解条件极值的方法——拉格朗日 (Lagrange) 乘数法.

首先从比较简单的三元函数、一个约束条件入手, 找出一般方法.

定理8.8.3 设函数  $f(x,y,z),\varphi (x,y,z)$  在点  $P_{0}(x_{0},y_{0},z_{0})$  的某个邻域内有连续一阶偏导数，  $\nabla \varphi (x_0,y_0,z_0)\neq 0$  若  $P_{0}$  是目标函数  $f(x,y,z)$  在约束条件 $\varphi (x,y,z) = 0$  下的极值点,则存在  $\lambda$  使

$$
\left\{ \begin{array}{l} f _ {x} (x _ {0}, y _ {0}, z _ {0}) + \lambda \varphi_ {x} (x _ {0}, y _ {0}, z _ {0}) = 0, \\ f _ {y} (x _ {0}, y _ {0}, z _ {0}) + \lambda \varphi_ {y} (x _ {0}, y _ {0}, z _ {0}) = 0, \\ f _ {z} (x _ {0}, y _ {0}, z _ {0}) + \lambda \varphi_ {z} (x _ {0}, y _ {0}, z _ {0}) = 0, \end{array} \right.
$$

即

$$
\nabla f (x _ {0}, y _ {0}, z _ {0}) + \lambda \nabla \varphi (x _ {0}, y _ {0}, z _ {0}) = 0.
$$

证 设  $\varphi(x, y, z) = 0$  所确定的曲面为  $\Sigma$ , 则  $P_0 \in \Sigma$ . 设  $\Gamma: x = x(t), y = y(t), z = z(t)$  是  $\Sigma$  上过点  $P_0$  的任意一条光滑曲线, 且  $P_0$  对应  $t_0$ , 则  $f(x(t), y(t), z(t))$

在点  $t_0$  取得极值, 于是有

$$
\frac {\mathrm {d}}{\mathrm {d} t} f (x (t), y (t), z (t)) | _ {t = t _ {0}} = 0,
$$

即

$$
f _ {x} \left(x _ {0}, y _ {0}, z _ {0}\right) x ^ {\prime} \left(t _ {0}\right) + f _ {y} \left(x _ {0}, y _ {0}, z _ {0}\right) y ^ {\prime} \left(t _ {0}\right) + f _ {z} \left(x _ {0}, y _ {0}, z _ {0}\right) z ^ {\prime} \left(t _ {0}\right) = 0.
$$

记  $\dot{s} = (x'(t_0), y'(t_0), z'(t_0))$ , 它是曲线  $\Gamma$  在点  $P_0$  的切向量, 上式可写成

$$
\nabla f (x _ {0}, y _ {0}, z _ {0}) \cdot s = 0.
$$

因为曲线  $\Gamma$  是  $\Sigma$  上任意一条过  $P_0$  的曲线, 所以  $\nabla f(x_0, y_0, z_0)$  垂直于曲面  $\Sigma$  在点  $P_0$  的切平面. 因  $\nabla \varphi(x_0, y_0, z_0)$  是曲面  $\Sigma$  在点  $P_0$  的法向量, 故  $\nabla f(x_0, y_0, z_0)$  与  $\nabla \varphi(x_0, y_0, z_0)$  平行. 又  $\nabla \varphi(x_0, y_0, z_0) \neq 0$ , 所以存在  $\lambda$  使  $\nabla f(x_0, y_0, z_0) = -\lambda \nabla \varphi(x_0, y_0, z_0)$ , 即

$$
\nabla f (x _ {0}, y _ {0}, z _ {0}) + \lambda \nabla \varphi (x _ {0}, y _ {0}, z _ {0}) = 0.
$$

因为  $P_0$  在  $\Sigma$  上,  $P_0$  还应满足  $\varphi(x_0, y_0, z_0) = 0$ , 由此可知  $P_0$  应该是方程组

$$
\left\{ \begin{array}{l} f _ {x} (x, y, z) + \lambda \varphi_ {x} (x, y, z) = 0, \\ f _ {y} (x, y, z) + \lambda \varphi_ {y} (x, y, z) = 0, \\ f _ {z} (x, y, z) + \lambda \varphi_ {z} (x, y, z) = 0, \\ \varphi (x, y, z) = 0 \end{array} \right.
$$

的解. 引进辅助函数

$$
L (x, y, z, \lambda) = f (x, y, z) + \lambda \varphi (x, y, z),
$$

方程组各个方程依次是辅助函数对  $x, y, z, \lambda$  的偏导数，我们称这个辅助函数为拉格朗日函数， $\lambda$  为拉格朗日乘数。

由此我们得到, 若  $P_{0}$  是目标函数  $f(x,y,z)$  在约束条件  $\varphi (x,y,z)$  下的极值点，且  $\nabla \varphi (x_0,y_0,z_0)\neq 0$  时，  $P_{0}$  一定是相应拉格朗日函数

$$
L (x, y, z, \lambda) = f (x, y, z) + \lambda \varphi (x, y, z)
$$

的驻点.

需要注意的是, 条件极值问题并没有完全转化为拉格朗日函数的无约束极值问题, 在判断该可能极值点是否是极值点时, 不能用无约束极值问题的判别方法, 而要根据实际问题的性质来判定.

例8.8.4 在椭球面  $\frac{x^2}{a^2} + \frac{y^2}{b^2} + \frac{z^2}{c^2} = 1 (a > 0, b > 0, c > 0)$  上位于第一卦限的部分求一点  $P$ , 使过点  $P$  的切平面与三个坐标平面所围成的四面体体积最小.

解设  $P$  点坐标为  $(x,y,z)$  ，由例8.7.3知，过  $P$  点的切平面方程为

$$
\frac {x X}{a ^ {2}} + \frac {y Y}{b ^ {2}} + \frac {z Z}{c ^ {2}} = 1,
$$

其中  $x, y, z$  是常量， $X, Y, Z$  为变量。这个平面在三个坐标轴上截距分别为  $\frac{a^2}{x}, \frac{b^2}{y}, \frac{c^2}{z}$ ，从而切平面与三个坐标轴围成的四面体体积为

$$
V = \frac {1}{6} \frac {a ^ {2} b ^ {2} c ^ {2}}{x y z} (x > 0, y > 0, z > 0).
$$

要使  $V$  最小, 只要  $xyz$  最大. 又  $P(x,y,z)$  在椭球面上, 所以约束条件为  $\frac{x^2}{a^2} +\frac{y^2}{b^2} +$ $\frac{z^2}{c^2} = 1,$  ，从而得到拉格朗日函数

$$
L (x, y, z, \lambda) = x y z + \lambda \left(\frac {x ^ {2}}{a ^ {2}} + \frac {y ^ {2}}{b ^ {2}} + \frac {z ^ {2}}{c ^ {2}} - 1\right).
$$

解方程组

$$
\left\{ \begin{array}{l} L _ {x} = y z + \frac {2 \lambda x}{a ^ {2}} = 0, \\ L _ {y} = x z + \frac {2 \lambda y}{b ^ {2}} = 0, \\ L _ {z} = x y + \frac {2 \lambda z}{c ^ {2}} = 0, \\ L _ {\lambda} = \frac {x ^ {2}}{a ^ {2}} + \frac {y ^ {2}}{b ^ {2}} + \frac {z ^ {2}}{c ^ {2}} - 1 = 0, \end{array} \right.
$$

由前三个方程可得  $\frac{x^2}{a^2} = \frac{y^2}{b^2} = \frac{z^2}{c^2}$ , 代入第四个方程可得

$$
x = {\frac {a}{\sqrt {3}}}, \quad y = {\frac {b}{\sqrt {3}}}, \quad z = {\frac {c}{\sqrt {3}}} \quad ({\text {不 必 求 出}} \lambda),
$$

这是问题的唯一可能极值点. 根据问题的实际情况知所求最小体积一定存在, 所以使所求体积最小的点为

$$
P \left(\frac {a}{\sqrt {3}}, \frac {b}{\sqrt {3}}, \frac {c}{\sqrt {3}}\right),
$$

最小体积为

$$
V = \frac {\sqrt {3}}{2} a b c.
$$

我们称利用拉格朗日函数求解条件极值的方法为拉格朗日乘数法, 这种方法对二元函数及一般的  $n$  元函数也适用.

定理8.8.4 设  $n$  元函数  $f(P), \varphi(P)$  在  $P_0$  的某个邻域内有连续一阶偏导数且  $\nabla \varphi(P_0) \neq 0$ . 若  $P_0$  是目标函数  $f(P)$  在约束条件  $\varphi(P) = 0$  下的极值点, 则存在常数  $\lambda$ , 使得

$$
\nabla f (P _ {0}) + \lambda \nabla \varphi (P _ {0}) = 0.
$$

根据定理8.8.4, 在  $\nabla \varphi(P_0) \neq 0$  的条件下, 将求解条件极值可能极值点的问题转化成求相应拉格朗日函数的驻点. 从定理证明过程看, 满足  $\nabla \varphi(P) = 0$ ,  $\varphi(P) = 0$  的点也可能是条件极值点.

例8.8.5 求坐标原点到曲线  $(x - 1)^3 - y^2 = 0$  的最短距离

解 原点到点  $P(x, y)$  的距离  $d = \sqrt{x^2 + y^2}$ , 要  $d$  最小, 只要  $x^2 + y^2$  最小. 又点  $P$  在曲线上, 故  $(x - 1)^3 - y^2 = 0$  是约束条件. 作拉格朗日函数

$$
L (x, y, \lambda) = x ^ {2} + y ^ {2} + \lambda \left((x - 1) ^ {3} - y ^ {2}\right),
$$

解方程组

$$
\left\{ \begin{array}{l} L _ {x} = 2 x + 3 \lambda (x - 1) ^ {2} = 0, \\ L _ {y} = 2 y - 2 \lambda y = 0, \\ L _ {\lambda} = (x - 1) ^ {3} - y ^ {2} = 0, \end{array} \right.
$$

由第二个方程得  $y = 0$  或  $\lambda = 1$ . 将  $y = 0$  代入第三个方程得  $x = 1$ , 但  $x = 1$  不满足第一个方程;  $\lambda = 1$  时第一个方程无解. 所以此方程组无解. 为此我们考虑求解  $\nabla \varphi(P) = 0, \varphi(P) = 0$ , 得

$$
\left\{ \begin{array}{l} \varphi_ {x} = 3 (x - 1) ^ {2} = 0, \\ \varphi_ {y} = - 2 y = 0, \\ \varphi (x, y) = (x - 1) ^ {3} - y ^ {2} = 0, \end{array} \right.
$$

解得  $x = 1, y = 0$ . 由于坐标原点到曲线  $\varphi(x, y) = 0$  的最短距离一定存在, 故最短距离为  $\sqrt{1^2 + 0^2} = 1$ .

拉格朗日乘数法可以推广到一般  $n$  元函数  $f(P)$  和  $m$  个附加条件  $\varphi_{i}(P) = 0$ $(i = 1,2,\dots ,m)$ . 引进拉格朗日函数

$$
L \left(x _ {1}, x _ {2}, \dots , x _ {n}, \lambda_ {1}, \lambda_ {2}, \dots , \lambda_ {m}\right) = f \left(x _ {1}, x _ {2}, \dots , x _ {n}\right) + \sum_ {i = 1} ^ {m} \lambda_ {i} \varphi_ {i} \left(x _ {1}, x _ {2}, \dots , x _ {n}\right),
$$

通过解  $n + m$  个方程形成的方程组

$$
\left\{ \begin{array}{l} {\frac {\partial L}{\partial x _ {1}} = 0, \dots , \frac {\partial L}{\partial x _ {n}} = 0,} \\ {\frac {\partial L}{\partial \lambda_ {1}} = 0, \dots , \frac {\partial L}{\partial \lambda_ {m}} = 0,} \end{array} \right.
$$

找到可能极值点, 再根据实际问题的性质找出极值点.

例8.8.6 求函数  $f(x, y, z) = x + 2y + 3z$  在平面  $x - y + z = 1$  与柱面  $x^2 + y^2 = 1$  的交线上的最大值.

解 本题目标函数为  $f(x,y,z) = x + 2y + 3z$  ，约束条件为  $\varphi_1(x) = x - y + z - 1 = 0, \varphi_2(x) = x^2 + y^2 - 1 = 0.$  建立拉格朗日函数

$$
L (x, y, z, \lambda_ {1}, \lambda_ {2}) = x + 2 y + 3 z + \lambda_ {1} (x - y + z - 1) + \lambda_ {2} (x ^ {2} + y ^ {2} - 1),
$$

解方程组

$$
\left\{ \begin{array}{l} L _ {x} = 1 + \lambda_ {1} + 2 x \lambda_ {2} = 0, \\ L _ {y} = 2 - \lambda_ {1} + 2 y \lambda_ {2} = 0, \\ L _ {z} = 3 + \lambda_ {1} = 0, \\ L _ {\lambda_ {1}} = x - y + z - 1 = 0, \\ L _ {\lambda_ {2}} = x ^ {2} + y ^ {2} - 1 = 0, \end{array} \right.
$$

得

$$
\lambda_ {1} = - 3, x = \frac {2}{\sqrt {2 9}}, y = - \frac {5}{\sqrt {2 9}}, z = 1 - \frac {7}{\sqrt {2 9}},
$$

或

$$
\lambda_ {1} = - 3, x = - \frac {2}{\sqrt {2 9}}, y = \frac {5}{\sqrt {2 9}}, z = 1 + \frac {7}{\sqrt {2 9}},
$$

得到两个可能极值点. 注意到  $\varphi_{1} = 0$  与  $\varphi_{2} = 0$  的交是一有界闭曲线, 函数在交线上一定有最大和最小值, 计算可能极值点相应的函数值得

$$
f \left(\frac {2}{\sqrt {2 9}}, - \frac {5}{\sqrt {2 9}}, 1 - \frac {7}{\sqrt {2 9}}\right) = 3 - \sqrt {2 9},
$$

$$
f \left(- \frac {2}{\sqrt {2 9}}, \frac {5}{\sqrt {2 9}}, 1 + \frac {7}{\sqrt {2 9}}\right) = 3 + \sqrt {2 9}.
$$

可见, 点  $\left(-\frac{2}{\sqrt{29}}, \frac{5}{\sqrt{29}}, 1 + \frac{7}{\sqrt{29}}\right)$  是条件极值问题的最大值点, 最大值为  $3 + \sqrt{29}$ .

# 习题 8.8

1. 求下列函数的极值：

(1)  $f(x,y) = 3xy - x^3 -y^3;$

(2)  $f(x,y) = 3x^{2}y + y^{3} - 3x^{2} - 3y^{2} + 2;$

(3)  $f(x,y) = (1 + \mathrm{e}^{y})\cos x - y\mathrm{e}^{y};$

(4)  $f(x,y) = \mathrm{e}^{x}\cos y.$

2. 求下列函数在有界闭区域  $D$  上的最大值和最小值：

(1)  $f(x,y) = x^{2} + y^{2} + x^{2}y + 4, \quad D = \{(x,y)||x|\leqslant 1, |y|\leqslant 1\}$ ;

(2)  $f(x,y) = 2x^{2} + x + y^{2} - 2,\quad D = \{(x,y)\mid x^{2} + y^{2}\leqslant 4\}$

(3)  $f(x,y) = 1 + xy - x - y,\quad D$  ：由抛物线  $y = x^{2}$  和直线  $y = 4$  所围区域

3. 用拉格朗日乘数法求下列函数  $f$  在附加条件下的最大值和最小值：

(1)  $f(x,y) = \mathrm{e}^{-xy},\quad x^{2} + y^{2} = 1;$

(2)  $f(x,y,z) = xyz$  ，  $x^{2} + 2y^{2} + 3z^{2} = 6;$

(3)  $f(x,y,z,t) = x + y + z + t, \quad x^{2} + y^{2} + z^{2} + t^{2} = 1;$

(4)  $f(x,y) = x + 2y,\quad x + y + z = 1,\quad y^2 +z^2 = 4.$

4. 求表面积为  $12\mathrm{m}^2$  的无盖长方形水箱的最大容积

5. 平面  $x + y + 2z - 2 = 0$  与抛物面  $z = x^2 + y^2$  的交线是一椭圆, 求原点到该椭圆的最长与最短距离.

# *8.9 二元函数的泰勒公式

# 8.9.1 二元函数的泰勒公式

在上册4.3节知, 如果函数  $f(x)$  在  $x_0$  的某个邻域内有  $(n + 1)$  阶导数, 则在此邻域内, 一元函数的  $n$  阶泰勒公式

$$
\begin{array}{l} f (x) = f \left(x _ {0}\right) + f ^ {\prime} \left(x _ {0}\right) \left(x - x _ {0}\right) + \frac {f ^ {\prime \prime} \left(x _ {0}\right)}{2 !} \left(x - x _ {0}\right) ^ {2} + \dots + \frac {f ^ {(n)} \left(x _ {0}\right)}{n !} \left(x - x _ {0}\right) ^ {n} \\ + \frac {f ^ {(n + 1)} \left(x _ {0} + \theta \left(x - x _ {0}\right)\right)}{(n + 1) !} (x - x _ {0}) ^ {n + 1} \quad (0 <   \theta <   1) \\ \end{array}
$$

成立. 利用上述公式, 可以用  $n$  次多项式近似表达函数  $f(x)$ , 若  $f^{(n+1)}(x)$  有界, 则当  $x \to x_0$  时, 余项  $\frac{f^{(n+1)}(x_0 + \theta(x - x_0))}{(n+1)!} (x - x_0)^{n+1}$  是比  $(x - x_0)^n$  高阶的无穷小. 对于多元函数来说, 无论是为了理论或是实际计算的目的, 都有必要考虑用多个变量的多项式来近似地表达一个给定的多元函数, 并能具体地算出误差. 下面给出二元函数的泰勒公式.

定理8.9.1 设  $z = f(x, y)$  在点  $(x_0, y_0)$  的某一邻域内有  $(n + 1)$  阶的连续偏导数,  $(x_0 + h, y_0 + k)$  为此邻域内一点, 则

$$
\begin{array}{l} f (x _ {0} + h, y _ {0} + k) = f (x _ {0}, y _ {0}) + \left(h \frac {\partial}{\partial x} + k \frac {\partial}{\partial y}\right) f (x _ {0}, y _ {0}) \\ + \frac {1}{2 !} \left(h \frac {\partial}{\partial x} + k \frac {\partial}{\partial y}\right) ^ {2} f (x _ {0}, y _ {0}) + \dots + \frac {1}{n !} \left(h \frac {\partial}{\partial x} + k \frac {\partial}{\partial y}\right) ^ {n} f (x _ {0}, y _ {0}) \\ + \frac {1}{(n + 1) !} \left(h \frac {\partial}{\partial x} + k \frac {\partial}{\partial y}\right) ^ {n + 1} f \left(x _ {0} + \theta h, y _ {0} + \theta k\right) \quad (0 <   \theta <   1), \\ \end{array}
$$

其中记号  $\left(h\frac{\partial}{\partial x} +k\frac{\partial}{\partial y}\right)f(x_0,y_0)$  表示  $h f_{x}(x_{0},y_{0}) + k f_{y}(x_{0},y_{0})$  ，记号  $\left(h\frac{\partial}{\partial x} +k\frac{\partial}{\partial y}\right)^2 f(x_0,y_0)$  表示  $h^2 f_{xx}(x_0,y_0) + 2hk f_{xy}(x_0,y_0) + k^2 f_{yy}(x_0,y_0).$  一般地，记号  $\left(h\frac{\partial}{\partial x} +k\frac{\partial}{\partial y}\right)^m f(x_0,y_0)$  表示  $\sum_{p = 0}^{m}\mathrm{C}_{m}^{p}h^{p}k^{m - p}\frac{\partial^{m}f}{\partial x^{p}\partial y^{m - p}}\Big|_{\substack{x = x_0\\ y = y_0}}.$

由于证明过于繁琐, 不再给出.

这个公式称为二元函数  $z = f(x,y)$  在点  $(x_0,y_0)$  的  $n$  阶泰勒公式, 其中余项

$$
R _ {n} = \frac {1}{(n + 1) !} \left(h \frac {\partial}{\partial x} + k \frac {\partial}{\partial y}\right) ^ {n + 1} f \left(x _ {0} + \theta h, y _ {0} + \theta k\right) (0 <   \theta <   1)
$$

称为拉格朗日余项

同样可证, 若  $f(x,y)$  所有  $(n + 1)$  阶偏导数在点  $(x_0,y_0)$  的某个邻域内有界, 则  $R_{n} = o(\rho^{n})$ , 其中  $\rho = \sqrt{h^{2} + k^{2}}$ .

当  $n = 0$  时，公式成为

$$
f \left(x _ {0} + h, y _ {0} + k\right) = f \left(x _ {0}, y _ {0}\right) + h f _ {x} \left(x _ {0} + \theta h, y _ {0} + \theta k\right) + k f _ {y} \left(x _ {0} + \theta h, y _ {0} + \theta k\right),
$$

这是二元函数的拉格朗日中值公式. 由此可推出, 如果二元函数  $z = f(x,y)$  的偏导数  $f_{x}(x,y)$  和  $f_{y}(x,y)$  在某一区域内都等于零, 则二元函数在该区域内是一常数.

称  $x_0 = 0, y_0 = 0$  的泰勒公式为麦克劳林公式，即

$$
\begin{array}{l} f (x, y) = f (0, 0) + \left(x \frac {\partial}{\partial x} + y \frac {\partial}{\partial y}\right) f (0, 0) + \frac {1}{2 !} \left(x \frac {\partial}{\partial x} + y \frac {\partial}{\partial y}\right) ^ {2} f (0, 0) \\ + \dots + \frac {1}{n !} \left(x \frac {\partial}{\partial x} + y \frac {\partial}{\partial y}\right) ^ {n} f (0, 0) \\ + \frac {1}{(n + 1) !} \left(x \frac {\partial}{\partial x} + y \frac {\partial}{\partial y}\right) ^ {n + 1} f (\theta x, \theta y) (0 <   \theta <   1). \\ \end{array}
$$

例8.9.1 求函数  $f(x,y) = \ln (1 + x + y)$  的三阶麦克劳林公式

解  $f_{x}(x,y) = f_{y}(x,y) = \frac{1}{1 + x + y},$

$$
\begin{array}{l} f _ {x x} (x, y) = f _ {x y} (x, y) = f _ {y y} (x, y) = - \frac {1}{(1 + x + y) ^ {2}}, \\ \frac {\partial^ {3} f (x , y)}{\partial x ^ {p} \partial y ^ {3 - p}} = \frac {2 !}{(1 + x + y) ^ {3}} \quad (p = 0, 1, 2, 3), \\ \frac {\partial^ {4} f (x , y)}{\partial x ^ {p} \partial y ^ {4 - p}} = - \frac {3 !}{(1 + x + y) ^ {4}} \quad (p = 0, 1, 2, 3, 4), \\ \end{array}
$$

所以

$$
\begin{array}{l} \left(x \frac {\partial}{\partial x} + y \frac {\partial}{\partial y}\right) f (0, 0) = x + y, \quad \left(x \frac {\partial}{\partial x} + y \frac {\partial}{\partial y}\right) ^ {2} f (0, 0) = - (x + y) ^ {2}, \\ \left(x \frac {\partial}{\partial x} + y \frac {\partial}{\partial y}\right) ^ {3} f (0, 0) = 2 (x + y) ^ {3}. \\ \end{array}
$$

又  $f(0,0) = 0$  ，于是有

$$
\ln (1 + x + y) = x + y - \frac {1}{2} (x + y) ^ {2} + \frac {1}{3} (x + y) ^ {3} + R _ {3},
$$

其中  $R_{3} = \frac{1}{4!}\left(x\frac{\partial}{\partial x} +y\frac{\partial}{\partial y}\right)^{4}f(\theta x,\theta y) = -\frac{1}{4}\frac{(x + y)^{4}}{(1 + \theta x + \theta y)^{4}}\quad (0 <   \theta <  1).$

# 8.9.2 极值充分条件的证明

现在来证明8.8节中定理8.8.2

设函数  $z = f(x,y)$  在点  $P_{0}(x_{0},y_{0})$  的某邻域  $U_{1}(P_{0})$  内有二阶连续偏导数, 且  $f_{x}(x_{0},y_{0}) = 0$ ,  $f_{y}(x_{0},y_{0}) = 0$ .

依二元函数泰勒公式, 对任一  $(x_0 + h, y_0 + k) \in U_1(P_0)$ , 有

$$
\begin{array}{l} \Delta f = f \left(x _ {0} + h, y _ {0} + k\right) - f \left(x _ {0}, y _ {0}\right) \\ = \frac {1}{2} \left[ h ^ {2} f _ {x x} \left(x _ {0} + \theta h, y _ {0} + \theta k\right) + 2 h k f _ {x y} \left(x _ {0} + \theta h, y _ {0} + \theta k\right) + k ^ {2} f _ {y y} \left(x _ {0} + \theta h, y _ {0} + \theta k\right) \right] \\ \end{array}
$$

$$
(0 <   \theta <   1).
$$

(1)  $AC - B^2 > 0$ , 即  $f_{xx}(x_0, y_0)f_{yy}(x_0, y_0) - [f_{xy}(x_0, y_0)]^2 > 0$ .

因为  $f(x,y)$  的二阶偏导数在  $U_{1}(P_{0})$  内连续，所以存在  $P_0$  的邻域  $U_{2}(P_{0})\subset$ $U_{1}(P_{0})$  ，使得对任一  $(x_0 + \theta h,y_0 + \theta k)\in U_2(P_0)$  ，有

$$
f _ {x x} (x _ {0} + \theta \dot {h}, y _ {0} + \theta k) f _ {y y} (x _ {0} + \theta h, y _ {0} + \theta k) - \left[ f _ {x y} (x _ {0} + \theta h, y _ {0} + \theta k) \right] ^ {2} > 0,
$$

且  $f_{xx}(x_0 + \theta h, y_0 + \theta k)$  与  $f_{xx}(x_0, y_0)$  同号. 为书写方便, 把  $f_{xx}(x, y), f_{xy}(x, y), f_{yy}(x, y)$  在  $(x_0 + \theta h, y_0 + \theta k)$  处的值记为  $f_{xx}, f_{xy}, f_{yy}$ , 于是

$$
\Delta f = \frac {1}{2 f _ {x x}} \left[ (h f _ {x x} + k f _ {x y}) ^ {2} + k ^ {2} (f _ {x x} f _ {y y} - f _ {x y} ^ {2}) \right].
$$

当  $h, k$  不同时为零时，上式右端方括号内的值为正，所以  $\Delta f$  与  $f_{xx} (= A)$  同号. 当  $A > 0$  时， $f(x_0, y_0)$  为极小值；当  $A < 0$  时， $f(x_0, y_0)$  为极大值.

(2)  $AC - B^2 < 0$ , 即  $f_{xx}(x_0, y_0)f_{yy}(x_0, y_0) - [f_{xy}(x_0, y_0)]^2 < 0$ . 这又分两种情况.

$1^{\circ}$ $f_{xx}(x_0,y_0) = f_{yy}(x_0,y_0) = 0,$  此时  $[f_{xy}(x_0,y_0)]^2\neq 0.$  当  $k = h$  时，

$$
\Delta f = \frac {h ^ {2}}{2} \left[ f _ {x x} (x _ {0} + \theta_ {1} h, y _ {0} + \theta_ {1} h) + 2 f _ {x y} (x _ {0} + \theta_ {1} h, y _ {0} + \theta_ {1} h) + f _ {y y} (x _ {0} + \theta_ {1} h, y _ {0} + \theta_ {1} h) \right];
$$

当  $k = -h$  时，

$$
\Delta f = \frac {h ^ {2}}{2} \left[ f _ {x x} (x _ {0} + \theta_ {2} h, y _ {0} + \theta_ {2} h) - 2 f _ {x y} (x _ {0} + \theta_ {2} h, y _ {0} + \theta_ {2} h) + f _ {y y} (x _ {0} + \theta_ {2} h, y _ {0} + \theta_ {2} h) \right],
$$

其中  $0 < \theta_{1}$ ,  $\theta_{2} < 1$ . 当  $h \to 0$  时, 以上两式方括号内的极限分别是  $2f_{xy}(x_0, y_0) \neq 0$  和  $-2f_{xy}(x_0, y_0) \neq 0$ , 这表明当  $h$  充分接近于零时,  $\Delta f$  有不同符号的值, 所以  $f(x_0, y_0)$  不是极值.

$2^{\circ}$ $f_{xx}(x_0,y_0),f_{yy}(x_0,y_0)$  中至少有一个不为零,假设  $f_{xx}(x_0,y_0)\neq 0$

当  $k = 0$  时,  $\Delta f = \frac{1}{2} h^{2}f_{xx}(x_{0} + \theta h,y_{0})$ , 当  $h$  充分接近于零时,  $\Delta f$  与  $f_{xx}(x_0,y_0)$  同号.

当  $h = -f_{xy}(x_0,y_0)\cdot s$  ，  $k = f_{xx}(x_0,y_0)\cdot s$  时，

$$
\begin{array}{l} \Delta f = \frac {1}{2} s ^ {2} \left\{[ f _ {x y} (x _ {0}, y _ {0}) ] ^ {2} f _ {x x} (x _ {0} + \theta h, y _ {0} + \theta k) \right. \\ - 2 f _ {x y} \left(x _ {0}, y _ {0}\right) f _ {x x} \left(x _ {0}, y _ {0}\right) f _ {x y} \left(x _ {0} + \theta h, y _ {0} + \theta k\right) \\ \left. + \left[ f _ {x x} \left(x _ {0}, y _ {0}\right) \right] ^ {2} f _ {y y} \left(x _ {0} + \theta h, y _ {0} + \theta k\right) \right\}, \\ \end{array}
$$

当  $s \to 0$  时, 花括号内极限值为

$$
f _ {x x} (x _ {0}, y _ {0}) := \left\{f _ {x x} (x _ {0}, y _ {0}) f _ {y y} (x _ {0}, y _ {0}) - \left[ f _ {x y} (x _ {0}, y _ {0}) \right] ^ {2} \right\},
$$

与  $f_{xx}(x_0,y_0)$  异号, 即当  $\pmb{S}$  充分接近于零时，  $\Delta f$  有不同符号的值，  $f(x_0,y_0)$  不是极值点.

(3)  $AC - B^2 = 0$ , 通过两个例子说明其不确定性.  $f(x,y) = x^4 + y^4$  与  $g(x,y) = x^2 + y^3$  的驻点都是  $(0,0)$ , 在该驻点处都满足  $AC - B^2 = 0$ , 但  $(0,0)$  点是  $f(x,y)$  的极小值点, 而  $g(x,y)$  在  $(0,0)$  点没有极值.

# 习题 8.9

1. 求函数  $f(x, y) = 2x^{2} - xy - y^{2} - 6x - 3y + 5$  在点 (1, -2) 处的泰勒公式

2. 求函数  $f(x, y) = \mathrm{e}^{x} \ln (1 + y)$  的三阶麦克劳林公式

# 第8章总练习题

1. 在“充分非必要”、“必要非充分”、“充要”、“既不充分又不必要”四者中选择一个正确的填入下列空格中：

(1)  $f(x,y)$  在点  $(x,y)$  可微是  $f(x,y)$  在该点连续的 条件;

(2)  $z = f(x, y)$  在点  $(x, y)$  的偏导数  $\frac{\partial z}{\partial x}, \frac{\partial z}{\partial y}$  存在是  $f(x, y)$  在该点可微分的 ______ 条件;

(3)  $f(x,y)$  在点  $(x,y)$  连续是  $f(x,y)$  在该点的偏导数存在的 条件;

(4)  $z = f(x, y)$  在点  $(x, y)$  连续且偏导数  $\frac{\partial z}{\partial x}, \frac{\partial z}{\partial y}$  存在是  $f(x, y)$  在该点可微分的条件;

(5)  $z = f(x, y)$  的偏导数  $\frac{\partial z}{\partial x}, \frac{\partial z}{\partial y}$  在点  $(x, y)$  存在且连续是  $f(x, y)$  在该点可微分的条件；

(6)  $z = f(x, y)$  的两个二阶混合偏导数  $\frac{\partial^2 z}{\partial x \partial y}$  及  $\frac{\partial^2 z}{\partial y \partial x}$  在区域  $D$  内连续是这两个混合偏导数在  $D$  内相等的 ______ 条件.

2. 证明极限  $\lim_{\substack{x\to 0\\ y\to 0}}\frac{xy^2}{x^2 + y^4}$  不存在

3. 证明: 若  $f(x, y)$  在全平面连续, 且  $\lim_{x^2 + y^2 \to +\infty} f(x, y) = A$  存在, 则  $f(x, y)$  是有界函数.

4. 设  $f(x, y) = \left\{ \begin{array}{ll} \frac{x^2y}{x^2 + y^2}, & x^2 + y^2 \neq 0, \\ 0, & x^2 + y^2 = 0, \end{array} \right.$  求  $f_x(x, y), f_y(x, y)$ .

5. 求下列函数的一阶及二阶偏导数：

(1)  $z = \ln (x + y^2)$ ;

(2)  $z = x^{y}$

6. 设  $f(x, y) = \left\{ \begin{array}{ll} \frac{x^2y^2}{(x^2 + y^2)^{\frac{3}{2}}}, & x^2 + y^2 \neq 0, \\ 0, & x^2 + y^2 = 0, \end{array} \right.$  证明  $f(x, y)$  在点 (0,0) 处连续且偏导数存在，但不可微分.

7. 设  $z = f(x, y)$  在点 (1,1) 处可微, 且  $f(1,1) = 1$ ,  $\left.\frac{\partial f}{\partial x}\right|_{(1,1)} = 2$ ,  $\left.\frac{\partial f}{\partial y}\right|_{(1,1)} = 3$ ,  $\varphi(x) = f(x, f(x, x))$ , 求  $\left.\frac{\mathrm{d}}{\mathrm{d}x}\varphi^3(x)\right|_{x=1}$ .

8. 设  $u = f(x, y, z)$  有连续的一阶偏导数, 又函数  $y = y(x)$ ,  $z = z(x)$  分别由  $\mathrm{e}^{xy} - xy = 2$  和  $\mathrm{e}^x = \int_0^{x - z}\frac{\sin t}{t}\mathrm{d}t$  确定, 求  $\frac{\mathrm{d}u}{\mathrm{d}x}$ .

9. 求由方程组  $\left\{ \begin{array}{l} x = u + v, \\ y = u^2 + v^2, \\ z = u^3 + v^3 \end{array} \right.$  所确定的隐函数  $z = f(x, y)$  在点 (1,1) 处的偏导数  $\frac{\partial z}{\partial x}, \frac{\partial z}{\partial y}$ .

10.  $z = \mathrm{e}^{-x} - f(x - 2y)$  ，当  $y = 0$  时  $z = x^{2}$  ，求  $\frac{\partial z}{\partial x}$

11. 求螺旋线  $x = a\cos \theta, y = a\sin \theta, z = b\theta$  在点  $(a,0,0)$  处的切线及法平面方程

12. 在曲面  $z = xy$  上求一点, 使这点处的法线垂直于平面  $x + 3y + z + 9 = 0$ , 并写出这法线的方程.

13. 证明：曲面  $z = xf\left(\frac{y}{x}\right)$  的所有切平面都经过坐标原点

14. 设  $x$  轴正方向到方向  $l$  的转角为  $\varphi$ , 求函数  $f(x, y) = x^{2} - xy + y^{2}$  在点 (1,1) 处沿方向  $l$  的方向导数, 并分别确定转角  $\varphi$ , 使这导数有 (1) 最大值; (2) 最小值; (3) 等于 0.

15. 过曲面  $2x^{2} + 3y^{2} + z^{2} = 6$  上点  $P_{0}(1,1,1)$  处指向外侧的法向量为  $\pmb{n}$ ，求函数  $u = \frac{\sqrt{6x^2 + 8y^2}}{z}$  在点  $P_{0}$  处沿方向  $\pmb{n}$  的方向导数。

16. 在椭圆  $x^{2} + 4y^{2} = 4$  上求一点, 使其到直线  $2x + 3y - 6 = 0$  的距离最短

# 第9章 重 积 分

一元函数的积分已经在上册进行了比较详细的讨论, 对于多元函数也有相似的问题, 称为重积分. 本章将讨论二元函数在平面区域上的二重积分和三元函数在空间立体上的三重积分, 并介绍它们的一些应用.

# 9.1 二重积分的概念与性质

# 9.1.1 二重积分的概念

先看两个具体的实例，了解二重积分的数学思想

实例9.1.1曲顶柱体的体积．设二元函数  $z = f(x,y)$  是定义在平面有界区域  $D$  上恒正的连续函数,即  $f(x,y) > 0$  ，其图形(图9.1)为曲面  $S,S$  位于坐标平面 $xOy$  上方，由曲面  $S_{\cdot}$  坐标平面  $xOy$  上的区域  $D$  和以  $D$  的边界  $C$  为准线且母线平行于  $\textit{\textbf{z}}$  轴的柱面所围成的立体  $\Omega$  称为在区域  $D$  上以曲面  $s$  为顶的曲顶柱体.我们知道平顶柱体的体积是底面积  $\times$  高，但对于曲顶的柱体还没有现成的计算方法，回忆在处理平面上曲边梯形的方法，同样可以用“分割，近似，求和，取极限”的方法来计算曲顶柱体  $\Omega$  的体积  $V$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/5f9c214cc436668a70f27b2167aecbd549653252c4f87a391e1264065ed59893.jpg)



图9.1


![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/c6e3ded49b825b29a0ad2621f2df6487e5d8a94f57b1880b5662a3adc6d17c69.jpg)



图9.2


如图9.2所示，先把区域  $D$  任意分成  $n$  个小区域

$$
\Delta \sigma_ {1}, \Delta \sigma_ {2}, \dots , \Delta \sigma_ {n},
$$

在每个小区域  $\Delta \sigma_{i}(i = 1,2,\dots ,n)$  上，以曲面  $S$  为顶得到一个细长的小曲顶柱体 $\Delta \Omega_{i}$  .于是，曲顶柱体  $\Omega$  被分割成  $_n$  个小曲顶柱体

$$
\Delta \Omega_ {1}, \Delta \Omega_ {2}, \dots , \Delta \Omega_ {n},
$$

在每个小区域  $\Delta \sigma_{i}$  上任取一点  $P_{i}(\xi_{i},\eta_{i})$  ，以  $f(\xi_i,\eta_i)$  为高，  $\Delta \sigma_{i}$  为底作一小平顶柱体,  $\Delta \sigma_{i}$  的面积仍记为  $\Delta \sigma_{i}$  .当  $\Delta \sigma_{i}$  很小(如可以包含在一个很小的邻域中)时,由于  $f(x,y)$  连续,所以在  $\Delta \sigma_{i}$  内  $f(x,y)$  几乎可以看成常数  $f(\xi_i,\eta_i)$  .这样  $\Delta \Omega_{i}$  与 $f(\xi_i,\eta_i)\Delta \sigma_i$  就非常接近了,因此可以用平顶柱体的体积  $f(\xi_i,\eta_i)\Delta \sigma_i$  作为  $\Delta \Omega_{i}$  的体积  $\Delta V_{i}$  的近似值,即

$$
\Delta V _ {i} \approx f (\xi_ {i}, \eta_ {i}) \Delta \sigma_ {i},
$$

从而整个曲顶柱体体积的近似值为

$$
V = \sum_ {i = 1} ^ {n} \Delta V _ {i} \approx \sum_ {i = 1} ^ {n} f (\xi_ {i}, \eta_ {i}) \Delta \sigma_ {i}.
$$

容易看出, 随着区域  $D$  的无限细分, 相应作出的这个和也就无限接近所给曲顶柱体  $\Omega$  的体积  $V$ .

这里所谓“区域  $D$  的无限细分”指的是：每个小区域  $\Delta \sigma_{i}$  中任意两点之间的距离随着  $n\to \infty$  时趋于零，即区域  $\Delta \sigma_{i}$  随着  $n\rightarrow \infty$  而缩成一点．为方便起见，把有界闭区域上任意两点间距离的最大值称为该区域的直径．根据这个定义，小区域 $\Delta \sigma_{i}$  中任意两点之间的距离趋于零即为  $\Delta \sigma_{i}$  的直径趋于零.

设  $d_{i}(i = 1,2,\dots ,n)$  为小区域  $\Delta \sigma_{i}$  的直径，并将所有小区域的直径的最大值记为  $\| \Delta \sigma \|$  ，即

$$
\left\| \Delta \sigma \right\| = \max  \left\{d _ {1}, d _ {2}, \dots , d _ {n} \right\},
$$

则当  $\| \Delta \sigma \| \to 0$  时, 和式  $\sum_{i=1}^{n} f(\xi_i, \eta_i) \Delta \sigma_i$  的极限即为曲顶柱体  $\Omega$  的体积  $V$ , 即

$$
V = \operatorname * {l i m} _ {\| \Delta \sigma \| \to 0} \sum_ {i = 1} ^ {n} f (\xi_ {i}, \eta_ {i}) \Delta \sigma_ {i}.
$$

实例9.1.2 平面薄板的质量。设一块非均匀的平面薄板位于坐标平面  $xOy$  的有界闭区域  $D$  上，其面密度  $\mu$  是点坐标  $(x,y)$  的连续函数  $\mu (x,y)$ ，求该薄板的质量  $m$ 。

与上例类似, 先把薄板区域  $D$  任意分成  $n$  个小区域

$$
\Delta \sigma_ {1}, \Delta \sigma_ {2}, \dots , \Delta \sigma_ {n},
$$

在每个小区域  $\Delta \sigma_{i}(i = 1,2,\dots ,n)$  上任取一点  $P_{i}(\xi_{i},\eta_{i})$  ，当小区域  $\Delta \sigma_{i}$  的直径  $d_{i}$  很小时，由面密度函数  $\mu (x,y)$  的连续性，可把小区域  $\Delta \sigma_{i}$  上的面密度近似地看作常量 $\mu (\xi_i,\eta_i)$  .由此得到  $\Delta \sigma_{i}$  的质量  $\Delta m_{i}$  的近似值：

$$
\Delta m _ {i} \approx \mu (\xi_ {i}, \eta_ {i}) \Delta \sigma_ {i},
$$

从而整块薄板的质量近似值为

$$
m = \sum_ {i = 1} ^ {n} \Delta m _ {i} \approx \sum_ {i = 1} ^ {n} \mu (\xi_ {i}, \eta_ {i}) \Delta \sigma_ {i}.
$$

当所有小区域直径的最大值

$$
\left\| \Delta \sigma \right\| = \max  \left\{d _ {1}, d _ {2}, \dots , d _ {n} \right\}
$$

趋于零时, 上述和式的极限就是非均匀薄板的质量  $m$ , 即

$$
m = \lim  _ {\| \Delta \sigma \| \rightarrow 0} \sum_ {i = 1} ^ {n} \mu (\xi_ {i}, \eta_ {i}) \Delta \sigma_ {i}.
$$

以上两个例子实际背景虽然各不相同, 但都可以通过“分割, 近似, 求和, 取极限”的步骤最终归结为求形如

$$
\operatorname * {l i m} _ {\| \Delta \sigma \| \to 0} \sum_ {i = 1} ^ {n} f (\xi_ {i}, \eta_ {i}) \Delta \sigma_ {i}
$$

的和式极限问题

定义9.1.1 设  $z = f(x, y)$  是定义在平面有界闭区域  $D$  上的一个有界函数，将区域  $D$  任意分成  $n$  个小区域，其面积和直径分别为

$$
\Delta \sigma_ {i}   \text {和}   d _ {i}     (i = 1, 2, \dots , n),
$$

在每个小区域上任取一点  $P_{i}(\xi_{i},\eta_{i})$  ，作和式

$$
\sum_ {i = 1} ^ {n} f \left(\xi_ {i}, \eta_ {i}\right) \Delta \sigma_ {i}. \tag {9.1.1}
$$

如果当  $\| \Delta \sigma \| = \max \{d_1, d_2, \dots, d_n\} \to 0$  时，不论区域  $D$  如何分法，以及点  $P_i(\xi_i, \eta_i)$  如何取法，和式 (9.1.1) 有确定的极限值  $I$ ，则称函数  $f(x, y)$  在区域  $D$  上可积，并称  $I$  为函数  $f(x, y)$  在区域  $D$  上的二重积分，记作

$$
\iint_ {D} f (x, y) \mathrm {d} \sigma ,
$$

即

$$
\iint_ {D} f (x, y) \mathrm {d} \sigma = \lim  _ {\| \Delta \sigma \| \rightarrow 0} \sum_ {i = 1} ^ {n} f (\xi_ {i}, \eta_ {i}) \Delta \sigma_ {i}, \tag {9.1.2}
$$

其中, 函数  $f(x,y)$  称为被积函数, 区域  $D$  称为积分区域,  $\mathrm{d}\sigma$  称为面积元素,  $x$  和  $y$  称为积分变量.

由于当二重积分存在时，积分值与对积分区域  $D$  的分割方式无关，所以在直角坐标系中经常用两组分别平行于  $\pmb{x}$  轴和  $\pmb{y}$  轴的直线来分割  $D$  ，这样得到的小区域  $\Delta \sigma_{i}$  ，除了包含边界点的以外都是小矩形.若  $\Delta \sigma_{i}$  的两边长记为  $\Delta x_{i}$  与  $\Delta y_{i}$  ，则 $\Delta \sigma_{i} = \Delta x_{i}\cdot \Delta y_{i}$  .因此，也把二重积分记号中的面积元素  $\mathrm{d}\sigma$  写成  $\mathrm{d}x\mathrm{d}y$  ，这时

$$
\iint_ {D} f (x, y) \mathrm {d} \sigma = \iint_ {D} f (x, y) \mathrm {d} x \mathrm {d} y.
$$

由第一个例子可知, 当  $f(x,y) \geqslant 0$  时, 二重积分  $\iint_{D} f(x,y) \mathrm{d}\sigma$  的几何解释是在有界闭区域  $D$  上以曲面  $z = f(x,y)$  为顶的曲顶柱体的体积. 而当  $f(x,y) \leqslant 0$  时, 曲顶柱体位于坐标平面  $xOy$  的下方, 此时二重积分

$$
\begin{array}{l} \iint_ {D} f (x, y) \mathrm {d} \sigma = \lim  _ {\| \Delta \sigma \| \rightarrow 0} \sum_ {i = 1} ^ {n} f (\xi_ {i}, \eta_ {i}) \Delta \sigma_ {i} = - \lim  _ {\| \Delta \sigma \| \rightarrow 0} \sum_ {i = 1} ^ {n} | f (\xi_ {i}, \eta_ {i}) | \Delta \sigma_ {i} \\ = - \iint_ {D} | f (x, y) | d \sigma , \\ \end{array}
$$

即为坐标平面  $xOy$  下方的曲顶柱体体积加一负号. 若规定位于平面  $xOy$  上方的曲顶柱体体积取正值, 并称其为正体积, 而位于平面  $xOy$  下方的曲顶柱体体积取负值, 并称其为负体积. 根据下面将叙述的二重积分的性质 3, 一般二重积分  $\iint_{D} f(x,y) \mathrm{d}\sigma$  就等于坐标平面  $xOy$  上、下方各个曲顶柱体正、负体积的代数和.

特别地, 若  $f(x,y)$  为常数,  $f(x,y) = 1$ , 则二重积分  $\iint_{D} \mathrm{d}\sigma$  表示高为 1, 底为  $D$

的平顶柱体的体积, 在数值上等于区域  $D$  的面积  $\sigma$ , 即

$$
\iint_ {D} \mathrm {d} \sigma = \sigma .
$$

# 9.1.2 可积性条件和二重积分的性质

可以证明当  $f(x,y)$  在有界闭域  $D$  上连续时, (9.1.2) 式右端和式的极限必定存在. 因此,  $f(x,y)$  在  $D$  上连续是二重积分可积的充分条件.

更一般的结论是: 若  $f(x, y)$  在  $D$  上有界, 且在  $D$  上除去有限个点或有限条光滑曲线外都连续, 则  $f(x, y)$  在  $D$  上是可积的.

假定  $f(x,y), g(x,y)$  在有界闭区域  $D$  上可积. 设  $\sigma$  为区域  $D$  的面积, 则二重积分有以下性质:

性质1  $\iint_{D}[f(x,y)\pm g(x,y)]\mathrm{d}\sigma = \iint_{D}f(x,y)\mathrm{d}\sigma \pm \iint_{D}g(x,y)\mathrm{d}\sigma .$

性质2  $\iint_{D}k\cdot f(x,y)\mathrm{d}\sigma = k\cdot \iint_{D}f(x,y)\mathrm{d}\sigma ,$  其中  $k$  为常数

性质1和性质2说明二重积分运算具有线性

性质3（区域可加性）若把区域  $D$  用一光滑曲线分成两个区域  $D_{1}$  和  $D_{2}$ , 则

$$
\iint_ {D} f (x, y) \mathrm {d} \sigma = \iint_ {D _ {1}} f (x, y) \mathrm {d} \sigma + \iint_ {D _ {2}} f (x, y) \mathrm {d} \sigma .
$$

性质4 若在区域  $D$  上有  $f(x,y)\leqslant g(x,y)$  ，则

$$
\iint_ {D} f (x, y) \mathrm {d} \sigma \leqslant \iint_ {D} g (x, y) \mathrm {d} \sigma .
$$

性质5 若  $M$  和  $m$  分别是  $f(x,y)$  在  $D$  上的最大值和最小值, 则

$$
m \sigma \leqslant \iint_ {D} f (x, y) \mathrm {d} \sigma \leqslant M \sigma .
$$

性质6  $\left|\iint_{D}f(x,y)\mathrm{d}\sigma \right|\leqslant \iint_{D}|f(x,y)|\mathrm{d}\sigma .$

性质7（二重积分中值定理）若函数  $f(x,y)$  在有界闭域  $D$  上连续, 则在  $D$  上至少存在一点  $(\xi ,\eta)$ , 使得

$$
\iint_ {D} f (x, y) \mathrm {d} \sigma = f (\xi , \eta) \sigma .
$$

证 因为  $f(x, y)$  在有界闭域  $D$  上连续, 所以  $f(x, y)$  在有界闭域  $D$  上有最大值  $M$  和最小值  $m$ . 由性质5可得

$$
m \leqslant \frac {1}{\sigma} \iint_ {D} f (x, y) \mathrm {d} \sigma \leqslant M,
$$

即  $\frac{1}{\sigma}\iint_{D}f(x,y)\mathrm{d}\sigma$  是介于连续函数  $f(x,y)$  的最大值  $M$  和最小值  $m$  之间的值.由连续函数介值定理可知,在  $D$  上至少存在一点  $(\xi ,\eta)$  ，使得

$$
f (\xi , \eta) = \frac {1}{\sigma} \iint_ {D} f (x, y) \mathrm {d} \sigma ,
$$

即

$$
\iint_ {D} f (x, y) \mathrm {d} \sigma = f (\xi , \eta) \cdot \sigma .
$$

二重积分中值定理的几何解释是：在区域  $D$  上以曲面  $z = f(x,y)$  为顶的曲顶柱体体积（正负体积的代数和）等于同一底面而高为  $f(\xi ,\eta)$  的平顶柱体的体积.因此  $\frac{1}{\sigma}\iint_{D}f(x,y)\mathrm{d}\sigma$  是二元函数  $f(x,y)$  在区域  $D$  上的平均值

# 习题 9.1

1. 设有一平面薄板 (不计其厚度), 占有  $xOy$  平面上的闭区域  $D$ , 薄板上分布着面密度为  $\mu = \mu(x,y)$  的电荷, 且  $\mu(x,y)$  在  $D$  上连续, 试用二重积分表达该板上的全部电荷  $Q$ .

2. 下列二重积分表达怎样的空间立体的体积？试画出下列空间立体的图形：

(1)  $\iint_{D} (x^2 + y^2 + 1) \, \mathrm{d}\sigma,$  其中区域  $D$  是圆域  $x^2 + y^2 \leqslant 1$ ;

(2)  $\iint_{D} y \, \mathrm{d}\sigma$ , 其中区域  $D$  是三角形域  $x \geqslant 0, y \geqslant 0, x + y \leqslant 1$ .

3. 利用二重积分定义证明：

(1)  $\iint_{D} \mathrm{d}\sigma = \sigma$  (其中  $\sigma$  为  $D$  的面积);

(2)  $\iint_{D} k \cdot f(x, y) \mathrm{d}\sigma = k \cdot \iint_{D} f(x, y) \mathrm{d}\sigma$  (其中  $k$  为常数);

(3)  $\iint_{D} f(x, y) \mathrm{d}\sigma = \iint_{D_1} f(x, y) \mathrm{d}\sigma + \iint_{D_2} f(x, y) \mathrm{d}\sigma,$  其中  $D = D_1 \cup D_2$ ，且  $D_1$  和  $D_2$  为两个无公共内点的闭区域.

4. 利用二重积分的性质估计下列积分的值：

(1)  $I = \iint_{D} xy(x + y)\mathrm{d}\sigma$  ，其中  $D$  是矩形闭区域：  $0\leqslant x\leqslant 1,0\leqslant y\leqslant 1;$

(2)  $I = \iint_{D} \sin^2 x \sin^2 y \, \mathrm{d}\sigma$ , 其中  $D$  是矩形闭区域:  $0 \leqslant x \leqslant \pi, 0 \leqslant y \leqslant \pi$ ;

(3)  $I = \iint_{D} (x^{2} + 4y^{2} + 9) \, \mathrm{d}\sigma$ , 其中  $D$  是圆形闭区域:  $x^{2} + y^{2} \leqslant 4$ ;

(4)  $I = \iint_{D} (x + y + 1) \, \mathrm{d}\sigma$ , 其中  $D$  是矩形闭区域:  $0 \leqslant x \leqslant 1, 0 \leqslant y \leqslant 2$ .

# 9.2 二重积分的计算

按照二重积分的定义计算二重积分，除少数比较简单的被积函数和积分区域外，对于绝大多数的函数和区域这种方法没有可操作性。因此，必须寻找一种便于计算的方法。回想定积分的计算方法，我们希望能将二重积分的计算化为定积分的计算。下面就来介绍这个方法，把二重积分的计算化为计算两次定积分。

# 9.2.1 应用直角坐标计算二重积分

首先介绍两种特殊的积分区域

如图9.3所示，由直线  $x = a, x = b$  与  $[a, b]$  上的连续曲线  $y = y_{1}(x), y = y_{2}(x)(y_{1}(x) \leqslant y_{2}(x))$  所围成的积分区域称为  $\pmb{x}$  型区域，它可表示为

$$
D = \left\{(x, y) \mid y _ {1} (x) \leqslant y \leqslant y _ {2} (x), a \leqslant x \leqslant b \right\}.
$$

连续函数  $f(x,y)$  在  $\pmb{x}$  型区域  $D$  上的二重积分有如下计算公式：

$$
\iint_ {D} f (x, y) \mathrm {d} \sigma = \int_ {a} ^ {b} \left(\int_ {y _ {1} (x)} ^ {y _ {2} (x)} f (x, y) \mathrm {d} y\right) \mathrm {d} x.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/807de85d401196c80c6856bfd018a6c02c04356cab7170580062880e10dfd099.jpg)



图9.3


公式的证明从略，现对  $f(x,y)\geqslant 0$  的情形从几何上加以解释：

$\iint_{D} f(x, y) \mathrm{d}\sigma$  的几何意义是  $D$  上以曲面  $z = f(x, y)$  为顶的曲顶柱体  $\Omega$  的体积. 下面用定积分的方法来计算这个体积.

如图9.4(a)，在  $[a,b]$  上任意取  $x$  ，过点  $(x,0,0)$  作垂直于  $x$  轴的平面，它截曲顶柱体  $\Omega$  所得的截面(图9.4(a)中阴影部分)是一个曲边梯形，此曲边梯形在坐标平

面  $yOz$  上的正投影如图9.4(b)所示, 其面积为

$$
A (x) = \int_ {y _ {1} (x)} ^ {y _ {2} (x)} f (x, y) \mathrm {d} y.
$$

利用已知平行截面面积为  $A(x)(x\in [a,b])$  的立体体积公式, 得到所求曲顶柱体体积为

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/04a5288ce7466a4741a34111a5acbcbe4a9a451fcaae29c61c476d37dc9120fc.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/ea0f8b41692c62f9382310333a0632bf098c327863e9d2e07e8305e663e2a0e8.jpg)



图9.4


$$
V = \int_ {a} ^ {b} A (x) \mathrm {d} x = \int_ {a} ^ {b} \left[ \int_ {y _ {1} (x)} ^ {y _ {2} (x)} f (x, y) \mathrm {d} y \right] \mathrm {d} x. \tag {9.2.1}
$$

公式 (9.2.1) 说明  $f(x, y)$  在  $x$  型积分区域上的二重积分可以通过两次定积分来计算. (9.2.1) 式右边表示先对  $y$  求定积分, 这时把被积函数  $f(x, y)$  中的  $x$  暂时看作  $[a, b]$  中的任一常数, 其积分下限与上限分别是  $x$  的函数  $y_1(x)$  和  $y_2(x)$ . 然后, 把第一次积分所得的结果 (一般为  $x$  的函数) 再对  $x$  由  $a$  到  $b$  求定积分. 注意两次定积分的积分限都必须是由小到大. (9.2.1) 式也可写成

$$
\iint_ {D} f (x, y) \mathrm {d} \sigma = \int_ {a} ^ {b} \int_ {y _ {1} (x)} ^ {y _ {2} (x)} f (x, y) \mathrm {d} y \mathrm {d} x = \int_ {a} ^ {b} \mathrm {d} x \int_ {y _ {1} (x)} ^ {y _ {2} (x)} f (x, y) \mathrm {d} y. \tag {9.2.2}
$$

如图9.5所示，由直线  $y = c, y = d$  与  $[c,d]$  上的连续曲线  $x = x_{1}(y), x = x_{2}(y) (x_{1}(y) \leqslant x_{2}(y))$  所围成的积分区域称为  $y$  型区域，它可以表示为

$$
D = \{(x, y) | x _ {1} (y) \leqslant x \leqslant x _ {2} (y), c \leqslant y \leqslant d \}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/3b58a11dabd30d8b9a5c63b9f915fbfcf411ee21c10ac4129c590ddb5cb32151.jpg)



图9.5


对  $y$  型区域, 连续函数  $f(x,y)$  在  $D$  上的二重积分可类似地推得

$$
\iint_ {D} f (x, y) \mathrm {d} \sigma = \int_ {c} ^ {d} \int_ {x _ {1} (y)} ^ {x _ {2} (y)} f (x, y) \mathrm {d} x \mathrm {d} y = \int_ {c} ^ {d} \mathrm {d} y \int_ {x _ {1} (y)} ^ {x _ {2} (y)} f (x, y) \mathrm {d} x. \tag {9.2.3}
$$

对于 (9.2.3) 式中右边的两个积分表示先把被积函数  $f(x, y)$  中的  $y$  看作常数，对  $x$  求定积分，其积分下限和上限分别为  $x_{1}(y)$  和  $x_{2}(y)$ . 然后再把第一次积分的结果（一般是  $y$  的函数）再对  $y$  由  $c$  到  $d$  求定积分. 两次定积分的积分限也必须是由小到大.

特别地, 若积分区域  $D$  是矩形区域:

$$
\{(x, y) \mid a \leqslant x \leqslant b, c \leqslant y \leqslant d \},
$$

则它既可看作  $x$  型区域又可看作  $y$  型区域, 因而有

$$
\iint_ {D} f (x, y) \mathrm {d} \sigma = \int_ {a} ^ {b} \mathrm {d} x \int_ {c} ^ {d} f (x, y) \mathrm {d} y = \int_ {c} ^ {d} \mathrm {d} y \int_ {a} ^ {b} f (x, y) \mathrm {d} x. \tag {9.2.4}
$$

称公式(9.2.2)~(9.2.4)右边表示的积分为二次（累次）积分

注意到  $x$  型 (或  $y$  型) 区域有如下几何特征: 它的边界曲线, 除左、右 (或上、下) 两端外与垂直于  $x$  轴 (或垂直于  $y$  轴) 的直线至多有两个交点, 而两端部分的边界可以是一点, 也可以是垂直于  $x$  轴 (或垂直于  $y$  轴) 的直线段. 若区域  $D$  既不是  $x$  型的, 又不是  $y$  型的, 一般可以作辅助曲线把  $D$  分成有限个无公共内点的  $x$  型或者  $y$  型区域 (图9.6), 区域  $D$  上的二重积分就等于各个部分区域上的积分之和, 从而解决了一般区域上的二重积分的计算问题.

例9.2.1 计算二重积分

$$
I = \iint_ {D} \frac {x ^ {2}}{y ^ {2}} \mathrm {d} \sigma ,
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/5ddd0496033d01fac1c1771ccc827463110cfe05cda08e2e8e78508eeebd7456.jpg)



图9.6


其中  $D$  是由直线  $x = 2, y = x$  及双曲线  $xy = 1$  所围成的区域

解 区域  $D$  为如图9.7所示的曲边三角形  $ABC$ , 它在  $\pmb{x}$  轴上的投影为区间[1,2], 积分区域  $D$  可看作  $\pmb{x}$  型区域:

$$
D = \left\{(x, y) | \frac {1}{x} \leqslant y \leqslant x, 1 \leqslant x \leqslant 2 \right\}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/6d5bec9a169f558d34d5089fc666eee197aa3111333e2537e6d4ff8cd6e26e70.jpg)



图9.7


由公式 (9.2.2) 可以得到

$$
I = \int_ {1} ^ {2} \mathrm {d} x \int_ {\frac {1}{x}} ^ {x} \frac {x ^ {2}}{y ^ {2}} \mathrm {d} y = \int_ {1} ^ {2} \left[ - \frac {x ^ {2}}{y} \right] _ {\frac {1}{x}} ^ {x} \mathrm {d} x = \int_ {1} ^ {2} (- x + x ^ {3}) \mathrm {d} x = \frac {9}{4}.
$$

例9.2.2 计算二重积分  $I = \iint_{D} (4 - x^{2} - y^{2}) \, \mathrm{d}\sigma,$  其中  $D$  是矩形域:  $0 \leqslant x \leqslant \frac{3}{2}$ ,

$$
0 \leqslant y \leqslant 1.
$$

解 矩形  $D$  的图形如图9.8所示

若把区域看作  $x$  型区域，由公式(9.2.4)可得到

$$
\begin{array}{l} I = \int_ {0} ^ {\frac {3}{2}} d x \int_ {0} ^ {1} (4 - x ^ {2} - y ^ {2}) d y \\ = \int_ {0} ^ {\frac {3}{2}} \left[ 4 y - x ^ {2} y - \frac {y ^ {3}}{3} \right] _ {0} ^ {1} d x \\ = \int_ {0} ^ {\frac {3}{2}} \left(\frac {1 1}{3} - x ^ {2}\right) \mathrm {d} x = \frac {3 5}{8}. \\ \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/cb9a523188e3108f7a03acad053f9388e44d2764628a932fd4ff7fa63186511a.jpg)



图9.8


若看作  $y$  型区域, 还是由公式 (9.2.4) 得

$$
I = \int_ {0} ^ {1} \mathrm {d} y \int_ {0} ^ {\frac {3}{2}} (4 - x ^ {2} - y ^ {2}) \mathrm {d} x = \int_ {0} ^ {1} \left[ 4 x - \frac {x ^ {3}}{3} - x y ^ {2} \right] _ {0} ^ {\frac {3}{2}} \mathrm {d} y = \frac {3 5}{8}.
$$

例9.2.3 计算二重积分

$$
I = \iint_ {D} (x ^ {2} + y ^ {2}) \mathrm {d} \sigma ,
$$

其中  $D$  是由直线  $y = x, y = 1, y = 3$  及  $y = 1 + x$  所围成的区域

解 区域  $D$  图形如图9.9(a)所示

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/66063b915fe7639b5d6026cbf3fb54b3e6f203ffdcfb45b0831415f5f3d5373f.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/342cc7ae684d35ded0989fbb83be38fe07f492037d52e494c3ada0e2ba7d967f.jpg)



(b)



图9.9


若把区域  $D$  看作  $y$  型区域： $D = \{(x, y) | y - 1 \leqslant x \leqslant y, 1 \leqslant y \leqslant 3\}$ ，则

$$
\begin{array}{l} I = \iint_ {D} (x _ {j} ^ {2} + y ^ {2}) \mathrm {d} \sigma = \int_ {1} ^ {3} \mathrm {d} y \int_ {y - 1} ^ {y} (x ^ {2} + y ^ {2}) \mathrm {d} x \\ = \int_ {1} ^ {3} \left[ \frac {x ^ {3}}{3} + x y ^ {2} \right] _ {y - 1} ^ {y} d y = \int_ {1} ^ {3} \left(2 y ^ {2} - y + \frac {1}{3}\right) d y \\ = 1 4. \\ \end{array}
$$

若把例9.2.3的区域  $D$  按  $\pmb{x}$  型区域积分，如图9.9(b)所示，则必须把  $D$  分成 $D_{1},D_{2}$  和  $D_{3}$  三个区域，它们分别表示为

$$
\begin{array}{l} D _ {1} = \left\{\left(x, y\right) | 1 \leqslant y \leqslant 1 + x, 0 \leqslant x \leqslant 1 \right\}, \\ D _ {2} = \left\{(x, y) \mid x \leqslant y \leqslant 1 + x, 1 \leqslant x \leqslant 2 \right\}, \\ D _ {3} = \{(x, y) | x \leqslant y \leqslant 3, 2 \leqslant x \leqslant 3 \}. \\ \end{array}
$$

这样二重积分就化为

$$
\begin{array}{l} I = \iint_ {D} (x ^ {2} + y ^ {2}) \mathrm {d} \sigma = \iint_ {D _ {1}} (x ^ {2} + y ^ {2}) \mathrm {d} \sigma + \iint_ {D _ {2}} (x ^ {2} + y ^ {2}) \mathrm {d} \sigma + \iint_ {D _ {3}} (x ^ {2} + y ^ {2}) \mathrm {d} \sigma \\ = \int_ {0} ^ {1} \mathrm {d} x \int_ {1} ^ {1 + x} (x ^ {2} + y ^ {2}) \mathrm {d} y + \int_ {1} ^ {2} \mathrm {d} x \int_ {x} ^ {1 + x} (x ^ {2} + y ^ {2}) \mathrm {d} y + \int_ {2} ^ {3} \mathrm {d} x \int_ {x} ^ {3} (x ^ {2} + y ^ {2}) \mathrm {d} y \\ = \frac {7}{6} + \frac {1 3}{2} + \frac {1 9}{3} = 1 4. \\ \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/07260cbc1dbfd8fd094755b25b40cc7e61b07c49444634e2fe387f2b95231f95.jpg)



图9.10


从整个计算过程来看, 这个二重积分采用先对  $x$  再对  $y$  的二次积分 (把  $D$  看成  $y$  型区域) 比先对  $y$  再对  $x$  的二次积分 (把  $D$  看作  $x$  型区域) 要方便许多.

例9.2.4 计算二重积分

$$
I = \iint_ {D} x ^ {2} \mathrm {e} ^ {- y ^ {2}} \mathrm {d} \sigma ,
$$

其中  $D$  是由直线  $x = 0, y = 1$  及  $y = x$  所围成的区域.

解 积分区域  $D$  如图9.10所示. 若将  $D$

看作  $y$  型区域：

$$
D = \{(x, y) | 0 \leqslant x \leqslant y, 0 \leqslant y \leqslant 1 \},
$$

那么

$$
I = \iint_ {D} x ^ {2} \mathrm {e} ^ {- y ^ {2}} \mathrm {d} \sigma = \int_ {0} ^ {1} \mathrm {d} y \int_ {0} ^ {y} x ^ {2} \mathrm {e} ^ {- y ^ {2}} \mathrm {d} x = \frac {1}{3} \int_ {0} ^ {1} y ^ {3} \mathrm {e} ^ {- y ^ {2}} \mathrm {d} y.
$$

由分部积分方法, 可以得到

$$
I = \frac {1}{6} - \frac {1}{3 e}.
$$

若把  $D$  看作  $\pmb{x}$  型区域, 那么

于是

$$
I = \int_ {0} ^ {1} \mathrm {d} x \int_ {x} ^ {1} x ^ {2} \mathrm {e} ^ {- y ^ {2}} \mathrm {d} y = \int_ {0} ^ {1} x ^ {2} \left(\int_ {x} ^ {1} \mathrm {e} ^ {- y ^ {2}} \mathrm {d} y\right) \mathrm {d} x.
$$

由于  $\mathrm{e}^{-y^2}$  的原函数不能用初等函数表示，因此此例是一个无法完成先对  $y$  积分的二重积分计算的典型例子.

例9.2.5 改变二次积分

$$
I = \int_ {0} ^ {1} \mathrm {d} x \int_ {x} ^ {\sqrt {x}} f (x, y) \mathrm {d} y
$$

的积分次序.

解 若把这个二次积分看成  $f(x,y)$  在区域  $D$  上的二重积分，即

$$
I = \iint_ {D} f (x, y) \mathrm {d} \sigma ,
$$

则由二次积分的积分次序与积分限可知,  $D$  为如图9.11所示的  $\pmb{x}$  型区域:

$$
D = \left\{(x, y) \mid x \leqslant y \leqslant \sqrt {x}, 0 \leqslant x \leqslant 1 \right\};
$$

若把  $D$  表示成  $y$  型区域, 则可表示为

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/d80283032595ddd5a140abf48dbcbe34169a1844e6537f802a760cb6f4e2493b.jpg)



图9.11


$$
D = \left\{(x, y) | y ^ {2} \leqslant x \leqslant y, 0 \leqslant y \leqslant 1 \right\}.
$$

由此得到相对应的先对  $x$  后对  $y$  的累次积分

$$
I = \iint_ {D} f (x, y) \mathrm {d} \sigma = \int_ {0} ^ {1} \mathrm {d} y \int_ {y ^ {2}} ^ {y} f (x, y) \mathrm {d} x.
$$

# 9.2.2 应用极坐标计算二重积分

设  $f(x,y)$  在平面区域  $D$  上连续, 如图9.12(a)所示, 可以用极坐标中  $\pmb{r}$  为常数的一族同心圆和  $\theta$  为常数的一族始于极点的射线来分割积分区域  $D$ . 设它们把  $D$  分成  $n$  个小区域

$$
\Delta \sigma_ {1}, \Delta \sigma_ {2}, \dots , \Delta \sigma_ {n},
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/68196b589f6f17c0009ad743a1842a313abff91d6d659bea229e51cf16d3293e.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/d6a6aa60543551048020de7b485d0cd9b306a797ce146b035a4c8960b82cd34a.jpg)



(b)



图9.12


如图9.12(b),  $\Delta \sigma_{i}$  的面积为(我们仍然把  $\Delta \sigma_{i}$  看作  $\Delta \sigma_{i}$  的面积)

$$
\begin{array}{l} \Delta \sigma_ {i} = \frac {1}{2} \left[ \left(r _ {i} + \Delta r _ {i}\right) ^ {2} \Delta \theta_ {i} - r _ {i} ^ {2} \Delta \theta_ {i} \right] = \left(r _ {i} + \frac {1}{2} \Delta r _ {i}\right) \Delta r _ {i} \Delta \theta_ {i} \\ = \bar {r} _ {i} \Delta r _ {i} \Delta \theta_ {i} \quad (i = 1, 2, \dots , n), \tag {9.2.5} \\ \end{array}
$$

其中  $\overline{r}_i = r_i + \frac{1}{2}\Delta r_i$  是  $r_i$  和  $r_i + \Delta r_i$  的平均数. 由于在可积的前提下, 二重积分的值与区域  $D$  的分法和点  $P_i(\xi_i, \eta_i)$  的取法无关, 故可取  $\xi_i = \overline{r}_i\cos \theta_i, \eta_i = \overline{r}_i\sin \theta_i$ , 于是有

$$
\begin{array}{l} \iint_ {D} f (x, y) \mathrm {d} \sigma = \lim  _ {\| \Delta \sigma \| \rightarrow 0} \sum_ {i = 1} ^ {n} f (\xi_ {i}, \eta_ {i}) \Delta \sigma_ {i} \\ = \lim  _ {\| \Delta \sigma \| \rightarrow 0} \sum_ {i = 1} ^ {n} f (\bar {r} _ {i} \cos \theta_ {i}, \bar {r} _ {i} \sin \theta_ {i}) \Delta \sigma_ {i} \\ = \lim  _ {\| \Delta \sigma \| \rightarrow 0} \sum_ {i = 1} ^ {n} f (\bar {r} _ {i} \cos \theta_ {i}, \bar {r} _ {i} \sin \theta_ {i}) \bar {r} _ {i} \Delta r _ {i} \Delta \theta_ {i}. \tag {9.2.6} \\ \end{array}
$$

若记

$$
F (r, \theta) = f (r \cos \theta , r \sin \theta) r,
$$

则  $F(r,\theta)$  是关于  $(r,\theta)$  的连续函数. 根据二重积分的定义, (9.2.6) 式最后的和式极限可以看作函数  $F(r,\theta)$  关于坐标  $(r,\theta)$  的二重积分, 即

$$
\begin{array}{l} \lim  _ {\| \Delta \sigma \| \rightarrow 0} \sum_ {i = 1} ^ {n} f (\bar {r} _ {i} \cos \theta_ {i}, \bar {r} _ {i} \sin \theta_ {i}) \bar {r} _ {i} \Delta r _ {i} \Delta \theta_ {i} \\ = \iint_ {D} f (r \cos \theta , r \sin \theta) r d r d \theta . \\ \end{array}
$$

从而得到了二重积分在极坐标系下的计算公式：

$$
\iint_ {D} f (x, y) \mathrm {d} \sigma = \iint_ {D} f (r \cos \theta , r \sin \theta) r \mathrm {d} r \mathrm {d} \theta , \tag {9.2.7}
$$

其中  $\mathrm{d}\sigma = r\mathrm{d}r\mathrm{d}\theta$  称为极坐标系中的面积元素

如同在直角坐标系中的二重积分可以化为二次积分一样，极坐标系中的二重积分也可以化为二次积分进行计算.

下面介绍极坐标系中的两种特殊的积分区域

如图9.13(a)所示，由过极点的两条射线  $\theta = \alpha, \theta = \beta$  和  $[\alpha, \beta]$  上的连续曲线  $r = r_1(\theta), r = r_2(\theta) (r_1(\theta) \leqslant r_2(\theta))$  所围成的区域称为极坐标系中的  $\theta$  型区域，可表示为

$$
D = \{(r, \theta) | r _ {1} (\theta) \leqslant r \leqslant r _ {2} (\theta), \alpha \leqslant \theta \leqslant \beta \}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/fb1b75be828837ad9c02c0c7a15d30758b557fa23055f105337f965b89ec530d.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/241b942140a575509f81d1506a6dbecb858c95862847b2ef17eceebc55fe55e4.jpg)



(b)



图9.13


如图9.13(b)所示，由两条弧  $r = r_1, r = r_2$  和  $[r_1, r_2]$  上的连续曲线  $\theta = \theta_1(r), \theta = \theta_2(r)$  ( $\theta_1(r) \leqslant \theta_2(r)$ ) 所围成的区域称为极坐标中的  $r$  型区域，可表示为

$$
D = \left\{(r, \theta) | \theta_ {1} (r) \leqslant \theta \leqslant \theta_ {2} (r), r _ {1} \leqslant r \leqslant r _ {2} \right\}.
$$

当积分区域  $D$  是  $\theta$  型区域时，(9.2.7)式的右边的二重积分可化为先对  $r$  再对 $\theta$  的累次积分

$$
\iint_ {D} f (r \cos \theta , r \sin \theta) r \mathrm {d} r \mathrm {d} \theta = \int_ {\alpha} ^ {\beta} \mathrm {d} \theta \int_ {r _ {1} (\theta)} ^ {r _ {2} (\theta)} f (r \cos \theta , r \sin \theta) r \mathrm {d} r; \tag {9.2.8}
$$

当积分区域  $D$  是  $\pmb{r}$  型区域时，(9.2.7)式的右边的二重积分可化为先对  $\theta$  再对 $\pmb{r}$  的累次积分

$$
\iint_ {D} f (r \cos \theta , r \sin \theta) r \mathrm {d} r \mathrm {d} \theta = \int_ {r _ {1}} ^ {r _ {2}} r \mathrm {d} r \int_ {\theta_ {1} (r)} ^ {\theta_ {2} (r)} f (r \cos \theta , r \sin \theta) \mathrm {d} \theta . \tag {9.2.9}
$$

若极点  $O$  在区域  $D$  的边界上(图9.14(a)), 而  $D$  的边界曲线方程为  $r = r(\theta) (\alpha \leqslant \theta \leqslant \beta)$ , 其中  $r(\theta)$  是  $[\alpha, \beta]$  上的连续函数, 则

$$
D = \{(r, \theta) | 0 \leqslant r \leqslant r (\theta), \alpha \leqslant \theta \leqslant \beta \}.
$$

按(9.2.8)公式，二重积分可化为

$$
\iint_ {D} f (r \cos \theta , r \sin \theta) r \mathrm {d} r \mathrm {d} \theta = \int_ {\alpha} ^ {\beta} \mathrm {d} \theta \int_ {0} ^ {r (\theta)} f (r \cos \theta , r \sin \theta) r \mathrm {d} r. \tag {9.2.10}
$$

若极点  $O$  在区域  $D$  内 (图9.14(b)), 而  $D$  的边界曲线方程为  $r = r(\theta) (0 \leqslant \theta \leqslant 2\pi)$ , 其中  $r(\theta)$  是  $[0, 2\pi]$  上的连续函数, 则

$$
D = \{(r, \theta) | 0 \leqslant r \leqslant r (\theta), 0 \leqslant \theta \leqslant 2 \pi \},
$$

这时二重积分化为

$$
\iint_ {D} f (r \cos \theta , r \sin \theta) r d r d \theta = \int_ {0} ^ {2 \pi} d \theta \int_ {0} ^ {r (\theta)} f (r \cos \theta , r \sin \theta) r d r. \tag {9.2.11}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/fe09d950701b8f786ab4749a6a7492face7a9f577a80267ad4de12c2144a652a.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/bf2c5ba14759789e0fffbf0f378e8e8711b46442f898f0abba4a57f2e62d4628.jpg)



(b)



图9.14


特别地, 若积分区域  $D$  是圆心在极点, 半径为  $a$  的圆形区域, 即

$$
D = \{(r, \theta) | 0 \leqslant r \leqslant a, 0 \leqslant \theta \leqslant 2 \pi \},
$$

二重积分便化为

$$
\iint_ {D} f (r \cos \theta , r \sin \theta) r \mathrm {d} r \mathrm {d} \theta = \int_ {0} ^ {2 \pi} \mathrm {d} \theta \int_ {0} ^ {a} f (r \cos \theta , r \sin \theta) r \mathrm {d} r. \tag {9.2.12}
$$

注一般来说, 积分区域为圆形区域 (或部分圆形区域、环形区域) 或被积函数形如  $f(x^{2} + y^{2})$  时, 在极坐标系中计算二重积分较为方便.

例9.2.6 计算二重积分

$$
I = \iint_ {D} \sin {\sqrt {x ^ {2} + y ^ {2}}} \mathrm {d} \sigma ,
$$

其中  $D$  是环形区域：  $\pi^2\leqslant x^2 +y^2\leqslant 4\pi^2$

解 在极坐标系中, 积分区域为  $D = \{(r,\theta)|\pi \leqslant r\leqslant 2\pi ,0\leqslant \theta \leqslant 2\pi \}$

$$
\begin{array}{l} I = \iint_ {D} \sin r \cdot r \mathrm {d} r \mathrm {d} \theta = \int_ {0} ^ {2 \pi} \mathrm {d} \theta \int_ {\pi} ^ {2 \pi} r \sin r \mathrm {d} r \\ = \int_ {0} ^ {2 \pi} [ - r \cos r + \sin r ] _ {\pi} ^ {2 \pi} d \theta \\ = - \int_ {0} ^ {2 \pi} 3 \pi d \theta = - 6 \pi^ {2}. \\ \end{array}
$$

若在直角坐标系  $Oxy$  中直接化为累次积分来计算上述二重积分, 则要把  $D$  分成如图 9.15 所示的四个小区域  $D_{1}, D_{2}, D_{3}, D_{4}$ , 且在每个小区域上将会遇到十分复杂的累次积分计算.

例9.2.7 求由球面  $x^{2} + y^{2} + z^{2} = a^{2}$  与柱面  $x^{2} + y^{2} = ax(a > 0)$  所围成的立体的体积  $V$

解 图9.16(a)显示了所求立体在第一卦限部分的图形.由对称性可得

$$
V _ {i} = 4 \iint_ {D} \sqrt {a ^ {2} - x ^ {2} - y ^ {2}} \mathrm {d} \sigma ,
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/23fc448dd7ee5f501c14a76fff782d85f29650573bd509243f45e386176bdf94.jpg)



图9.15


其中积分区域  $D$  是由半圆  $y = \sqrt{ax - x^2}$  与  $x$  轴所围成的区域 (图9.16(b)). 由于半圆  $y = \sqrt{ax - x^2}$  在极坐标系中的方程为

$$
r = a \cos \theta \quad \left(0 \leqslant \theta \leqslant \frac {\pi}{2}\right),
$$

极点  $O$  在区域  $D$  的边界上, 由 (9.2.10) 式可得

$$
V = 4 \iint_ {D} \sqrt {a ^ {2} - r ^ {2}} r \mathrm {d} r \mathrm {d} \theta = 4 \int_ {0} ^ {\frac {\pi}{2}} \mathrm {d} \theta \int_ {0} ^ {a \cos \theta} \sqrt {a ^ {2} - r ^ {2}} r \mathrm {d} r
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/f44fc5e8940785154a4e57fdcd794025a1ea51690a86beca66ed94a8e5b7946d.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/ae1ed660f3c66abacce5298a088e98cbe52bbfd6180a06b4c62164aecf29cb0f.jpg)



(b)



图9.16


$$
\begin{array}{l} = 4 \int_ {0} ^ {\frac {\pi}{2}} \left[ - \frac {1}{3} (a ^ {2} - r ^ {2}) ^ {\frac {3}{2}} \right] _ {0} ^ {a \cos \theta} d \theta = \frac {4}{3} a ^ {3} \int_ {0} ^ {\frac {\pi}{2}} (1 - \sin^ {3} \theta) d \theta \\ = \frac {2}{3} a ^ {3} \left(\pi - \frac {4}{3}\right). \\ \end{array}
$$

例9.2.8 计算二重积分

$$
I = \iint_ {D} \mathrm {e} ^ {- \left(x ^ {2} + y ^ {2}\right)} \mathrm {d} \sigma ,
$$

其中  $D$  是圆域：  $x^{2} + y^{2}\leqslant a^{2}$  ，并由此证明概率积分：

$$
J = \int_ {0} ^ {+ \infty} \mathrm {e} ^ {- x ^ {2}} \mathrm {d} x = \frac {\sqrt {\pi}}{2}. \tag {9.2.13}
$$

解 由公式(9.2.12)，有

$$
I = \int_ {0} ^ {2 \pi} d \theta \int_ {0} ^ {a} e ^ {- r ^ {2}} r d r = \int_ {0} ^ {2 \pi} \left[ - \frac {1}{2} e ^ {- r ^ {2}} \right] _ {0} ^ {a} d \theta = \pi \left(1 - e ^ {- a ^ {2}}\right). \tag {9.2.14}
$$

为证明(9.2.13)，设

$$
J (a) = \int_ {0} ^ {a} \mathrm {e} ^ {- x ^ {2}} \mathrm {d} x,
$$

有

$$
J = \lim  _ {a \rightarrow + \infty} J (a).
$$

由于

$$
\begin{array}{l} J ^ {2} (a) = \int_ {0} ^ {a} \mathrm {e} ^ {- x ^ {2}} \mathrm {d} x \cdot \int_ {0} ^ {a} \mathrm {e} ^ {- y ^ {2}} \mathrm {d} y = \int_ {0} ^ {a} \mathrm {d} x \cdot \int_ {0} ^ {a} \mathrm {e} ^ {- (x ^ {2} + y ^ {2})} \mathrm {d} y \\ = \iint_ {R} \mathrm {e} ^ {- \left(x ^ {2} + y ^ {2}\right)} \mathrm {d} \sigma , \\ \end{array}
$$

其中  $R$  为正方形 (图9.17). 设  $D_{1}, D_{2}$  为图9.17所示的四分之一圆域, 则  $D_{1} \subset R \subset D_{2}$ , 故有

$$
\iint_ {D _ {1}} \mathrm {e} ^ {- (x ^ {2} + y ^ {2})} \mathrm {d} \sigma \leqslant \iint_ {R} \mathrm {e} ^ {- (x ^ {2} + y ^ {2})} \mathrm {d} \sigma \leqslant \iint_ {D _ {2}} \mathrm {e} ^ {- (x ^ {2} + y ^ {2})} \mathrm {d} \sigma .
$$

根据(9.2.14)式，有

$$
\frac {\pi}{4} \left(1 - \mathrm {e} ^ {- a ^ {2}}\right) <   J ^ {2} (a) <   \frac {\pi}{4} \left(1 - \mathrm {e} ^ {- 2 a ^ {2}}\right),
$$

对此不等式取  $a \to +\infty$  时的极限, 就得到

$$
{ } ^ { \prime } J ^ { 2 } = \frac { \pi } { 4 } \quad \Rightarrow \quad J = \frac { \sqrt { \pi } } { 2 } .
$$

本题若在直角坐标系中直接计算, 会遇到不能用初等函数表示的积分  $\int \mathrm{e}^{-x^2}\mathrm{d}x$  而在极坐标系中就不再有此困难.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/42838ffe465399c3bffadaee4cf121a39962ba55ded01684c88e547d06ad6a67.jpg)



图9.17


![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/26ce3a90e0202ee683139f87a9355ed7d2ae806f23537e585e5de80dac9d3a63.jpg)



图9.18


例9.2.9 求双纽线  $r^2 = a^2\cos 2\theta$  所围成的平面区域(图9.18)的面积解如图9.18所示，利用图形的对称性，所求面积为

$$
A = 4 \iint_ {D} \mathrm {d} \sigma ,
$$

其中积分区域为

$$
D = \left\{(r, \theta) | 0 \leqslant r \leqslant a \sqrt {\cos 2 \theta}, 0 \leqslant \theta \leqslant \frac {\pi}{4} \right\}.
$$

于是

$$
\begin{array}{l} A = 4 \iint_ {D} \mathrm {d} \sigma = 4 \int_ {0} ^ {\frac {\pi}{4}} \mathrm {d} \theta \int_ {\dot {0}} ^ {a \sqrt {\cos 2 \theta}} r \mathrm {d} r = 4 \int_ {0} ^ {\frac {\pi}{4}} \frac {a ^ {2}}{2} \cos 2 \theta \mathrm {d} \theta \\ = a ^ {2} \sin 2 \theta \Big | _ {0} ^ {\frac {\pi}{4}} = a ^ {2}. \\ \end{array}
$$

# 9.2.3 二重积分的换元法

用极坐标计算二重积分, 其实质就是作了一个坐标变换

$$
\left\{ \begin{array}{l} x = r \cos \theta , \\ y = r \sin \theta . \end{array} \right.
$$

注意, 这个变换是一对一的, 这是二重积分换元法的一种特殊情形. 利用二重积分的换元公式可以计算比较复杂的二重积分.

定理9.2.1 设  $f(x,y)$  在  $xOy$  平面的闭区域  $D$  上连续, 变换

$$
T: x = \varphi (u, v), \quad y = \psi (u, v),
$$

将  $uOv$  平面上的闭区域  $D^{\prime}$  变为  $xOy$  平面上的闭区域  $D$  ，且

(1)  $\varphi(u, v)$ ,  $\psi(u, v)$  在  $D'$  上有一阶连续偏导数;

(2) 在  $D'$  上雅可比行列式

$$
J (u, v) = \frac {\partial (x , y)}{\partial (u , v)} \neq 0;
$$

(3) 变换  $T: D' \to D$  是一对一的, 则有

$$
\iint_ {D} f (x, y) \mathrm {d} x \mathrm {d} y = \iint_ {D ^ {\prime}} f [ \varphi (u, v), \psi (u, v) ] | J (u, v) | \mathrm {d} u \mathrm {d} v. \tag {9.2.15}
$$

公式 (9.2.15) 称为二重积分换元公式

例9.2.10 计算二重积分  $\iint_{D} \mathrm{e}^{\frac{y - x}{y + z}} \, \mathrm{d}x \, \mathrm{d}y$ , 其中  $D$  是由  $x$  轴、 $y$  轴和直线  $x + y = 2$  所围成的闭区域.

解 令  $u = y - x, v = y + x,$  则  $x = \frac{v - u}{2},y = \frac{v + u}{2}.$  于是  $xOy$  平面上的区域  $D$  对应于  $uOv$  平面上的区域  $D^{\prime}$  .由  $v = 2,u = v$  和  $u = -v$  围成，将  $D^{\prime}$  看成  $\pmb{v}$  区域：  $D^{\prime} = \{(u,v)| - v\leqslant u\leqslant v,0\leqslant v\leqslant 2\}$  .而变换的雅可比行列式为

$$
J = \frac {\partial (x , y)}{\partial (u , v)} = \left| \begin{array}{c c} - \frac {1}{2} & \frac {1}{2} \\ \frac {1}{2} & \frac {1}{2} \end{array} \right| = - \frac {1}{2}.
$$

根据公式 (9.2.15), 得

$$
\begin{array}{l} \iint_ {D} \mathrm {e} ^ {\frac {y - x}{y + x}} \mathrm {d} x \mathrm {d} y = \iint_ {D} \mathrm {e} ^ {\frac {u}{v}} \left| - \frac {1}{2} \right| \mathrm {d} u \mathrm {d} v = \frac {1}{2} \int_ {0} ^ {2} \mathrm {d} v \int_ {- v} ^ {v} \mathrm {e} ^ {\frac {u}{v}} \mathrm {d} u \\ = \frac {1}{2} \int_ {0} ^ {2} \left(\mathrm {e} - \mathrm {e} ^ {- 1}\right) v \mathrm {d} v = \mathrm {e} - \mathrm {e} ^ {- 1}. \\ \end{array}
$$

# 习题 9.2

1. 将二重积分  $\iint_{D} f(x, y) \mathrm{d}\sigma$  化为二次积分 (两种次序), 其中  $D$  分别如下:

(1) 以点  $(0,0), (2,0), (1,1)$  为顶点的三角形；

(2) 由曲线  $y = x^2$  和  $y = 1$  所围成的区域；

(3) 在第一象限中由  $y = 2x, 2y = x$  和  $xy = 2$  所围成的区域;

(4) 圆域  $x^{2} + (y - a)^{2}\leqslant a^{2}$

(5) 由直线  $x = 3, x = 5, 3x - 2y + 4 = 0$  和  $3x - 2y + 1 = 0$  所围成的区域.

2. 画出下列各二次积分所对应的二重积分的积分区域，并更换积分顺序：

(1)  $\int_0^1\mathrm{d}y\int_0^3 f(x,y)\mathrm{d}x;$

(2)  $\int_{1}^{3}\mathrm{d}y\int_{-y}^{2y}f(x,y)\mathrm{d}x;$

(3)  $\int_{1}^{\mathrm{e}}\mathrm{d}x\int_{0}^{\ln x}f(x,y)\mathrm{d}y;$

(4)  $\int_0^1\mathrm{d}x\int_0^{x^2}f(x,y)\mathrm{d}y + \int_1^3\mathrm{d}x\int_0^{\frac{1}{2} (3 - x)}f(x,y)\mathrm{d}y.$

3. 计算下列二重积分：

(1)  $\iint_{D} x \ln y \, \mathrm{d}\sigma,$  其中  $D$  为矩形域:  $0 \leqslant x \leqslant 4, 1 \leqslant y \leqslant \mathbf{e}$ ;

(2)  $\iint_{D} \left( \cos^2 x + \sin^2 y \right) \, \mathrm{d}\sigma,$  其中  $D$  为矩形域:  $0 \leqslant x \leqslant \frac{\pi}{4}, 0 \leqslant y \leqslant \frac{\pi}{4}$ ;

(3)  $\iint_{D} xy^2 \, \mathrm{d}\sigma$ , 其中  $D$  为抛物线  $y^2 = 2px$  与直线  $x = \frac{p}{2} (p > 0)$  所围成的区域;

(4)  $\iint_{D} \frac{1}{\sqrt{2a - x}} \mathrm{d}\sigma (a > 0)$ , 其中  $D$  为由  $(x - a)^2 + (y - a)^2 = a^2$  的下半圆与直线  $x = 0, y = 0$  所围成的区域;

(5)  $\iint_{D} \sqrt{x} \, \mathrm{d}\sigma$ , 其中  $D$  为圆域:  $x^2 + y^2 \leqslant x$ ;

(6)  $\iint_{D} (x - y) \, \mathrm{d}\sigma,$  其中  $D$  为由曲线  $y = 2 - x^2$  与直线  $y = 2x - 1$  所围成的区域;

(7)  $\iint_{D} \frac{x^2}{y^2} \mathrm{d}\sigma$ , 其中  $D$  为由双曲线  $xy = 1$  与直线  $x = \frac{1}{2}, y = x$  所围成的区域;

(8)  $\iint_{D} x \, \mathrm{d}\sigma$ , 其中  $D$  为由不等式  $x^2 + y^2 \geqslant 2$  和  $x^2 + y^2 \leqslant 2x$  所决定的区域.

4. 在极坐标系中计算下列二重积分：

(1)  $\iint_{D} \frac{\sin \sqrt{x^2 + y^2}}{\sqrt{x^2 + y^2}} \, \mathrm{d}\sigma,$  其中  $D$  为圆环:  $\frac{\pi^2}{9} \leqslant x^2 + y^2 \leqslant \pi^2$ ;

(2)  $\iint_{D} \sqrt{R^2 - x^2 - y^2} \, \mathrm{d}\sigma,$  其中  $D$  为圆域:  $x^2 + y^2 \leqslant Rx$ ;

(3)  $\iint_{D} \arctan \frac{y}{x} \mathrm{d}\sigma$ , 其中  $D$  为由不等式  $1 \leqslant x^{2} + y^{2} \leqslant 4, y \geqslant 0$  及  $y \leqslant x$  所决定的区域;

(4)  $\iint_{D} (x^{2} + y^{2}) \, \mathrm{d}\sigma,$  其中  $D$  为由双纽线  $(x^{2} + y^{2})^{2} = a^{2}(x^{2} - y^{2})$  所围成的区域.

5. 利用二重积分求下列图形  $D$  的面积：

(1) 由抛物线  $y^{2} = 2x + 1, y^{2} = -4x + 4$  所围成的图形；

(2) 由曲线  $x^{2} + y^{2} = 4x, x^{2} + y^{2} = 8x, y = x, y = \sqrt{3}x$  所围成的图形；

(3) 由不等式  $r \leqslant a (1 + \cos \theta)$  及  $r \leqslant a$  所决定的图形

6. 利用二重积分求下列立体  $D$  的体积：

(1) 由曲面  $z = 1 - x^2 - y^2$  和平面  $y = x, y = \sqrt{3} x, z = 0$  所围成的立体在第一卦限中的部分;

(2) 由曲面  $z = x^{2} + y^{2}$  与  $z = \sqrt{x^2 + y^2}$  所围立体

# 9.3 三重积分

# 9.3.1 三重积分的概念和性质

实例9.3.1 非均匀物体的质量. 设非均匀物体分布在三维空间中的一个有界闭域  $\Omega$  上, 其体密度  $\mu$  为点坐标  $(x,y,z)$  的连续函数  $\mu (x,y,z)$ , 求物体  $\Omega$  的质量  $m$ .

首先, 把  $\Omega$  任意分割成  $n$  个空间小区域  $\Delta V_{1}, \Delta V_{2}, \dots, \Delta V_{n}$ . 在每个小区域  $\Delta V_{i} (i = 1, 2, \dots, n)$  中任取一点  $P_{i} (\xi_{i}, \eta_{i}, \zeta_{i})$ , 当小区域  $\Delta V_{i}$  的直径很小时, 由于体密度函数  $\mu$  是  $(x, y, z)$  的连续函数, 故在  $\Delta V_{i}$  上的体密度可近似地看作常量  $\mu(\xi_{i}, \eta_{i}, \zeta_{i})$ . 若小区域  $\Delta V_{i}$  的体积用  $\Delta V_{i}$  表示, 则小区域  $\Delta V_{i}$  的质量  $\Delta m_{i}$  可以用  $\mu(\xi_{i}, \eta_{i}, \zeta_{i}) \cdot \Delta V_{i}$  近似代替, 即为

$$
\Delta m _ {i} \approx \mu \left(\xi_ {i}, \eta_ {i}, \zeta_ {i}\right) \Delta V _ {i}.
$$

这样, 整个  $\Omega$  的质量的近似值为

$$
m = \sum_ {i = 1} ^ {n} \Delta m _ {i} \approx \sum_ {i = 1} ^ {n} \mu (\xi_ {i}, \eta_ {i}, \zeta_ {i}) \Delta V _ {i}.
$$

设  $d_{i}(i = 1,2,\dots ,n)$  为小区域  $V_{i}$  的直径，并记小区域中的最大直径为

$$
\left\| \Delta V \right\| = \max  \left\{d _ {1}, d _ {2}, \dots , d _ {n} \right\},
$$

则当  $\| \Delta V\| \to 0$  时, 和式  $\sum_{i = 1}^{n}\mu (\xi_{i},\eta_{i},\zeta_{i})\Delta V_{i}$  的极限就是该非均匀物体的质量  $m$  ，即

$$
m = \lim  _ {\| \Delta V \| \to 0} \sum_ {i = 1} ^ {n} \mu (\xi_ {i}, \eta_ {i}, \zeta_ {i}) \Delta V _ {i}.
$$

由此实例可以给出三重积分的定义

定义9.3.1 设  $f(x,y,z)$  为定义在空间有界闭域  $\Omega$  上的一个有界函数, 把区域  $\Omega$  任意分成  $n$  个空间小区域, 其体积和直径分别为

$$
\Delta V _ {i} \text {和} d _ {i} (i = 1, 2, \dots , n).
$$

在每个小区域上任取一点  $P_{i}(\xi_{i},\eta_{i},\zeta_{i})$  ，作和式

$$
\sum_ {i = 1} ^ {n} f \left(\xi_ {i}, \eta_ {i}, \zeta_ {i}\right) \Delta V _ {i}. \tag {9.3.1}
$$

如果当小区域的最大直径  $\| \Delta V\| \to 0$  时, 不论区域  $\Omega$  如何分法以及点  $P_{i}(\xi_{i},\eta_{i},\zeta_{i})$  如何取法, 和式 (9.3.1) 有确定的极限  $I$ , 则称函数  $f(x,y,z)$  在区域  $\Omega$  上可积, 并称此极限  $I$  为函数  $f(x,y,z)$  在区域  $\Omega$  上的三重积分, 记作

$$
\iiint_ {\Omega} f (x, y, z) \mathrm {d} V,
$$

即

$$
\iiint_ {\Omega} f (x, y, z) \mathrm {d} V = \lim  _ {\| \Delta V \| \rightarrow 0} \sum_ {i = 1} ^ {n} f \left(\xi_ {i}, \eta_ {i}, \zeta_ {i}\right) \Delta V _ {i}, \tag {9.3.2}
$$

其中函数  $f(x,y,z)$  称为被积函数，区域  $\Omega$  称为积分区域， $\mathrm{d}V$  称为体积元素， $x,y,z$  称为积分变量.

因为三重积分的值与对积分区域  $\Omega$  的分割方式无关, 所以在直角坐标关系中经常用平行于坐标平面的三族平面来分割  $\Omega$ , 这样得到的小区域  $\Delta V_{i}$ , 除了包含边界点的小区域以外都是小长方体. 若  $\Delta V_{i}$  的三条棱长记为  $\Delta x_{i}, \Delta y_{i}, \Delta z_{i}$ , 则  $\Delta V_{i} = \Delta x_{i} \cdot \Delta y_{i} \cdot \Delta z_{i}$ . 因此我们也把三重积分记号中的体积元素  $\mathrm{d}V$  写成  $\mathrm{d}x\mathrm{d}y\mathrm{d}z$ , 这时

$$
\iiint_ {\Omega} f (x, y, z) \mathrm {d} V = \iiint_ {\Omega} f (x, y, z) \mathrm {d} x \mathrm {d} y \mathrm {d} z.
$$

若函数  $f(x,y,z)$  在有界闭域  $\Omega$  上连续, 则  $f(x,y,z)$  在  $\Omega$  上可积. 更一般的结论是: 若函数  $f(x,y,z)$  在  $\Omega$  上有界且在  $\Omega$  上除去有限个点或有限条光滑曲线或有限光滑曲面外都连续, 则  $f(x,y,z)$  在  $\Omega$  上可积 (证明从略).

设  $f(x,y,z)$  和  $g(x,y,z)$  在有界闭域  $\Omega$  上连续, 且设  $V$  为有界闭域  $\Omega$  的体积, 则三重积分有以下的性质:

(1)  $\iiint_{\Omega}[f(x,y,z) + g(x,y,z)]\mathrm{d}V = \iiint_{\Omega}f(x,y,z)\mathrm{d}V + \iiint_{\Omega}g(x,y,z)\mathrm{d}V.$

(2)  $\iiint_{\Omega} k \cdot f(x, y, z) \, \mathrm{d}V = k \iiint_{\Omega} f(x, y, z) \, \mathrm{d}V.$

(3) 如果将区域  $\Omega$  用光滑曲面分成两个区域  $\Omega_{1}$  和  $\Omega_{2}$ , 则

$$
\iiint_ {\Omega} f (x, y, z) \mathrm {d} V = \iiint_ {\Omega_ {1}} f (x, y, z) \mathrm {d} V + \iiint_ {\Omega_ {2}} f (x, y, z) \mathrm {d} V.
$$

(4) 如果在区域  $\Omega$  上, 有  $f(x,y,z)\leqslant g(x,y,z)$ , 则

$$
\iiint_ {\Omega} f (x, y, z) \mathrm {d} V \leqslant \iiint_ {\Omega} (x, y, z) \mathrm {d} V.
$$

(5) 如果  $M$  和  $m$  分别是  $f(x, y, z)$  在  $\Omega$  上的最大值与最小值, 则

$$
m V \leqslant \iiint_ {\Omega} f (x, y, z) \mathrm {d} V \leqslant M V.
$$

(6)  $\left|\iiint_{\Omega} f(x, y, z) \mathrm{d}V\right| \leqslant \iiint_{\Omega} |f(x, y, z)| \mathrm{d}V.$

(7) (三重积分中值定理) 如果函数  $f(x, y, z)$  在有界闭域  $\Omega$  上连续, 则在  $\Omega$  上至少存在一点  $P(\xi, \eta, \zeta)$ , 使得

$$
\iiint_ {\Omega} f (x, y, z) \mathrm {d} V = f (\xi , \eta , \zeta) V,
$$

其中  $V$  表示区域的体积. 特别地, 当  $f(x,y,z)$  在  $\Omega$  上恒等于1时, 有

$$
\iiint_ {\Omega} \mathrm {d} V = V.
$$

# 9.3.2 三重积分的计算

# 1. 化三重积分为累次积分

与二重积分类似, 三元函数  $f(x,y,z)$  在区域  $\Omega$  上的三重积分

$$
\iiint_ {\Omega} f (x, y, z) \mathrm {d} V
$$

也可以化为累次 (三次) 积分来计算. 首先对积分区域作一些讨论

如图9.19所示，设区域  $\Omega$  是由母线平行于  $z$  轴的柱面和曲面  $z = z_{1}(x,y)$ $z = z_{2}(x,y)$  所围成的区域，  $\Omega$  在坐标平面  $xOy$  上的投影区域为有界闭域  $D_{xy}$  ，且 $z_{1}(x,y),z_{2}(x,y)$  是  $D_{xy}$  上的连续函数，满足  $z_{1}(x,y)\leqslant z_{2}(x,y)$  .这种区域称为  $xy$  型区域，它可以表示为

$$
\Omega = \left\{(x, y, z) \mid z _ {1} (x, y) \leqslant z \leqslant z _ {2} (x, y), (x, y) \in D _ {x y} \right\}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/ccef291c1ea6a9fa100e6621f874b2be21f8acfe458e832ecdfed8d8aac1d829.jpg)



图9.19


连续函数  $f(x,y,z)$  在  $xy$  型区域  $\Omega$  上的三重积分可以化为先对  $z$  求定积分，再在区域  $D_{xy}$  上求二重积分，即

$$
\iiint_ {\Omega} f (x, y, z) \mathrm {d} V = \iint_ {D _ {x y}} \left[ \int_ {z _ {1} (x, y)} ^ {z _ {2} (x, y)} f (x, y, z) \mathrm {d} z \right] \mathrm {d} x \mathrm {d} y. \tag {9.3.3}
$$

公式(9.3.3)的证明从略.它表明，为求函数  $f(x,y,z)$  在  $xy$  型区域  $\Omega$  上的三重积分，可先将  $\Omega$  向坐标平面  $xOy$  作投影得到投影区域  $D_{xy}$ ；接着对任意取定的点  $(x,y)\in D_{xy}$ ，求函数  $f(x,y,z)$ （看作关于  $z$  的一元函数）从点  $z_{1}(x,y)$  到  $z_{2}(x,y)$  的定积分

$$
\int_ {z _ {1} (x, y)} ^ {z _ {2} (x, y)} f (x, y, z) \mathrm {d} z,
$$

由此得到一个关于  $x, y$  的二元函数; 最后再求该二元函数在区域  $D_{xy}$  上的二重积分. 通过这三个步骤, 就得到  $f(x, y, z)$  在区域  $\Omega$  上的三重积分.

如果区域  $D_{xy}$  为

$$
D _ {x y} = \left\{(x, y) | y _ {1} (x) \leqslant y \leqslant y _ {2} (x), a \leqslant x \leqslant b \right\},
$$

是  $x$  型区域, 则  $\Omega$  可表示为

$$
\Omega = \left\{(x, y, z) | z _ {1} (x, y) \leqslant z \leqslant z _ {2} (x, y), y _ {1} (x) \leqslant y \leqslant y _ {2} (x), a \leqslant x \leqslant b \right\}.
$$

于是，三重积分最终化为三次积分

$$
\iiint_ {\Omega} f (x, y, z) \mathrm {d} V = \int_ {a} ^ {b} \left[ \int_ {y _ {1} (x)} ^ {y _ {2} (x)} \left(\int_ {z _ {1} (x, y)} ^ {z _ {2} (x, y)} f (x, y, z) \mathrm {d} z\right) \mathrm {d} y \right] \mathrm {d} x. \tag {9.3.4}
$$

(9.3.3)式和(9.3.4)式又可分别简单地写成

$$
\iiint_ {\Omega} f (x, y, z) \mathrm {d} V = \iint_ {D _ {x y}} \mathrm {d} x \mathrm {d} y \int_ {z _ {1} (x, y)} ^ {z _ {2} (x, y)} f (x, y, z) \mathrm {d} z \tag {9.3.5}
$$

和

$$
\iiint_ {\Omega} f (x, y, z) \mathrm {d} V = \int_ {a} ^ {b} \mathrm {d} x \int_ {y _ {1} (x)} ^ {y _ {2} (x)} \mathrm {d} y \int_ {z _ {1} (x, y)} ^ {z _ {2} (x, y)} f (x, y, z) \mathrm {d} z. \tag {9.3.6}
$$

类似地, 可以讨论  $\Omega$  为  $yz$  型和  $zx$  型区域的情形 (这两类区域的定义请读者自行给出).

当  $\Omega$  为  $yz$  型区域时, 则有公式

$$
\iiint_ {\Omega} f (x, y, z) \mathrm {d} V = \iint_ {D _ {y z ^ {\prime}}} \mathrm {d} y \mathrm {d} z \int_ {x _ {1} (y, z)} ^ {x _ {2} (y, z)} f (x, y, z) \mathrm {d} x, \tag {9.3.7}
$$

其中  $D_{yz}$  是  $\Omega$  在坐标平面  $yOz$  上的投影区域,  $x = x_{2}(y,z)$  和  $x = x_{1}(y,z)$  分别是围成  $\Omega$  的前后两个曲面的区域.

当  $\Omega$  为  $zx$  型区域时候, 则有公式

$$
\iiint_ {\Omega} f (x, y, z) \mathrm {d} V = \iint_ {D _ {z x}} \mathrm {d} z \mathrm {d} x \int_ {y _ {1} (z, x)} ^ {y _ {2} (z, x)} f (x, y, z) \mathrm {d} y, \tag {9.3.8}
$$

其中  $D_{zx}$  是  $\Omega$  在坐标平面  $zOx$  上的投影区域,  $y = y_{1}(z,x)$  和  $y = y_{2}(z,x)$  分别是围成  $\Omega$  的左右两个曲面的函数.

(9.3.7) 式和 (9.3.8) 式右边的积分也可进一步化成三次积分

注意, 这里讨论的区域  $\Omega$  有如下几何特征: 若区域  $\Omega$  在某个坐标平面上的投影为平面区域  $D$ , 过  $D$  内任何一点作垂直于  $D$  所在坐标平面的直线, 则该直线与  $\Omega$  的边界曲面至多有两个交点. 对于一般区域, 则可通过添加若干辅助平面 (或曲面), 把空间区域分成有限个  $xy$  型,  $yz$  型,  $zx$  型区域, 然后再分别利用公式 (9.3.4), (9.3.7) 和 (9.3.8) 来计算三重积分.

例9.3.1 计算三重积分  $\iiint_{\Omega} x \, \mathrm{d}x \, \mathrm{d}y \, \mathrm{d}z$ ，其中  $\Omega$  为三个坐标平面与平面  $x + 2y + z = 1$  所围成的闭区域。

解 作闭区域  $\Omega$  如图9.20. 将  $\Omega$  投影到  $xOy$  平面上得  $D_{xy}$ , 于是  $0 \leqslant z \leqslant 1 - x - 2y$ . 而  $D_{xy}$  可以表示为

$$
D _ {x y} = \left\{(x, y) \mid 0 \leqslant y \leqslant \frac {1}{2} (1 - x), 0 \leqslant x \leqslant 1 \right\},
$$

于是

$$
\begin{array}{l} \iiint_ {\Omega} x \mathrm {d} x \mathrm {d} y \mathrm {d} z = \int_ {0} ^ {1} \mathrm {d} x \int_ {0} ^ {\frac {1}{2} (1 - x)} \mathrm {d} y \int_ {0} ^ {1 - x - 2 y} x \mathrm {d} z = \int_ {0} ^ {1} x \mathrm {d} x \int_ {0} ^ {\frac {1}{2} (1 - x)} (1 - x - 2 y) \mathrm {d} y \\ = \frac {1}{4} \int_ {0} ^ {1} x (1 - 2 x + x ^ {2}) \mathrm {d} x = \frac {1}{4 8}. \\ \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/12dd3fa98a6ffc3b893d5c9133ff59cfc1b3d028582262d3dbd0f485a792227b.jpg)



图9.20


例9.3.2 计算三重积分  $I = \iiint_{\Omega} y \cos(z + x) \, \mathrm{d}V$ ，其中  $\Omega$  是由抛物柱面  $y = \sqrt{x}$  与平面  $y = 0, z = 0, x + z = \frac{\pi}{2}$  所围成的区域（图9.21(a))。

解 作  $\Omega$  向坐标平面  $xOy$  的投影 (图9.21(b)),

$$
D _ {x y} = \left\{(x, y) | 0 \leqslant y \leqslant \sqrt {x}, 0 \leqslant x \leqslant \frac {\pi}{2} \right\}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/e5ea11fcc3e28d3b85460ed0ef4e859da383ec7c5f69d86046a30d802a2a3ee7.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/94ef51071ab3cc79e9118a7ccd73ec5d219bb406ddfbdfb0273214134efec003.jpg)



(b)



图9.21


$\Omega$  的上、下两个边界面分别是  $z = \frac{\pi}{2} - x, z = 0$ . 由公式 (9.3.6) 可得

$$
\begin{array}{l} I = \iint_ {D _ {x y}} \mathrm {d} x \mathrm {d} y \int_ {0} ^ {\frac {\pi}{2} - x} y \cos (z + x) \mathrm {d} z \\ = \int_ {0} ^ {\frac {\pi}{2}} \mathrm {d} x \int_ {0} ^ {\sqrt {x}} y \mathrm {d} y \int_ {0} ^ {\frac {\pi}{2} - x} \cos (z + x) \mathrm {d} z = \int_ {0} ^ {\frac {\pi}{2}} \mathrm {d} x \int_ {0} ^ {\sqrt {x}} y (1 - \sin x) \mathrm {d} y \\ = \frac {1}{2} \int_ {0} ^ {\frac {\pi}{2}} x (1 - \sin x) \mathrm {d} x = \frac {\pi^ {2}}{1 6} - \frac {1}{2}. \\ \end{array}
$$

如果将  $\Omega$  看成  $zx$  型区域, 则  $\Omega$  在坐标平面  $zOx$  上的投影  $D_{zx}$  是由直线  $z = 0, x = 0$  和  $z = \frac{\pi}{2} - x$  所围成的区域, 此时  $\Omega$  的左右两个边界分别是平面  $y = 0$

和抛物柱面  $y = \sqrt{x}$  由公式(9.3.7)得到

$$
\begin{array}{l} I = \iint_ {D _ {z x}} \mathrm {d} z \mathrm {d} x \int_ {0} ^ {\sqrt {x}} y \cos (z + x) \mathrm {d} y \\ = \int_ {0} ^ {\frac {\pi}{2}} \mathrm {d} x \int_ {0} ^ {\frac {\pi}{2} - x} \cos (z + x) \mathrm {d} z \int_ {0} ^ {\sqrt {x}} y \mathrm {d} y = \frac {1}{2} \int_ {0} ^ {\frac {\pi}{2}} x \mathrm {d} x \int_ {0} ^ {\frac {\pi}{2} - x} \cos (z + x) \mathrm {d} z \\ = \frac {1}{2} \int_ {0} ^ {\frac {\pi}{2}} x (1 - \sin x) d x = \frac {\pi^ {2}}{1 6} - \frac {1}{2}. \\ \end{array}
$$

# 2. 利用柱面坐标计算三重积分

引入柱面坐标系. 如图 9.22(a) 所示, 在空间直角坐标系  $Oxyz$  的坐标平面  $xOy$  上建立以原点为极点,  $x$  轴的正半轴为极轴的极坐标系, 则点  $P(x,y,z)$  在  $xOy$  平面上的投影点  $Q$  可用极坐标表示为  $(r,\theta)$ . 从而由点  $P$  的空间位置决定了一个数组  $(r,\theta,z)$ . 反之, 给定一个数组  $(r,\theta,z)$ , 可以在坐标平面上作出极坐标为  $(r,\theta)$  的点  $Q$ , 再过点  $Q$  作坐标平面  $xOy$  的垂线, 在垂线上取竖坐标为  $z$  的点  $P$ , 这说明数组  $(r,\theta,z)$  唯一地对应着空间的一点  $P$ , 称数组  $(r,\theta,z)$  为点  $P$  的柱面坐标.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/267bc95b3b75a75517c548b660b49e80190ccc6fdfef781d69cba5f93d3c4084.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/3d28777182e4b94338b01bc7fdd4d6608080a979b42e783485b9cdca0b7ee742.jpg)



(b)



图9.22


在柱面坐标  $(r,\theta ,z)$  中,前两个坐标  $(r,\theta)$  是点  $P$  在  $xOy$  平面上的投影点的极坐标，而第三个坐标  $\textit{\textbf{z}}$  是点  $P$  的竖坐标.当  $P$  取遍空间一切点时，  $r,\theta ,z$  的取值范

围规定为

$$
0 \leqslant r <   + \infty , \quad 0 \leqslant \theta <   2 \pi , \quad - \infty <   z <   + \infty .
$$

点  $P$  的直角坐标  $(x,y,z)$  与其柱面坐标  $(r,\theta ,z)$  之间的关系为

$$
\left\{ \begin{array}{l l} x = r \cos \theta , \\ y = r \sin \theta , \\ z = z. \end{array} \right.
$$

在柱面坐标系下，三组坐标面（见图9.22(b)）分别是

$r = r_0$  表示以  $z$  轴为对称轴、  $r_0$  为半径的圆柱面；

$\theta = \theta_0$  表示过  $z$  轴的一个半平面, 它与坐标半平面  $zOx (x \geqslant 0)$  所成二面角为  $\theta_0$ ;

$z = z_{0}$  表示过点  $(0,0,z_0)$  且平行于坐标平面  $xOy$  的平面.

柱面坐标为  $(r_0,\theta_0,z_0)$  的点, 是上述柱面坐标系中三个坐标面的唯一交点. 在柱面坐标系中, 计算三重积分时, 可以用  $r$  为常数,  $\theta$  为常数,  $z$  为常数三组坐标面来分割积分区域  $\Omega$ , 它们把  $\Omega$  分成  $n$  个如图9.23所示的小区域  $\Delta \Omega_i (i = 1,2,\dots,n)$ , 其体积  $\Delta V_i$  等于底面  $ABCD$  的面积  $\overline{r}_i \cdot \Delta r_i \cdot \Delta \theta_i$  乘以高  $\Delta z_i$ , 即

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/20cc11effda92525b333d6dd6b1c71aa1b9b96cfb874674b6e448cd588ecbb77.jpg)



图9.23


其中  $\overline{r}_i = r_i + \frac{1}{2}\Delta r_i$  于是，由三重积分的定义，有

$$
\begin{array}{l} \iiint_ {\Omega} f (x, y, z) \mathrm {d} V = \operatorname * {l i m} _ {\| \Delta V \| \to 0} \sum_ {i = 1} ^ {n} f (\overline {{{r}}} _ {i} \cos \theta_ {i}, \overline {{{r}}} _ {i} \sin \theta_ {i}) \overline {{{r}}} _ {i} \cdot \Delta r _ {i} \cdot \Delta \theta_ {i} \cdot \Delta z _ {i} \\ = \iiint_ {\Omega} f (r \cos \theta , r \sin \theta) r d r d \theta d z, \tag {9.3.9} \\ \end{array}
$$

其中  $\mathrm{d}V = r\mathrm{d}r\mathrm{d}\theta \mathrm{d}z$  是在柱面坐标系中的体积元素

在柱面坐标系中的三重积分与直角坐标系中的三重积分类似, 也可以化为三次积分.

例9.3.3 计算三重积分

$$
I = \iiint_ {\Omega} z \sqrt {x ^ {2} + y ^ {2}} \mathrm {d} V,
$$

其中  $\Omega$  是由抛物面  $x^{2} + y^{2} = z$  与  $x^{2} + y^{2} = 4 - z$  所围成的空间区域 (图9.24).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/4a29f10582a01ed490a6286540ca9f2c4945ea5a5136dd95981aeef10af892ca.jpg)



图9.24


解 抛物面  $x^{2} + y^{2} = z$  与  $x^{2} + y^{2} = 4 - z$  的交线  $C$  的方程为

$$
C: \left\{ \begin{array}{l} x ^ {2} + y ^ {2} = z, \\ x ^ {2} + y ^ {2} = 4 - z, \end{array} \right.
$$

从中消去  $z$  ，得到它在坐标平面  $xOy$  上的投影曲线  $C_1$  的方程为

$$
C _ {1}: \left\{ \begin{array}{l} x ^ {2} + y ^ {2} = 2, \\ z = 0. \end{array} \right.
$$

于是,  $\Omega$  在坐标平面  $xOy$  上的投影区域  $D_{xy}$  是圆域

$$
x ^ {2} + y ^ {2} \leqslant 2.
$$

由于抛物线  $x^{2} + y^{2} = z$  与  $x^{2} + y^{2} = 4 - x$  在柱面坐标系中的方程分别为

$$
r ^ {2} = z \quad {\text {与}} \quad r ^ {2} = 4 - z,
$$

所以积分区域  $\Omega$  在柱面坐标系中可以表示为

$$
\Omega = \left\{(r, \theta , z) | r ^ {2} \leqslant z \leqslant 4 - r ^ {2}, 0 \leqslant r \leqslant \sqrt {2}, 0 \leqslant \theta \leqslant 2 \pi \right\}.
$$

由公式 (9.3.9) 可得

$$
\begin{array}{l} I = \iiint_ {\Omega} z r ^ {2} \mathrm {d} r \mathrm {d} \theta \mathrm {d} z = \int_ {0} ^ {2 \pi} \mathrm {d} \theta \int_ {0} ^ {\sqrt {2}} \mathrm {d} r \int_ {r ^ {2}} ^ {4 - r ^ {2}} z r ^ {2} \mathrm {d} z \\ = 2 \pi \int_ {0} ^ {\sqrt {2}} \frac {1}{2} r ^ {2} \left[ (4 - r ^ {2}) ^ {2} - r ^ {4} \right] d r = 8 \pi \int_ {0} ^ {\sqrt {2}} (2 r ^ {2} - r ^ {4}) d r \\ = \frac {6 4}{1 5} \sqrt {2} \pi . \\ \end{array}
$$

# 3. 利用球面坐标计算三重积分

引入球面坐标系也可以对三重积分进行计算. 如图 9.25 所示, 在空间直角坐标系  $Oxyz$  中的一个点  $P$  可以确定一个数组  $(\rho, \theta, \varphi)$ , 其中  $\rho$  是点  $P$  到原点  $O$  的距离,  $\theta$  是坐标半平面  $zOx (x \geqslant 0)$  到通过  $z$  轴和点  $P$  的半平面的转角, 而  $\varphi$  是  $z$  轴正方向到  $\overline{OP}$  的转角. 反之, 给定了一个数组  $(\rho, \theta, \varphi)$ , 按上述  $\rho, \theta, \varphi$  的定义即可决定空间上的一个点  $P$ , 我们称数组  $(\rho, \theta, \varphi)$  为点  $P$  的球面坐标.

当点  $P$  取遍空间一切点时， $\rho, \theta, \varphi$  的取值范围规定为

$$
0 \leqslant \rho <   + \infty , \quad 0 \leqslant \theta <   2 \pi , \quad 0 \leqslant \varphi \leqslant \pi ,
$$

点  $P$  的直角坐标  $(x,y,z)$  与其球面坐标  $(\rho ,\theta ,\varphi)$  之间的关系为

$$
\left\{ \begin{array}{l l} x = \rho \sin \varphi \cos \theta , \\ y = \rho \sin \varphi \sin \theta , \\ z = \rho \cos \varphi . \end{array} \right. \tag {9.3.10}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/ad50308978bd4d7e7da3772e0c57bee5ef3541fca463762733f4a6b2e62651f7.jpg)



图9.25


![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/84e5f5a467d2e766a4f8027dfd2e812c31d129ec5b3c098e66afccd49b5d949d.jpg)



图9.26


在球面坐标系下, 三组坐标面是

$\rho = \rho_0$  表示以原点为球心,  $\rho_0$  为半径的球面;

$\theta = \theta_0$  表示过  $z$  轴且与坐标平面  $zOx(x\geqslant 0)$  夹角为  $\theta_0$  的半平面；

$\varphi = \varphi_0$  表示以原点为顶点,  $z$  轴为对称轴且以  $2\varphi_0$  为顶角的圆锥面.

球面坐标为  $(\rho_0,\theta_0,\varphi_0)$  的点,是上述球面坐标系中三个坐标面的唯一交点.

在球面坐标系中计算三重积分时, 可以用过  $\rho =$  常数,  $\theta =$  常数,  $\varphi =$  常数三组坐标面来分割区域  $\Omega$ , 它们把  $\Omega$  分成  $n$  个如图9.26所示的小区域  $\Delta V_{i}$ . 由于  $\Delta V_{i}$  可近似地看成边长分别为  $\Delta \rho_{i}, \rho_{i} \Delta \varphi_{i}$  和  $\rho_{i} \sin \varphi_{i} \Delta \theta_{i}$  的长方体, 因而其体积

$$
\Delta V _ {i} \approx \rho_ {i} ^ {2} \sin \varphi_ {i} \Delta \theta_ {i} \Delta \rho_ {i} \Delta \varphi_ {i}.
$$

取  $\mathrm{d}V = \rho^2\sin \varphi \mathrm{d}\rho \mathrm{d}\theta \mathrm{d}\varphi$  作为球面坐标系下的体积元素, 便得到在球面坐标系

下三重积分的计算公式：

$$
\begin{array}{l} \iiint_ {\Omega} f (x, y, z) \mathrm {d} V \\ = \iiint_ {\Omega} f (\rho \cos \theta \sin \varphi , \rho \sin \theta \sin \varphi , \rho \cos \varphi) \rho^ {2} \sin \varphi d \rho d \theta d \varphi . \tag {9.3.11} \\ \end{array}
$$

在球面坐标系中的三重积分同样可以化为三次积分

例9.3.4 计算三重积分

$$
I = \iiint_ {\Omega} z ^ {3} \mathrm {d} V,
$$

其中  $\Omega$  是由球  $x^{2} + y^{2} + z^{2} = 2az$  与锥面  $\sqrt{x^2 + y^2} = z\tan \alpha \left(0 < \alpha < \frac{\pi}{2}\right)$  所围成的区域.

解  $\Omega$  的图形如图9.27所示, 使用球面坐标系下的公式(9.3.11)进行计算. 由于球面  $x^{2} + y^{2} + z^{2} = 2az$  与锥面  $\sqrt{x^2 + y^2} = z\tan \alpha$  在球面坐标系下的方程分别为  $\rho = 2a\cos \varphi$  与  $\varphi = \alpha$ , 因此区域  $\Omega$  在球面坐标系中可表示为

$$
\Omega = \left\{\left(\rho , \theta , \varphi\right) | 0 \leqslant \rho \leqslant 2 a \cos \varphi , 0 \leqslant \theta \leqslant 2 \pi , 0 \leqslant \varphi \leqslant \alpha \right\}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/cd594cdedaa8fe9d6755ef46a1b4d7a4794a6633a12bebd05ac3ef76f021fab1.jpg)



图9.27


由公式 (9.3.11) 可得

$$
\begin{array}{l} I = \iiint_ {\Omega} z ^ {3} \mathrm {d} V = \iiint_ {\Omega} \rho^ {5} \cos^ {3} \varphi \sin \varphi \mathrm {d} \rho \mathrm {d} \theta \mathrm {d} \varphi \\ = \int_ {0} ^ {2 \pi} d \theta \int_ {0} ^ {\alpha} d \varphi \int_ {0} ^ {2 a \cos \varphi} \rho^ {5} \cos^ {3} \varphi \sin \varphi d \rho = 2 \pi \int_ {0} ^ {\alpha} \frac {3 2}{3} a ^ {6} \cos^ {9} \varphi \sin \varphi d \varphi \\ = \frac {3 2 \pi}{1 5} a ^ {6} (1 - \cos^ {1 0} \alpha). \\ \end{array}
$$

# 习题 9.3

1. 把三重积分  $\iiint_{\Omega} f(x, y, z) \mathrm{d}V$  化为三次积分，其中  $\Omega$  分别是

(1) 由平面  $x = 1, x = 2, z = 0, y = x$  和  $z = y$  所围成的区域;

(2) 在第一卦限中由柱面  $z = \sqrt{y}$  与平面  $x + y = 4, x = 0, z = 0$  所围成的区域;

(3) 由抛物面  $z = 3x^{2} + y^{2}$  和柱面  $z = 1 - x^{2}$  所围成的区域

2. 计算下列三重积分：

(1)  $\iiint_{\Omega} xy \, \mathrm{d}V,$  其中  $\Omega$  是由  $0 \leqslant z \leqslant \frac{1}{6}(12 - 3x - 2y)$  和不等式  $0 \leqslant x \leqslant 1, 0 \leqslant y \leqslant 3$  所确定的区域;

(2)  $\iiint_{\Omega} \frac{1}{(1 + x + y + z)^3} \mathrm{d}V,$  其中  $\Omega$  为平面  $x + y + z = 1, x = 0, y = 0, z = 0$  所围成的区域;

(3)  $\iiint_{\Omega} z \, \mathrm{d}V$ , 其中  $\Omega$  是由锥面  $z = \frac{h}{R} \sqrt{x^2 + y^2}$  与平面  $z = h$  ( $R > 0, h > 0$ ) 所围成的闭区域.

3. 用柱面坐标或球面坐标将三重积分  $\iiint_{\Omega} f(x, y, z) \mathrm{d}V$  化为三次积分，其中  $\Omega$  分别是如下各组不等式所确定的区域：

(1)  $x^{2} + y^{2} + z^{2}\leqslant a^{2},\quad x^{2} + y^{2} + z^{2}\leqslant 2az;$

(2)  $0 \leqslant z \leqslant x^{2} + y^{2}, x^{2} + y^{2} \leqslant a^{2}, y \geqslant 0;$

(3)  $x^{2} + y^{2} + z^{2}\leqslant a^{2},z^{2}\leqslant 3(x^{2} + y^{2})$

(4)  $x^{2} + y^{2} + z^{2}\leqslant a^{2},\quad x\geqslant 0,\quad y\geqslant 0,\quad z\geqslant 0.$

4. 在柱面坐标系中或球面坐标系中计算下列三重积分：

(1)  $\iiint \left(x^{2} + y^{2}\right)\mathrm{d}V,$  其中  $\Omega$  是由曲面  $x^{2} + y^{2} = 2z$  和平面  $z = 2$  所围成的区域;

(2)  $\iiint_{\Omega} \sqrt{x^2 + y^2 + z^2} \, \mathrm{d}V,$  其中  $\Omega$  是由球面  $x^2 + y^2 + z^2 = z$  所围成的闭区域;

(3)  $\iiint_{\Omega} z \sqrt{x^2 + y^2} \, \mathrm{d}V,$  其中  $\Omega$  是由  $x = \sqrt{2y - y^2}$  及平面  $x = 0, z = 0, z = 1$  所围成的区域;

(4)  $\iiint_{\Omega} \frac{\sin \sqrt{x^2 + y^2 + z^2}}{x^2 + y^2 + z^2} \, \mathrm{d}V,$  其中  $\Omega$  是球壳  $\frac{1}{4} \leqslant x^2 + y^2 + z^2 \leqslant 1$  在第一卦限中的部分.

5. 利用三重积分求下列立体  $\Omega$  的体积, 其中  $\Omega$  分别为

(1) 由柱面  $z = 9 - y^2$  和平面  $3x + 4y = 12, x = 0, z = 0$  所围成的区域;

(2) 由抛物面  $x^{2} + y^{2} = z$  与  $x^{2} + y^{2} = 8 - z$  所围成的区域;

(3) 由抛物面  $z = x^{2} + y^{2}, z = 2(x^{2} + y^{2})$  和柱面  $x = \sqrt{y}$  以及平面  $y = x$  所围成的区域.

# 9.4 重积分的应用

由引入重积分概念时所举的实例知道，二重积分可用来计算平面区域的面积、空间立体的体积及非均匀物体的质量等。本节进一步介绍二重积分在计算空间曲面的面积和非均匀物体的重心，平面薄板的转动惯量的应用。

# 9.4.1 曲面的面积

设曲面  $S$  的方程为  $z = z(x,y)$ , 它在坐标平面  $xOy$  上的投影区域为  $D$ ,  $z(x,y)$  在  $D$  上有连续的一阶偏导数  $z_x'(x,y), z_y'(x,y)$ , 因而在曲面上每一点处都存在切平面和法线, 且切平面的变化是连续的 (这种曲面称为光滑曲面). 下面用微元法求曲面的面积 (为方便起见, 不加区别地将曲面  $S$  的面积仍然记为  $S$ ).

如图9.28所示，在区域  $D$  上任取微小区域  $\mathrm{d}\sigma$  (其面积仍记作  $\mathrm{d}\sigma$  )，以  $\mathrm{d}\sigma$  的边界为准线作母线平行于  $z$  轴的柱面，此柱面在  $S$  上截下一个微小的曲面(称为曲面 $S$  的微元)  $\Delta S,$  其面积仍然记作  $\Delta S.$  在曲面微元  $\Delta S$  上任取一点  $M(x,y,z(x,y))$  过点  $M$  作曲面  $S$  的切平面，此切平面被柱面截下切平面微元  $\Delta \Pi$  (其面积仍记为 $\Delta \Pi)$  .当  $\mathrm{d}\sigma$  的直径非常小时，由于  $z = z(x,y)$  偏导连续，故可用  $\Delta \Pi$  近似代替  $\Delta S,$  也就是

$$
\Delta S \approx \Delta \Pi .
$$

设此切平面的法向量与  $z$  轴正向所夹的锐角为  $\gamma$ , 则  $\Delta \Pi$  与其投影  $\mathrm{d}\sigma$  的面积之间的关系为

$$
\mathrm {d} \sigma = \Delta \Pi \cos \gamma ,     \text {或 者}         \Delta \Pi = \frac {\mathrm {d} \sigma}{\cos \gamma}.
$$

由前面关于曲面的切平面与法线的有关知识可知

$$
\cos \gamma = \frac {1}{\sqrt {1 + z _ {x} ^ {\prime 2} + z _ {y} ^ {\prime 2}}}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/180bcf0555539fcf4e288a9288694a6028a8c3e6e3f6b5f84ca8d8e89d98fdae.jpg)



图9.28


可以证明当  $\mathrm{d}\sigma$  的直径趋于零时  $\Delta S - \Delta \Pi$  是比  $\mathrm{d}\sigma$  高阶的无穷小, 因而有

$$
\mathrm {d} S = \Delta \Pi = \sqrt {1 + z _ {x} ^ {\prime 2} + z _ {y} ^ {\prime 2}} \mathrm {d} \sigma . \tag {9.4.1}
$$

由此得到光滑曲面  $S$  的面积计算公式：

$$
S = \iint_ {D} \mathrm {d} S = \iint_ {D} \sqrt {1 + z _ {x} ^ {\prime 2} + z _ {y} ^ {\prime 2}} \mathrm {d} \sigma . \tag {9.4.2}
$$

由(9.4.1)式给出的  $\mathrm{d}S$  称为曲面  $z = z(x,y)$  的面积元素

类似地, 当曲面  $S$  的方程为  $x = x(y,z)$  或  $y = y(x,z)$  时, 相应的面积计算公式分别为

$$
S = \iint_ {D ^ {\prime}} \sqrt {1 + x _ {y} ^ {\prime 2} + x _ {z} ^ {\prime 2}} d \sigma , \tag {9.4.3}
$$

与

$$
S = \iint_ {D ^ {\prime \prime}} \sqrt {1 + y _ {x} ^ {\prime 2} + y _ {z} ^ {\prime 2}} \mathrm {d} \sigma , \tag {9.4.4}
$$

其中  $D^{\prime}$  和  $D''$  分别是曲面  $S$  在坐标平面  $yOz$  和  $zOx$  上的投影区域

例9.4.1 求半径为  $a$  的球的表面积

解 先求上半球面的表面积. 取上半球面方程  $z = \sqrt{a^2 - x^2 - y^2}$ , 它在  $xOy$  平面上的投影区域  $D$  可表示为  $x^2 + y^2 \leqslant a^2$ . 由

$$
\frac {\partial z}{\partial x} = \frac {- x}{\sqrt {a ^ {2} - x ^ {2} - y ^ {2}}}, \quad \frac {\partial z}{\partial y} = \frac {- y}{\sqrt {a ^ {2} - x ^ {2} - y ^ {2}}},
$$

所以

$$
\sqrt {1 + \left(\frac {\partial z}{\partial x}\right) ^ {2} + \left(\frac {\partial z}{\partial y}\right) ^ {2}} = \frac {a}{\sqrt {a ^ {2} - x ^ {2} - y ^ {2}}}.
$$

由于此函数在闭区域  $D = \{(x,y)|x^2 +y^2\leqslant a^2\}$  上无界，不能直接应用曲面面积公式，所以先取区域  $D_{1}$  ：  $x^{2} + y^{2}\leqslant b^{2}(0 < b < a)$  为积分区域，算出相应于  $D_{1}$  上的球面面积  $A_{1}$  后，令  $b\to a$  ，取  $A_{1}$  的极限就得到半球面的面积

$$
A _ {1} = \iint_ {D _ {1}} \frac {a}{\sqrt {a ^ {2} - x ^ {2} - y ^ {2}}} \mathrm {d} \sigma ,
$$

利用极坐标

$$
\begin{array}{l} A _ {1} = \iint_ {D _ {1}} \frac {a}{\sqrt {a ^ {2} - r ^ {2}}} r \mathrm {d} r \mathrm {d} \theta = a \int_ {0} ^ {2 \pi} \mathrm {d} \theta \int_ {0} ^ {b} \frac {a}{\sqrt {a ^ {2} - r ^ {2}}} r \mathrm {d} r \\ = 2 \pi a \int_ {0} ^ {b} \frac {1}{\sqrt {a ^ {2} - r ^ {2}}} r \mathrm {d} r = 2 \pi a \left(a - \sqrt {a ^ {2} - b ^ {2}}\right), \\ \end{array}
$$

取极限

$$
\lim  _ {b \rightarrow a} A _ {1} = \lim  _ {b \rightarrow a} 2 \pi a \left(a - \sqrt {a ^ {2} - b ^ {2}}\right) = 2 \pi a ^ {2}.
$$

这就是半个球面的面积. 整个球面积就是

$$
A = 4 \pi a ^ {2}.
$$

# 9.4.2 物体的重心

设一平面薄板位于平面区域  $D$  上, 它在点  $P(x,y)$  处的面密度为  $\mu (x,y)$ , 且  $\mu (x,y)$  是  $D$  上的连续函数, 下面来求薄板的重心.

在区域  $D$  上任一点  $P(x,y)$  处取一面积微元  $\mathrm{d}\sigma$  ，对应于  $\mathrm{d}\sigma$  的质量微元为  $\mathrm{dm} = \mu (x,y)\mathrm{d}\sigma$  .当把  $\mathrm{dm}$  近似看作一个质点时，  $\mathrm{dm}$  关于  $y$  轴和  $x$  轴的静力矩分别为

$$
\left\{ \begin{array}{l} \mathrm {d} M _ {y} = x \mu (x, y) \mathrm {d} \sigma , \\ \mathrm {d} M _ {x} = y \mu (x, y) \mathrm {d} \sigma . \end{array} \right.
$$

于是, 整块薄板关于  $y$  轴和  $x$  轴的静力矩分别为

$$
\left\{ \begin{array}{l l} M _ {y} = \underset {D} {\iint} x \mu (x, y) \mathrm {d} \sigma , \\ M _ {x} = \underset {D} {\iint} y \mu (x, y) \mathrm {d} \sigma . \end{array} \right.
$$

根据重心的定义，便得到薄板的重心坐标分别为

$$
\left\{ \begin{array}{l} x _ {G} = \frac {M _ {y}}{m} = \frac {\iint_ {D} x \mu (x , y) \mathrm {d} \sigma}{\iint_ {D} \mu (x , y) \mathrm {d} \sigma}, \\ y _ {G} = \frac {M _ {x}}{m} = \frac {\iint_ {D} y \mu (x , y) \mathrm {d} \sigma}{\iint_ {D} \mu (x , y) \mathrm {d} \sigma}. \end{array} \right. \tag {9.4.5}
$$

若平面薄板的密度为常数  $\mu$  ，则由上式得到

$$
\left\{ \begin{array}{l} x _ {G} = \frac {1}{\sigma} \iint_ {D} x \mathrm {d} \sigma , \\ y _ {G} = \frac {1}{\sigma} \iint_ {D} y \mathrm {d} \sigma . \end{array} \right. \tag {9.4.6}
$$

类似地, 设空间物体  $\Omega$  的体密度为  $\mu(x,y,z)$ , 则  $\Omega$  的重心  $G(x_{G},y_{G},z_{G})$  的坐标为

$$
\left\{ \begin{array}{l} x _ {G} = \frac {\iiint_ {G} x \mu (x , y , z) \mathrm {d} V}{\iiint_ {G} \mu (x , y , z) \mathrm {d} V}, \\ y _ {G} = \frac {\iiint_ {G} y \mu (x , y , z) \mathrm {d} V}{\iiint_ {G} \mu (x , y , z) \mathrm {d} V}, \\ z _ {G} = \frac {\iiint_ {G} z \mu (x , y , z) \mathrm {d} V}{\iiint_ {G} \mu (x , y , z) \mathrm {d} V}. \end{array} \right. \tag {9.4.7}
$$

若空间物体  $\Omega$  的体密度为常数  $\mu$ , 则 (9.4.7) 式就变为

$$
\left\{ \begin{array}{l} x _ {G} = \frac {1}{V} \iiint_ {G} x \mathrm {d} V, \\ y _ {G} = \frac {1}{V} \iiint_ {G} y \mathrm {d} V, \\ z _ {G} = \frac {1}{V} \iiint_ {G} z \mathrm {d} V, \end{array} \right.
$$

其中  $V = \iiint_{G} \mathrm{d}V$  是  $\Omega$  的体积.

例9.4.2 求密度为常数  $\mu$  的均匀椭圆薄板  $\frac{x^2}{a^2} + \frac{y^2}{b^2} \leq 1$  在第一象限部分的重心.

解 由于该四分之一椭圆域  $D$  的面积为  $\sigma = \frac{1}{4}\pi ab$ , 根据公式 (9.4.6), 该薄板的重心坐标为

$$
x _ {G} = \frac {1}{\sigma} \iint_ {D} x \mathrm {d} \sigma = \frac {4}{\pi a b} \int_ {0} ^ {b} \mathrm {d} y \int_ {0} ^ {\frac {a}{b} \sqrt {b ^ {2} - y ^ {2}}} x \mathrm {d} x = \frac {4 a}{3 \pi},
$$

$$
y _ {G} = \frac {1}{\sigma} \iint_ {D} y \mathrm {d} \sigma = \frac {4}{\pi a b} \int_ {0} ^ {a} \mathrm {d} x \int_ {0} ^ {\frac {b}{a} \sqrt {a ^ {2} - x ^ {2}}} y \mathrm {d} y = \frac {4 b}{3 \pi}.
$$

# 9.4.3 平面薄板的转动惯量

设在  $xOy$  平面上有  $\pmb{n}$  个质点, 它们分别位于点  $(x_{1},y_{1}),(x_{2},y_{2}),\dots ,(x_{n},y_{n})$  处, 质量分别为  $m_1,m_2,\dots ,m_n$  . 由力学知识知道, 该质点系对于  $\pmb{x}$  轴以及  $\pmb{y}$  轴的转动惯量分别为

$$
I _ {x} = \sum_ {i = 1} ^ {n} y _ {i} ^ {2} m _ {i} \quad {\text {和}} \quad I _ {y} = \sum_ {i = 1} ^ {n} x _ {i} ^ {2} m _ {i}.
$$

设有一薄板, 占有  $xOy$  平面上的闭区域  $D$ , 在点  $(x,y)$  处的面密度为  $\rho(x,y)$ . 假定  $\rho(x,y)$  在  $D$  上连续, 现在要求该薄板对于  $x$  轴的转动惯量  $I_x$  及对于  $y$  轴的转动惯量  $I_y$ .

应用微元法, 在闭区域  $D$  上任取一个直径很小的闭区域  $\mathrm{d}\sigma$  (这小区域的面积仍记作  $\mathrm{d}\sigma$ ),  $(x,y)$  是这小区域上的一个点. 因为  $\mathrm{d}\sigma$  的直径很小, 且  $\rho(x,y)$  在  $D$  上连续, 所以  $\mathrm{d}\sigma$  的质量近似等于  $\rho(x,y)\mathrm{d}\sigma$ , 这部分质量可近似看作集中在点  $(x,y)$  上, 于是可写出薄板对于  $x$  轴及对于  $y$  轴的转动惯量的微元:

$$
\mathrm {d} I _ {x} = y ^ {2} \rho (x, y) \mathrm {d} \sigma , \qquad \mathrm {d} I _ {y} = x ^ {2} \rho (x, y) \mathrm {d} \sigma ,
$$

这样薄板对  $x$  轴及对  $y$  轴的转动惯量分别为

$$
I _ {x} = \iint_ {D} y ^ {2} \rho (x, y) \mathrm {d} \sigma , \qquad I _ {y} = \iint_ {D} x ^ {2} \rho (x, y) \mathrm {d} \sigma .
$$

例9.4.3 求半径为  $a$  的均匀半圆薄板（面密度为常量  $\rho$ ）对于其直径的转动惯量。

解 取直角坐标系如图9.29所示, 则薄板所占闭区域  $D$  可表示为

$$
D = \left\{(x, y) \mid x ^ {2} + y ^ {2} \leqslant a ^ {2}, y \geqslant 0 \right\}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/101f4ceacd919f8692b8c1021c52587f0982629f46eaf96322cfb625e9a7eb3a.jpg)



图9.29


因此所求对于直径的转动惯量就是半圆薄板对于  $x$  轴的转动惯量  $I_{x}$

$$
\begin{array}{l} I _ {x} = \underset {D} {\iint} \rho y ^ {2} \mathrm {d} \sigma = \rho \underset {D} {\iint} r ^ {2} \sin^ {2} \theta r \mathrm {d} r \mathrm {d} \theta = \rho \int_ {0} ^ {\pi} \mathrm {d} \theta \int_ {0} ^ {a} r ^ {3} \sin^ {2} \theta \mathrm {d} r \\ = \rho \cdot \frac {a ^ {4}}{4} \int_ {0} ^ {\pi} \sin^ {2} \theta \mathrm {d} \theta = \frac {1}{4} \rho a ^ {4} \cdot \frac {\pi}{2} = \frac {1}{4} M a ^ {2}, \\ \end{array}
$$

其中  $M = \frac{1}{2}\pi a^2\rho$  为半圆薄板的质量

类似地, 对于体密度为  $\mu(x,y,z)$  的空间物体  $\Omega$  对于  $x$  轴、 $y$  轴、 $z$  轴的转动惯量为

$$
\begin{array}{l} I _ {x} = \iiint_ {G} (y ^ {2} + z ^ {2}) \mu (x, y, z) \mathrm {d} V, \\ I _ {y} = \iiint_ {G} (x ^ {2} + z ^ {2}) \mu (x, y, z) \mathrm {d} V, \\ I _ {z} = \iiint_ {G} (x ^ {2} + y ^ {2}) \mu (x, y, z) \mathrm {d} V. \\ \end{array}
$$

# 习题 9.4

1. 求圆锥面  $z = \sqrt{x^2 + y^2}$  被柱面  $x^2 + y^2 = x$  所割下部分的曲面面积

2. 求由旋转抛物面  $z = x^2 + y^2$  与平面  $z = 1$  所围成立体在第一卦限部分的质量, 假定其密度为  $\mu = x + y$ .

3. 求圆  $x^{2} + y^{2} = a^{2}$  与  $x^{2} + y^{2} = 4a^{2}$  所围的均匀环在第一象限部分的重心

4. 求椭圆抛物面  $z = x^{2} + y^{2}$  与平面  $z = 1$  所围成的均匀物体的重心

5. 求半径为  $a$ , 高为  $h$  的均匀圆柱体对于过中心而平行于母线的轴的转动惯量 (设密度为  $\rho = 1$ ).

# 第9章总练习题

1. 计算下列二重积分：

(1)  $\iint_{D} (1 + x) \sin y \, \mathrm{d}\sigma$ , 其中  $D$  是顶点分别为  $(0,0), (1,0), (1,2)$  和  $(0,1)$  的梯形闭区域;

(2)  $\iint_{D} (x^2 - y^2) \, \mathrm{d}\sigma,$  其中  $D$  是闭区域:  $0 \leqslant y \leqslant \sin x, 0 \leqslant x \leqslant \pi$ ;

(3)  $\iint_{D} (y^2 + 3x - 6y + 9)\mathrm{d}\sigma,$  其中  $D$  是闭区域:  $x^2 + y^2 \leqslant R^2$ .

2. 交换下列二次积分的次序：

(1)  $\int_0^4\mathrm{d}y\int_{-\sqrt{4 - y}}^{\frac{1}{2} (y - 4)}f(x,y)\mathrm{d}x;$

(2)  $\int_0^1\mathrm{d}x\int_{\sqrt{x}}^{1 + \sqrt{1 - x^2}}f(x,y)\mathrm{d}y;$

(3)  $\int_{-\sqrt{2}}^{\sqrt{2}}\mathrm{d}x\int_{x^2}^{4 - x^2}f(x,y)\mathrm{d}y.$

3. 设函数  $f(x)$  在  $[0,1]$  上连续，且有  $\int_0^1 f(x)\mathrm{d}x = A$  求  $\int_0^1\mathrm{d}x\int_x^1 f(x)f(y)\mathrm{d}y.$

4. 求  $\iint_{D} \ln (x + \sqrt{1 + x^2}) \mathrm{e}^{y^2} \, \mathrm{d}x \, \mathrm{d}y,$  其中  $D: |x| \leqslant 1, |y| \leqslant 1$ .

5. 计算下列三重积分：

(1)  $\iiint_{\Omega} z^2 \, \mathrm{d}V$ , 其中  $\Omega$  是两个球  $x^2 + y^2 + z^2 \leqslant R^2$  和  $x^2 + y^2 + z^2 \leqslant 2Rz$  ( $R > 0$ ) 的公共部分;

(2) 计算  $\iiint_{\Omega} (x^2 + y^2 + z) \, \mathrm{d}V,$  其中  $\Omega$  是由曲线  $\left\{ \begin{array}{l} y^2 = 2z, \\ x = 0 \end{array} \right.$  绕  $z$  轴旋转一周而成的曲面与平面  $z = 4$  所围成的立体;

(3) 求椭球体  $\frac{x^2}{a^2} + \frac{y^2}{b^2} + \frac{z^2}{c^2} \leqslant 1$  的体积.

6. 在均匀的半径为  $R$  的半圆形薄板的直径另一边要接上一个一边与直径等长的同样材料的均匀矩形薄板, 为了使整个均匀薄板的重心恰好落在圆心上, 间接上去的均匀矩形薄板另一边的长度应是多少?

7. 求由抛物线  $y = x^2$  及直线  $y = 1$  所围成的均匀薄板 (面密度为常数  $\rho$ ) 对于直线  $y = -1$  的转动惯量.

# 第10章 曲线积分和曲面积分

定积分的积分域是区间, 而二重积分的积分域则是平面上的区域, 那么在平面中和空间中一段曲线上定义的函数, 甚至是空间中一片曲面上定义的函数是否也有类似的积分运算呢? 如在物理学中, 力对某个物体沿曲线所做的功, 曲面形状非均匀物体的质量等就属于这类问题.

# 10.1·第一型曲线积分

# 10.1.1 第一型曲线积分的概念

在引入定义之前, 先看两个实例

实例10.1.1 曲线状物体的质量。设有一平面曲线状的物体  $L$ ，已知其线密度为点  $P(x, y)$  的连续函数  $\mu(x, y)$ ，现在要计算  $L$  的质量  $m$ ，运用微元分析的方法，在曲线段  $L$  上的长度微元就是曲线弧长的微分  $\mathrm{d}s$ 。于是该曲线状物体的质量微元相应地便是  $\mathrm{dm} = \mu(x, y) \mathrm{d}s$ ，总和起来得到所求曲线状物体的质量为

$$
m = \int_ {L} \mathrm {d} m = \int_ {L} \mu (x, y) \mathrm {d} s,
$$

这里  $\int_{L} \mathrm{d}m$  可以理解为在  $L$  上将所有质量微元加起来

实例10.1.2 曲顶柱面的侧面积. 设  $f(x,y)$  为连续函数, 且  $f(x,y) \geqslant 0$ , 如图10.1所示, 在以坐标平面  $xOy$  上的平面曲线  $L$  为准线, 母线平行于  $z$  轴的柱面上截取  $0 \leqslant z \leqslant f(x,y)$  的那部分  $A$ , 称为以  $L$  为底, 以  $z = f(x,y)$  为顶的曲顶柱面. 根据微元法, 曲顶柱面的微元是曲线  $L$  弧长微分  $\mathrm{d}s$  与  $f(x,y)$  的乘积, 即

$$
\mathrm {d} A = f (x, y) \mathrm {d} s.
$$

将这些微元加起来就得到曲顶柱面  $A$  的面积, 即

$$
A = \int_ {L} \mathrm {d} A = \int_ {L} f (x, y) \mathrm {d} s.
$$

以上两个实例都是函数在曲线上的积分问题, 这类积分的定义如下. 下面所论述到的曲线均指长度为有限的曲线段.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/20f6c7d710358ff83e24f255c8a7af26ab76a4ba259a4dc4bc809af3a7f6c252.jpg)



图10.1


定义10.1.1 设  $f(x,y)$  是定义在平面光滑曲线  $L$  上的有界函数, 将  $L$  分成  $n$  个小曲线段. 设第  $i$  个小曲线段  $\widehat{A_{i-1}A_i}$  的长度为  $\Delta s_i$ , 在  $\widehat{A_{i-1}A_i}$  上任取一点  $(\xi_i, \eta_i)$ , 作和式  $\sum_{i=1}^{n} f(\xi_i, \eta_i) \Delta s_i$ . 如果对任何  $L$  的分法及介点  $(\xi_i, \eta_i)$  的取法, 只要各个小弧段的长度的最大值  $\|\Delta s\| \to 0$  时, 上述和式的极限总有确定的值  $I$ , 则称  $I$  为函数  $f(x,y)$  在曲线  $L$  上的第一型曲线积分或对弧长的曲线积分, 记作

$$
\int_ {L} f (x, y) \mathrm {d} s,
$$

即

$$
\int_ {L} f (x, y) \mathrm {d} s = \lim  _ {\| \Delta S \| \rightarrow 0} \sum_ {i = 1} ^ {n} f (\xi_ {i}, \eta_ {i}) \Delta s _ {i}, \tag {10.1.1}
$$

其中函数  $f(x,y)$  称为被积函数, 曲线  $L$  称为积分路径,  $\mathrm{d}s$  称为弧长元素.

可以证明：若函数  $f(x,y)$  在光滑曲线  $L$  或者分段光滑曲线  $L$  上连续，则  $f(x,y)$  在曲线  $L$  上的第一型曲线积分存在.

类似地, 可以定义三元函数  $f(x,y,z)$  沿空间曲线  $L$  的第一型曲线积分:

$$
\int_ {L} f (x, y, z) \mathrm {d} s = \lim  _ {\| \Delta S \| \rightarrow 0} \sum_ {i = 1} ^ {n} f (\xi_ {i}, \eta_ {i}, \varsigma_ {i}) \Delta S _ {i}.
$$

如果  $L$  是封闭曲线, 则常将  $\int_{L} f(x,y) \mathrm{d}s$  和  $\int_{L} f(x,y,z) \mathrm{d}s$  记为  $\oint_{L} f(x,y) \mathrm{d}s$  和  $\oint_{L} f(x,y,z) \mathrm{d}s$ .

由第一型曲线积分的定义可知，它有与定积分类似的性质。例如，当  $f(x, y)$ ， $g(x, y)$  在  $L$  上的积分存在时，有

(1)  $\int_{L}[f(x,y)\pm g(x,y)]\mathrm{d}s = \int_{L}f(x,y)\mathrm{d}s\pm \int_{L}g(x,y)\mathrm{d}s;$

(2)  $\int_{L}K\cdot f(x,y)\mathrm{d}s = K\cdot \int_{L}f(x,y)\mathrm{d}s$  （  $K$  为常数);

(3)  $\int_{L}f(x,y)\mathrm{d}s = \int_{L_1}f(x,y)\mathrm{d}s + \int_{L_2}f(x,y)\mathrm{d}s\quad (L = L_1 + L_2);$

(4)  $\int_{L} \mathrm{d}s = S$  (S为  $L$  的长度);

(5) 若  $L$  关于  $x$  轴 (或  $y$  轴) 对称,  $f(x, y)$  关于  $y$  (或  $x$ ) 是奇函数, 即  $f(x, -y) = -f(x, y)$  (或  $f(-x, y) = -f(x, y)$ ), 则

$$
\int_ {L} f (x, y) \mathrm {d} s = 0.
$$

# 10.1.2 第一型曲线积分的计算

重积分的计算是将重积分化为若干次定积分进行计算的, 第一型曲线积分的计算也可以化为定积分来计算.

设函数  $f(x,y)$  为定义在平面光滑曲线  $L$  上的连续函数,  $L$  的参数方程为

$$
\left\{ \begin{array}{l} x = \varphi (t), \\ y = \psi (t) \end{array} \right. (\alpha \leqslant t \leqslant \beta).
$$

若将区间  $[\alpha, \beta]$  划分为

$$
\alpha = t _ {0} <   t _ {1} <   \dots <   t _ {n} = \beta ,
$$

由弧长的计算公式及定积分的中值定理可得

$$
\Delta s _ {i} = \int_ {t _ {i - 1}} ^ {t _ {i}} \sqrt {\varphi^ {\prime 2} (t) + \psi^ {\prime 2} (t)} d t = \sqrt {\varphi^ {\prime 2} \left(t _ {i} ^ {*}\right) + \psi^ {\prime 2} \left(t _ {i} ^ {*}\right)} \Delta t _ {i},
$$

其中  $\Delta t_{i} = t_{i} - t_{i - 1},t_{i - 1} <   t_{i}^{*} <   t_{i}$ $(i = 1,2,\dots ,n)$

如果积分  $\int_{L}f(x,y)\mathrm{d}s$  存在,则其值与点  $(\xi_i,\eta_i)$  的取法无关，因此不妨取

$$
\xi_ {i} = \varphi \left(t _ {i} ^ {*}\right), \quad \eta_ {i} = \psi \left(t _ {i} ^ {*}\right) \quad (i = 1, 2, \dots , n).
$$

由于当  $\Delta s_{i}$  的最大值  $\| \Delta s\| \to 0$  时，  $\Delta t_i$  的最大值  $\| \Delta t\| \to 0$  ，因此

$$
\begin{array}{l} \int_ {L} f (x, y) \mathrm {d} s = \lim  _ {\| \Delta S \| \rightarrow 0} \sum_ {i = 1} ^ {n} f (\xi_ {i}, \eta_ {i}) \Delta s _ {i} \\ = \lim  _ {\| \Delta t \| \rightarrow 0} \sum_ {i = 1} ^ {n} f \left[ \varphi (t _ {i} ^ {*}), \psi (t _ {i} ^ {*}) \right] \sqrt {\varphi^ {\prime 2} (t _ {i} ^ {*}) + \psi^ {\prime 2} (t _ {i} ^ {*})} \Delta t _ {i} \\ \end{array}
$$

$$
= \int_ {\alpha} ^ {\beta} f [ \varphi (t), \psi (t) ] \sqrt {\varphi^ {\prime 2} (t) + \psi^ {\prime 2} (t)} d t. \tag {10.1.2}
$$

这就是第一型曲线积分的计算公式

特别地, 如果曲线  $L$  由方程  $y = y(x) (a \leqslant x \leqslant b)$  给出, 这时可将  $L$  看成参数方程

$$
\left\{ \begin{array}{l} x = t, \\ y = y (t) \end{array} \right. (a \leqslant t \leqslant b),
$$

从而可得

$$
\int_ {L} f (x, y) \mathrm {d} s = \int_ {a} ^ {b} f [ x, y (x) ] \sqrt {1 + y ^ {\prime 2} (x)} \mathrm {d} x. \tag {10.1.3}
$$

对空间第一型曲线积分也有类似的结果. 设函数  $f(x, y, z)$  为定义在空间光滑曲线  $L$  上的连续函数, 若  $L$  的参数方程为

$$
\left\{ \begin{array}{l} x = \varphi (t), \\ y = \psi (t), \quad (\alpha \leqslant t \leqslant \beta), \\ z = \omega (t) \end{array} \right.
$$

则有

$$
\int_ {L} f (x, y, z) \mathrm {d} s = \int_ {\alpha} ^ {\beta} f [ \varphi (t), \psi (t), \omega (t) ] \sqrt {\varphi^ {\prime 2} (t) + \psi^ {\prime 2} (t) + \omega^ {\prime 2} (t)} \mathrm {d} t.
$$

由于弧长的微分  $\mathrm{d}s$  总是正的, 所以相应的  $L$  也应当为正的, 因此上面等式右边定积分的下限必须小于上限.

例10.1.1 设  $L$  为单位圆的右半圆周, 求  $\int_{L}|y|\mathrm{d}s$ .

解法一 曲线  $L$  的参数方程为

$$
\left\{ \begin{array}{l l} x = \cos t, \\ y = \sin t \end{array} \right. \left(- \frac {\pi}{2} \leqslant t \leqslant \frac {\pi}{2}\right),
$$

根据公式 (10.1.2) 得

$$
\begin{array}{l} \int_ {L} | y | \mathrm {d} s = \int_ {- \frac {\pi}{2}} ^ {\frac {\pi}{2}} | \sin t | \sqrt {[ (\cos t) ^ {\prime} ] ^ {2} + [ (\sin t) ^ {\prime} ] ^ {2}} \mathrm {d} t \\ = \int_ {- \frac {\pi}{2}} ^ {0} (- \sin t) d t + \int_ {0} ^ {\frac {\pi}{2}} \sin t d t = 2. \\ \end{array}
$$

解法二 视  $y$  为参数,  $L$  的方程为

$$
L: \left\{ \begin{array}{l l} x = \sqrt {1 - y ^ {2}}, \\ y = y \end{array} \right. (- 1 \leqslant y \leqslant 1),
$$

则根据公式 (10.1.3) 得

$$
\begin{array}{l} \int_ {L} | y | \mathrm {d} s = \int_ {- 1} ^ {1} | y | \sqrt {1 + \left[ (\sqrt {1 - y ^ {2}}) ^ {\prime} \right] ^ {2}} \mathrm {d} y \\ = \int_ {- 1} ^ {1} | y | \frac {1}{\sqrt {1 - y ^ {2}}} d y = 2 \int_ {0} ^ {1} \frac {y}{\sqrt {1 - y ^ {2}}} d y \\ = - \int_ {0} ^ {1} \frac {1}{\sqrt {1 - y ^ {2}}} \mathrm {d} (1 - y ^ {2}) = - 2 (1 - y ^ {2}) ^ {\frac {1}{2}} \Big | _ {0} ^ {1} \\ = 2. \\ \end{array}
$$

例10.1.2 计算  $\int_{L}(x + y)\mathrm{d}s,$  其中  $L$  为  $O(0,0), A(1,0), B(0,1)$  为顶点的三角形的边界 (图10.2).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/66e26ca473108e7b637ccaea008aad46949608df942359f5f896a6554f22144b.jpg)



图10.2


解因  $L$  由  $AB,BO,O A$  三条线段连接而成，故

$$
\int_ {L} (x + y) \mathrm {d} s = \int_ {A B} (x + y) \mathrm {d} s + \int_ {B O} (x + y) \mathrm {d} s + \int_ {O A} (x + y) \mathrm {d} s.
$$

由于线段  $AB, BO, OA$  的表示式分别为

$$
y = 1 - x, \qquad x = 0, \qquad y = 0,
$$

因此可得

$$
\begin{array}{l} \int_ {A B} (x + y) \mathrm {d} s = \int_ {0} ^ {1} [ x + (1 - x) ] \sqrt {1 + (- 1) ^ {2}} \mathrm {d} x = \sqrt {2}, \\ \int_ {B O} (x + y) \mathrm {d} s = \int_ {0} ^ {1} (0 + y) \sqrt {1 + 0 ^ {2}} \mathrm {d} y = \frac {1}{2}, \\ \int_ {O A} (x + y) \mathrm {d} s = \int_ {0} ^ {1} (x + 0) \sqrt {1 + 0 ^ {2}} \mathrm {d} x = \frac {1}{2}, \\ \end{array}
$$

从而

$$
\int_ {L} (x + y) \mathrm {d} s = \sqrt {2} + \frac {1}{2} + \frac {1}{2} = \sqrt {2} + 1.
$$

例10.1.3 计算  $\int_{L} \sqrt{2y^2 + z^2} \, \mathrm{d}s$ ,  $L$  为球面  $x^2 + y^2 + z^2 = a^2$  与平面  $x = y$  相交的圆周, 其中  $a > 0$ .

解 曲线  $L: \left\{ \begin{array}{l} x^{2} + y^{2} + z^{2} = a^{2}, \\ x = y \end{array} \right.$  也可以表示为  $\left\{ \begin{array}{l} 2y^{2} + z^{2} = a^{2}, \\ x = y, \end{array} \right.$  这是一个半径为  $a$  的圆. 由于被积函数  $\sqrt{2y^2 + z^2} = \sqrt{a^2} = a$ , 故

$$
\int_ {L} \sqrt {2 y ^ {2} + z ^ {2}}   \mathrm {d} s = \int_ {L} a \mathrm {d} s = a   \int_ {L} \mathrm {d} s = a \times (L   \text {的 弧 长}) = a \cdot 2 \pi a = 2 \pi a ^ {2}.
$$

例10.1.4 计算  $\oint_{L}(x^{2}y + xy^{2})\mathrm{d}s,$  其中  $L$  为单位圆

解  $\oint_{L}(x^{2}y + xy^{2})\mathrm{d}s = \oint_{L}x^{2}y\mathrm{d}s + \oint_{L}xy^{2}\mathrm{d}s,$  由于  $L$  关于  $x$  轴和  $y$  轴都是对称的，而  $x^{2}y$  关于  $y$  是奇函数， $xy^{2}$  关于  $x$  是奇函数，故

$$
\oint_ {L} x ^ {2} y \mathrm {d} s = 0, \quad \oint_ {L} x y ^ {2} \mathrm {d} s = 0,
$$

从而

$$
\oint_ {L} (x ^ {2} y + x y ^ {2}) \mathrm {d} s = 0.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/e4f120c2893f44223ba8d859ba3c0b2e4fb724b3797ef81cd5d6adac39a86ede.jpg)



图10.3


例10.1.5 求圆柱面  $x^{2} + y^{2} = a^{2}$  被圆柱面  $x^{2} + z^{2} = a^{2}$  所截得的部分面积  $A$

解图10.3是被截得的柱面在第一卦限的部分，由被截柱面的对称性可知，它是所求面积 $A$  的  $\frac{1}{8}$  设在坐标平面  $xOy$  上的圆  $x^{2} + y^{2} = a^{2}$  在第一象限部分的曲线记为  $L$  ，则被截的柱面在第一卦限的部分正是以曲线  $L$  为准线，母线平行于  $z$  轴，以  $z = \sqrt{a^2 - x^2}$  为顶的曲顶柱面，故

$$
\frac {A}{8} = \int_ {L} \sqrt {a ^ {2} - x ^ {2}} d s.
$$

由  $L$  的参数方程

$$
\left\{ \begin{array}{l} x = a \cos t, \\ y = a \sin t \end{array} \right. \left(0 \leqslant t \leqslant \frac {\pi}{2}\right),
$$

及  $\mathrm{ds} = a\mathrm{dt}$  ，可得

$$
\begin{array}{l} A = 8 \int_ {L} \sqrt {a ^ {2} - x ^ {2}} d s = 8 \int_ {0} ^ {\frac {\pi}{2}} a \sqrt {1 - \cos^ {2} t} a d t \\ = 8 a ^ {2} \int_ {0} ^ {\frac {\pi}{2}} \sin t d t = 8 a ^ {2}. \\ \end{array}
$$

# 习题 10.1

1. 计算下列第一型曲线积分：

(1)  $\int_{L} \sqrt{x^2 + y^2} \, \mathrm{d}s$ , 其中  $L$  为以原点为圆心,  $a$  为半径的上半圆周;

(2)  $\oint_{L} \frac{\mathrm{d}s}{x^2 + y^2 + z^2}$ , 其中  $L$  为  $x^2 + y^2 + z^2 = 5$  与  $z = 1$  的交线;

(3)  $\int_{L} xy \, \mathrm{d}s$ , 其中  $L$  为椭圆  $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$  在第一象限中的弧段;

(4)  $\oint_{L} x \, \mathrm{d}s$ , 其中  $L$  为由在  $xOy$  平面上的直线  $y = x$  及抛物线  $y = x^2$  所围成区域的边界;

(5)  $\int_{L}(x + y)\mathrm{d}s,$  其中  $L$  为以  $O(0,0),A(1,0),B(1,1)$  为顶点的三角形边界;

(6)  $\oint_{L} xy \, \mathrm{d}s,$  其中  $L$  为直线  $x = 0, y = 0, x = 4, y = 4$  所构成的正方形边界;

(7)  $\int_{L}x^{2}yz\mathrm{d}s,$  其中  $L$  为折线  $OABC:O(0,0,0),A(0,0,2),B(1,0,2),C(1,3,2);$

(8)  $\int_{L}y^{2}\mathrm{d}s,$  其中  $L$  为  $\left\{ \begin{array}{ll}x = a(t - \sin t),\\ y = a(1 - \cos t) \end{array} \right.$ $(0\leqslant t\leqslant \pi)$

(9)  $\int_{L} z \mathrm{d}s,$  其中  $L$  为  $\left\{ \begin{array}{ll} x = t \cos t, \\ y = t \sin t, \\ z = t \end{array} \right.$ $(0 \leqslant t \leqslant t_0)$ .

2. 有一半圆周形物体, 曲线方程为

$$
\left\{ \begin{array}{l} x = a \cos t, \\ y = a \sin t \end{array} \right. (0 \leqslant t \leqslant \pi),
$$

其上每一点的密度等于该点的纵坐标, 求该物体的质量  $M$ .

3. 求圆柱面  $x^{2} + y^{2} = ax$  被球面  $x^{2} + y^{2} + z^{2} = a^{2}$  所截的部分的面积

4. 设在  $xOy$  平面内有一曲线弧  $L$ , 在点  $(x,y)$  处它的线密度为  $\mu(x,y)$ , 试用对弧长的曲线积分分别表达:

(1) 这曲线弧对  $x$  轴, 对  $y$  轴的转动惯量  $I_x, I_y$ ;

(2) 这曲线弧重心的坐标  $(\bar{x}, \bar{y})$

# 10.2 第二型曲线积分

# 10.2.1 第二型曲线积分的概念

本节要讨论另一种曲线积分——对坐标的曲线积分，在具体讨论之前先看一个实例.

实例10.2.1 力沿曲线所做的功. 设质点在变力  $\pmb{F}(\pmb{x},\pmb{y}) = P(\pmb{x},\pmb{y})\pmb{i} + Q(\pmb{x},\pmb{y})\pmb{j}$  的作用下从  $A$  点沿平面光滑曲线  $L$  移动到  $B$  点, 现在要计算变力  $\pmb{F}$  所做的功  $W$ . 运用微元分析的方法, 有向曲线的微元为  $\mathrm{d}\pmb{r}$  (它的方向是有向曲线的切向, 它的长度为曲线弧长的微分  $\mathrm{d}s$ ); 相应的力做功的微元就是  $\mathrm{d}W = \pmb{F} \cdot \mathrm{d}\pmb{r}$ , 将这些功微元加

起来就得到变力  $\pmb{F}$  所做的功为

$$
W = \int_ {L} \boldsymbol {F} \cdot \mathrm {d} \boldsymbol {r}.
$$

因为  $\mathrm{d}\pmb {r} = (\mathrm{d}x,\mathrm{d}y)$  ，可得到功的另一个表达式为

$$
W = \int_ {L} (P (x, y), Q (x, y)) (\mathrm {d} x, \mathrm {d} y) = \int_ {L} P (x, y) \mathrm {d} x + Q (x, y) \mathrm {d} y.
$$

这就是要讨论的另一类曲线积分，下面给出定义

定义10.2.1 设  $P(x,y), Q(x,y)$  是定义在平面有向光滑曲线  $L$  上的有界函数, 将  $L$  分成  $n$  个小段. 设第  $i$  个小曲线段  $A_{i-1}A_i$  在  $x$  轴和  $y$  轴上的投影分别是  $\Delta x_i$  和  $\Delta y_i$ , 并在  $A_{i-1}A_i$  上任取一点  $(\xi_i, \eta_i)$ , 作和式  $\sum_{i=1}^{n} P(\xi_i, \eta_i) \Delta x_i$  与  $\sum_{i=1}^{n} Q(\xi_i, \eta_i) \Delta y_i$ . 如果对任何  $L$  的分法及介点  $(\xi_i, \eta_i)$  的取法, 只要各个小弧段的长度的最大值  $\|\Delta s\| \to 0$  时, 上述两个和式的极限存在且有确定的值, 则称这两极限之和为向量函数  $(P(x,y), Q(x,y))$  在有向曲线  $L$  上的第二型曲线积分, 或对坐标的曲线积分, 记作

$$
\int_ {L} P (x, y) \mathrm {d} x + Q (x, y) \mathrm {d} y,
$$

即

$$
\int_ {L} P (x, y) \mathrm {d} x + Q (x, y) \mathrm {d} y = \lim  _ {\| \Delta S \| \rightarrow 0} \sum_ {i = 1} ^ {n} P \left(\xi_ {i}, \eta_ {i}\right) \Delta x _ {i} + \lim  _ {\| \Delta S \| \rightarrow 0} \sum_ {i = 1} ^ {n} Q \left(\xi_ {i}, \eta_ {i}\right) \Delta y _ {i}, \tag {10.2.1}
$$

其中  $P(x,y),Q(x,y)$  称为被积函数，曲线  $L$  称为积分路径

可以证明：若函数  $P(x,y),Q(x,y)$  分别在有向光滑曲线(或分段光滑曲线)  $\pmb{L}$  上连续，则  $(P(x,y),Q(x,y))$  在有向曲线  $L$  上的第二型曲线积分存在.

类似地，可以定义空间向量函数：

$$
\boldsymbol {F} (x, y, z) = \left(P (x, y, z), Q (x, y, z), R (x, y, z)\right)
$$

沿空间有向光滑曲线  $L$  上的第二型曲线积分

$$
\begin{array}{l} \int_ {L} P (x, y, z) \mathrm {d} x + Q (x, y, z) \mathrm {d} y + R (x, y, z) \mathrm {d} z \\ = \lim  _ {\| \Delta S \| \rightarrow 0} \sum_ {i = 1} ^ {n} P (\xi_ {i}, \eta_ {i}, \varsigma_ {i}) \Delta x _ {i} + \lim  _ {\| \Delta S \| \rightarrow 0} \sum_ {i = 1} ^ {n} Q (\xi_ {i}, \eta_ {i}, \varsigma_ {i}) \Delta y _ {i} \\ + \lim  _ {\| \Delta S \| \rightarrow 0} \sum_ {i = 1} ^ {n} R (\xi_ {i}, \eta_ {i}, \varsigma_ {i}) \Delta z _ {i}. \\ \end{array}
$$

设  $\alpha(x, y), \beta(x, y)$  为平面有向曲线  $L$  上点  $(x, y)$  处切线向量的方向角，则由  $\cos \alpha \mathrm{d}s = \mathrm{d}x$ ,  $\cos \beta \mathrm{d}s = \mathrm{d}y$  可得平面曲线  $L$  上第一型曲线积分和第二型曲线积分之间的关系式：

$$
\int_ {L} P \mathrm {d} x + Q \mathrm {d} y = \int_ {L} (P \cos \alpha + Q \cos \beta) \mathrm {d} s.
$$

类似地, 空间曲线  $L$  上第一型曲线积分和第二型曲线积分之间的关系式为

$$
\int_ {L} P \mathrm {d} x + Q \mathrm {d} y + R \mathrm {d} z = \int_ {L} (P \cos \alpha + Q \cos \beta + R \cos \gamma) \mathrm {d} s,
$$

其中,  $\alpha(x,y,z), \beta(x,y,z), \gamma(x,y,z)$  为有向曲线  $L$  上点  $(x,y,z)$  处切线向量的方向角.

第二型曲线积分有下列性质：

(1)  $\int_{L} [P_{1}(x,y) + P_{2}(x,y)] \, \mathrm{d}x + [Q_{1}(x,y) + Q_{2}(x,y)] \, \mathrm{d}y$

$$
= \int_ {L} P _ {1} (x, y) \mathrm {d} x + Q _ {1} (x, y) \mathrm {d} y + \int_ {L} P _ {2} (x, y) \mathrm {d} x + Q _ {2} (x, y) \mathrm {d} y;
$$

(2)  $\int_{L} K \cdot [P(x,y)\mathrm{d}x + Q(x,y)\mathrm{d}y] = K \cdot \int_{L} P(x,y)\mathrm{d}x + Q(x,y)\mathrm{d}y$  (  $K$  为常数);

(3) 如果把  $L$  分成  $L_{1}$  和  $L_{2}$ $(L_{1}, L_{2}$  的方向与  $L$  相同), 则

$$
\begin{array}{l} \int_ {L} P (x, y) \mathrm {d} x + Q (x, y) \mathrm {d} y \\ = \int_ {L _ {1}} P (x, y) \mathrm {d} x + Q (x, y) \mathrm {d} y + \int_ {L _ {2}} P (x, y) \mathrm {d} x + Q (x, y) \mathrm {d} y; \\ \end{array}
$$

(4) 设  $L$  是有向曲线,  $L^{-}$  是与  $L$  方向相反的有向曲线, 则

$$
\int_ {L ^ {-}} P (x, y) \mathrm {d} x + Q (x, y) \mathrm {d} y = - \int_ {L} P (x, y) \mathrm {d} x + Q (x, y) \mathrm {d} y.
$$

# 10.2.2 第二型曲线积分的计算

第二型曲线积分同样可以化为定积分来计算

设函数  $P(x,y)$  与  $Q(x,y)$  为定义在平面有向光滑曲线  $L$  上的连续函数,  $L$  的参数方程为

$$
\left\{ \begin{array}{l l} {x = \varphi (t),} \\ {y = \psi (t)} \end{array} \right. \quad \alpha \leqslant t \leqslant \beta (\text {或} \alpha \geqslant t \geqslant \beta),
$$

其中  $\alpha$  对应  $L$  的起点,  $\beta$  对应  $L$  的终点

设  $\alpha = t_0, t_1, \dots, t_{n-1}, t_n = \beta$  为一列单调变化的参数值, 根据拉格朗日中值定理有

$$
\Delta x _ {i} = x _ {i} - x _ {i - 1} = \varphi (t _ {i}) - \varphi (t _ {i - 1}) = \varphi^ {\prime} \left(t _ {i} ^ {*}\right) \left(t _ {i} - t _ {i - 1}\right),
$$

其中  $t_i^*$  介于  $t_{i - 1}$  与  $t_i$  之间.若积分  $\int_L P(x,y)\mathrm{d}x$  存在,则其值与  $(\xi_i,\eta_i)$  的取法无关.因此不妨取

$$
\xi_ {i} = \varphi \left(t _ {i} ^ {*}\right), \quad \eta_ {i} = \psi \left(t _ {i} ^ {*}\right) \quad (i = 1, 2, \dots , n).
$$

由于  $\Delta s = \sqrt{\varphi'^2(t^*) + \psi'^2(t^*)}\Delta t,$  当  $\| \Delta s\| \to 0$  时,  $\Delta t_{i}$  的最大值  $\| \Delta t\| \to 0$  故可得

$$
\begin{array}{l} \int_ {L} P (x, y) \mathrm {d} x = \lim _ {\| \Delta S \| \to 0} \sum_ {i = 1} ^ {n} P (\xi_ {i}, \eta_ {i}) \Delta x _ {i} \\ = \lim  _ {\| \Delta t \| \rightarrow 0} \sum_ {i = 1} ^ {n} P \left[ \varphi \left(t _ {i} ^ {*}\right), \psi \left(t _ {i} ^ {*}\right)\right] \varphi^ {\prime} \left(t _ {i} ^ {*}\right)\left(t _ {i} - t _ {i - 1}\right) \\ = \int_ {\alpha} ^ {\beta} P \left[ \varphi (t), \psi (t) \right] \varphi^ {\prime} (t) \mathrm {d} t. \\ \end{array}
$$

同样可得

$$
\int_ {L} Q (x, y) \mathrm {d} y = \int_ {\alpha} ^ {\beta} Q \left[ \varphi (t), \psi (t) \right] \psi^ {\prime} (t) \mathrm {d} t.
$$

于是得到第二型曲线积分计算公式：

$$
\begin{array}{l} \int_ {L} P (x, y) \mathrm {d} x + Q (x, y) \mathrm {d} y \\ = \int_ {\alpha} ^ {\beta} \left\{P [ \varphi (t), \psi (t) ] \varphi^ {\prime} (t) + Q [ \varphi (t), \psi (t) ] \psi^ {\prime} (t) \right\} \mathrm {d} t, \tag {10.2.2} \\ \end{array}
$$

这里下限  $\alpha$  对应  $L$  的起点, 上限  $\beta$  对应  $L$  的终点

若  $L$  由方程  $y = \psi (x)$  或者  $x = \varphi (y)$  给出，则此时可将方程看作参数方程的特殊情形.例如，当  $L$  由  $y = \psi (x)$  给出，可把  $L$  看作  $\left\{ \begin{array}{ll}x = x,\\ y = \psi (x) \end{array} \right.$ $(\alpha \leqslant x\leqslant \beta)$  ，从而

$$
\int_ {L} P (x, y) \mathrm {d} x + Q (x, y) \mathrm {d} y = \int_ {\alpha} ^ {\beta} \left\{P [ x, \psi (x) ] + Q [ x, \psi (x) ] \psi^ {\prime} (x) \right\} \mathrm {d} x. \tag {10.2.3}
$$

类似地, 对于空间有向光滑曲线  $L$ ,

$$
\left\{ \begin{array}{l l} {x = \varphi (t),} \\ {y = \psi (t),} & {(\alpha \leqslant t \leqslant \beta ,   \text {或}   \alpha \geqslant t \geqslant \beta),} \\ {z = \omega (t)} \end{array} \right.
$$

有·

$$
\begin{array}{l} \int_ {L} P (x, y, z) \mathrm {d} x + Q (x, y, z) \mathrm {d} y + R (x, y, z) \mathrm {d} z \\ = \int_ {\alpha} ^ {\beta} \left\{P [ \varphi (t), \psi (t), \omega (t) ] \varphi^ {\prime} (t) + Q [ \varphi (t), \psi (t), \omega (t) ] \psi^ {\prime} (t) \right. \\ + R [ \varphi (t), \psi (t), \omega (t) ] \omega^ {\prime} (t) \} d t, \\ \end{array}
$$

其中  $\alpha$  对应  $L$  的起点,  $\beta$  对应  $L$  的终点

例10.2.1 计算  $\int_{L}y\mathrm{d}x + x\mathrm{d}y$  ，其中  $L$  分别为图10.4的下列路线：

(1) 沿抛物线  $y = 2x^{2}$  从  $O$  到  $B$  的一段；

(2) 沿直线  $y = 2x$  从  $O$  到  $B$  的一段；

(3) 沿有向折线  $OAB$ .

解 (1) 抛物线方程为  $y = 2x^{2}$  ( $0 \leqslant x \leqslant 1$ ), 起点为  $O$ , 终点为  $B$  的横坐标分别是 0, 1, 故

$$
\int_ {L} y \mathrm {d} x + x \mathrm {d} y = \int_ {0} ^ {1} (2 x ^ {2} + x \cdot 4 x) \mathrm {d} x = 2;
$$

(2) 直线方程为  $y = 2x$  ( $0 \leqslant x \leqslant 1$ ), 起点为  $O$ , 终点为  $B$  的横坐标分别是 0, 1, 故

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/4655f666a4e422544534b24b4776e4790080250b7b599cd4c455156bb9fc39aa.jpg)



图10.4


$$
\int_ {L} y \mathrm {d} x + x \mathrm {d} y = \int_ {0} ^ {1} (2 x + x \cdot 2) \mathrm {d} x = 2;
$$

(3) 沿有向折线段  $OAB$  的曲线积分等于沿直线段  $OA$  和  $AB$  的曲线积分之和, 直线段  $OA$  的方程为  $y = 0 (0 \leqslant x \leqslant 1)$ ,  $\mathrm{d}y = 0$ , 故

$$
\int_ {O A} y \mathrm {d} x + x \mathrm {d} y = \int_ {0} ^ {1} 0 \mathrm {d} x = 0,
$$

直线段  $AB$  的方程为  $x = 1 (0 \leqslant y \leqslant 2)$ ,  $\mathrm{d}x = 0$ , 故

$$
\int_ {A B} y \mathrm {d} x + x \mathrm {d} y = \int_ {0} ^ {2} 1 \mathrm {d} y = 2,
$$

于是

$$
\int_ {L} y \mathrm {d} x + x \mathrm {d} y = 0 + 2 = 2.
$$

此例可以看出, 虽然沿着不同的路径, 但是曲线积分的值可以相等.

例10.2.2 计算  $\int_{L}y^{2}\mathrm{d}x$  ，其中  $L$  分别为图10.5的下列路线：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/8a6daca377f40796a284d91d7853736de550fe9982d743837d72a0835b5dff80.jpg)



图10.5


(1) 半径为  $a$ , 圆心为原点, 按逆时针方向绕行的上半圆周;

(2) 从点  $A(a,0)$  沿  $x$  轴到点  $B(-a,0)$  的直线段

解 (1)  $L$  是参数方程  $\left\{ \begin{array}{ll}x = a\cos \theta ,\\ y = a\sin \theta \end{array} \right.$  当参数  $\theta$  从0变到  $\pi$  的曲线弧，因此

$$
\begin{array}{l} \int_ {L} y ^ {2} \mathrm {d} x = \int_ {0} ^ {\pi} a ^ {2} \sin^ {2} \theta (- a \sin \theta) \mathrm {d} \theta = a ^ {2} \int_ {0} ^ {\pi} (1 - \cos^ {2} \theta) \mathrm {d} (\cos \theta) \\ = a ^ {3} \Bigl (\cos \theta - \frac {\cos^ {3} \theta}{3} \Bigr) \Biggl | _ {0} ^ {\pi} = - \frac {4}{3} a ^ {3}; \\ \end{array}
$$

(2)  $L$  的方程为  $y = 0, x$  从  $a$  变到  $-a$ , 因此

$$
\int_ {L} y ^ {2} \mathrm {d} x = \int_ {a} ^ {- a} 0 \mathrm {d} x = 0.
$$

本例中两个曲线积分被积函数相同, 起点和终点也相同, 但沿着不同的路径得出的值并不相等.

例10.2.3 计算  $\oint_{L} \frac{(y + x) \mathrm{d}x - (x - y) \mathrm{d}y}{x^2 + y^2}$ , 其中  $L$  为半径为  $R$  的圆周:

$$
x ^ {2} + y ^ {2} = R ^ {2} (\text {取 逆 时 针 方 向}).
$$

解 取  $L$  的参数方程为  $\left\{ \begin{array}{ll}x = R\cos \theta ,\\ y = R\sin \theta , \end{array} \right.$  当参数  $\theta$  从0变到  $2\pi$  时，有

$$
\begin{array}{l} \oint_ {L} \frac {(y + x) \mathrm {d} x - (x - y) \mathrm {d} y}{x ^ {2} + y ^ {2}} \\ = \int_ {0} ^ {2 \pi} \frac {R (\cos \theta + \sin \theta) (- R \sin \theta) - R (\cos \theta - \sin \theta) R \cos \theta}{R ^ {2}} d \theta \\ = - 2 \pi . \\ \end{array}
$$

例10.2.4 求质点在变力  $\pmb{F} = (x^{3}, 3y^{2}z, -x^{2}y)$  的作用下，沿着直线段  $MO$  从点  $M(3, 2, 1)$  移动到原点  $O$  所做的功  $W$ .

解 质点在变力  $\pmb{F}$  作用下沿着有向线段  $\overrightarrow{MO}$  移动, 力  $\pmb{F}$  所做的功  $W$  为向量函数  $\pmb{F}$  沿直线段  $MO$  的第二型曲线积分, 即

$$
W = \int_ {M O} x ^ {3} \mathrm {d} x + 3 y ^ {2} z \mathrm {d} y - x ^ {2} y \mathrm {d} z.
$$

由于直线段  $MO$  的参数方程为

$$
\left\{ \begin{array}{l} x = 3 t, \\ y = 2 t, \quad (0 \leqslant t \leqslant 1), \\ z = t \end{array} \right.
$$

起点  $M$  、终点  $O$  分别对应参数1,0，因此

$$
W = \int_ {1} ^ {0} [ (3 t) ^ {3} \cdot 3 + 3 (2 t) ^ {2} \cdot t \cdot 2 - (3 t) ^ {2} \cdot 2 t \cdot 1 ] \mathrm {d} t = \int_ {1} ^ {0} 8 7 t ^ {3} \mathrm {d} t = - \frac {8 7}{4}.
$$

# 习题 10.2

1. 计算下列第二型曲线积分：

(1)  $\int_{L} (2a - y)\mathrm{d}x + \mathrm{d}y,$  其中  $L$  为旋轮线

$$
\left\{ \begin{array}{l} x = a (t - \sin t), \\ y = a (1 - \cos t) \end{array} \right. (0 \leqslant t \leqslant 2 \pi)
$$

沿  $t$  增加方向的一段；

(2)  $\int_{L} (x^{2} - y^{2}) \mathrm{d}x$ , 其中  $L$  为抛物线  $y = x^{2}$  从点  $(0,0)$  到点  $(2,4)$  的一段弧;

(3)  $\int_{L}y\mathrm{d}x + x\mathrm{d}y,$  其中  $L$  为圆周  $x = R\cos t,y = R\sin t$  上对应  $t$  从0到  $\frac{\pi}{2}$  的一段弧;

(4)  $\oint_{L} \frac{-x \mathrm{d}x + y \mathrm{d}y}{x^2 + y^2}$ , 其中  $L$  为圆  $x^2 + y^2 = a^2$  沿逆时针方向的一周;

(5)  $\oint_{L} y \, \mathrm{d}x + \sin x \, \mathrm{d}y,$  其中  $L$  为曲线  $y = \sin x$  ( $0 \leqslant x \leqslant \pi$ ) 与  $x$  轴所围成的封闭曲线沿顺时针方向;

(6)  $\int_{L}x^{2}\mathrm{d}x + 3z^{2}y\mathrm{d}y - 2xy\mathrm{d}z,$  其中  $L$  是从点  $A(2, - 1,3)$  到点  $B(1,0,0)$  的直线段;

(7)  $\oint_{L} (y^{2} - z^{2}) \mathrm{d}x + (z^{2} - x^{2}) \mathrm{d}y + (x^{2} - y^{2}) \mathrm{d}z, L$  为球面  $x^{2} + y^{2} + z^{2} = 1$  在第一卦限部分的边界曲线，其方向沿曲线依次经过坐标平面  $xOy, yOz$  和  $zOx$ ;

(8)  $\int_{L} \frac{x \mathrm{d}x + y \mathrm{d}y + z \mathrm{d}z}{\sqrt{x^2 + y^2 + z^2 - x - y + 2z}}$  其中  $L$  为从点  $A(1,1,1)$  到点  $B(4,4,4)$  的直线段；

(9)  $\int_{L} (x^{2} + y^{2}) \mathrm{d}x + (x^{2} - y^{2}) \mathrm{d}y,$  其中  $L$  为曲线  $y = 1 - |1 - x|$  从对应于  $x = 0$  的点到  $x = 2$  的点;

(10)  $\oint_{L} 3y\mathrm{d}x - xz\mathrm{d}y + yz^{2}\mathrm{d}z,$  其中  $L$  为圆周  $\left\{ \begin{array}{ll}x^2 +y^2 = 2z,\\ z = 2, \end{array} \right.$  从  $z$  轴正向看去这圆周取逆时针方向.

2. 设在空间中一质点受力的作用, 力的方向指向原点, 大小与质点到平面  $xOy$  的距离成反比 (比例系数为  $K$ ). 若质点沿直线从点  $M(a,b,c)$  移动到点  $N(2a,2b,2c) (c > 0)$ , 求力所做的功.

3. 设位于点  $(0,1)$  的质点  $A$  对质点  $M$  的引力大小为  $\frac{K}{r^2}$  ( $K > 0$  为常数,  $r$  为质点  $A$  与  $M$  之间的距离), 质点  $M$  沿曲线  $y = \sqrt{2x - x^2}$  自  $B(2,0)$  运动到  $O(0,0)$ , 求在此运动过程中引力对质点  $M$  所做的功.

# 10.3 格林公式 第二型曲线积分与路径无关的条件

# 10.3.1 格林(Green)公式

牛顿-莱布尼茨公式指出函数  $f(x)$  在区间  $[a,b]$  上的定积分  $\int_{a}^{b}f(x)\mathrm{d}x$  与  $f(x)$  的原函数  $F(x)$  在区间的边界  $a,b$  两点值的关系, 那么, 二重积分有没有类似的性质呢? 这就是本节要讨论的格林公式. 先看一个实例.

实例10.3.1 平面流体速度场的流出量．考察平面流体的速度场中由封闭曲线所围区域的流出量.设平面流体的速度场为

$$
\boldsymbol {V} (x, y) = \lambda (x, y) \boldsymbol {i} + \mu (x, y) \boldsymbol {j},
$$

在此速度场内有一个封闭的光滑曲线  $L$ , 它围成一个区域  $D$  (图10.6). 取  $\pmb{t}$  为曲线逆时针走向的单位切向量,  $\pmb{n}$  为  $L$  的单位外法向量. 若  $\pmb{n}$  与  $\pmb{x}$  轴  $\pmb{y}$  轴正向的夹角分别为  $\alpha, \beta = \frac{\pi}{2} - \alpha$ , 则  $\pmb{t}$  与  $\pmb{x}$  轴、 $\pmb{y}$  轴正向的夹角分别为  $\pi - \beta$  和  $\alpha$ . 设  $L$  的弧长微元为  $\mathrm{ds}$ , 于是  $\cos (\pi - \beta) \mathrm{ds} = \mathrm{dx}$ ,  $\cos \alpha \mathrm{ds} = \mathrm{dy}$ . 根据微元法和物理学知识知道, 通过  $L$  的流出量  $\pmb{m}$  的微元为

$$
\mathrm {d} m = \boldsymbol {V} \cdot \boldsymbol {n} \mathrm {d} s,
$$

其中

$$
\boldsymbol {n} \cdot \mathrm {d} s = (\cos \alpha \dot {\boldsymbol {i}} + \cos \beta \boldsymbol {j}) \mathrm {d} s = (\cos \alpha \boldsymbol {i} - \cos (\pi - \beta) \boldsymbol {j}) \mathrm {d} s = \mathrm {d} y \boldsymbol {i} - \mathrm {d} x \boldsymbol {j}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/ea43889251d2d78441c2406ecd5f34f65dfa10ba431da7252d79dac61e91c808.jpg)



图10.6


由此可得

$$
\mathrm {d} m = \lambda (x, y) \mathrm {d} y - \mu (x, y) \mathrm {d} x.
$$

于是整个边界  $L$  上的流出量为

$$
m = \oint_ {L} \lambda (x, y) \mathrm {d} y - \mu (x, y) \mathrm {d} x,
$$

这是一个沿  $L$  的第二型曲线积分

另外在  $L$  内部考察，在  $D$  内任一点  $(\xi, \eta)$ ，以长和宽为  $\Delta x, \Delta y$  划出一个小矩形  $\Delta D$ （图10.7）。在此小矩形左边的流出量约为  $-\lambda (\xi, \eta) \cdot \Delta y$ ；在右边的流出量约为  $\lambda (\xi + \Delta x, \eta) \cdot \Delta y$ ，近似于  $\left(\lambda (\xi, \eta) + \frac{\partial \lambda}{\partial x} \Delta x\right) \Delta y$ ；在底边的流出量约为  $\mu (\xi, \eta) \cdot \Delta x$ ；在顶边的流出量约为  $\mu (\xi, \eta + \Delta y) \cdot \Delta x$ ，近似于  $\left(\mu (\xi, \eta) + \frac{\partial \mu}{\partial y} \Delta y\right) \Delta x$ ，它们的代数和近似等于

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/ed29de9ae664589ac40a607dfb307ff19b3347279e175161ddc07423b3b9a9be.jpg)



图10.7


$$
\begin{array}{l} \Delta m = - \lambda (\xi , \eta) \Delta y + \left(\lambda (\xi , \eta) + \frac {\partial \lambda}{\partial x} \Delta x\right) \Delta y \\ - \mu (\xi , \eta) \Delta x + \left(\mu (\xi , \eta) + \frac {\partial u}{\partial y} \Delta y\right) \Delta x \\ = \left(\frac {\partial \lambda}{\partial x} + \frac {\partial \mu}{\partial y}\right) \Delta x \Delta y. \\ \end{array}
$$

由此可知在区域微元  $\mathrm{d}D = \mathrm{d}x\mathrm{d}y$  上的流出量微元为

$$
\mathrm {d} m = \left(\frac {\partial \lambda}{\partial x} + \frac {\partial \mu}{\partial y}\right) \mathrm {d} x \mathrm {d} y.
$$

这样在整个  $D$  上的流出量就是

$$
m = \iint_ {D} \left(\frac {\partial \lambda}{\partial x} + \frac {\partial \mu}{\partial y}\right) \mathrm {d} x \mathrm {d} y.
$$

这是一个区域  $D$  内的二重积分

由于两种方法算得的都是流出量, 其结果应该是一样的. 于是得到等式

$$
\oint_ {L} - \mu \mathrm {d} x + \lambda \mathrm {d} y = \iint_ {D} \left(\frac {\partial \lambda}{\partial x} + \frac {\partial \mu}{\partial y}\right) \mathrm {d} x \mathrm {d} y,
$$

此等式将区域  $D$  上的二重积分与沿它的边界的有向曲线积分联系了起来, 这便是格林公式.

定理10.3.1（格林定理）设有界闭区域  $D$  由分段光滑的封闭曲线  $L$  所围成，若函数  $P(x,y),Q(x,y)$  在  $D$  上具有连续的一阶偏导数，则

$$
\iint_ {D} \left(\frac {\partial Q}{\partial x} - \frac {\partial P}{\partial y}\right) \mathrm {d} x \mathrm {d} y = \oint_ {L} P \mathrm {d} x + Q \mathrm {d} y, \tag {10.3.1}
$$

其中  $L$  为区域  $D$  的正向边界曲线

区域  $D$  的正向这样确定：设平面区域  $D$  由一条或者几条封闭曲线所围成，当沿  $D$  的边界的某一方向前进时，如果区域  $D$  总在左侧，则称此前进方向为区域  $D$  的边界曲线的正向，反之则是反向。

公式 (10.3.1) 称为格林公式

证 先设闭区域  $D$  的边界曲线  $L$  与平行于坐标轴的任何直线的交点不多于两个, 并设  $D$  由曲线  $y = y_{1}(x)$  和  $y = y_{2}(x)$  围成 (图10.8(a)).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/787a34bdd01a59e49df3ef7f5dde5d102448b5b17a067af98e178a906500001c.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/121a4fd3e27a59111c27cc86e52dd4d6c582cecb35905e8b63efd6769e255cd4.jpg)



(b)



图10.8


于是，由二重积分计算公式得

$$
\begin{array}{l} \iint_ {D} \frac {\partial P}{\partial y} \mathrm {d} x \mathrm {d} y = \int_ {a} ^ {b} \mathrm {d} x \int_ {y _ {1} (x)} ^ {y _ {2} (x)} \frac {\partial P}{\partial y} \mathrm {d} y = \int_ {a} ^ {b} [ P (x, y _ {2} (x)) - P (x, y _ {1} (x)) ] \mathrm {d} x \\ = \int_ {a} ^ {b} P (x, y _ {2} (x)) \mathrm {d} x - \int_ {a} ^ {b} P (x, y _ {1} (x)) \mathrm {d} x, \\ \end{array}
$$

再由第二型曲线积分的性质和计算公式，得

$$
\begin{array}{l} \oint_ {L} P \mathrm {d} x = \int_ {L _ {1}} P \mathrm {d} x + \int_ {L _ {2}} P \mathrm {d} x = \int_ {a} ^ {b} P (x, y _ {1} (x)) \mathrm {d} x + \int_ {b} ^ {a} P (x, y _ {2} (x)) \mathrm {d} x \\ = \int_ {a} ^ {b} P (x, y _ {1} (x)) \mathrm {d} x - \int_ {a} ^ {b} P (x, y _ {2} (x)) \mathrm {d} x. \\ \end{array}
$$

比较上述两式即可得

$$
- \iint_ {D} \frac {\partial P}{\partial y} \mathrm {d} x \mathrm {d} y = \oint_ {L} P \mathrm {d} x.
$$

类似地, 借助于图 10.8(b) 可推得

$$
\iint_ {D} \frac {\partial Q}{\partial x} \mathrm {d} x \mathrm {d} y = \oint_ {L} Q \mathrm {d} y.
$$

将以上两个结果相加, 得到

$$
\iint_ {D} \left(\frac {\partial Q}{\partial x} - \frac {\partial P}{\partial y}\right) d x d y = \oint_ {L} P d x + Q d y.
$$

如果  $D$  的边界曲线  $L$  与某平行于坐标轴的直线的交点多于两个, 则可使用辅助曲线将  $D$  分成若干个小区域, 使每个小区域都属于前面所述形状, 这时在每个小区域上格林公式都成立, 然后利用积分的可加性即可证明在区域  $D$  上格林公式仍旧成立.

例如, 当  $D$  为如图10.9所示区域时, 利用辅助线  $\widehat{AB}$  将  $D$  分成  $D_{1}$  和  $D_{2}, D_{1}$  的边界为  $L_{1} + \widehat{AB}, D_{2}$  的边界为  $L_{2} + \widehat{BA}$ , 于是

$$
\begin{array}{l} \iint_ {D} \left(\frac {\partial Q}{\partial x} - \frac {\partial P}{\partial y}\right) \mathrm {d} x \mathrm {d} y = \left(\iint_ {D _ {1}} + \iint_ {D _ {2}}\right) \left(\frac {\partial Q}{\partial x} - \frac {\partial P}{\partial y}\right) \mathrm {d} x \mathrm {d} y \\ = \left(\int_ {L _ {1}} + \int_ {\widehat {A B}} + \int_ {L _ {2}} + \int_ {\widehat {B A}}\right) P \mathrm {d} x + Q \mathrm {d} y = \left(\int_ {L _ {1}} + \int_ {L _ {2}}\right) P \mathrm {d} x + Q \mathrm {d} y \\ = \oint_ {L} P \mathrm {d} x + Q \mathrm {d} y. \\ \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/30314b4c47de6a2aee209f896be9b08dae71bd2b60d8dedeedc5d01e0ee266b1.jpg)



图10.9


下面说明格林公式的一个简单应用

在格林公式中令  $P(x,y) = -y, Q(x,y) = x$ ，则可得

$$
\oint_ {L} x \mathrm {d} y - y \mathrm {d} x = \iint_ {D} 2 \mathrm {d} x \mathrm {d} y = 2 S _ {D},
$$

这里  $S_{D}$  表示区域  $D$  的面积, 于是有

$$
S _ {D} = \frac {1}{2} \oint_ {L} x \mathrm {d} y - y \mathrm {d} x.
$$

同样当令  $P(x,y) = 0$  ，  $Q(x,y) = x$  (或  $P(x,y) = -y,Q(x,y) = 0)$  时，就有

$$
S _ {D} = \oint_ {L} x \mathrm {d} y = - \oint_ {L} y \mathrm {d} x.
$$

例10.3.1 求椭圆  $\frac{x^2}{a^2} +\frac{y^2}{b^2} = 1$  所围成的区域面积  $A$

解 椭圆边界的正向可描述为

$$
L: \left\{ \begin{array}{l} x = a \cos t, \\ y = b \sin t, \end{array} \right. \quad t: 0 \to 2 \pi ,
$$

其中  $t:0\to 2\pi$  表示参数  $t$  从起点0到终点  $2\pi$  的变化方向.于是

$$
\begin{array}{l} A = \frac {1}{2} \oint_ {L} x \mathrm {d} y - y \mathrm {d} x \\ = \frac {1}{2} \int_ {0} ^ {2 \pi} \left\{a \cos t b \cos t - b \sin t (- a \sin t) \right\} d t \\ = \pi a b. \\ \end{array}
$$

与其他计算椭圆面积的方法相比，利用曲线积分的方法更为简便

例10.3.2 求  $\oint_{L}x^{2}y\mathrm{d}x - y^{3}\mathrm{d}y,$  其中  $L$  为曲线  $y^{3} = x^{2}$  与直线  $y = x$  围成区域的边界,取顺时针方向 (图10.10).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/99613a04a4db1acd0ddd1e3ebaeb75fd535b0d1c087cc2efa4f311b4f3751190.jpg)



图10.10


解 这里  $P(x,y) = x^{2}y, Q(x,y) = -y^{3}, \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} = -x^{2}$ . 于是

$$
\begin{array}{l} \oint_ {L} P \mathrm {d} x + Q \mathrm {d} y = - \oint_ {L ^ {-}} P \mathrm {d} x + Q \mathrm {d} y \\ = - \iint_ {D} \left(\frac {\partial Q}{\partial x} - \frac {\partial P}{\partial y}\right) d x d y = \iint_ {D} x ^ {2} d x d y \\ = \int_ {0} ^ {1} \mathrm {d} x \int_ {x} ^ {x ^ {\frac {3}{2}}} x ^ {2} \mathrm {d} y = \int_ {0} ^ {1} x ^ {2} \left(x ^ {\frac {2}{3}} - x\right) \mathrm {d} x \\ = \int_ {0} ^ {1} (x ^ {\frac {8}{3}} - x ^ {3}) \mathrm {d} x = \left. \left[ \frac {3}{1 1} x ^ {\frac {1 1}{3}} - \frac {x ^ {4}}{4} \right] \right| _ {0} ^ {1} = \frac {1}{4 4}. \\ \end{array}
$$

例10.3.3 求  $\int_{L}(x^{2} - 2y)\mathrm{d}x + (3x + ye^{y})\mathrm{d}y,$  其中  $L$  为直线段：  $y = 1 - \frac{1}{2} x,x:$ $2\to 0$  与圆弧段  $y = \sqrt{1 - x^2},x:0\to -1$  之并(图10.11).

解 因  $L$  不是封闭曲线, 为了应用格林公式, 需补上一直线段:

$$
y = 0, \qquad x: - 1 \to 2.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/25332cf6e780d8b1236348e85b6d632cdeab8002e6be154b4ca728c7bdbe1883.jpg)



图10.11


这样曲线  $ABCA$  围成区域  $D$ , 于是

$$
\begin{array}{l} \int_ {L} (x ^ {2} - 2 y) \mathrm {d} x + (3 x + y \mathrm {e} ^ {y}) \mathrm {d} y \\ = \oint_ {A B C A} (x ^ {2} - 2 y) d x + (3 x + y e ^ {y}) d y - \int_ {\overline {{C A}}} (x ^ {2} - 2 y) d x + (3 x + y e ^ {y}) d y \\ = \iint_ {D} [ 3 - (- 2) ] \mathrm {d} x \mathrm {d} y - \int_ {- 1} ^ {2} x ^ {2} \mathrm {d} x \\ = 5 \left(\frac {1}{4} \pi + 1\right) - 3 = \frac {5}{4} \pi + 2. \\ \end{array}
$$

例10.3.4 求  $\oint_{L} \frac{-y \mathrm{d}x + x \mathrm{d}y}{x^2 + y^2}$ , 其中  $L$  为椭圆  $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$  取正向 (图10.12).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/5001ff5262f659d0d929970285ca132d75a452b796dff29b0559057ea5ec41cc.jpg)



图10.12


解 因为  $P(x, y) = -\frac{y}{x^2 + y^2}, Q(x, y) = \frac{x}{x^2 + y^2}$  在  $(0, 0)$  不存在，所以在包含原点的任何区域上不满足格林公式的条件。因此，以原点为圆心，以  $r$  为半径（ $r$  小于  $a$  和  $b$ ）作圆周  $L_r$ ，取顺时针方向。这样，在  $L$  和  $L_r$  围成的环形区域  $D$  内满足格林公式，注意到

$$
\frac {\partial Q}{\partial x} - \frac {\partial P}{\partial y} = \frac {y ^ {2} - x ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}} + \frac {x ^ {2} - y ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}} = 0,
$$

故

$$
\begin{array}{l} \oint_ {L} \frac {- y \mathrm {d} x + x \mathrm {d} y}{x ^ {2} + y ^ {2}} = \left(\oint_ {L} + \oint_ {L _ {r}} - \oint_ {L _ {r}}\right) \frac {- y \mathrm {d} x + x \mathrm {d} y}{x ^ {2} + y ^ {2}} \\ = \iint_ {D} 0 \mathrm {d} x \mathrm {d} y - \oint_ {L _ {r}} \frac {- y \mathrm {d} x + x \mathrm {d} y}{x ^ {2} + y ^ {2}} = - \oint_ {L _ {r}} \frac {- y \mathrm {d} x + x \mathrm {d} y}{x ^ {2} + y ^ {2}}. \\ \end{array}
$$

由于  $L_{r}$  的参数方程为  $\left\{ \begin{array}{ll}x = r\cos t,\\ y = r\sin t \end{array} \right.$ $(t:2\pi \to 0)$  ，因此

$$
\begin{array}{l} - \oint_ {L _ {r}} \frac {- y \mathrm {d} x + x \mathrm {d} y}{x ^ {2} + y ^ {2}} = - \int_ {2 \pi} ^ {0} \frac {- (r \sin t) \cdot (- r \sin t) + r \cos t \cdot r \cos t}{r ^ {2}} \mathrm {d} t \\ = \int_ {0} ^ {2 \pi} d t = 2 \pi , \\ \end{array}
$$

由此可知

$$
\oint_ {L} \frac {- y \mathrm {d} x + x \mathrm {d} y}{x ^ {2} + y ^ {2}} = 2 \pi .
$$

# 10.3.2 曲线积分与路径无关的条件

由10.2节的例10.2.1和例10.2.2可以看到：对于第二型曲线积分，它的值有时与积分路径无关(如例10.2.1)，有时与积分路径有关(如例10.2.2)，那么，在什么条件下第二型曲线积分与积分路径无关呢？下面定理给出了这个问题的一个答案。

首先介绍一个概念. 对于平面区域  $D$ , 如果  $D$  内的任一封闭曲线皆可不经过  $D$  外的点而连续地收缩为  $D$  内的一点, 则称平面区域  $D$  为单连通区域.

定理10.3.2 设  $D$  为平面单连通区域, 若函数  $P(x,y), Q(x,y)$  在区域  $D$  上具有连续的一阶偏导数, 则下列四个条件等价.

(1) 对于区域  $D$  内的任意两条有相同起点和终点的分段光滑有向曲线  $L_{1}$  和  $L_{2}$ , 有

$$
\int_ {L _ {1}} P \mathrm {d} x + Q \mathrm {d} y = \int_ {L _ {2}} P \mathrm {d} x + Q \mathrm {d} y;
$$

(2) 在区域  $D$  内存在某函数  $u(x,y)$ , 使

$$
\mathrm {d} u = P \mathrm {d} x + Q \mathrm {d} y;
$$

(3) 在区域  $D$  内每一点处有

$$
\frac {\partial P}{\partial y} = \frac {\partial Q}{\partial x};
$$

(4) 沿区域  $D$  内任一分段光滑的封闭有向曲线  $L$  有

$$
\oint_ {L} P \mathrm {d} x + Q \mathrm {d} y = 0.
$$

证  $(1) \Rightarrow (2)$ . 在  $D$  内取一定点  $A(x_0, y_0)$ , 由条件, 对  $D$  内任意点  $B(x, y)$ ,  $\int_{\widehat{AB}} P \mathrm{d}x + Q \mathrm{d}y$  只与点  $A, B$  有关, 而与路径无关. 因此将它记为

$$
u (x, y) = \int_ {(x _ {0}, y _ {0})} ^ {(x, y)} P \mathrm {d} x + Q \mathrm {d} y.
$$

现在来求  $u(x,y)$  对  $\pmb{x}$  的偏导数.如图10.13所示，取绝对值充分小的  $\Delta x$  ，使 $B^{\prime}(x + \Delta x,y)\in D,$  则  $\pmb{u}$  的增量

$$
\begin{array}{l} \Delta u = u (x + \Delta x, y) - u (x, y) = \int_ {(x _ {0}, y _ {0})} ^ {(x + \Delta x, y)} P \mathrm {d} x + Q \mathrm {d} y - \int_ {(x _ {0}, y _ {0})} ^ {(x, y)} P \mathrm {d} x + Q \mathrm {d} y \\ = \left(\int_ {(x _ {0}, y _ {0})} ^ {(x, y)} + \int_ {(x, y)} ^ {(x + \Delta x, y)}\right) P \mathrm {d} x + Q \mathrm {d} y - \int_ {(x _ {0}, y _ {0})} ^ {(x, y)} P \mathrm {d} x + Q \mathrm {d} y \\ = \int_ {(x, y)} ^ {(x + \Delta x, y)} P \mathrm {d} x + Q \mathrm {d} y. \\ \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/e51280fa4412382169f60d88ddbbcc5414ef82471eb6dd6f211aa8d2459c80f7.jpg)



图10.13


取连结  $BB^{\prime}$  的直线段作为积分路径, 由于  $BB^{\prime}$  平行于  $\pmb{x}$  轴, 因此  $\mathrm{dy} = 0$ . 再应用定积分的中值定理, 可得

$$
\Delta u = \int_ {(x, y)} ^ {(x + \Delta x, y)} P \mathrm {d} x = \int_ {x} ^ {x + \Delta x} P (t, y) \mathrm {d} t = P (x + \theta \Delta x, y) \Delta x, \quad 0 \leqslant \theta \leqslant 1,
$$

故

$$
\frac {\partial u}{\partial x} = \lim  _ {\Delta x \rightarrow 0} \frac {\Delta u}{\Delta x} = \lim  _ {\Delta x \rightarrow 0} P (x + \theta \Delta x, y) = P (x, y).
$$

同理可证  $\frac{\partial u}{\partial y} = Q(x,y)$

由定理条件可知  $P$  和  $Q$  在  $D$  内连续, 故  $u(x,y)$  在  $D$  内可微, 且

$$
\mathrm {d} u = P \mathrm {d} x + Q \mathrm {d} y.
$$

$(2) \Rightarrow (3)$ . 设在  $D$  内存在  $u(x, y)$ , 使  $\mathrm{d}u = P \mathrm{~d}x + Q \mathrm{~d}y$ , 则

$$
\cdot \frac {\partial u}{\partial x} = P, \quad \frac {\partial u}{\partial y} = Q.
$$

由于假设  $P(x,y),Q(x,y)$  在  $D$  上具有连续的一阶偏导数，因而

$$
\frac {\partial P}{\partial y} = \frac {\partial^ {2} u}{\partial x \partial y} \quad \text {与} \quad \frac {\partial Q}{\partial x} = \frac {\partial^ {2} u}{\partial y \partial x}
$$

在  $D$  内连续, 从而  $\frac{\partial^2 u}{\partial x \partial y} = \frac{\partial^2 u}{\partial y \partial x}$ , 即

$$
{\frac {\partial P}{\partial y}} = {\frac {\partial Q}{\partial x}}.
$$

$(3) \Rightarrow (4)$ . 设  $D$  内任一分段光滑封闭曲线  $L$  所围区域为  $G$ , 则由格林公式有

$$
\oint_ {L} P \mathrm {d} x + Q \mathrm {d} y = \iint_ {G} \left(\frac {\partial Q}{\partial x} - \frac {\partial P}{\partial y}\right) \mathrm {d} x \mathrm {d} y,
$$

其中  $L$  关于  $G$  取正向. 由条件  $\frac{\partial P}{\partial y} = \frac{\partial Q}{\partial x}$ , 所以

$$
\oint_ {L} P \mathrm {d} x + Q \mathrm {d} y = \iint_ {G} 0 \mathrm {d} x \mathrm {d} y = 0.
$$

$(4) \Rightarrow (1)$ . 设区域  $D$  内两条彼此不相交的从  $A$  到  $B$  的分段光滑有向曲线为  $L_{1}$  和  $L_{2}$  (图 10.14(a)). 记  $L_{2}^{-}$  为与  $L_{2}$  同路径但反向的曲线, 则  $L_{1} \cup L_{2}^{-}$  为一分段光滑的封闭有向曲线, 因此

$$
\begin{array}{l} \int_ {L _ {1}} P \mathrm {d} x + Q \mathrm {d} y - \int_ {L _ {2}} P \mathrm {d} x + Q \mathrm {d} y = \int_ {L _ {1}} P \mathrm {d} x + Q \mathrm {d} y + \int_ {L _ {2} ^ {-}} P \mathrm {d} x + Q \mathrm {d} y \\ = \left(\int_ {L _ {1}} + \int_ {L _ {2} ^ {-}}\right) P \mathrm {d} x + Q \mathrm {d} y = 0, \\ \end{array}
$$

即

$$
\int_ {L _ {1}} P \mathrm {d} x + Q \mathrm {d} y = \int_ {L _ {2}} P \mathrm {d} x + Q \mathrm {d} y.
$$

如果  $L_{1}$  与  $L_{2}$  彼此相交 (图10.14(b)), 可作第三条从  $A$  到  $B$  的有向光滑曲线  $L_{3}$ , 使  $L_{3}$  与  $L_{1}, L_{2}$  都不相交. 由已证的结果, 沿  $L_{3}$  的积分与沿  $L_{1}, L_{2}$  的积分都相等, 故沿  $L_{1}$  的积分与沿  $L_{2}$  的积分相等.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/610b4c351b2fb4a837db539e05ff3885378ad79817905b83db8901268a6e8c7f.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/1bb5addaa1d1d677ea698bc01831171f1b2aa89c38ec4b34338aaade62d927ef.jpg)



(b)



图10.14


由上述证明可知定理提出的四个条件是等价的. 今后, 当曲线积分

$$
\int_ {\widehat {A B}} P \mathrm {d} x + Q \mathrm {d} y
$$

与路径无关时，都可简记为

$$
\int_ {A} ^ {B} P \mathrm {d} x + Q \mathrm {d} y \quad {\text {或}} \quad \int_ {(x _ {0}, y _ {0})} ^ {(x _ {1}, y _ {1})} P \mathrm {d} x + Q \mathrm {d} y,
$$

其中  $(x_0, y_0)$  与  $(x_1, y_1)$  分别是点  $A$  和点  $B$  的坐标.

例10.3.5 求  $\int_{L} (2xy^{3} - y^{2}\cos x)\mathrm{d}x + (1 - 2y\sin x + 3x^{2}y^{2})\mathrm{d}y,$  其中  $L$  为抛物线  $2x = \pi y^{2}$  从点  $(0,0)$  到点  $\left(\frac{\pi}{2},1\right)$  的一段弧(图10.15).

解 因  $\frac{\partial P}{\partial y} = 6xy^2 - 2y\cos x = \frac{\partial Q}{\partial x}$ , 所以积分与路径无关, 故可取积分路径为折线  $OAB$ , 其中  $OA$  为  $y = 0, x:0 \to \frac{\pi}{2}$ ,  $AB$  为  $x = \frac{\pi}{2}, y:0 \to 1$ , 于是

$$
\int_ {L} P \mathrm {d} x + Q \mathrm {d} y = \int_ {\overline {{O A}}} P \mathrm {d} x + Q \mathrm {d} y + \int_ {\overline {{A B}}} P \mathrm {d} x + Q \mathrm {d} y.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/53c085cb43103a9d9001f2695525f97c267e522a4d1c0c62ff9b228848cef605.jpg)



图10.15


由于在  $OA$  上  $y = 0, \mathrm{d}y = 0$ , 在  $AB$  上  $\mathrm{d}x = 0$ , 从而

$$
\begin{array}{l} \int_ {L} P \mathrm {d} x + Q \mathrm {d} y = \int_ {\overline {{A B}}} Q \mathrm {d} y = \int_ {0} ^ {1} \left(1 - 2 \dot {y} \sin \frac {\pi}{2} + 3 \left(\frac {\pi}{2}\right) ^ {2} y ^ {2}\right) \mathrm {d} y \\ = \left. \left(y - y ^ {2} + \frac {\pi^ {2}}{4} y ^ {3}\right) \right| _ {0} ^ {1} = \frac {\pi^ {2}}{4}. \\ \end{array}
$$

如果函数  $P(x,y),Q(x,y)$  在单连通区域  $D$  上具有连续的一阶偏导数，且在区域  $D$  内每一点处恒有  $\frac{\partial P}{\partial y} = \frac{\partial Q}{\partial x}$  则对  $D$  内任意点  $(x_0,y_0)$  ，二元函数

$$
u (x, y) = \int_ {(x _ {0}, y _ {0})} ^ {(x, y)} P (x, y) d x + Q (x, y) d y
$$

满足

$$
\mathrm {d} u (x, y) = P (x, y) \mathrm {d} x + Q (x, y) \mathrm {d} y,
$$

这时称函数  $u(x,y)$  为  $P\mathrm{d}x + Q\mathrm{d}y$  的一个原函数

设  $u(x,y),v(x,y)$  都是  $P\mathrm{d}x + Q\mathrm{d}y$  的原函数.令

$$
w (x, y) = u (x, y) - v (x, y),
$$

则有

$$
\frac {\partial w}{\partial x} = \frac {\partial u}{\partial x} - \frac {\partial v}{\partial x} = P - P = 0, \quad \frac {\partial w}{\partial y} = \frac {\partial u}{\partial y} - \frac {\partial v}{\partial y} = Q - Q = 0.
$$

由于  $\frac{\partial w}{\partial x} = 0$  得  $w = f(y)$  又由  $\frac{\partial w}{\partial y} = 0$  得  $f^{\prime}(y) = 0$  故  $f(y) = C,$  即  $w(x,y) = C,$  故有

$$
u (x, y) = v (x, y) + C.
$$

因此要求  $P\mathrm{d}x + Q\mathrm{d}y$  的全部原函数, 只要求出一个原函数, 再加上任意常数即可.

在计算原函数  $u(x,y)$  时, 由于曲线积分与积分路径无关, 因此常用如图10.16所示的折线路径  $AMB$  (或  $ANB$ ), 这样会减少计算工作量. 于是

$$
u (x, y) = \int_ {x _ {0}} ^ {x} P (x, y _ {0}) \mathrm {d} x + \int_ {y _ {0}} ^ {y} Q (x, y) \mathrm {d} y
$$

$$
\Big (\text {或} = \int_ {y _ {0}} ^ {y} Q (x _ {0}, y) \mathrm {d} y + \int_ {x _ {0}} ^ {x} P (x, y) \mathrm {d} x \Big).
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/89813edf0564c47494ef80f77155d64c4d038dc3ea065a2dd5b1fa222dae69d1.jpg)



图10.16


例10.3.6 试问  $(x^4 + 4xy^3)\mathrm{d}x + (6x^2y^2 - 5y^4)\mathrm{d}y$  是否为某个函数  $u(x,y)$  的全微分？若是，求出  $u(x,y)$

解 由  $P(x,y) = x^4 +4xy^3$  与  $Q(x,y) = 6x^{2}y^{2} - 5y^{4}$  ，得

$$
\frac {\partial P}{\partial y} = \frac {\partial Q}{\partial x} = 1 2 x y ^ {2},
$$

所以  $(x^{4} + 4xy^{3})\mathrm{d}x + (6x^{2}y^{2} - 5y^{4})\mathrm{d}y$  是某个函数的全微分.

下面介绍三种方法求原函数  $u(x,y)$

(1) 特殊路径法.

$$
\begin{array}{l} u (x, y) = \int_ {(0, 0)} ^ {(x, y)} P \mathrm {d} x + Q \mathrm {d} y + C = \int_ {0} ^ {x} P (x, 0) \mathrm {d} x + \int_ {0} ^ {y} Q (x, y) \mathrm {d} y + C \\ = \int_ {0} ^ {x} x ^ {4} \mathrm {d} x + \int_ {0} ^ {y} (6 x ^ {2} y ^ {2} - 5 y ^ {4}) \mathrm {d} y + C = \frac {1}{5} x ^ {5} + 2 x ^ {2} y ^ {3} - y ^ {5} + C. \\ \end{array}
$$

(2) 不定积分法.

由于  $\frac{\partial u}{\partial x} = P(x,y) = x^4 + 4xy^3$ ，因此

$$
u (x, y) = \frac {1}{5} x ^ {5} \dot {+} 2 x ^ {2} y ^ {3} + \varphi (y),
$$

其中  $\varphi(y)$  为任意函数. 于是可得  $\frac{\partial u}{\partial y} = Q(x, y) = 6x^2y^2 + \varphi'(y)$ . 又由于

$$
\frac {\partial u}{\partial y} = Q (x, y) = 6 x ^ {2} y ^ {2} - 5 y ^ {4},
$$

因此

$$
\varphi^ {\prime} (y) = - 5 y ^ {4},
$$

从而

$$
\varphi (y) = - y ^ {5} + C,
$$

即得原函数

$$
u (x, y) = \frac {1}{5} x ^ {5} + 2 x ^ {2} y ^ {3} - y ^ {5} + C.
$$

(3) 用观察的方法凑微分.

$$
\begin{array}{l} \left(x ^ {4} + 4 x y ^ {3}\right) \mathrm {d} x + \left(6 x ^ {2} y ^ {2} - 5 y ^ {4}\right) \mathrm {d} y \\ = x ^ {4} \mathrm {d} x - 5 y ^ {4} \mathrm {d} y + 4 x y ^ {3} \mathrm {d} x + 6 x ^ {2} y ^ {2} \mathrm {d} y \\ = \mathrm {d} \left(\frac {1}{5} x ^ {5} - y ^ {5}\right) + 2 y ^ {3} \mathrm {d} x ^ {2} + 2 x ^ {2} \mathrm {d} y ^ {3} \\ = \mathrm {d} \left(\frac {1}{5} x ^ {5} - y ^ {5}\right) + \mathrm {d} \left(2 x ^ {2} y ^ {3}\right) \\ = \mathrm {d} \left(\frac {1}{5} x ^ {5} - y ^ {5} + 2 x ^ {2} y ^ {3}\right), \\ \end{array}
$$

所以

$$
u (x, y) = \frac {1}{5} x ^ {5} + 2 x ^ {2} y ^ {3} - y ^ {5} + C.
$$

下面为积分与路径无关在物理中的一个应用

如果力函数  $\pmb{F} = P(x,y)\pmb{i} + Q(x,y)\pmb{j}$  在区域  $D$  内从  $A$  点到  $B$  点所做的功  $W$  与路径无关, 即

$$
\int_ {\widehat {A B}} P (x, y) \mathrm {d} x + Q (x, y) \mathrm {d} y
$$

只与起点  $A$  和终点  $B$  有关, 而与曲线  $\widehat{AB}$  的选取无关时, 则称此力  $\pmb{F}(\pmb{x},\pmb{y})$  为保守力, 而由  $\pmb{F}(\pmb{x},\pmb{y})$  所决定的力场称为保守力场. 如前所述, 当  $\frac{\partial P}{\partial y} = \frac{\partial Q}{\partial x}$  时, 由  $\pmb{F}(\pmb{x},\pmb{y}) = P(\pmb{x},\pmb{y})\pmb{i} + Q(\pmb{x},\pmb{y})\pmb{j}$  所决定的力场为保守力场.

例10.3.7 在牛顿引力场中, 如果在坐标原点处有一质量为  $m_0$  的物体  $M$ , 在点  $A(x,y)$  处放有质量为  $m$  的物体  $N$ , 则  $N$  被  $M$  以力  $\pmb{F}$  向中心吸引, 大小等于  $\pmb{F} = G\frac{m_0m}{r^2}$ , 其中  $r = \sqrt{x^2 + y^2}$ ,  $G$  为引力常数.

因为这力  $\pmb{F}$  与坐标轴间夹角的方向余弦为  $-\frac{x}{r}$  及  $-\frac{y}{r}$ , 故力  $\pmb{F}$  在坐标轴上的投影 (分量) 为

$$
P (x, y) = - G \frac {m _ {0} m}{r ^ {3}} x, \quad Q (x, y) = - G \frac {m _ {0} m}{r ^ {3}} y,
$$

于是

$$
\frac {\partial P}{\partial y} = \frac {\partial Q}{\partial x} = \frac {3 G m _ {0} m x y}{r ^ {5}}.
$$

因而牛顿引力场是保守场

我们学了第一型曲线积分和第二型曲线积分后，会发现两者之间有着本质的差别.

第一, 物理背景不一样, 第一型曲线积分是数量函数关于弧长的积分, 反映的是数量型的物理问题, 如曲线型物体的质量、重心等. 而第二型曲线积分则是向量函数的分量关于坐标的积分, 反映的是向量型的物理问题, 如变力做功问题.

第二, 第一型曲线积分与曲线的方向无关, 第二型曲线积分则要考虑曲线的方向, 不同的方向积分值要差一个负号.

# 习题 10.3

1. 利用曲线积分, 求星形线  $x = a\cos^3 t, y = a\sin^3 t$  所围成区域  $D$  的面积

2. 利用格林公式, 求下列曲线积分:

(1)  $\oint_{L} (x + y) \mathrm{d}x - (x - y) \mathrm{d}y,$  其中  $L$  为椭圆  $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$  沿逆时针方向一周;

(2)  $\oint_{L} (2x - y + 4)\mathrm{d}x + (5y + 3x - 6)\mathrm{d}y,$  其中  $L$  为三顶点分别为  $(0,0), (3,0)$  和  $(3,2)$  的三角形正向边界;

(3)  $\oint_{L} \mathrm{e}^{-(x^2 - y^2)} (\cos 2xy \, \mathrm{d}x + \sin 2xy \, \mathrm{d}y)$ , 其中  $L$  为正向圆周  $x^2 + y^2 = R^2$ ;

(4)  $\oint_{L} (x^{2} + y^{2}) \mathrm{d}x + (x^{2} - y^{2}) \mathrm{d}y,$  其中  $L$  为以点  $A(1,1), B(3,2), C(3,5)$  为顶点的三角形正向边界;

(5)  $\oint_{L} (x^{2}y\cos x + 2xy\sin x - y^{2}\mathrm{e}^{x})\mathrm{d}x + (x^{2}\sin x - 2ye^{x})\mathrm{d}y,$  其中  $L$  为正向星形线  $x^{\frac{2}{3}} + y^{\frac{2}{3}} = a^{\frac{2}{3}}(a > 0)$ ;

(6)  $\int_{L} (\mathrm{e}^{x} \sin y - y) \, \mathrm{d}x + (\mathrm{e}^{x} \cos y - 1) \, \mathrm{d}y,$  其中  $L$  为由点  $A(a,0)$  到点  $O(0,0)$  的上半圆周;

(7)  $\int_{L}(x^{2} - y)\mathrm{d}x + (x + \sin^{2}y)\mathrm{d}y,$  其中  $L$  为在圆周  $y = \sqrt{2x - x^2}$  上由点  $(0,0)$  到(1,1)的一段弧;

(8)  $\int_{L}(x^{2} + y)\mathrm{d}x + (x - y^{2})\mathrm{d}y,$  其中  $L$  为曲线  $y^{3} = x^{2}$  上  $A(0,0)$  到  $B(1,1)$  的一段弧;

(9)  $\int_{L} (\mathrm{e}^{y} - 12xy) \, \mathrm{d}x + (x\mathrm{e}^{y} - \cos y) \, \mathrm{d}y,$  其中  $L$  为曲线  $y = x^2$  上从  $A(-1,1)$  到  $B(1,1)$  的一段;

(10)  $\oint_{L} \frac{x \mathrm{d}y - y \mathrm{d}x}{4x^2 + y^2}$ , 其中  $L$  为以点 (1,0) 为中心,  $R$  ( $R > 1$ ) 为半径的圆周, 取逆时针方向.

3. 验证下列曲线积分与路径无关，并计算其值

(1)  $\int_{(0,0)}^{(1,0)}(x - y)(\mathrm{d}x - \mathrm{d}y);$

(2)  $\int_{(2,1)}^{(1,2)}\frac{y\mathrm{d}x - x\mathrm{d}y}{x^2}$  沿着与  $y$  轴不相交的路径;

(3)  $\int_{(1,0)}^{(2,1)} (2xy - y^4 + 3)\mathrm{d}x + (x^2 - 4xy^3)\mathrm{d}y;$

(4)  $\int_{(1,0)}^{(6,8)}\frac{x\mathrm{d}x + y\mathrm{d}y}{\sqrt{x^2 + y^2}}$  沿着右半平面内不通过原点的路径

4. 求下列全微分的原函数：

(1)  $2xy\mathrm{d}x + x^{2}\mathrm{d}y;$

(2)  $(x^{2} + 2xy - y^{2})\mathrm{d}x + (x^{2} - 2xy - y^{2})\mathrm{d}y;$

(3)  $4\sin x\sin 3y\cos x\mathrm{d}x - 3\cos 3y\cos 2x\mathrm{d}y;$

(4)  $\frac{2x(1 - \mathrm{e}^y)}{(1 + x^2)^2}\mathrm{d}x + \frac{\mathrm{e}^y}{1 + x^2}\mathrm{d}y;$

(5)  $\mathrm{e}^x [\mathrm{e}^y (x - y + 2) + y]\mathrm{d}x + \mathrm{e}^x [\mathrm{e}^y (x - y) + 1]\mathrm{d}y.$

5. 确定常数  $\lambda$ , 使在右半平面  $x > 0$  上的向量

$$
\boldsymbol {A} (x, y) = 2 x y \left(x ^ {4} + y ^ {2}\right) ^ {\lambda} \boldsymbol {i} - x ^ {2} \left(x ^ {4} + y ^ {2}\right) ^ {\lambda} \boldsymbol {j}
$$

为某二元函数  $u(x,y)$  的梯度，并求  $u(x,y)$

6. 设函数  $f(x)$  在  $(- \infty, + \infty)$  内具有一阶连续导数， $L$  是上半平面  $(y > 0)$  内有向分段光滑曲线，其起点为  $(a, b)$ ，终点为  $(c, d)$ ，记

$$
I = \int_ {L} {\frac {1}{y}} [ 1 + y ^ {2} f (x y) ] \mathrm {d} x + \frac {x}{y ^ {2}} [ y ^ {2} f (x y) - 1 ] \mathrm {d} y.
$$

(1) 证明曲线积分  $I$  与路径无关;

(2) 当  $ab = cd$  时, 求  $I$  的值.

7. 已知平面区域  $D = \{(x,y)|0\leqslant x\leqslant \pi ,0\leqslant y\leqslant \pi \}$  ，  $L$  为  $D$  的正向边界，证明：

(1)  $\oint_{L}x\mathrm{e}^{\sin y}\mathrm{d}y - y\mathrm{e}^{-\sin x}\mathrm{d}x = \oint_{L}x\mathrm{e}^{-\sin y}\mathrm{d}y - y\mathrm{e}^{\sin x}\mathrm{d}x;$

(2)  $\oint_{L}x\mathrm{e}^{\sin y}\mathrm{d}y - y\mathrm{e}^{-\sin x}\mathrm{d}x\geqslant 2\pi^{2}.$

# 10.4 第一型曲面积分

# 10.4.1 第一型曲面积分的概念

先看一个物理学中的实例

实例10.4.1 曲面状物体的质量。设有质量分布不均匀的空间曲面状物体  $\sum$ ，在其上任一点  $P(x, y, z)$  处的面密度为  $\mu(x, y, z)$ ，现要求  $\sum$  的质量  $m$ 。

类似于求曲线状物体的质量, 运用微元分析法, 在曲面  $\sum$  上取面积微元  $\mathrm{d}S$ , 于是该曲面状物体质量的微元相应地是  $\mathrm{dm} = \mu (x,y,z)\mathrm{d}S$ , 总和起来得到所求曲面状物体的质量为

$$
m = \iint_ {\Sigma} \mathrm {d} m = \iint_ {\Sigma} \mu (x, y, z) \mathrm {d} S.
$$

综合实例中的问题, 就可以给出第一型曲面积分的定义.

定义10.4.1 设函数  $f(x, y, z)$  是定义在光滑曲面  $\sum$  上的有界函数，把曲面分成  $n$  个小曲面块，第  $i$  个小曲面块记为  $\Delta S_{i}$ ，其面积也用  $\Delta S_{i}$  表示。在每个小面积块上任取一点  $(\xi_{i}, \eta_{i}, \zeta_{i})$ ，作和式  $\sum_{i=1}^{n} f(\xi_{i}, \eta_{i}, \zeta_{i}) \Delta S_{i}$ 。如果对曲面  $\sum$  任何的分法及点  $(\xi_{i}, \eta_{i}, \zeta_{i})$  的任何取法，只要各个小块曲面的直径的最大值  $\|\Delta S\| \to 0$  时，上述和式的极限总有确定的值  $I$ ，则称  $I$  为函数  $f(x, y, z)$  在曲面  $\sum$  上的第一型曲面积分，或对面积的曲面积分，记作

$$
\iint_ {\Sigma} f (x, y, z) \mathrm {d} S,
$$

即

$$
\iint_ {\Sigma} f (x, y, z) \mathrm {d} S = \lim  _ {\| \Delta S \| \rightarrow 0} \sum_ {i = 1} ^ {n} f (\xi_ {i}, \eta_ {i}, \zeta_ {i}) \Delta S _ {i},
$$

其中  $f(x,y,z)$  称为被积函数， $\sum$  称为积分曲面

由定义10.4.1可知，第一型曲面积分具有和第一型曲线积分相类似的性质，请读者自行叙述

# 10.4.2 第一型曲面积分的计算

设函数  $f(x,y,z)$  为定义在光滑曲面  $\sum$  上的连续函数, 若曲面  $\sum$  的方程为  $z = z(x,y)$ , 曲面在坐标平面  $xOy$  平面上的投影区域为有界闭区域  $D$ . 由于函

数  $f(x,y,z)$  定义在曲面  $\sum :z = z(x,y)$  上，因此变量  $x,y,z$  的变化受曲面方程 $z = z(x,y)$  的约束,实际上只有两个独立的变量  $x$  和  $y$  ，即

$$
f (x, y, z) = f (x, y, z (x, y)).
$$

另外, 曲面的微分为  $\mathrm{d}S = \sqrt{1 + z'_x^2 + z'_y^2}\mathrm{d}x\mathrm{d}y$  且  $x,y$  的变化范围是  $\sum$  在  $xOy$  平面上的投影  $D$ . 于是, 以  $f(x,y,z(x,y))$ ,  $\sqrt{1 + z'_x^2 + z'_y^2}\mathrm{d}x\mathrm{d}y$  和  $D$  分别代替  $f(x,y,z)$ ,  $\mathrm{d}S$  和  $\sum$ , 即又可得第一型曲面积分化为二重积分的计算公式:

$$
\iint_ {\sum} f (x, y, z) \mathrm {d} S = \iint_ {D} f (x, y, z (x, y)) \sqrt {1 + {z ^ {\prime}} _ {x} ^ {2} + {z ^ {\prime}} _ {y} ^ {2}} \mathrm {d} x \mathrm {d} y.
$$

若曲面  $\sum$  的方程为  $x = x(y,z)$  或  $y = y(z,x),\sum$  在  $yOz$  或  $zOx$  平面上投影区域分别为  $D_{yz}$  或  $D_{zx}$  ，则有

$$
\iint_ {\Sigma} f (x, y, z) \mathrm {d} S = \iint_ {D _ {y z}} f (x (y, z), y, z) \sqrt {1 + x ^ {\prime 2} _ {y} + x ^ {\prime 2} _ {z}} \mathrm {d} y \mathrm {d} z,
$$

或

$$
\iint_ {\Sigma} f (x, y, z) \mathrm {d} S = \iint_ {D _ {z x}} f (x, y (z, x), z) \sqrt {1 + y ^ {\prime} {} _ {x} ^ {2} + y ^ {\prime} {} _ {z} ^ {2}} \mathrm {d} z \mathrm {d} x.
$$

这里需要指出的是, 如果曲面  $\sum$  投影到某坐标平面上 (如  $xOy$  平面), 则在其投影区域  $D_{xy}$  内部任一点作垂直于  $xOy$  平面的直线与曲面  $\sum$  应该只有一个交点. 如果有两个或两个以上交点, 则应将曲面  $\sum$  分成几个部分使每部分符合上述条件, 然后分别计算出各部分曲面上的积分后相加, 其和就是在曲面  $\sum$  上的积分.

例10.4.1 求  $\iint_{\Sigma} (x^2 + y^2 + z^2) \, \mathrm{d}S$ ，其中曲面  $\sum$  为  $x^2 + y^2 + z^2 = 2az$ .

解 将曲面  $\sum$  分为上下两块  $\sum_{1}$  和  $\sum_{2}$  (图 10.17), 它们在  $xOy$  平面上的投影均为  $D$ , 则

$$
\iint_ {\Sigma} (x ^ {2} + y ^ {2} + z ^ {2}) \mathrm {d} S = \iint_ {\Sigma_ {1}} (x ^ {2} + y ^ {2} + z ^ {2}) \mathrm {d} S + \iint_ {\Sigma_ {2}} (x ^ {2} + y ^ {2} + z ^ {2}) \mathrm {d} S.
$$

由于  $\sum_{1}$  的方程为  $z = a + \sqrt{a^2 - x^2 - y^2}$ , 故

$$
\frac {\partial z}{\partial x} = \frac {- x}{\sqrt {a ^ {2} - x ^ {2} - y ^ {2}}}, \quad \frac {\partial z}{\partial y} = \frac {- y}{\sqrt {a ^ {2} - x ^ {2} - y ^ {2}}},
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/edb1e669daafb6e7718129fda2251c8fdfcff039ff9cde7f4da5779a31cb9bb7.jpg)



图10.17


于是

$$
\begin{array}{l} \iint_ {\Sigma_ {1}} \left(x ^ {2} + y ^ {2} + z ^ {2}\right) \mathrm {d} S = \iint_ {\Sigma_ {1}} 2 a z \mathrm {d} S \\ = 2 a \iint_ {D} \left(a + \sqrt {a ^ {2} - x ^ {2} - y ^ {2}}\right) \sqrt {1 + \left(\frac {- x}{\sqrt {a ^ {2} - x ^ {2} - y ^ {2}}}\right) ^ {2} + \left(\frac {- y}{\sqrt {a ^ {2} - x ^ {2} - y ^ {2}}}\right) ^ {2}} d x d y \\ = 2 a \iint_ {D} \left(a + \sqrt {a ^ {2} - x ^ {2} - y ^ {2}}\right) \frac {a}{\sqrt {a ^ {2} - x ^ {2} - y ^ {2}}} \mathrm {d} x \mathrm {d} y \\ = 2 a ^ {3} \iint_ {D} \frac {1}{\sqrt {a ^ {2} - x ^ {2} - y ^ {2}}} d x d y + 2 a ^ {2} \iint_ {D} d x d y \\ = 2 a ^ {3} \int_ {0} ^ {2 \pi} \mathrm {d} \theta \int_ {0} ^ {a} \frac {r}{\sqrt {a ^ {2} - r ^ {2}}} \mathrm {d} r + 2 a ^ {2} \pi a ^ {2} = 4 \pi a ^ {4} + 2 \pi a ^ {4} = 6 \pi a ^ {4}. \\ \end{array}
$$

由于  $\sum_{2}$  的方程为  $z = a - \sqrt{a^2 - x^2 - y^2}$ , 所以

$$
\frac {\partial z}{\partial x} = \frac {x}{\sqrt {a ^ {2} - x ^ {2} - y ^ {2}}}, \quad \frac {\partial z}{\partial y} = \frac {y}{\sqrt {a ^ {2} - x ^ {2} - y ^ {2}}},
$$

从而

$$
\iint_ {\Sigma_ {2}} \left(x ^ {2} + y ^ {2} + z ^ {2}\right) \mathrm {d} S = \iint_ {\Sigma_ {2}} 2 a z \mathrm {d} S
$$

$$
\begin{array}{l} = 2 a \iint_ {D} (a - \sqrt {a ^ {2} - x ^ {2} - y ^ {2}}) \sqrt {1 + \left(\frac {x}{\sqrt {a ^ {2} - x ^ {2} - y ^ {2}}}\right) ^ {2} + \left(\frac {y}{\sqrt {a ^ {2} - x ^ {2} - y ^ {2}}}\right) ^ {2}} d x d y \\ = 2 a \iint_ {D} (a - \sqrt {a ^ {2} - x ^ {2} - y ^ {2}}) \frac {a}{\sqrt {a ^ {2} - x ^ {2} - y ^ {2}}} d x d y \\ = 2 a ^ {3} \iint_ {D} \frac {1}{\sqrt {a ^ {2} - x ^ {2} - y ^ {2}}} \mathrm {d} x \mathrm {d} y - 2 a ^ {2} \iint_ {D} \mathrm {d} x \mathrm {d} y \\ = 2 a ^ {3} \int_ {0} ^ {2 \pi} \mathrm {d} \theta \int_ {0} ^ {a} \frac {r}{\sqrt {a ^ {2} - r ^ {2}}} \mathrm {d} r - 2 a ^ {2} \pi a ^ {2} \\ = 4 \pi a ^ {4} - 2 \pi a ^ {4} = 2 \pi a ^ {4}, \\ \end{array}
$$

因此

$$
\iint_ {\Sigma} \left(x ^ {2} + y ^ {2} + z ^ {2}\right) d s = 6 \pi a ^ {4} + 2 \pi a ^ {4} = 8 \pi a ^ {4}.
$$

当然, 此题还可以用对  $yOz$  平面或  $zOx$  面投影来加以计算, 但以对  $xOy$  面投影的方法计算较为简单.

在计算第一型曲面积分时, 还可以利用对称性

如果  $\sum$  关于  $yOz$  平面对称, 当  $f(x,y,z)$  为关于  $x$  的奇函数时,

$$
\iint_ {\Sigma} f (x, y, z) \mathrm {d} S = 0;
$$

当  $f(x,y,z)$  为关于  $\pmb{x}$  的偶函数时，

$$
\iint_ {\Sigma} f (x, y, z) \mathrm {d} S = 2 \iint_ {\Sigma_ {1}} f (x, y, z) \mathrm {d} S,
$$

其中  $\sum_{1} = \{(x,y,z)\in \sum ,x\geqslant 0\}$

如果  $\sum$  关于  $zOx$  或  $xOy$  面对称, 也有类似的结果

例10.4.2 求  $\iint_{\Sigma} (xy + yz + zx) \, \mathrm{d}S,$  其中  $\sum$  为圆锥面  $z = \sqrt{x^2 + y^2}$  被柱面  $x^2 + y^2 = 2ax$  所截部分 (图10.18).

解 由于  $\sum$  关于  $xOz$  面对称,  $xy, yz$  关于  $y$  为奇函数, 故

$$
\iint_ {\Sigma} x y \mathrm {d} S = \iint_ {\Sigma} y z \mathrm {d} S = 0,
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/c6120c2082e579c091ebc6634fee3a2e6010deed03cb63f479200888cb3c870d.jpg)



图10.18


从而

$$
\iint_ {\Sigma} (x y + y z + z x) \mathrm {d} S = \iint_ {\Sigma} z x \mathrm {d} S.
$$

设  $\sum$  在  $xOy$  面上的投影为  $D$ , 则  $D: x^{2} + y^{2} \leqslant 2ax$ , 故

$$
\begin{array}{l} \iint_ {\Sigma} z x \mathrm {d} S = \iint_ {D} x \sqrt {x ^ {2} + y ^ {2}} \sqrt {1 + \left(\frac {x}{\sqrt {x ^ {2} + y ^ {2}}}\right) ^ {2} + \left(\frac {y}{\sqrt {x ^ {2} + y ^ {2}}}\right) ^ {2}} \mathrm {d} x \mathrm {d} y \\ = \int_ {- \frac {\pi}{2}} ^ {\frac {\pi}{2}} \mathrm {d} \theta \int_ {0} ^ {2 a \cos \theta} r \cos r \cdot \sqrt {2} \cdot r \mathrm {d} r = \int_ {- \frac {\pi}{2}} ^ {\frac {\pi}{2}} \cos \theta \frac {\sqrt {2}}{4} r ^ {4} \Bigg | _ {0} ^ {2 a \cos \theta} \mathrm {d} \theta \\ = 4 \sqrt {2} a ^ {4} \int_ {- \frac {\pi}{2}} ^ {\frac {\pi}{2}} \cos^ {5} \theta \mathrm {d} \theta = 4 \sqrt {2} a ^ {4} \cdot 2 \cdot \frac {4}{5} \cdot \frac {2}{3} = \frac {6 4 \sqrt {2}}{1 5} a ^ {4}. \\ \end{array}
$$

# 习题 10.4

1. 计算下列第一型曲面积分：

(1)  $\iint_{\Sigma} \frac{1}{z} \mathrm{d}S,$  其中  $\sum$  为锥面  $z = \sqrt{x^2 + y^2}$  介于  $z = 1$  和  $z = 2$  的部分;

(2)  $\iint_{\Sigma} x^2 \, \mathrm{d}S,$  其中  $\sum$  为球面  $x^2 + y^2 + z^2 = a^2;$

(3)  $\iint_{\Sigma} (x + y + z) \, \mathrm{d}S,$  其中  $\sum$  为球面  $x^2 + y^2 + z^2 = a^2$  上  $z \geqslant h$  ( $0 < h < a$ ) 的部分,

(4)  $\iint_{\Sigma} (x^2 + y^2) \, \mathrm{d}S,$  其中  $\sum$  为锥面  $z = \sqrt{x^2 + y^2}$  与  $z = 1$  所围成立体的表面;

(5)  $\iint_{\Sigma} |xyz| \, \mathrm{d}S,$  其中  $\sum$  为  $z = x^2 + y^2$  被平面  $z = 1$  所割下的有限部分;

(6)  $\iint_{\Sigma} z \, \mathrm{d}S,$  其中  $\sum$  为锥面  $z = \sqrt{x^2 + y^2}$  在柱体  $x^2 + y^2 \leqslant 2x$  内的部分.

2. 若半径为  $a$  的球面上每点的面密度等于该点到球的某一直径上距离的平方, 求球面的质量.

3. 求抛物面壳  $z = \frac{1}{2} (x^2 + y^2) (0 \leqslant z \leqslant 1)$  的质量, 此壳的面密度大小为  $\mu = z$ .

4. 计算  $\iint_{\Sigma} \frac{1}{r^2} \mathrm{d}S$ ，其中  $\sum$  是圆柱面  $x^2 + y^2 = R^2$  介于平面  $z = 0$  及  $z = H$  之间的部分， $r$  是  $\sum$  上的点到原点之间的距离。

5. 计算  $\iint_{\Sigma} (x + 2y + 4z + 5)^2 \, \mathrm{d}S$ ，其中  $\sum$  为正八面体  $|x| + |y| + |z| \leqslant 1$  的表面。

# 10.5 第二型曲面积分

# 10.5.1 第二型曲面积分的概念

实例10.5.1 通过曲面的流量. 设一流体在空间中各点的速度为

$$
\boldsymbol {V} (x, y, z) = P (x, y, z) \boldsymbol {i} + Q (x, y, z) \boldsymbol {j} + R (x, y, z) \boldsymbol {k},
$$

空间中有一曲面  $\Sigma$ ，现在要计算单位时间内从  $\Sigma$  的一侧流向另一侧的总流量  $E$ 。

设  $\pmb{n} = \cos \alpha \cdot \pmb{i} + \cos \beta \cdot \pmb{j} + \cos \gamma \cdot \pmb{k}$  为  $\sum$  上的单位法向量,  $\pmb{n}$  的指向与要求的流向相同. 一般把要求的流向的那一侧称为正向. 这时  $\sum$  称为有向曲面. 运用微元分析法, 可导出流量表达式. 设曲面的面积微元为  $\mathrm{d}S$ , 在单位时间内, 流量微元是流体速度在曲面法向上的投影 (即速度与单位法向量的点积) 再乘以面积微元, 故流量微元

$$
\mathrm {d} E = \boldsymbol {V} \cdot \boldsymbol {n} \mathrm {d} S,
$$

总和起来得到流量

$$
E = \iint_ {\Sigma} d E = \iint_ {\Sigma} \boldsymbol {V} \cdot \boldsymbol {n} \mathrm {d} S.
$$

若记  $\mathrm{dy}\mathrm{dz} = \cos \alpha \mathrm{d}S$  ，  $\mathrm{dz}\mathrm{dx} = \cos \beta \mathrm{d}S$  ，  $\mathrm{dx}\mathrm{dy} = \cos \gamma \mathrm{d}S$  ，它们分别是有向曲面的面积微元  $\pmb{n}\mathrm{d}S$  在坐标平面  $yOz, zOx, xOy$  上的有向投影，其值可正可负，于是上述流

量又可表达为

$$
E = \iint_ {\Sigma} \boldsymbol {V} \cdot \boldsymbol {n} \mathrm {d} S = \iint_ {\Sigma} P (x, y, z) \mathrm {d} y \mathrm {d} z + Q (x, y, z) \mathrm {d} z \mathrm {d} x + R (x, y, z) \mathrm {d} x \mathrm {d} y.
$$

定义10.5.1 设  $\sum$  为光滑的有向曲面, 其正侧的单位法向量为

$$
\boldsymbol {n} (x, y, z) = \cos \alpha \cdot \boldsymbol {i} + \cos \beta \cdot \boldsymbol {j} + \cos \gamma \cdot \boldsymbol {k}.
$$

又设

$$
\boldsymbol {V} (x, y, z) = P (x, y, z) \boldsymbol {i} + Q (x, y, z) \boldsymbol {j} + R (x, y, z) \boldsymbol {k} _ {z}
$$

为定义在曲面  $\sum$  上的向量函数, 若数值函数

$$
\boldsymbol {V} (x, y, z) \cdot \boldsymbol {n} (x, y, z) = P (x, y, z) \cos \alpha + Q (x, y, z) \cos \beta + R (x, y, z) \cos \gamma
$$

在  $\sum$  上的第一型曲面积分

$$
\begin{array}{l} \iint_ {\Sigma} \boldsymbol {V} (x, y, z) \cdot \boldsymbol {n} (\dot {x}, y, z) d S \\ = \iint_ {\Sigma} (P (x, y, z) \cos \alpha + Q (x, y, z) \cos \beta + R (x, y, z) \cos \gamma) d S \\ \end{array}
$$

存在, 则称此积分为向量函数  $V(x,y,z)$  在有向曲面  $\sum$  上的第二型曲面积分.

如果记  $\cos \alpha \mathrm{d}S = \mathrm{d}y\mathrm{d}z,\cos \beta \mathrm{d}S = \mathrm{d}z\mathrm{d}x,\cos \gamma \mathrm{d}S = \mathrm{d}x\mathrm{d}y,$  则第二型曲面积分又可表示为

$$
\begin{array}{l} \iint_ {\Sigma} \boldsymbol {F} (x, y, z) \cdot \boldsymbol {n} (x, y, z) d S \\ = \iint_ {\Sigma} P (x, y, z) \mathrm {d} y \mathrm {d} z + Q (x, y, z) \mathrm {d} z \mathrm {d} x + R (x, y, z) \mathrm {d} x \mathrm {d} y. \\ \end{array}
$$

通常, 称上式右边的第二型曲面积分为关于坐标的曲面积分.

这里要注意的是, 同一个记号  $\mathrm{d}x\mathrm{d}y$ , 在二重积分中是恒为正的面积微元; 在关于坐标的曲面积分中它是有向曲面的面积微元在  $xOy$  平面上的投影, 它可正可负, 其符号与曲面法向与  $z$  轴正向的夹角的余弦  $\cos \gamma$  的符号相同.

大家一定还记得, 第二型曲线积分的定义与上面第二型曲面积分的定义用了不同方法, 其实, 第二型曲线积分也可以用第一型曲线积分来定义.

第二型曲面积分也有与第二型曲线积分相类似的性质，即有线性性质、区域可加性和方向性

$$
\left(\iint_ {\Sigma} P \mathrm {d} y \mathrm {d} z + Q \mathrm {d} z \mathrm {d} x + R \mathrm {d} x \mathrm {d} y = - \iint_ {\Sigma^ {-}} P \mathrm {d} y \mathrm {d} z + Q \mathrm {d} z \mathrm {d} x + R \mathrm {d} x \mathrm {d} y\right),
$$

其中  $\sum^{-}$  表示与  $\sum$  取相反侧的有向曲面

# 10.5.2 第二型曲面积分的计算

由定义, 第二型曲面积分可以看成第一型曲面积分, 然后按第一型曲面积分方法化为二重积分来计算, 即

$$
\iint_ {\Sigma} R (x, y, z) \mathrm {d} x \mathrm {d} y = \iint_ {\Sigma} R (x, y, z) \cos \gamma \mathrm {d} S = \pm \iint_ {D _ {x y}} R (x, y, z (x, y)) \mathrm {d} x \mathrm {d} y.
$$

二重积分前的正负号的选取方法：有向曲面  $\sum$  的方程为  $z = z(x,y)$ ， $\sum$  在  $xOy$  平面上的投影区域为  $D_{xy}$ ， $\sum$  的法向与  $z$  轴的夹角为  $\gamma$ 。由于等式左边有向曲面积分中的  $\mathrm{d}x\mathrm{d}y$  是带有符号的，等式最右边的二重积分中的  $\mathrm{d}x\mathrm{d}y$  面积元是恒正的，故二重积分前的正负号应这样选取：当  $\cos \gamma$  为正时取正号，这时有向曲面  $\sum$  的正侧为上侧； $\cos \gamma$  为负时取负号，这时有向曲面  $\sum$  的正侧为下侧。

类似地有

$$
\iint_ {\sum} P (x, y, z) \mathrm {d} y \mathrm {d} z = \pm \iint_ {D _ {y z}} R (x (y, z), y, z) \mathrm {d} y \mathrm {d} z,
$$

其中有向曲面  $\sum$  的方程为  $x = x(y,z), D_{yz}$  为  $\sum$  在  $yOz$  平面上的投影.

$$
\iint_ {\sum} Q (x, y, z) \mathrm {d} z \mathrm {d} x = \pm \iint_ {D _ {z x}} Q (x, y (z, x), z) \mathrm {d} z \mathrm {d} x,
$$

其中有向曲面  $\sum$  的方程为  $y = y(z, x)$ ,  $D_{zx}$  为  $\sum$  在  $zOx$  平面上的投影.

例10.5.1 求  $I = \iint_{\Sigma} xyz \, \mathrm{d}x \, \mathrm{d}y + xz \, \mathrm{d}y \, \mathrm{d}z + z^2 \, \mathrm{d}z \, \mathrm{d}x,$  其中  $\sum$  是圆柱面  $x^2 + z^2 = a^2$  在  $x \geqslant 0$  的一半被平面  $y = 0$  和  $y = h (h > 0)$  所截下部分的外侧（图10.19).

解 为计算  $I_{1} = \iint_{\Sigma} xyz \, \mathrm{d}x \, \mathrm{d}y$ ，将  $\sum$  分成两部分  $\sum_{1}$  和  $\sum_{2}$ ，其中  $\sum_{1}$  为

$z = \sqrt{a^2 - x^2}, 0 \leqslant x \leqslant a, 0 \leqslant y \leqslant h,$  其正侧为上侧;  $\sum_{2}$  为  $z = -\sqrt{a^2 - x^2},$ $0 \leqslant x \leqslant a, 0 \leqslant y \leqslant h,$  其正侧为下侧. 它们在  $xOy$  平面上的投影区域都是

$$
D _ {x y}: 0 \leqslant x \leqslant a, 0 \leqslant y \leqslant h,
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/9c295724387b78b53e8b5b56d99bf723ed2a9852cdbab86cded198ca69e9a407.jpg)



图10.19


故

$$
\begin{array}{l} \iint_ {\Sigma} x y z \mathrm {d} x \mathrm {d} y = \iint_ {\Sigma_ {1}} x y z \mathrm {d} x \mathrm {d} y + \iint_ {\Sigma_ {2}} x y z \mathrm {d} x \mathrm {d} y \\ = \iint_ {D _ {x y}} x y \sqrt {a ^ {2} - x ^ {2}} d x d y - \iint_ {D _ {x y}} x y \left(- \sqrt {a ^ {2} - x ^ {2}}\right) d x d y \\ = 2 \int_ {0} ^ {a} d x \int_ {0} ^ {h} x y \sqrt {a ^ {2} - x ^ {2}} d y = 2 \int_ {0} ^ {a} x \sqrt {a ^ {2} - x ^ {2}} d x \int_ {0} ^ {h} y d y \\ = \frac {1}{3} h ^ {2} a ^ {3}. \\ \end{array}
$$

由于  $\sum$  在  $yOz$  平面上的投影区域为  $D_{yz}:0\leqslant y\leqslant h, - a\leqslant z\leqslant a,$  又  $\boldsymbol{\Sigma}$  的正侧为前侧，故

$$
\iint_ {\Sigma} x z \mathrm {d} y \mathrm {d} z = \iint_ {D _ {y z}} z \sqrt {a ^ {2} - z ^ {2}} \mathrm {d} y \mathrm {d} z.
$$

注意到被积区域  $D_{yz}$  关于  $y$  轴对称, 被积函数  $z\sqrt{a^2 - z^2}$  关于  $z$  为奇函数, 于

是可得

$$
\iint_ {\Sigma} x z \mathrm {d} y \mathrm {d} z = 0.
$$

又由于  $\sum$  在  $zOx$  平面上投影为一曲线, 从而  $\mathrm{d}z\mathrm{d}x = 0$ . 因此

$$
\underset {\Sigma} {\iint} z ^ {2} \mathrm {d} z \mathrm {d} x = 0,
$$

于是

$$
I = \iint_ {\Sigma} x y z \mathrm {d} x \mathrm {d} y + x z \mathrm {d} y \mathrm {d} z + z ^ {2} \mathrm {d} z \mathrm {d} x = \frac {1}{3} h ^ {2} a ^ {3} + 0 + 0 = \frac {1}{3} h ^ {2} a ^ {3}.
$$

对于第二型曲面积分的计算再作以下讨论

如果有向曲面  $\sum$  的方程为  $z = z(x,y)$ , 此时曲面的法向为  $\pm \{-z'_x, -z'_y, 1\}$ , 单位法向为

$$
\left\{\cos \alpha , \cos \beta , \cos \gamma \right\} = \pm \left\{\frac {- z _ {x} ^ {\prime}}{\sqrt {1 + z _ {x} ^ {\prime 2} + z _ {y} ^ {\prime 2}}}, \frac {- z _ {y} ^ {\prime}}{\sqrt {1 + z _ {x} ^ {\prime 2} + z _ {y} ^ {\prime 2}}}, \frac {1}{\sqrt {1 + z _ {x} ^ {\prime 2} + z _ {y} ^ {\prime 2}}} \right\},
$$

当曲面的正侧为上侧时, 法向取正号; 当曲面的正侧为下侧时, 法向取负号. 由关系  $\cos \alpha \mathrm{d}S = \mathrm{d}y\mathrm{d}z$ ,  $\cos \beta \mathrm{d}S = \mathrm{d}z\mathrm{d}x$ ,  $\cos \gamma \mathrm{d}S = \mathrm{d}x\mathrm{d}y$ , 可得

$$
\mathrm {d} y \mathrm {d} z = \frac {\cos \alpha}{\cos \gamma} \mathrm {d} x \mathrm {d} y = - z _ {x} ^ {\prime} \mathrm {d} x \mathrm {d} y, \quad \mathrm {d} z \mathrm {d} x = \frac {\cos \beta}{\cos \gamma} \mathrm {d} x \mathrm {d} y = - z _ {y} ^ {\prime} \mathrm {d} x \mathrm {d} y.
$$

这样, 就可把一个第二型曲面积分全部转换成在  $xOy$  平面上的二重积分:

$$
\begin{array}{l} \iint_ {\Sigma} P (x, y, z) \mathrm {d} y \mathrm {d} z + Q (x, y, z) \mathrm {d} z \mathrm {d} x + R (x, y, z) \mathrm {d} x \mathrm {d} y \\ = \pm \iint_ {D _ {x y}} [ P (x, y, z (x, y)) (- z _ {x} ^ {\prime}) + Q (x, y, z (x, y)) (- z _ {y} ^ {\prime}) + R (x, y, z (x, y)) ] d x d y, \\ \end{array}
$$

这里  $D_{xy}$  为  $\sum$  在  $xOy$  平面上的投影, 当  $\sum$  的正侧为上侧时, 二重积分前取正号; 当  $\sum$  的正侧为下侧时, 二重积分前取负号.

类似可得有向曲面  $\sum$  的方程为  $y = y(z,x)$  时：

$$
\begin{array}{l} \iint_ {\Sigma} P (x, y, z) \mathrm {d} y \mathrm {d} z + Q (x, y, z) \mathrm {d} z \mathrm {d} x + R (x, y, z) \mathrm {d} x \mathrm {d} y \\ = \pm \iint_ {D _ {z x}} [ P (x, y (z, x), z) (- y _ {x} ^ {\prime}) + Q (x, y (z, x), z) + R (x, y (z, x), z) (- y _ {z} ^ {\prime}) ] d z d x. \\ \end{array}
$$

$\sum$  的方程为  $x = x(y,z)$  时：

$$
\begin{array}{l} \iint_ {\Sigma} P (x, y, z) \mathrm {d} y \mathrm {d} z + Q (x, y, z) \mathrm {d} z \mathrm {d} x + R (x, y, z) \mathrm {d} x \mathrm {d} y \\ = \pm \iint_ {D _ {y z}} [ P (x (y, z), y, z) + Q (x (y, z), y, z) (- x _ {y} ^ {\prime}) + R (x (y, z), y, z) (- x _ {z} ^ {\prime}) ] d y d z. \\ \end{array}
$$

在例10.5.1中, 将  $\sum$  的方程看成  $x = \sqrt{a^2 - z^2}$ , 取前侧, 那么

$$
\begin{array}{l} \iint_ {\Sigma} x y z \mathrm {d} x \mathrm {d} y + x z \mathrm {d} y \mathrm {d} z + z ^ {2} \mathrm {d} z \mathrm {d} x \\ = \iint_ {D _ {y z}} \left(y z \sqrt {a ^ {2} - z ^ {2}} \cdot \frac {z}{\sqrt {a ^ {2} - z ^ {2}}} + z \sqrt {a ^ {2} - z ^ {2}} + z ^ {2} \cdot 0\right) d y d z \\ = \int_ {0} ^ {h} y \mathrm {d} y \int_ {- a} ^ {a} z ^ {2} \mathrm {d} z = \frac {1}{3} h ^ {2} a ^ {3}. \\ \end{array}
$$

例10.5.2 设  $f(x,y,z)$  为连续函数,  $\sum$  为平面  $x - y + z = 1$  在第四卦限部分的上侧, 试求

$$
I = \iint_ {\Sigma} [ f (x, y, z) + x ] \mathrm {d} y \mathrm {d} z + [ 2 f (x, y, z) + y ] \mathrm {d} z \mathrm {d} x + [ f (x, y, z) + z ] \mathrm {d} x \mathrm {d} y.
$$

解  $\sum$  的方程为  $z = 1 - x + y$ , 所以  $z_x' = -1, z_y' = 1$ . 令  $D_{xy}$  为  $\sum$  在  $xOy$  平面上的投影, 于是

$$
\begin{array}{l} I = \iint_ {\Sigma} [ f (x, y, z) + x ] \cdot 1 + [ 2 f (x, y, z) + y ] (- 1) + [ f (x, y, z) + z ] \mathrm {d} x \mathrm {d} y \\ = \iint_ {\Sigma} (x - y + z) \mathrm {d} x \mathrm {d} y = \iint_ {D _ {x y}} \mathrm {d} x \mathrm {d} y. \\ \end{array}
$$

由于  $D_{xy}$  是腰长为1的等腰直角三角形，故  $D_{xy}$  的面积为  $\frac{1}{2}$ ，于是  $I = \frac{1}{2}$ .

计算第二型曲面积分也可以利用对称性

设有向曲面  $\sum$  关于  $xOy$  平面对称, 注意这里所说的对称包括曲面方向的对称, 则当  $f(x,y,z)$  为关于  $z$  的奇函数时,  $\iint_{\Sigma} f(x,y,z) \mathrm{d}x \mathrm{d}y = 2\iint_{\Sigma_1} f(x,y,z) \mathrm{d}x \mathrm{d}y$ , 其中  $\sum_{1}$  为  $\sum$  中  $z \geqslant 0$  的部分; 当  $f(x,y,z)$  为关于  $z$  的偶函数时,  $\iint_{\Sigma} f(x,y,z) \mathrm{d}x \mathrm{d}y = 0$ .

在有向曲面  $\sum$  关于  $zOx$  及关于  $yOz$  对称时, 有类似的结果.

例10.5.3 求  $I = \iint_{\Sigma} (x + y^2 + z^3) \, \mathrm{d}y \, \mathrm{d}z,$  其中  $\sum$  是球面  $x^2 + y^2 + z^2 = R^2,$  取外侧.

解 因  $\sum$  关于  $yOz$  平面对称, 而  $y^{2}, z^{3}$  关于  $x$  都是偶函数, 故

$$
\underset {\Sigma} {\oiint} (y ^ {2} + z ^ {3}) \mathrm {d} y \mathrm {d} z = 0.
$$

设  $\sum_{1}$  为  $\sum$  中  $x\geqslant 0$  的部分,  $D_{yz}$  为  $\sum_{1}$  在  $yOz$  平面上的投影,于是

$$
\begin{array}{l} \iint_ {\sum} (x + y ^ {2} + z ^ {3}) \mathrm {d} y \mathrm {d} z = 2 \iint_ {\sum_ {1}} x \mathrm {d} y \mathrm {d} z = 2 \iint_ {D _ {y z}} \sqrt {R ^ {2} - y ^ {2} - z ^ {2}} \mathrm {d} y \mathrm {d} z \\ = 2 \int_ {0} ^ {2 \pi} \mathrm {d} \theta \int_ {0} ^ {R} \sqrt {R ^ {2} - r ^ {2}} r \mathrm {d} r = \frac {4}{3} \pi R ^ {3}. \\ \end{array}
$$

# 习题 10.5

1. 求  $\iint_{\Sigma} yz \, \mathrm{d}z \, \mathrm{d}x + 2 \, \mathrm{d}x \, \mathrm{d}y,$  其中  $\sum$  为上半球面  $x^2 + y^2 + z^2 = 4, z \geqslant 0, \sum$  取外侧

2. 求  $\iint_{\Sigma} xyz \, \mathrm{d}x \, \mathrm{d}y$ ，其中  $\sum$  为球面  $x^2 + y^2 + z^2 = 1$  在第一、第五卦限部分的外侧。

3.  $\iint_{\Sigma} (z^2 + x) \, \mathrm{d}y \, \mathrm{d}z - z \, \mathrm{d}x \, \mathrm{d}y,$  其中  $\sum$  为旋转抛物面  $z = \frac{1}{2}(x^2 + y^2)$  介于  $z = 0$  及  $z = 2$  之间部分的下侧.

4. 求  $\iint_{\Sigma} (y - z) \, \mathrm{d}y \, \mathrm{d}z + (z - x) \, \mathrm{d}z \, \mathrm{d}x + (x - y) \, \mathrm{d}x \, \mathrm{d}y,$  其中  $\sum$  为圆锥面  $z = \sqrt{x^2 + y^2}$ $(0 \leqslant z \leqslant h)$  的下侧.

5. 求  $\iint_{\Sigma} \frac{\mathrm{e}^z \mathrm{d}x \mathrm{d}y}{\sqrt{x^2 + y^2}}$ ，其中  $\sum$  为由锥面  $z = \sqrt{x^2 + y^2}$  与平面  $z = 1, z = 2$  所围立体边界曲面的外侧。

6. 求  $\iint_{\Sigma} y \, \mathrm{d}y \, \mathrm{d}z - x \, \mathrm{d}z \, \mathrm{d}x + z^2 \, \mathrm{d}x \, \mathrm{d}y,$  其中  $\sum$  为锥面  $z = \sqrt{x^2 + y^2}$  被  $z = 1, z = 2$  所截部分的下侧.

7. 求  $\iint_{\Sigma} (2z^2 + xy) \, \mathrm{d}y \, \mathrm{d}z + (x^2 - yz) \, \mathrm{d}x \, \mathrm{d}y,$  其中  $\sum$  为圆柱面  $x^2 + y^2 = 1$  被平面

$y + z = 1$  和  $z = 0$  所截出有限部分的外侧

8. 求  $\iint_{\Sigma} x \, \mathrm{d}y \, \mathrm{d}z + y \, \mathrm{d}z \, \mathrm{d}x + z \, \mathrm{d}x \, \mathrm{d}y,$  其中  $\sum$  为曲面  $z = x^2 + y^2$  在第一卦限  $0 \leqslant z \leqslant 1$  部分的上侧.

# 10.6 高斯公式, 通量与散度

# 10.6.1 流体通过空间封闭曲面的流出量

设空间速度场由  $\pmb{V}(\pmb{x},\pmb{y},z) = P(\pmb{x},\pmb{y},z)\pmb{i} + Q(\pmb{x},\pmb{y},z)\pmb{j} + R(\pmb{x},\pmb{y},z)\pmb{k}$  给出,  $\sum$  为空间一封闭有向曲面, 取外侧. 根据10.5节讨论可知, 通过曲面  $\sum$  的流出量为

$$
\begin{array}{l} E = \oiint_ {\Sigma} \boldsymbol {V} \cdot \boldsymbol {n} \mathrm {d} S = \oiint_ {\Sigma} [ P (x, y, z) \cos \alpha + Q (x, y, z) \cos \beta + R (x, y, z) \cos \gamma ] \mathrm {d} S \\ = \oiint_ {\Sigma} P (x, y, z) \mathrm {d} y \mathrm {d} z + Q (x, y, z) \mathrm {d} z \mathrm {d} x + R (x, y, z) \mathrm {d} x \mathrm {d} y. \\ \end{array}
$$

现在我们在  $\sum$  所围成的空间区域  $\Omega$  内考察问题, 在  $\Omega$  内任意一点  $(\xi, \eta, \zeta)$ , 以长, 宽, 高为  $\Delta x, \Delta y, \Delta z$  划出一个小长方体  $\Delta \Omega$  (图10.20). 易见, 在后侧面, 流出量约为  $-P(\xi, \eta, \zeta) \Delta y \Delta z$ ; 在前侧面, 流出量约为  $P(\xi + \Delta x, \eta, \zeta) \Delta y \Delta z \approx \left[P(\xi, \eta, \zeta) + \frac{\partial P}{\partial x} \Delta x\right] \Delta y \Delta z$ , 两者之和约为  $\frac{\partial P}{\partial x} \Delta x \Delta y \Delta z$ . 类似可得左、右侧面流出量的和约为

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/3d4d0dda94a66bcc6df2a8c1987da5d15752f98c4f89a9dcb6cb09aa6d0b1827.jpg)



图10.20


$\frac{\partial Q}{\partial y} \Delta x \Delta y \Delta z,$  上、下侧面流出量的和约为  $\frac{\partial R}{\partial z} \Delta x \Delta y \Delta z.$  因此在  $\Delta \Omega$  上流出量总和约为  $\Delta E \approx \left(\frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z}\right) \Delta x \Delta y \Delta z,$  即在空间区域微元  $\mathrm{d}\Omega = \mathrm{d}x \mathrm{d}y \mathrm{d}z$  上流出量的微元为

$$
\mathrm {d} E = \left(\frac {\partial P}{\partial x} + \frac {\partial Q}{\partial y} + \frac {\partial R}{\partial z}\right) \mathrm {d} x \mathrm {d} y \mathrm {d} z.
$$

总和起来, 可得整个空间区域  $\Omega$  上流出量为

$$
E = \iiint_ {\Omega} \left(\frac {\partial P}{\partial x} + \frac {\partial Q}{\partial y} + \frac {\partial R}{\partial z}\right) \mathrm {d} x \mathrm {d} y \mathrm {d} z.
$$

两种方法得出的流出量应该是一样的, 于是得

$$
\iint_ {\Sigma} P \mathrm {d} y \mathrm {d} z + Q \mathrm {d} z \mathrm {d} x + R \mathrm {d} x \mathrm {d} y = \iiint_ {\Omega} \left(\frac {\partial P}{\partial x} + \frac {\partial Q}{\partial y} + \frac {\partial R}{\partial z}\right) \mathrm {d} x \mathrm {d} y \mathrm {d} z.
$$

上述等式将空间区域  $\Omega$  上的二重积分与沿它边界  $\sum$  上的有向曲面积分联系了起来 (试与格林公式比较).

# 10.6.2 高斯 (Gauss) 公式

定理10.6.1(高斯公式）设有界空间闭区域  $\Omega$  是由分片光滑有向曲面  $\sum$  (取外侧)所围成，函数  $P(x,y,z),Q(x,y,z),R(x,y,z)$  在  $\Omega$  上具有连续的一阶偏导数，则

$$
\oiint_ {\Sigma} P \mathrm {d} y \mathrm {d} z + Q \mathrm {d} z \mathrm {d} x + R \mathrm {d} x \mathrm {d} y = \iiint_ {\Omega} \left(\frac {\partial P}{\partial x} + \frac {\partial Q}{\partial y} + \frac {\partial R}{\partial z}\right) \mathrm {d} x \mathrm {d} y \mathrm {d} z.
$$

证 设闭区域  $\Omega$  在  $xOy$  平面上的投影为  $D_{xy}$ , 并假定穿过  $\Omega$  内部且平行于  $z$  轴的直线与  $\Omega$  的边界曲面  $\sum$  的交点恰好是两个, 这样, 可设  $\sum$  由  $\sum_1, \sum_2, \sum_3$  三部分组成 (图 10.21), 其中  $\sum_1$  由方程  $z = z_1(x,y)$ ,  $\sum_2$  由方程  $z = z_2(x,y)$  给定, 这里  $z_1(x,y) \leqslant z_2(x,y)$ ,  $\sum_3$  是以  $D_{xy}$  的边界为准线而母线平行于  $z$  轴的柱面上的一部分, 因此

$$
\begin{array}{l} \iiint_ {\Omega} \frac {\partial R}{\partial z} \mathrm {d} x \mathrm {d} y \mathrm {d} z = \iint_ {D _ {x y}} \mathrm {d} x \mathrm {d} y \int_ {z _ {1} (x, y)} ^ {z _ {2} (x, y)} \frac {\partial R}{\partial z} \mathrm {d} z \\ = \iint_ {D _ {x y}} [ R (x, y, z _ {2} (x, y)) - \dot {R} (x, y, z _ {1} (x, y)) ] d x d y. \\ \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/00b6171d69a61ee36b4da7acff5bb8a74a3451300fa2a14dfcc4fb23335647a1.jpg)



图10.21


而

$$
\begin{array}{l} \iint_ {\Sigma} R \mathrm {d} x \mathrm {d} y = \left(\iint_ {\Sigma_ {1}} + \iint_ {\Sigma_ {2}} + \iint_ {\Sigma_ {3}}\right) R \mathrm {d} x \mathrm {d} y, \\ \iint_ {\sum_ {1}} R \mathrm {d} x \mathrm {d} y = - \iint_ {D _ {x y}} R (x, y, z _ {1} (x, y)) \mathrm {d} x \mathrm {d} y, \\ \iint_ {\sum_ {2}} R \mathrm {d} x \mathrm {d} y = \iint_ {D _ {x y}} R (x, y, z _ {2} (x, y)) \mathrm {d} x \mathrm {d} y, \\ \iint_ {\Sigma_ {3}} R \mathrm {d} x \mathrm {d} y = 0, \\ \end{array}
$$

故

$$
\iint_ {\sum} R \mathrm {d} x \mathrm {d} y = \iint_ {D _ {x y}} [ R (x, y, z _ {2} (x, y)) - R (x, y, z _ {1} (x, y)) ] \mathrm {d} x \mathrm {d} y.
$$

于是可得

$$
\iiint_ {\Omega} \frac {\partial R}{\partial z} \mathrm {d} x \mathrm {d} y \mathrm {d} z = \oiint_ {\Sigma} R (x, y, z) \mathrm {d} x \mathrm {d} y.
$$

这里假定了穿过  $\Omega$  内部且平行于  $z$  轴的直线与  $\Omega$  的边界曲面  $\sum$  的交点恰好是两点。如果  $\Omega$  不满足此条件，总可以把它分割成若干个满足此条件的区域，并注意到分割曲面两侧的两个曲面积分的绝对值相等而符号相反，相加时正好抵消，因此等式对这样的闭区域仍然正确。

类似可得

$$
\iiint_ {\Omega} \frac {\partial P}{\partial x} \mathrm {d} x \mathrm {d} y \mathrm {d} z = \iint_ {\Sigma} P (x, y, z) \mathrm {d} y \mathrm {d} z,
$$

$$
\iiint_ {\Omega} \frac {\partial Q}{\partial y} \mathrm {d} x \mathrm {d} y \mathrm {d} z = \oiint_ {\Sigma} Q (x, y, z) \mathrm {d} z \mathrm {d} x,
$$

于是

$$
\iint_ {\Sigma} P \mathrm {d} y \mathrm {d} z + Q \mathrm {d} z \mathrm {d} x + R \mathrm {d} x \mathrm {d} y = \iiint_ {\Omega} \left(\frac {\partial P}{\partial x} + \frac {\partial Q}{\partial y} + \frac {\partial R}{\partial z}\right) \mathrm {d} x \mathrm {d} y \mathrm {d} z. \tag {10.6.1}
$$

公式 (10.6.1) 称为高斯公式

在高斯公式中, 若令  $P = x, Q = y, R = z$ , 则可得计算空间区域的体积公式

$$
V = \iiint_ {\Omega} \mathrm {d} x \mathrm {d} y \mathrm {d} z = \frac {1}{3} \iint_ {\Sigma} x \mathrm {d} y \mathrm {d} z + y \mathrm {d} z \mathrm {d} x + z \mathrm {d} x \mathrm {d} y,
$$

其中  $\sum$  为区域  $\Omega$  边界曲面的外侧

高斯公式将第二型曲面积分化为了三重积分，因此利用高斯公式可以简化某些第二型曲面积分的计算.

例10.6.1 求  $\iint_{\Sigma} x z^{2} \mathrm{~d} y \mathrm{~d} z + (x^{2} y - z^{3}) \mathrm{~d} z \mathrm{~d} x + (2 x y + y^{2} z) \mathrm{~d} x \mathrm{~d} y,$  其中  $\sum$  为由  $z = \sqrt{a^{2} - x^{2} - y^{2}}$  与  $z = 0$  所围半球区域  $\Omega$  的边界曲面的外侧.

解 这里  $P = xy^{2}, Q = x^{2}y - z^{3}, R = 2xy + y^{2}z,$  所以

$$
\frac {\partial P}{\partial x} = z ^ {2}, \quad \frac {\partial Q}{\partial y} = x ^ {2}, \quad \frac {\partial R}{\partial z} = y ^ {2},
$$

故

$$
\begin{array}{l} \iint_ {\Sigma} x z ^ {2} \mathrm {d} y \mathrm {d} z + (x ^ {2} y - z ^ {3}) \mathrm {d} z \mathrm {d} x + (2 x y + y ^ {2} z) \mathrm {d} x \mathrm {d} y \\ = \iiint_ {\Omega} \left(z ^ {2} + x ^ {2} + y ^ {2}\right) \mathrm {d} x \mathrm {d} y \mathrm {d} z = \int_ {0} ^ {\frac {\pi}{2}} \mathrm {d} \varphi \int_ {0} ^ {2 \pi} \mathrm {d} \theta \int_ {0} ^ {a} r ^ {4} \sin \varphi \mathrm {d} r \\ = \frac {2 \pi a ^ {5}}{5}. \\ \end{array}
$$

例10.6.2 求  $\iint_{\Sigma} (y^2 - x) \, \mathrm{d}y \, \mathrm{d}z + (z^2 - y) \, \mathrm{d}z \, \mathrm{d}x + (x^2 - z) \, \mathrm{d}x \, \mathrm{d}y,$  其中  $\sum$  为抛物面  $z = 2 - x^2 - y^2$  位于  $z \geqslant 0$  部分的上侧 (图10.22).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/5d8806328f1fe38bf50af1bcd645f81a2f01c7a201b7a627d491c9efc88fe18b.jpg)



图10.22


解  $\sum$  不是封闭曲面, 为了用高斯公式, 作辅助曲面  $\sum_{1}$  :  $z = 0$ ,  $x^{2} + y^{2} \leqslant 2$ , 取下侧, 则  $\sum_{1}$  和  $\sum$  构成一封闭曲面. 设其所围区域为  $\Omega$ , 于是

$$
\begin{array}{l} \oiint_ {\Sigma + \Sigma_ {1}} (y ^ {2} - x) \mathrm {d} y \mathrm {d} z + (z ^ {2} - y) \mathrm {d} z \mathrm {d} x + (x ^ {2} - z) \mathrm {d} x \mathrm {d} y \\ = \iiint_ {\Omega} (- 1 - 1 - 1) \mathrm {d} x \mathrm {d} y \mathrm {d} z = - 3 \int_ {0} ^ {2} \mathrm {d} z \iint_ {x ^ {2} + y ^ {2} \leqslant 2 - z} \mathrm {d} x \mathrm {d} y \\ = - 3 \int_ {0} ^ {2} \pi (2 - z) \mathrm {d} z = - 6 \pi . \\ \end{array}
$$

又

$$
\begin{array}{l} \iint_ {\Sigma_ {1}} (y ^ {2} - x) \mathrm {d} y \mathrm {d} z + (z ^ {2} - y) \mathrm {d} z \mathrm {d} x + (x ^ {2} - z) \mathrm {d} x \mathrm {d} y \\ = - \iint_ {x ^ {2} + y ^ {2} \leqslant 2} x ^ {2} \mathrm {d} x \mathrm {d} y = - \int_ {0} ^ {2 \pi} \mathrm {d} \theta \int_ {0} ^ {\sqrt {2}} r ^ {2} \cos^ {2} \theta r \mathrm {d} r \\ = - \int_ {0} ^ {2 \pi} \cos^ {2} \theta d \theta \int_ {0} ^ {\sqrt {2}} r ^ {3} d r = - \pi , \\ \end{array}
$$

所以

$$
\begin{array}{l} \iint_ {\Sigma} (y ^ {2} - x) \mathrm {d} y \mathrm {d} z + (z ^ {2} - y) \mathrm {d} z \mathrm {d} x + (x ^ {2} - z) \mathrm {d} x \mathrm {d} y \\ = \left(\iint_ {\sum + \sum_ {1}} - \iint_ {\sum_ {1}}\right) (y ^ {2} - x) d y d z + (z ^ {2} - y) d z d x + (x ^ {2} - z) d x d y \\ = - 6 \pi - (- \pi) = - 5 \pi . \\ \end{array}
$$

高斯公式的条件是闭曲面内函数  $P, Q, R$  都要具有一阶连续偏导数，因此当闭曲面内存在点不满足此条件时，不能马上应用高斯公式。一般可考虑将这些点挖去，然后再利用高斯公式。

例10.6.3 求  $\iint_{\Sigma} \frac{x}{r^3} \mathrm{d}y \mathrm{d}z + \frac{y}{r^3} \mathrm{d}z \mathrm{d}x + \frac{z}{r^3} \mathrm{d}x \mathrm{d}y,$  其中  $\sum$  为椭球面  $\frac{x^2}{a^2} + \frac{y^2}{b^2} + \frac{z^2}{c^2} = 1$ , 取外侧,  $r = \sqrt{x^2 + y^2 + z^2}$ .

解 作  $\sum_{\varepsilon}: x^2 + y^2 + z^2 = \varepsilon^2$ ，取内侧，且让  $\varepsilon$  足够小，使得  $\sum_{\varepsilon}$  围成的小球体  $\Omega_{\varepsilon}$  在  $\sum$  所围区域内部，则在  $\sum$  与  $\sum_{\varepsilon}$  围成的区域  $\Omega$  内满足高斯公式的条件。由

$$
\begin{array}{l} \frac {\partial P}{\partial x} = \frac {\partial}{\partial x} \left(\frac {x}{(x ^ {2} + y ^ {2} + z ^ {2}) ^ {3 / 2}}\right) = \frac {y ^ {2} + z ^ {2} - 2 x ^ {2}}{(x ^ {2} + y ^ {2} + z ^ {2}) ^ {5 / 2}}, \\ \frac {\partial Q}{\partial y} = \frac {x ^ {2} + z ^ {2} - 2 y ^ {2}}{(x ^ {2} + y ^ {2} + z ^ {2}) ^ {5 / 2}}, \\ \frac {\partial R}{\partial x} = \frac {x ^ {2} + y ^ {2} - 2 z ^ {2}}{\left(x ^ {2} + y ^ {2} + z ^ {2}\right) ^ {5 / 2}}, \\ \end{array}
$$

得

$$
\frac {\partial P}{\partial x} + \frac {\partial Q}{\partial y} + \frac {\partial R}{\partial z} = 0,
$$

于是

$$
\begin{array}{l} \iint_ {\Sigma} \frac {x}{r ^ {3}} d y d z + \frac {y}{r ^ {3}} d z d x + \frac {z}{r ^ {3}} d x d y \\ = \left(\oiint_ {\Sigma + \Sigma_ {e}} - \oiint_ {\Sigma_ {e}}\right) \frac {x}{r ^ {3}} d y d z + \frac {y}{r ^ {3}} d z d x + \frac {z}{r ^ {3}} d x d y \\ = \iiint_ {\Omega} 0 \mathrm {d} V - \oiint_ {\sum_ {\varepsilon}} \frac {x}{r ^ {3}} \mathrm {d} y \mathrm {d} z + \frac {y}{r ^ {3}} \mathrm {d} z \mathrm {d} x + \frac {z}{r ^ {3}} \mathrm {d} x \mathrm {d} y \\ \end{array}
$$

$$
\begin{array}{l} = - \frac {1}{\varepsilon^ {3}} \oiint_ {\Sigma_ {\varepsilon}} x \mathrm {d} y \mathrm {d} z + y \mathrm {d} z \mathrm {d} x + z \mathrm {d} x \mathrm {d} y \\ = \frac {1}{\varepsilon^ {3}} \iiint_ {\Omega_ {\varepsilon}} (1 + 1 + 1) \mathrm {d} V = \frac {1}{\varepsilon^ {3}} \cdot 3 \cdot \frac {4}{3} \cdot \pi \varepsilon^ {3} = 4 \pi . \\ \end{array}
$$

# 10.6.3 通量和散度

设有向量场  $\pmb{V}(x,y,z) = P(x,y,z)\pmb{i} + Q(x,y,z)\pmb{j} + R(x,y,z)\pmb{k}$ , 其中  $P, Q, R$  具有一阶连续偏导数,  $\sum$  是场内一有向曲面,  $\pmb{n}$  是  $\sum$  上单位法向量, 则  $\iint_{\Sigma} \pmb{V} \cdot \pmb{n} \mathrm{d}S$  称为向量场  $\pmb{V}$  通过曲面  $\sum$  向着指定侧的通量 (流量). 根据高斯公式, 有

$$
\oiint_ {\Sigma} \boldsymbol {V} \cdot \boldsymbol {n} \mathrm {d} S = \iiint_ {\Omega} \left(\frac {\partial P}{\partial x} + \frac {\partial Q}{\partial y} + \frac {\partial R}{\partial z}\right) \mathrm {d} V.
$$

我们称  $\frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z}$  为向量场  $V$  的散度, 记为  $\mathrm{div} V$ , 即

$$
\operatorname {d i v} \boldsymbol {V} = \frac {\partial P}{\partial x} + \frac {\partial Q}{\partial y} + \frac {\partial R}{\partial z}.
$$

现在高斯公式可写成

$$
\iiint_ {\Omega} \operatorname {d i v} \boldsymbol {V} \mathrm {d} V = \oiint_ {\Sigma} \boldsymbol {V} \cdot \boldsymbol {n} \mathrm {d} S. \tag {10.6.2}
$$

在10.6.1节的讨论中曾得出在空间区域微元  $\mathrm{d}\Omega = \mathrm{d}x\mathrm{d}y\mathrm{d}z$  上流出量的微元为  $\mathrm{d}E = \left(\frac{\partial P}{\partial x} +\frac{\partial Q}{\partial y} +\frac{\partial R}{\partial z}\right)\mathrm{d}x\mathrm{d}y\mathrm{d}z,$  于是散度  $\operatorname {div}\boldsymbol {V} = \frac{\operatorname{d}\boldsymbol{E}}{\operatorname{d}\boldsymbol{V}},$  可以理解为在单位时间单位体积内所产生的流体质量.当点  $M$  的散度  $\operatorname {div}V(M) > 0$  时，称点  $M$  是源,此时围绕点  $M$  的充分小的封闭曲面  $\sum ,$  其流出量  $\iint_{\Sigma}\pmb {V}\cdot \pmb {n}\mathrm{d}s$  必定大于0.当点  $M$  的散度  $\operatorname {div}\pmb {V}(M) <   0$  时，称  $M$  为洞.如果处处满足  $\operatorname {div}\pmb {V} = 0,$  这意味着对于任何封闭曲面有  $\iint_{\Sigma}\pmb {V}\cdot \pmb {n}\mathrm{d}s = 0,$  则称此向量场为无源场

# 习题 10.6

1. 利用高斯公式计算下列曲面积分：

(1)  $\iint_{\Sigma} yz \, \mathrm{d}y \, \mathrm{d}z + xz \, \mathrm{d}z \, \mathrm{d}x + xy \, \mathrm{d}x \, \mathrm{d}y,$  其中  $\sum$  是单位球面  $x^2 + y^2 + z^2 = 1$  的外侧;

(2)  $\iint_{\Sigma} x^2 \, \mathrm{d}y \, \mathrm{d}z + y^2 \, \mathrm{d}z \, \mathrm{d}x + z^2 \, \mathrm{d}x \, \mathrm{d}y,$  其中  $\sum$  是锥面  $x^2 + y^2 = z^2$  与平面  $z = h (h > 0)$  所围成的立体表面的外侧;

(3)  $\iint_{\Sigma} x^3 \, \mathrm{d}y \, \mathrm{d}z + y^3 \, \mathrm{d}z \, \mathrm{d}x + z^3 \, \mathrm{d}x \, \mathrm{d}y,$  其中  $\sum$  是球面  $x^2 + y^2 + z^2 = a^2$  的外侧;

(4)  $\iint_{\Sigma} 4xz \, \mathrm{d}y \, \mathrm{d}z - y^2 \, \mathrm{d}z \, \mathrm{d}x + yz \, \mathrm{d}x \, \mathrm{d}y,$  其中  $\sum$  是平面  $x = 0, y = 0, z = 0, x = 1, y = 1, z = 1$  所围成的立方体的表面的外侧;

(5)  $\iint_{\Sigma} \frac{x^3 \mathrm{d}y \mathrm{d}z + y^3 \mathrm{d}z \mathrm{d}x + z^3 \mathrm{d}x \mathrm{d}y}{\sqrt{x^2 + y^2 + z^2}}$ ，其中  $\sum$  为球面  $x^2 + y^2 + z^2 = a^2$  的外侧；

(6)  $\iint_{\Sigma} (x^3 \cos \alpha + y^3 \cos \beta + z^3 \cos \gamma) \, \mathrm{d}S,$  其中  $\sum$  是锥面  $z^2 = x^2 + y^2$  在  $-1 \leqslant z \leqslant 0$  的部分,  $\cos \alpha, \cos \beta, \cos \gamma$  是  $\sum$  上任一点  $(x, y, z)$  的法线向量的方向余弦, 且  $\cos \gamma < 0$ ;

(7)  $\iint_{\Sigma} (2x + z)\mathrm{d}y\mathrm{d}z + z\mathrm{d}x\mathrm{d}y,$  其中  $\sum$  为  $z = x^2 + y^2$  ( $0 \leqslant z \leqslant 1$ ) 取上侧.

2. 设空间区域  $\Omega$  由曲面  $z = a^{2} - x^{2} - y^{2}$  与平面  $z = 0$  围成, 其中  $a$  为正常数, 记  $\Omega$  表面的外侧为  $\sum$ ,  $\Omega$  的体积为  $V$ , 证明:

$$
\iint_ {\Sigma} x ^ {2} y z ^ {2} \mathrm {d} y \mathrm {d} z - x y ^ {2} z ^ {2} \mathrm {d} z \mathrm {d} x + z (1 + x y z) \mathrm {d} x \mathrm {d} y = V.
$$

3. 求下列向量场  $\mathbf{V}$  的散度：

(1)  $V = (y^{2} + z^{2})\pmb {i} + (z^{2} + x^{2})\pmb {j} + (x^{2} + y^{2})\pmb{k};$

(2)  $V = \frac{x}{yz} i + \frac{y}{zx} j + \frac{z}{xy} k;$

(3)  $V = \mathrm{e}^{xy}\pmb {i} + \cos (xy)\pmb {j} + \cos (xz^2)\pmb{k}.$

4. 求  $\iint_{\Sigma} z \, \mathrm{d}x \, \mathrm{d}y + \frac{1}{x} f\left(\frac{x}{y}\right) \, \mathrm{d}z \, \mathrm{d}x + \frac{1}{y} f\left(\frac{x}{y}\right) \, \mathrm{d}y \, \mathrm{d}z,$  其中  $f(u)$  具有连续的导数,  $\sum$  为曲面  $x^2 + y^2 = 4, z = 2y^2$ , 平面  $z = 0$  所围成的立体的表面的内侧.

# 10.7 斯托克斯公式, 环流量与旋度

# 10.7.1 斯托克斯 (Stokes) 公式

在10.3节中, 利用格林公式得到平面力场  $\pmb{F}(\pmb{x},\pmb{y}) = P(\pmb{x},\pmb{y})\pmb{i} + Q(\pmb{x},\pmb{y})\pmb{j}$  为保守力场的充要条件. 很自然, 我们还希望得到三维空间的力场为保守力场的条件, 通过下面的定理, 可以回答这个问题.

定理10.7.1（斯托克斯公式）设  $\sum$  为标准曲面①， $L$  为  $\sum$  的分段光滑的边界； $L$  的正向与  $\sum$  的侧符合右手规则②，函数  $P(x,y,z), Q(x,y,z), R(x,y,z)$  在  $\sum$  及  $L$  上具有连续的一阶导数，则

$$
\begin{array}{l} \iint_ {\Sigma} \left(\frac {\partial R}{\partial y} - \frac {\partial Q}{\partial z}\right) \mathrm {d} y \mathrm {d} z + \left(\frac {\partial P}{\partial z} - \frac {\partial R}{\partial x}\right) \mathrm {d} z \mathrm {d} x + \left(\frac {\partial Q}{\partial x} - \frac {\partial P}{\partial y}\right) \mathrm {d} x \mathrm {d} y \\ = \oint_ {L} P \mathrm {d} x + Q \mathrm {d} y + R \mathrm {d} z. \\ \end{array}
$$

证 不失一般性, 设  $\sum$  取上侧,  $\sum$  在  $xOy$  平面上投影为  $D$ ,  $C$  为  $D$  的正向边界 (即  $L$  在  $xOy$  平面上的投影),  $\sum$  的方程为  $z = f(x,y)$ , 我们可把曲面积分化为二重积分, 再利用复合函数微分法、格林公式可得

$$
\begin{array}{l} \iint_ {\Sigma} \frac {\partial P}{\partial z} \mathrm {d} z \mathrm {d} x - \frac {\partial P}{\partial y} \mathrm {d} x \mathrm {d} y = \iint_ {\Sigma} \left(\frac {\partial P}{\partial z} (- f _ {y}) - \frac {\partial P}{\partial y}\right) \mathrm {d} x \mathrm {d} y \\ = - \iint_ {D} \frac {\partial}{\partial y} P [ x, y, f (x, y) ] \mathrm {d} x \mathrm {d} y = \oint_ {C} P [ x, y, f (x, y) ] \mathrm {d} x \\ = \oint_ {L} P (x, y, z) d x. \\ \end{array}
$$

类似可得

$$
\begin{array}{l} \iint_ {\Sigma} \frac {\partial Q}{\partial x} \mathrm {d} x \mathrm {d} y - \frac {\partial Q}{\partial z} \mathrm {d} y \mathrm {d} z = \oint_ {L} Q (x, y, z) \mathrm {d} y, \\ \iint_ {\Sigma} \frac {\partial R}{\partial y} \mathrm {d} y \mathrm {d} z - \frac {\partial R}{\partial x} \mathrm {d} z \mathrm {d} x = \oint_ {L} R (x, y, z) \mathrm {d} z, \\ \end{array}
$$

于是

$$
\begin{array}{l} \iint_ {\Sigma} \left(\frac {\partial R}{\partial y} - \frac {\partial Q}{\partial z}\right) d y d z + \left(\frac {\partial P}{\partial z} - \frac {\partial R}{\partial x}\right) d z d x + \left(\frac {\partial Q}{\partial x} - \frac {\partial P}{\partial y}\right) d x d y \\ = \oint_ {L} P \mathrm {d} x + Q \mathrm {d} y + R \mathrm {d} z. \\ \end{array}
$$

$$
\begin{array}{l} \sum = \{(x, y, z) | z = z (x, y), (x, y) \in D _ {x y} \} \\ = \{(x, y, z) | y = y (z, x), (z, x) \in D _ {z x} \} \\ = \{(x, y, z) | x = x (y, z), (y, z) \in D _ {y z} \}, \\ \end{array}
$$

且  $z = z(x,y),y = y(z,x),x = x(y,z)$  均有连续的偏导数,则称  $\sum$  为标准曲面

② 当右手大拇指指向有向曲面  $\sum$  的法线方向时, 其他四个手指所指的方向为曲面  $\sum$  边界  $L$  的正向, 则称其为符合右手规则.

显然, 对有限多块标准曲面拼成的有向曲面, 斯托克斯公式仍然成立, 因为此时每两块的公共边界上的曲线积分值恰好抵消.

为了便于记忆, 斯托克斯公式可形式地写成

$$
\iint_ {\Sigma} \left| \begin{array}{c c c} \mathrm {d} y \mathrm {d} z & \mathrm {d} z \mathrm {d} x & \mathrm {d} x \mathrm {d} y \\ \frac {\partial}{\partial x} & \frac {\partial}{\partial y} & \frac {\partial}{\partial z} \\ P & Q & R \end{array} \right| = \oint_ {L} P \mathrm {d} x + Q \mathrm {d} y + R \mathrm {d} z.
$$

将等号左式的行列式展开, 规定  $\frac{\partial}{\partial x}$  乘  $Q$  就是  $\frac{\partial Q}{\partial x}$ , 其余依次类推. 于是与斯托克斯公式完全相同.

例10.7.1 求  $\oint_{L} 3z \mathrm{d}x + 5x \mathrm{d}y - 2y \mathrm{d}z,$  其中  $L$  为圆柱  $x^{2} + y^{2} = 1$  与平面  $z = y + 3$  的交线, 从  $z$  轴正向看去为逆时针方向.

解设  $\sum$  为平面  $z = y + 3$  被  $x^{2} + y^{2} = 1$  所截有限部分的上侧, 则  $L$  的方向为  $\sum$  的边界曲线的正向. 由斯托克斯公式, 得

$$
\begin{array}{l} \oint_ {L} 3 z \mathrm {d} x + 5 x \mathrm {d} y - 2 y \mathrm {d} z \\ = \iint_ {\Sigma} (- 2 - 0) d y d z + (3 - 0) d z d x + (5 - 0) d x d y \\ = \iint_ {\Sigma} \left[ (- 2) \left(- z _ {x} ^ {\prime}\right) + 3 \left(- z _ {y} ^ {\prime}\right) + 5 \right] d x d y = 2 \iint_ {x ^ {2} + y ^ {2} \leqslant 1} d x d y = 2 \pi . \\ \end{array}
$$

例10.7.2 求  $\oint_{L}(y^{2} - z^{2})\mathrm{d}x + (2z^{2} - x^{2})\mathrm{d}y + (3x^{2} - y^{2})\mathrm{d}z,$  其中  $L$  是平面  $x + y + z = 2$  与柱面  $|x| + |y| = 1$  的交线, 从  $z$  轴正向看去,  $L$  沿逆时针方向.

解 设  $\sum$  为平面  $x + y + z = 2$  上  $L$  所围部分的上侧,  $D$  为  $\sum$  在  $xOy$  平面内的投影, 由斯托克斯公式得

$$
\begin{array}{l} \oint_ {L} (y ^ {2} - z ^ {2}) \mathrm {d} x + (2 z ^ {2} - x ^ {2}) \mathrm {d} y + (3 x ^ {2} - y ^ {2}) \mathrm {d} z \\ = \iint_ {\Sigma} (- 2 y - 4 z) d y d z + (- 2 z - 6 x) d z d x + (- 2 x - 2 y) d x d y \\ = \iint_ {\Sigma} [ (- 2 y - 4 z) (- z _ {x} ^ {\prime}) + (- 2 z - 6 x) (- z _ {y} ^ {\prime}) + (- 2 x - 2 y) ] \mathrm {d} x \mathrm {d} y \\ = \iint_ {\Sigma} (- 2 y - 4 z - 2 z - 6 x - 2 x - 2 y) d x d y \\ \end{array}
$$

$$
= - 2 \iint_ {D} (x - y + 6) \mathrm {d} x \mathrm {d} y = - 1 2 \iint_ {D} \mathrm {d} x \mathrm {d} y = - 2 4.
$$

上式中  $\iint_{D} x \, \mathrm{d}x \, \mathrm{d}y = \iint_{D} y \, \mathrm{d}x \, \mathrm{d}y = 0$  是因为  $D$  关于  $x$  轴、 $y$  轴都对称，且函数  $x$  关于  $x$  是奇函数，函数  $y$  关于  $y$  是奇函数.

# 10.7.2 空间曲线积分与路径无关的条件

现在可以回答本节一开始提出的问题。根据斯托克斯公式，只要  $P, Q, R$  有一阶连续偏导数，且  $\frac{\partial P}{\partial y} = \frac{\partial Q}{\partial x}, \frac{\partial Q}{\partial z} = \frac{\partial R}{\partial y}, \frac{\partial R}{\partial x} = \frac{\partial P}{\partial z}$ ，对于任何闭曲线  $L$ ，只要  $\oint_{L} P \mathrm{d}x + Q \mathrm{d}y + R \mathrm{d}z = 0$ ，便可得空间曲线积分  $\int_{L} P \mathrm{d}x + Q \mathrm{d}y + R \mathrm{d}z$  与路径无关。如果力场  $\pmb{F}(x, y, z) = P(x, y, z)\pmb{i} + Q(x, y, z)\pmb{j} + R(x, y, z)\pmb{k}$  满足上述条件，那么它是保守力场。

实际上上述条件还是一个充要条件. 验证如下：

取  $L$  位于一个平行于  $xOy$  平面的某平面上时, 在  $L$  上  $z$  为常量, 故有

$$
\oint_ {L} P \mathrm {d} x + Q \mathrm {d} y + R \mathrm {d} z = \oint_ {L} P \mathrm {d} x + Q \mathrm {d} y = \oiint_ {\Sigma} \left(\frac {\partial Q}{\partial x} - \frac {\partial P}{\partial y}\right) \mathrm {d} x \mathrm {d} y.
$$

由10.3节定理10.3.2可知

$$
\frac {\partial Q}{\partial x} = \frac {\partial P}{\partial y}.
$$

同样可以推出

$$
\frac {\partial R}{\partial y} = \frac {\partial Q}{\partial z}, \qquad \frac {\partial P}{\partial z} = \frac {\partial R}{\partial x}.
$$

例10.7.3 在电场中, 如果在坐标原点处有一带电荷  $e$  的质点, 在点  $A(x,y,z)$  处放一具有单位正电荷的质点  $M$ , 那么由电学知, 质点  $M$  所受力  $\pmb{F}(\pmb{x},\pmb{y},z)$  为

$$
\boldsymbol {F} (x, y, z) = \frac {e}{r ^ {3}} x \boldsymbol {i} + \frac {e}{r ^ {3}} y \boldsymbol {j} + \frac {e}{r ^ {3}} z \boldsymbol {k},
$$

其中  $r = \sqrt{x^2 + y^2 + z^2}$  由于

$$
\begin{array}{l} P (x, y, z) = \frac {e}{r ^ {3}} x, \qquad Q (x, y, z) = \frac {e}{r ^ {3}} y, \qquad R (x, y, z) = \frac {e}{r ^ {3}} z, \\ \frac {\partial Q}{\partial x} = \frac {\partial P}{\partial y} = - \frac {3 e x y}{r ^ {5}}, \quad \frac {\partial R}{\partial y} = \frac {\partial Q}{\partial z} = - \frac {3 e y z}{r ^ {5}}, \quad \frac {\partial P}{\partial z} = \frac {\partial R}{\partial x} - \frac {3 e x z}{r ^ {5}}, \\ \end{array}
$$

所以此电场是保守场

类似于10.3.2节的讨论还可得：

在单连通区域  $V$  内, 如果有一阶连续偏导函数  $P(x,y,z), Q(x,y,z), R(x,y,z)$  满足  $\frac{\partial Q}{\partial x} = \frac{\partial P}{\partial y}, \frac{\partial R}{\partial y} = \frac{\partial Q}{\partial z}, \frac{\partial P}{\partial z} = \frac{\partial R}{\partial x}$ , 那么

$$
u (x, y, z) = \int_ {(x _ {0}, y _ {0}, z _ {0})} ^ {(x, y, z)} P \mathrm {d} x + Q \mathrm {d} y + R \mathrm {d} z
$$

是  $P\mathrm{d}x + Q\mathrm{d}y + R\mathrm{d}z$  的一个原函数, 即

$$
\mathrm {d} u = P \mathrm {d} x + Q \mathrm {d} y + R \mathrm {d} z.
$$

# 10.7.3 环流量与旋度

设有向量场

$$
\boldsymbol {V} (x, y, z) = P (x, y, z) \boldsymbol {i} + Q (x, y, z) \boldsymbol {j} + R (x, y, z) \boldsymbol {k},
$$

$L$  为场内一有向闭曲线, 则曲线积分

$$
\oint_ {L} P \mathrm {d} x + Q \mathrm {d} y + R \mathrm {d} z
$$

称为向量场  $\mathbf{V}$  沿有向闭曲线  $L$  的环流量. 设  $\sum$  的边界为  $L$ , 且  $L$  的正向与  $\sum$  的侧符合右手规则, 则由斯托克斯公式可得

$$
\begin{array}{l} \oint_ {L} P \mathrm {d} x + Q \mathrm {d} y + R \mathrm {d} z \\ = \iint_ {\Sigma} \left(\frac {\partial R}{\partial y} - \frac {\partial Q}{\partial z}\right) d y d z + \left(\frac {\partial P}{\partial z} - \frac {\partial R}{\partial x}\right) d z d x + \left(\frac {\partial Q}{\partial x} - \frac {\partial P}{\partial y}\right) d x d y. \\ \end{array}
$$

我们称

$$
\left(\frac {\partial R}{\partial y} - \frac {\partial Q}{\partial z}\right) \boldsymbol {i} + \left(\frac {\partial P}{\partial z} - \frac {\partial R}{\partial x}\right) \boldsymbol {j} + \left(\frac {\partial Q}{\partial x} - \frac {\partial P}{\partial y}\right) \boldsymbol {k}
$$

为向量场  $\pmb{V}$  的旋度, 记为  $\mathrm{rot}V$ . 若  $\sum$  上的单位法向量记为  $\pmb{n}$ ,  $L$  上的单位切向量记为  $\pmb{t}$ , 则斯托克斯公式可写成

$$
\oint_ {L} \boldsymbol {V} \cdot \boldsymbol {t} d s = \iint_ {\Sigma} \operatorname {r o t} \boldsymbol {V} \cdot \boldsymbol {n} d S.
$$

因此斯托克斯公式可以这样描述：向量场  $\pmb{V}$  沿有向闭曲线  $L$  的环流量等于向量场  $\pmb{V}$  的旋度通过  $L$  所张曲面  $\sum$  的通量，这里  $L$  的正向与  $\sum$  的侧符合右手规则.为了便于记忆,将  $\mathrm{rot}V$  形式地表示为

$$
\operatorname {r o t} \boldsymbol {V} = \left| \begin{array}{c c c} \boldsymbol {i} & \boldsymbol {j} & \boldsymbol {k} \\ \frac {\partial}{\partial x} & \frac {\partial}{\partial y} & \frac {\partial}{\partial z} \\ P & Q & R \end{array} \right|.
$$

由前小节讨论知, 当  $\operatorname{rot} V = 0$  (零向量) 时, 空间曲线积分与路径无关.

例10.7.4 求  $V = (x^{2} - yz)i + (y^{2} - xz)j + (z^{2} - xy)k$  的旋度, 并求曲线积分  $\int_{L}(x^{2} - yz)\mathrm{d}x + (y^{2} - xz)\mathrm{d}y + (z^{2} - xy)\mathrm{d}z,$  其中  $L$  是沿螺旋线

$$
\left\{ \begin{array}{l} x = a \cos \theta , \\ y = a \sin \theta , \\ z = h \theta / 2 \pi \end{array} \right.
$$

从点  $A(a,0,0)$  到点  $B(a,0,h)$  的有向曲线

解 因为

$$
\operatorname {r o t} V = \left| \begin{array}{c c c} i & j & k \\ \frac {\partial}{\partial x} & \frac {\partial}{\partial y} & \frac {\partial}{\partial z} \\ x ^ {2} - y z & y ^ {2} - x z & z ^ {2} - x y \end{array} \right| = 0,
$$

所以曲线积分与路径无关. 特别取  $A(a,0,0)$  到  $B(a,0,h)$  的直线段为积分路径, 则有

$$
\int_ {L} (x ^ {2} - y z) \mathrm {d} x + (y ^ {2} - x z) \mathrm {d} y + (z ^ {2} - x y) \mathrm {d} z = \int_ {0} ^ {h} z ^ {2} \mathrm {d} z = \frac {1}{3} h ^ {3}.
$$

# 习题 10.7

1. 利用斯托克斯公式, 计算下列曲线积分:

(1)  $\oint_{L} (2y + z) \mathrm{d}x + (x - z) \mathrm{d}y + (y - x) \mathrm{d}z,$  其中  $L$  是  $x + y + z = 1$  与坐标平面的交线, 从  $z$  轴的正向看取逆时针方向;

(2)  $\oint_{L} x^{2}y^{3}\mathrm{d}x + \mathrm{d}y + \mathrm{d}z,$  其中  $L$  为坐标平面  $xOy$  上的圆周  $x^{2} + y^{2} = a^{2}$ , 并取逆时针方向;

(3)  $\oint_{L} y^{2} \mathrm{d}x + z^{2} \mathrm{d}y + x^{2} \mathrm{d}z$ , 其中  $L$  为球面  $x^{2} + y^{2} + z^{2} = a^{2}$  与柱面  $x^{2} + y^{2} = ax (a > 0)$  位于  $xOy$  平面上方的交线, 从  $x$  轴正向看去,  $L$  取逆时针方向;

(4)  $\oint_{L} 2y\mathrm{d}x + 3x\mathrm{d}y - z^2\mathrm{d}z,$  其中  $L$  为  $x^2 + y^2 + z^2 = 9$  与  $z = 0$  交线, 从  $z$  轴正向看去, 取逆时针方向.

2. 求向量场  $\pmb{V} = (x - z)\pmb{i} + (x^3 + yz)\pmb{j} - 3xy^2\pmb{k}$  沿闭曲线  $L: \left\{ \begin{array}{ll} z = 2 - \sqrt{x^2 + y^2}, \\ z = 0 \end{array} \right.$  （从  $z$  轴正向看， $L$  取逆时针方向）的环流量。

3. 求下列向量场  $\mathbf{V}$  的旋度：

(1)  $V = x^{2}\sin y\pmb{i} + y^{2}\sin (xz)\pmb{j} + xy\sin (\cos z)\pmb{k};$

(2)  $V = 4xzi + yz^2 j + (x^2 + 2y^2 z - 1)\pmb{k}$ .

4. 证明  $(yze^{xyz} + 2x)\mathrm{d}x + (zx\mathrm{e}^{xyz} + 3y^2)\mathrm{d}y + (xy\mathrm{e}^{xyz} + 4z^3)\mathrm{d}z$  是全微分, 并求其原函数.

# 第10章总练习题

1. 计算下列曲线积分：

(1)  $\int_{L}xyz\mathrm{d}s,$  其中  $L$  为螺线  $x = a\cos t,y = a\sin t,z = bt$ $(0\leqslant t\leqslant 2\pi ,0 <   a <   b)$

(2)  $\int_{L} (xy + yz + zx) \mathrm{d}s,$  其中  $L$  为球面  $x^{2} + y^{2} + z^{2} = a^{2}$  与平面  $x + y + z = 0$  的交线;

(3)  $\int_{L} \frac{\mathrm{d}s}{x - y}$ , 其中  $L$  是直线  $y = \frac{1}{2} x - 2$  上从  $(0, -2)$  到  $(4, 0)$  之间的一段;

(4)  $\oint_{L} \frac{x \, \mathrm{d}y - y \, \mathrm{d}x}{x^2 + 4y^2}$ , 其中  $L$  为正向椭圆  $\frac{(x - 4)^2}{9} + \frac{(y - 3)^2}{4} = 1$ ;

(5)  $\int_{L} (\mathrm{e}^{y} - 12xy) \, \mathrm{d}x + (x\mathrm{e}^{y} - \cos y) \, \mathrm{d}y,$  其中  $L$  为曲线  $y = x^2$  上从  $A(-1,1)$  到  $B(1,1)$  的一段;

(6)  $\int_{L} (\mathrm{e}^{x} \sin y - b(x + y)) \mathrm{d}x + (\mathrm{e}^{x} \cos y - ax) \mathrm{d}y,$  其中  $a, b$  为正的常数,  $L$  为从点  $A(2a,0)$  沿曲线  $y = \sqrt{2ax - x^2}$  到点  $O(0,0)$  的弧;

(7)  $\int_{L} \frac{(3y - x)\mathrm{d}x + (y - 3x)\mathrm{d}y}{(x + y)^{3}}$ , 其中  $L$  是由点  $A\left(\frac{\pi}{2},0\right)$  沿曲线  $y = \frac{\pi}{2}\cos x$  到点  $B\left(0,\frac{\pi}{2}\right)$  的弧.

2. 计算下列曲面积分：

(1)  $\iint_{\Sigma} z^3 \, \mathrm{d}S,$  其中  $\sum$  为上半球面  $z = \sqrt{a^2 - x^2 - y^2}$  被柱面  $x^2 + y^2 = ax$  所截得的部分;

(2)  $\iint_{\Sigma} \frac{z}{\rho(x, y, z)} \mathrm{d}S,$  其中  $\sum$  为椭球面  $\frac{x^2}{2} + \frac{y^2}{2} + z^2 = 1$  的上半部分,  $\rho(x, y, z)$  为  $\sum$  上点  $(x, y, z)$  处的切平面到点  $O(0,0,0)$  的距离;

(3)  $\iint_{\Sigma} (x^4 - y^4 + y^2 z^2 - x^2 z^2 + 1) \, \mathrm{d}S,$  其中  $\sum$  是圆锥  $z = \sqrt{x^2 + y^2}$  被柱面  $x^2 + y^2 = 2x$  所截下的部分;

(4)  $\iint_{\Sigma} z(x \cos \alpha + y \cos \beta + z \cos \gamma) \, \mathrm{d}S,$  其中  $\sum$  为椭球面  $\frac{x^2}{a^2} + \frac{y^2}{b^2} + \frac{z^2}{c^2} = 1$  的上半部分,  $\cos \alpha, \cos \beta, \cos \gamma$  为其外法线方向的方向余弦;

(5)  $\iint_{\Sigma} z \, \mathrm{d}x \, \mathrm{d}y + x \, \mathrm{d}y \, \mathrm{d}z + y \, \mathrm{d}z \, \mathrm{d}x,$  其中  $\sum$  为柱面  $x^2 + y^2 = 1$  被平面  $z = 0$  及  $z = 3$  所截得的在第一卦限内的部分的前侧;

(6)  $\iint_{\Sigma} (8y + 1)x\mathrm{d}y\mathrm{d}z + 2(1 - y^2)\mathrm{d}z\mathrm{d}x - 4yz\mathrm{d}x\mathrm{d}y,$  其中  $\sum$  是由曲线  $\left\{ \begin{array}{l} z = \sqrt{y - 1}, \\ x = 0 \end{array} \right.$ $(1 \leqslant y \leqslant 3)$  绕  $y$  轴旋转一周所成的曲面, 它们的法向量与  $y$  轴正向的夹角大于  $\frac{\pi}{2}$ ;

(7)  $\iint_{\Sigma} \sqrt{x^2 + y^2 + z^2} (x \mathrm{d}y \mathrm{d}z + y \mathrm{d}z \mathrm{d}x + z \mathrm{d}x \mathrm{d}y)$ , 其中  $\sum$  为曲面  $x^2 + y^2 + z^2 = R^2$  的外侧;

(8)  $\iint_{\Sigma} x^3 \, \mathrm{d}y \, \mathrm{d}z + \left[\frac{1}{z} f\left(\frac{y}{z}\right) + y^3\right] \, \mathrm{d}z \, \mathrm{d}x + \left[\frac{1}{y} f\left(\frac{y}{z}\right) + z^3\right] \, \mathrm{d}x \, \mathrm{d}y,$  其中  $f(u)$  一阶连续可导,  $\sum$  为锥面  $y^2 + z^2 - x^2 = 0 (x > 0)$  与球面  $x^2 + y^2 + z^2 = 1, x^2 + y^2 + z^2 = 4$  所围立体表面的外侧.

3. 验证下列曲线积分与路径无关, 并求其值:

(1)  $\int_{(0,0)}^{(a,b)}\mathrm{e}^x (\cos y\mathrm{d}x - \sin y\mathrm{d}y);$

(2)  $\int_{(1,1,1)}^{(2,3, - 4)}x\mathrm{d}x + y^2\mathrm{d}y - z^3\mathrm{d}z;$

(3)  $\int_{(x_1,y_1,z_1)}^{(x_2,y_2,z_2)}\frac{x\mathrm{d}x + y\mathrm{d}y + z\mathrm{d}z}{\sqrt{x^2 + y^2 + z^2}}$  其中  $(x_{1},y_{1},z_{1}),(x_{2},y_{2},z_{2})$  在球面  $x^{2} + y^{2} + z^{2} = R^{2}$  上.

4. 试确定  $a, b$  的值, 使  $\frac{ax + y}{x^2 + y^2} \mathrm{d}x - \frac{x - y + b}{x^2 + y^2} \mathrm{d}y$  是某函数  $u(x, y)$  的全微分, 并求出这样的一个原函数.

5. 设  $f(x)$  为正值连续函数, 试证不等式

$$
\oint_ {L} \frac {- y}{f (x)} \mathrm {d} x + x f (y) \mathrm {d} y \geqslant 2 \pi a ^ {2},
$$

其中  $L$  是圆周  $(x - a)^2 +(y - a)^2 = a^2 (a > 0)$  取逆时针方向.

6. 试证：若  $\sum$  是光滑的封闭曲面，且它围成的立体的体积为  $V$ ，则有

$$
V = \frac {1}{3} \iint_ {\Sigma} (x \cos \alpha + y \cos \beta + z \cos \gamma) \mathrm {d} S,
$$

其中  $\cos \alpha, \cos \beta, \cos \gamma$  是曲面  $\sum$  的外法线的方向余弦

7. 已知流体速度  $V = xy\mathbf{i} + yz\mathbf{j} + xz\mathbf{k}$ , 求由平面  $z = 1, x = 0, y = 0$  和锥面  $z^2 = x^2 + y^2$  所围成的立体在第一卦限部分向外流出的流量.

8. 求力  $\pmb{F} = y\pmb{i} + z\pmb{j} + x\pmb{k}$  沿有向闭曲线  $L$  所做的功, 其中  $L$  为平面  $x + y + z = 1$  被三个坐标面所截成的三角形的边界, 从  $z$  轴正向看去, 沿顺时针方向.

# 第11章 无穷级数

我们在上册中已经学过泰勒公式, 知道在一定条件下, 一个函数可以用多项式近似表示, 多项式的次数越高精确程度也就越高. 但是要用多项式精确表示一个函数是做不到的, 这就启发我们去研究这样一个问题: 是否有可能用无限多项幂函数的和来精确表示函数. 另外, 在数学和实际问题中碰到的很多值, 如  $e, \sin 13^\circ, \ln 3$  等很难计算, 如果能将这类值精确地表示成无限多个容易计算的有理数的和, 那么求出这类值的近似值就不那么困难了. 这些“无限项”求和的问题涉及微积分中的一个重要的内容——无穷级数.

# 11.1 数项级数的概念和性质

# 11.1.1 无穷级数的概念

设有数列

$$
u _ {1}, u _ {2}, \dots , u _ {n}, \dots , \tag {11.1.1}
$$

对数列 (11.1.1) 的各项依次用加号连接起来的表达式

$$
u _ {1} + u _ {2} + \dots + u _ {n} + \dots \tag {11.1.2}
$$

称为常数项无穷级数, 简称数项级数或级数. 其中  $u_{n}$  称为级数 (11.1.2) 的一般项 (或通项). (11.1.2) 也可写成  $\sum_{n=1}^{\infty} u_{n}$ , 即

$$
\sum_ {n = 1} ^ {\infty} u _ {n} = u _ {1} + u _ {2} + \dots + u _ {n} + \dots .
$$

应该注意, 无穷级数中的无限个数相加只是形式上的. 因为无限相加与有限相加本质上是有差别的, 有限相加的和总是存在的, 而无限相加是否一定有 “和” 还不知道, 即使有 “和”, 和是什么? 这些就构成了无穷级数的基本问题.

如级数  $1 - 1 + 1 - 1 + 1 + \dots$  ，若加括号  $(1 - 1) + (1 - 1) + (1 - 1) + \dots$  ，则其和为0;换一种方法加括号  $1 - (1 - 1) - (1 - 1) + \dots$  ，则其和为1.

为了搞清楚这些问题, 先从有限和着手, 考虑级数  $\sum_{n=1}^{\infty} u_n$  前面有限项的和:

$$
S _ {1} = u _ {1},
$$

$$
S _ {2} = u _ {1} + u _ {2},
$$

中

$$
S _ {n} = u _ {1} + u _ {2} + \dots + u _ {n},
$$

称数列  $\{S_n\}$  为级数  $\sum_{n=1}^{\infty} u_n$  的部分和数列, 称第  $n$  项

$$
S _ {n} = u _ {1} + u _ {2} + \dots + u _ {n}
$$

为级数  $\sum_{n=1}^{\infty} u_n$  的前  $n$  项部分和.

定义11.1.1 如果级数  $\sum_{n=1}^{\infty} u_n$  的部分和数列  $\{S_n\}$  有极限, 即

$$
\lim  _ {n \to \infty} S _ {n} = S,
$$

则称级数  $\sum_{n=1}^{\infty} u_n$  收敛, 并称  $S$  为级数  $\sum_{n=1}^{\infty} u_n$  的和, 记作

$$
S = \sum_ {n = 1} ^ {\infty} u _ {n}.
$$

如果  $\{S_n\}$  没有极限, 则称级数  $\sum_{n=1}^{\infty} u_n$  发散.

根据定义, 级数  $\sum_{n=1}^{\infty} u_n$  是否有和 (是否收敛) 的问题转化为部分和数列  $\{S_n\}$  是否收敛的问题.

例11.1.1 证明几何级数

$$
a + a q + a q ^ {2} + \dots + a q ^ {n - 1} + \dots \quad (a \neq 0)
$$

当  $|q| < 1$  时收敛,  $|q| \geqslant 1$  时发散.

证  $|q|\neq 1$  时，级数的部分和为

$$
S _ {n} = a + a q + a q ^ {2} + \dots + a q ^ {n - 1} = \frac {a (1 - q ^ {n})}{1 - q}.
$$

所以, 当  $|q| < 1$  时, 有

$$
\lim  _ {n \rightarrow \infty} S _ {n} = \lim  _ {n \rightarrow \infty} \frac {a (1 - q ^ {n})}{1 - q} = \frac {a}{1 - q},
$$

原级数收敛, 其和为  $S = \frac{a}{1 - q}$ ;

当  $|q| > 1$  时, 有

$$
\lim  _ {n \rightarrow \infty} S _ {n} = \lim  _ {n \rightarrow \infty} \frac {a (1 - q ^ {n})}{1 - q} = \infty ,
$$

原级数发散

$q = 1$  时, 级数为

$$
a + a + a + \dots + a + \dots .
$$

它的部分和  $S_{n} = na$  ，  $\lim_{n\to \infty}S_n = \infty$  ，所以级数发散

$q = -1$  时, 级数为

$$
a - a + a - \dots + a + \dots .
$$

于是  $S_{2n} = 0, S_{2n + 1} = a$ . 因此  $\{S_n\}$  没有极限, 所以级数也发散.

综合起来,  $|q| < 1$  时, 几何级数  $\sum_{n=1}^{\infty} a q^{n-1}$  收敛;  $|q| \geqslant 1$  时, 几何级数  $\sum_{n=1}^{\infty} a q^{n-1}$  发散.

例11.1.2 证明级数  $\sum_{n=1}^{\infty} \frac{1}{n(n+1)} = \frac{1}{1 \cdot 2} + \frac{1}{2 \cdot 3} + \frac{1}{3 \cdot 4} + \cdots + \frac{1}{n \cdot (n+1)} + \cdots$  收敛, 并求和.

证 由于  $\frac{1}{1\cdot 2} = 1 - \frac{1}{2},\frac{1}{2\cdot 3} = \frac{1}{2} -\frac{1}{3},\frac{1}{n\cdot(n + 1)} = \frac{1}{n} -\frac{1}{n + 1},$

$$
\begin{array}{l} S _ {n} = \frac {1}{1 \cdot 2} + \frac {1}{2 \cdot 3} + \frac {1}{3 \cdot 4} + \dots + \frac {1}{n \cdot (n + 1)} \\ = \left(1 - \frac {1}{2}\right) + \left(\frac {1}{2} - \frac {1}{3}\right) + \dots + \left(\frac {1}{n} - \frac {1}{n + 1}\right) \\ = 1 - \frac {1}{n + 1}, \\ \end{array}
$$

所以  $\lim_{n\to \infty}S_n = 1$  因此级数收敛,其和为1.

例11.1.3 证明级数  $1 + 2 + 3 + \dots + n + \dots = \sum_{n=1}^{\infty} n$  发散

证 因为  $S_{n} = 1 + 2 + 3 + \dots + n = \frac{1}{2} n(n + 1)$ , 所以  $\lim_{n\to \infty}S_n = +\infty$ , 从而级数  $\sum_{n=1}^{\infty}n$  发散.

例11.1.4 证明级数

$$
1 + \frac {1}{2} + \frac {1}{3} + \dots + \frac {1}{n} + \dots \tag {11.1.3}
$$

是发散的 (这个级数称为调和级数).

证 这个级数的一般项  $u_{n} = \frac{1}{n}$  可以用一个积分表示：  $\frac{1}{n} = \int_{n}^{n + 1}\frac{1}{n}\mathrm{d}x.$  当  $n\leqslant x\leqslant n + 1$  时，有  $\frac{1}{n}\geqslant \frac{1}{x},$  所以

$$
{\frac {1}{n}} = \int_ {n} ^ {n + 1} {\frac {1}{n}} \mathrm {d} x \geqslant \int_ {n} ^ {n + 1} {\frac {1}{x}} \mathrm {d} x = \ln (n + 1) - \ln n.
$$

于是

$$
\begin{array}{l} S _ {n} = 1 + \frac {1}{2} + \frac {1}{3} + \dots + \frac {1}{n} \\ \geqslant (\ln 2 - \ln 1) + (\ln 3 - \ln 2) + \dots + (\ln (n + 1) - \ln n) \\ = \ln (n + 1), \\ \end{array}
$$

因此  $\lim_{n\to \infty}S_n = +\infty$  ，从而调和级数(11.1.3)发散

# 11.1.2 收敛级数的性质

上面用级数的定义对几个级数的收敛性进行了判断. 一般来说, 要用  $\lim_{n\to \infty}S_n$  是否存在来判断级数是否收敛是困难的, 需要对级数的收敛性建立一些基于级数本身性质的判断法. 首先引进收敛级数的一些性质, 利用这些性质可以判断一些级数的收敛或发散 (敛散性).

定理11.1.1(级数收敛的必要条件）如果级数  $\sum_{n = 1}^{\infty}u_n$  收敛,则  $\lim_{n\to \infty}u_n = 0,$  即收敛级数的一般项收敛于0.

证 设级数  $\sum_{n=1}^{\infty} u_n$  收敛于和  $S$ , 则其部分和数列  $\{S_n\}$  也收敛于  $S$ . 由于  $u_n = S_n - S_{n-1}$ , 所以

$$
\lim  _ {n \rightarrow \infty} u _ {n} = \lim  _ {n \rightarrow \infty} S _ {n} - \lim  _ {n \rightarrow \infty} S _ {n - 1} = 0.
$$

定理11.1.1说明级数  $\sum_{n = 1}^{\infty}u_n$  的一般项  $u_{n}$  收敛于0是该级数收敛的必要条件.也就是如果  $\lim_{n\to \infty}u_n\neq 0,$  则级数  $\sum_{n = 1}^{\infty}u_{n}$  一定发散.如上面的例11.1.3.

例11.1.5 讨论级数  $\sum_{n = 1}^{\infty}\frac{n}{2n + 1}$  的敛散性

解 因为

$$
\lim  _ {n \to \infty} u _ {n} = \lim  _ {n \to \infty} \frac {n}{2 n + 1} = \frac {1}{2} \neq 0,
$$

所以级数  $\sum_{n = 1}^{\infty}\frac{n}{2n + 1}$  发散

值得注意的是  $\lim_{n\to \infty}u_n = 0$  只是级数  $\sum_{n = 1}^{\infty}u_{n}$  收敛的必要条件，  $\lim_{n\to \infty}u_n = 0$  并不能保证  $\sum_{n = 1}^{\infty}u_{n}$  收敛(即不是  $\sum_{n = 1}^{\infty}u_{n}$  收敛的充分条件).如调和级数(11.1.3)的一般项  $u_{n} = \frac{1}{n}$  趋于0,但不收敛.

定理11.1.2 设级数  $\sum_{n=1}^{\infty} u_n$  与  $\sum_{n=1}^{\infty} v_n$  都收敛, 其和分别为  $S$  与  $T$ , 则级数  $\sum_{n=1}^{\infty} (u_n \pm v_n)$  也收敛, 且其和为  $S \pm T$ . 也就是

$$
\sum_ {n = 1} ^ {\infty} \left(u _ {n} \pm v _ {n}\right) = \sum_ {n = 1} ^ {\infty} u _ {n} \pm \sum_ {n = 1} ^ {\infty} v _ {n}.
$$

证 设收敛级数  $\sum_{n=1}^{\infty} u_n$  与  $\sum_{n=1}^{\infty} v_n$  的部分和分别为  $S_n$  与  $T_n$ , 则  $\lim_{n \to \infty} S_n = S$ ,  $\lim_{n \to \infty} T_n = T$ . 于是  $\sum_{n=1}^{\infty} (u_n \pm v_n)$  的部分和为

$$
W _ {n} = \left(u _ {1} \pm v _ {1}\right) + \left(u _ {2} \pm v _ {2}\right) + \dots + \left(u _ {n} \pm v _ {n}\right) = S _ {n} \pm T _ {n}.
$$

因此

$$
\lim  _ {n \rightarrow \infty} W _ {n} = \lim  _ {n \rightarrow \infty} S _ {n} \pm \lim  _ {n \rightarrow \infty} T _ {n} = S \pm T,
$$

即两个收敛级数可以逐项相加或逐项相减

定理11.1.3 如果级数  $\sum_{n=1}^{\infty} u_n$  收敛, 其和为  $S, k$  是任一常数, 则级数  $\sum_{n=1}^{\infty} k \cdot u_n$  也收敛, 且其和为  $kS$ , 即

$$
\sum_ {n = 1} ^ {\infty} k \cdot u _ {n} = k \sum_ {n = 1} ^ {\infty} u _ {n}.
$$

证明留作习题

推论 级数  $\sum_{n=1}^{\infty} u_n$  与  $\sum_{n=1}^{\infty} k \cdot u_n$  ( $k$  是不为 0 的常数) 有相同的敛散性.

定理11.1.4 增加、去掉或改变级数的有限项不影响该级数的敛散性

证 设原级数为  $\sum_{n=1}^{\infty} u_n$ ，其部分和为  $S_n$ 。改变这个级数有限项后得到的级数为  $\sum_{n=1}^{\infty} v_n$ ，其部分和为  $T_n$ 。设改变的项中下标最大的项为  $u_p$ ，则当  $n > p$  时，有

$u_{n} = v_{n}$  于是当  $n > p$  时，

$$
\begin{array}{l} T _ {n} - S _ {n} = \left(v _ {1} + v _ {2} + \dots + v _ {p} + v _ {p + 1} + \dots + v _ {n}\right) \\ - \left(u _ {1} + u _ {2} + \dots + u _ {p} + u _ {p + 1} + \dots + u _ {n}\right) \\ = T _ {p} - S _ {p} = M, \\ \end{array}
$$

这里  $M = T_{p} - S_{p}$  是与  $\pmb{n}$  无关的常数.由此可得数列  $\{S_n\}$  与  $\{T_n\}$  同时收敛或同时发散，即改变级数的有限项，不改变级数敛散性(当然会影响收敛级数的和).

根据定理11.1.4,如果级数  $\sum_{n = 1}^{\infty}u_n$  收敛，其和为  $S,$  则级数

$$
u _ {n + 1} + u _ {n + 2} + \dots
$$

也收敛, 其和为

$$
R _ {n} = S - S _ {n},
$$

$R_{n}$  称为收敛级数  $\sum_{n = 1}^{\infty}u_n$  的第  $n$  项后的余项, 表示以部分和  $S_{n}$  近似代替  $S$  时产生的误差. 发散级数没有和, 因此也没有余项的概念.

定理11.1.5 如果级数  $\sum_{n=1}^{\infty} u_n$  收敛, 则对该级数的项任意加括号后得到的级数

$$
(u _ {1} + u _ {2} + \dots + u _ {n _ {1}}) + (u _ {n _ {1} + 1} + u _ {n _ {1} + 2} + \dots + u _ {n _ {2}}) + \dots + (u _ {n _ {k - 1} + 1} + \dots + u _ {n _ {k}}) + \dots \tag {11.1.4}
$$

仍然收敛, 且和不变.

证 设原级数  $\sum_{n=1}^{\infty} u_n$  的部分和为  $S_n$ , 级数 (11.1.4) 的前  $k$  项部分和为  $A_k$ , 则有

$$
A _ {1} = u _ {1} + u _ {2} + \dots + u _ {n _ {1}} = S _ {n _ {1}},
$$

$$
A _ {2} = \left(u _ {1} + u _ {2} + \dots + u _ {n _ {1}}\right) + \left(u _ {n _ {1} + 1} + u _ {n _ {1} + 2} + \dots + u _ {n _ {2}}\right) = S _ {n _ {2}},
$$

···

$$
A _ {k} = \left(u _ {1} + u _ {2} + \dots + u _ {n _ {1}}\right) + \left(u _ {n _ {1} + 1} + u _ {n _ {1} + 2} + \dots + u _ {n _ {2}}\right) + \dots + \left(u _ {n _ {k - 1} + 1} + \dots + u _ {n _ {k}}\right) = S _ {n _ {k}}.
$$

所以 (11.1.4) 的部分和数列  $\{A_k\}$  是原级数部分和数列  $\{S_n\}$  的一个子列, 由  $\{S_n\}$  的收敛性知道, 其子列  $\{A_k\}$  也收敛, 且

$$
\lim  _ {k \rightarrow \infty} A _ {k} = \lim  _ {n \rightarrow \infty} S _ {n}.
$$

注 加括号后的级数收敛, 不能得出原级数收敛, 这与数列的一个子列收敛不能得出该数列收敛的理由是一样的. 如级数  $(1 - 1) + (1 - 1) + \dots$  收敛于0, 去掉括号后的级数  $1 - 1 + 1 - 1 + \dots$  发散.

根据数列的性质, 如果数列的某个子列发散, 那么该数列也发散, 可以推得如果加了括号后的级数发散, 那么原级数一定发散.

最后, 再讨论级数与数列的关系、由前面讨论知道可以由级数  $\sum_{n=1}^{\infty} u_n$  得到部分和数列  $\{S_n\}$ , 并且级数的敛散性由部分和数列确定; 反之, 对任一数列  $\{a_n\}$ , 如果令

$$
u _ {1} = a _ {1}, u _ {2} = a _ {2} - a _ {1}, \dots , u _ {n} = a _ {n} - a _ {n - 1}, \dots ,
$$

则级数  $\sum_{n=1}^{\infty} u_n = a_1 + (a_2 - a_1) + \cdots + (a_n - a_{n-1}) + \cdots$  与数列  $\{a_n\}$  有相同的敛散性, 且收敛时有

$$
\sum_ {n = 1} ^ {\infty} u _ {n} = \lim  _ {n \rightarrow \infty} a _ {n}.
$$

数列与级数的这种关系, 对我们理解级数的敛散性很有帮助.

# 11.1.3 柯西 (Cauchy) 收敛准则

在学习数列时, 已经知道可以用数列一般项的特性来判断数列是否会收敛, 这就是柯西收敛判断准则. 根据数列与级数的关系, 同样, 可以对级数建立柯西准则.

定理11.1.6(柯西准则）级数  $\sum_{n = 1}^{\infty}u_n$  收敛的充分必要条件是对于任意给定的 $\varepsilon >0,$  存在  $N\in \mathbb{N},$  使当  $n > N$  时，对一切自然数  $\pmb{p}$  ，都有

$$
\left| u _ {n + 1} + u _ {n + 2} + \dots + u _ {n + p} \right| <   \varepsilon .
$$

证 设级数  $\sum_{n=1}^{\infty} u_n$  的部分和为  $S_n$ , 由于

$$
\left| u _ {n + 1} + u _ {n + 2} + \dots + u _ {n + p} \right| = \left| S _ {n + p} - S _ {n} \right|,
$$

根据数列的柯西准则, 即得定理的结论

例11.1.6 用柯西准则判别级数  $\sum_{n=1}^{\infty} \frac{1}{n^{2}}$  的敛散性

解 对任何自然数  $p$ , 有

$$
\begin{array}{l} \left| u _ {n + 1} + u _ {n + 2} + \dots + u _ {n + p} \right| \\ = \frac {1}{(n + 1) ^ {2}} + \frac {1}{(n + 2) ^ {2}} + \dots + \frac {1}{(n + p) ^ {2}} \\ <   \frac {1}{n (n + 1)} + \frac {1}{(n + 1) (n + 2)} + \dots + \frac {1}{(n + p - 1) (n + p)} \\ = \frac {1}{n} - \frac {1}{n + p} <   \frac {1}{n}, \\ \end{array}
$$

所以对任一给定的  $\varepsilon > 0$ ，只要取自然数  $N \geqslant \left[\frac{1}{\varepsilon}\right] + 1$ ，则当  $n > N$  时，对一切  $p \in \mathbb{N}$ ，都有

$$
\left| \frac {1}{(n + 1) ^ {2}} + \frac {1}{(n + 2) ^ {2}} + \dots + \frac {1}{(n + p) ^ {2}} \right| <   \frac {1}{n} <   \varepsilon .
$$

根据柯西准则,  $\sum_{n=1}^{\infty} \frac{1}{n^{2}}$  收敛.

# 习题 11.1

1. 写出下列级数的第 5 个部分和  $S_{5}$

(1)  $\sum_{n = 1}^{\infty}\frac{1 + n}{1 + n^2};$

(2)  $\sum_{n = 1}^{\infty}\frac{(-1)^{n - 1}}{5^n};$

(3)  $\sum_{n = 1}^{\infty}\frac{1\cdot 3\cdots(2n - 1)}{2\cdot 4\cdots(2n)};$

(4)  $\sum_{n = 1}^{\infty}\frac{n!}{n^n}.$

2. 写出下列级数的一般项  $u_{n}$

(1)  $2 - 1 + \frac{4}{5} -\frac{5}{7} +\frac{6}{9} +\dots ;$

(2)  $\frac{\sqrt{x}}{2} + \frac{x}{2 \cdot 4} + \frac{x\sqrt{x}}{2 \cdot 4 \cdot 6} + \frac{x^2}{2 \cdot 4 \cdot 6 \cdot 8} + \dots;$

(3)  $\frac{a^2}{3} -\frac{a^3}{5} +\frac{a^4}{7} -\frac{a^5}{9} +\dots ;$

(4)  $\frac{1}{2} + \frac{1 \cdot 2}{3 \cdot 4} + \frac{1 \cdot 2 \cdot 3}{4 \cdot 5 \cdot 6} + \frac{1 \cdot 2 \cdot 3 \cdot 4}{5 \cdot 6 \cdot 7 \cdot 8} + \cdots$ .

3. 根据级数收敛与发散的定义判别下列级数的敛散性：

(1)  $\sum_{n = 1}^{\infty}\ln {\frac{n}{n + 1}};$

(2)  $\sum_{n = 1}^{\infty}\frac{1}{(2n - 1)(2n + 1)};$

(3)  $\sum_{n = 1}^{\infty}\left(\sqrt{n + 1} -\sqrt{n}\right);$

(4)  $\sum_{n=1}^{\infty} \sin \frac{n\pi}{6}$ .

4. 一个收敛级数与一个发散级数逐项相加得到的级数收敛还是发散？两个发散数列逐项相加得到的级数是否一定发散？

5. 证明级数  $\sum_{n=1}^{\infty} u_n$  与  $\sum_{n=1}^{\infty} k \cdot u_n (k \neq 0$  是常数) 有相同的敛散性

6. 讨论下列级数的敛散性：

(1)  $\frac{1}{1001} + \frac{2}{2001} + \frac{3}{3001} + \dots + \frac{n}{1000n + 1} + \dots$ ;

(2)  $\frac{\pi}{\sqrt{10}} + \frac{\pi^2}{10} + \frac{\pi^3}{10\sqrt{10}} + \dots + \frac{\pi^n}{10^{\frac{n}{2}}} + \dots$ ;

(3)  $\frac{8}{9} - \frac{8^2}{9^2} + \frac{8^3}{9^3} + \dots + (-1)^{n-1} \frac{8^n}{9^n} + \dots$ ;

(4)  $\sum_{n=1}^{\infty}\left[\left(\frac{\mathrm{e}}{3}\right)^n + \left(\frac{2}{\mathrm{e}}\right)^n\right]$ ;

(6)  $\sum_{n=1}^{\infty}\left(\frac{1}{2^n} + \frac{1}{2n}\right)$ ;

(8)  $\sum_{n = 1}^{\infty}\frac{n(n + 1) + 2^n}{n(n + 1)\cdot 2^n};$

(5)  $\sum_{n=1}^{\infty} n \sin \frac{\pi}{n}$ ;

(7)  $\sum_{n=1}^{\infty} \frac{1}{\sqrt[n]{3}}$ ;

(9)  $\sum_{n=1}^{\infty} \frac{1}{\left(1 + \frac{1}{n}\right)^n}$ .

7. 用柯西准则判别下列级数的敛散性：

(1)  $\sum_{n = 1}^{\infty}\frac{(-1)^{n + 1}}{n};$

(2)  $\sum_{n=1}^{\infty} \frac{\sin nx}{2^n}$ .

# 11.2 正项级数

# 11.2.1 正项级数的收敛准则

如果级数  $\sum_{n=1}^{\infty} u_n$  的每一项都是非负实数 (即  $u_n \geqslant 0, n = 1,2,\dots$ ), 则称该级数为正项级数. 对于每一项都是非正的级数, 可以用 (-1) 乘以每一项而得到正项级数, 这类级数的敛散性可以化为正项级数来讨论. 由于正项级数比较简单, 也容易讨论, 首先建立一个有关正项级数收敛性的判别准则, 然后再建立一些判别级数敛散性的方法.

定理11.2.1 正项级数  $\sum_{n=1}^{\infty} u_n$  收敛的充分必要条件是其部分和数列  $\{S_n\}$  有界.

证 由于  $\sum_{n=1}^{\infty} u_n$  是正项级数, 它的部分和数列  $\{S_n\}$  满足

$$
S _ {n + 1} = S _ {n} + u _ {n + 1} \geqslant S _ {n},
$$

所以  $\{S_n\}$  是单调增加数列

必要性  $\sum_{n=1}^{\infty} u_n$  收敛, 则  $\{S_n\}$  也收敛, 从而  $\{S_n\}$  有界.

充分性 由于  $\{S_n\}$  是单调增加数列, 如果  $\{S_n\}$  有界, 则根据数列单调有界准则, 知  $\{S_n\}$  收敛, 也就是  $\sum_{n=1}^{\infty} u_n$  收敛.

例11.2.1 证明  $p$  级数

$$
\sum_ {n = 1} ^ {\infty} \frac {1}{n ^ {p}} = 1 + \frac {1}{2 ^ {p}} + \frac {1}{3 ^ {p}} + \dots + \frac {1}{n ^ {p}} + \dots
$$

当  $p \leqslant 1$  时发散,  $p > 1$  时收敛

证 当  $p \leqslant 1$  时,

$$
S _ {n} = 1 + \frac {1}{2 ^ {p}} + \frac {1}{3 ^ {p}} + \dots + \frac {1}{n ^ {p}} \geqslant 1 + \frac {1}{2} + \frac {1}{3} + \dots + \frac {1}{n}.
$$

上式右边是调和级数  $\sum_{n=1}^{\infty} \frac{1}{n}$  的部分和, 它发散到正无穷大, 因此  $p$  级数也发散到正无穷大.

当  $p > 1$  时, 有  $x^p \leqslant n^p$ , 或  $\frac{1}{x^p} \geqslant \frac{1}{n^p}$  ( $n - 1 \leqslant x \leqslant n$ ), 于是

$$
\int_ {n - 1} ^ {n} \frac {\mathrm {d} x}{n ^ {p}} <   \int_ {n - 1} ^ {n} \frac {\mathrm {d} x}{x ^ {p}}, \quad n = 1, 2, 3, \dots ,
$$

从而

$$
\begin{array}{l} S _ {n} = 1 + \frac {1}{2 ^ {p}} + \frac {1}{3 ^ {p}} + \dots + \frac {1}{n ^ {p}} \leqslant 1 + \int_ {1} ^ {2} \frac {\mathrm {d} x}{x ^ {p}} + \int_ {2} ^ {3} \frac {\mathrm {d} x}{x ^ {p}} + \dots + \int_ {n - 1} ^ {n} \frac {\mathrm {d} x}{x ^ {p}} \\ = 1 + \int_ {1} ^ {n} \frac {\mathrm {d} x}{x ^ {p}} = 1 + \frac {1}{p - 1} \left(1 - \frac {1}{n ^ {p - 1}}\right) <   1 + \frac {1}{p - 1}, \\ \end{array}
$$

即  $\{S_n\}$  有上界. 因此当  $p > 1$  时,  $p$  级数收敛

由例11.2.1可知，级数

$$
\sum_ {n = 1} ^ {\infty} \frac {1}{\sqrt {n}} = 1 + \frac {1}{\sqrt {2}} + \frac {1}{\sqrt {3}} + \dots + \frac {1}{\sqrt {n}} + \dots
$$

发散, 而级数

$$
\sum_ {n = 1} ^ {\infty} \frac {1}{n ^ {2}} = 1 + \frac {1}{2 ^ {2}} + \frac {1}{3 ^ {2}} + \dots + \frac {1}{n ^ {2}} + \dots
$$

收敛.

# 11.2.2 比较判别法

当了解了正项级数的收敛准则及有了若干敛散性已知的级数, 就可以建立以下比较判别法.

定理11.2.2 设级数  $\sum_{n=1}^{\infty} u_n$  和  $\sum_{n=1}^{\infty} v_n$  都是正项级数, 且  $u_n \leqslant v_n (n = 1, 2, \dots)$ .

(1) 如果级数  $\sum_{n=1}^{\infty} v_n$  收敛, 则级数  $\sum_{n=1}^{\infty} u_n$  也收敛;

(2) 如果级数  $\sum_{n=1}^{\infty} u_n$  发散, 则级数  $\sum_{n=1}^{\infty} v_n$  也发散.

证 (1) 记  $\{S_n\}$  为  $\sum_{n=1}^{\infty} u_n$  的部分和.  $\{T_n\}$  为  $\sum_{n=1}^{\infty} v_n$  的部分和. 由于  $\sum_{n=1}^{\infty} v_n$  收敛, 所以  $\{T_n\}$  有上界  $M$ . 而  $0 \leqslant u_n \leqslant v_n (n = 1,2,\dots)$ , 于是

$$
0 \leqslant S _ {n} \leqslant T _ {n} \leqslant M,
$$

由定理11.2.1知  $\sum_{n = 1}^{\infty}u_n$  也收敛

(2) 如果  $\sum_{n=1}^{\infty} v_n$  收敛, 则由 (1) 知  $\sum_{n=1}^{\infty} u_n$  也收敛, 与  $\sum_{n=1}^{\infty} u_n$  发散的假设矛盾, 故  $\sum_{n=1}^{\infty} v_n$  发散.

根据11.1节定理11.1.3和定理11.1.4,可将定理11.2.2的条件“  $u_{n}\leqslant v_{n}(n = 1,2,\dots)$  ”改为“存在  $N\in \mathbb{N}^{+}$  及常数  $k > 0$  ，使得当  $n > N$  时，有  $u_{n}\leqslant kv_{n}$  ”，定理11.2.2的结论仍然成立.

例11.2.2 判别下列级数的敛散性：

(1)  $\sum_{n = 1}^{\infty}\frac{1}{\sqrt{n(n + 1)}};$

(2)  $\sum_{n = 1}^{\infty}\frac{1}{\sqrt{n(n^{2} + 1)}}.$

解 (1) 由于  $\frac{1}{\sqrt{n(n + 1)}} > \frac{1}{n + 1}$ , 而级数  $\sum_{n = 1}^{\infty} \frac{1}{(n + 1)}$  发散 (为什么), 所以  $\sum_{n = 1}^{\infty} \frac{1}{\sqrt{n(n + 1)}}$  发散.

(2) 因为  $\frac{1}{\sqrt{n(n^2 + 1)}} < \frac{1}{n^{\frac{3}{2}}}$ , 而  $\sum_{n=1}^{\infty} \frac{1}{n^{\frac{3}{2}}}$  是  $p = \frac{3}{2} > 1$  的  $p$  级数, 是收敛级数, 所以  $\sum_{n=1}^{\infty} \frac{1}{\sqrt{n(n^2 + 1)}}$  收敛.

注 使用比较判别法的关键是要找到敛散性已知可以比较的级数, 如  $p$  级数、几何级数.

推论（比较判别法的极限形式）设  $\sum_{n=1}^{\infty} u_n, \sum_{n=1}^{\infty} v_n$  都是正项级数，且  $v_n \neq 0$ 。如果  $\lim_{n \to \infty} \frac{u_n}{v_n} = l$ ，则

(i) 当  $0 < l < +\infty$  时,  $\sum_{n=1}^{\infty} u_n, \sum_{n=1}^{\infty} v_n$  有相同的敛散性;

(ii) 当  $l = 0$  且  $\sum_{n=1}^{\infty} v_n$  收敛时,  $\sum_{n=1}^{\infty} u_n$  也收敛;

(iii) 当  $l = +\infty$  且  $\sum_{n=1}^{\infty} v_n$  发散时,  $\sum_{n=1}^{\infty} u_n$  也发散.

证 (i) 因为  $\lim_{n\to \infty}\frac{u_n}{v_n} = l > 0,$  对  $\varepsilon = \frac{l}{2} > 0,$  存在  $N \in \mathbb{N}^{+},$  使当  $n > N$  时, 有

$$
\left| \frac {u _ {n}}{v _ {n}} - l \right| <   \frac {l}{2},
$$

即  $\frac{l}{2} v_{n} < u_{n} < \frac{3}{2} l v_{n}$ . 所以  $\sum_{n=1}^{\infty} u_{n}$  与  $\sum_{n=1}^{\infty} v_{n}$  同时收敛或者同时发散.

(ii) 由于  $\lim_{n\to \infty}\frac{u_n}{v_n} = 0,$  对  $\varepsilon = 1$  ，存在  $N\in \mathbb{N}^{+}$  ，当  $n > N$  时，有

$$
\left| \frac {u _ {n}}{v _ {n}} \right| = \frac {u _ {n}}{v _ {n}} <   1,
$$

即  $u_{n} < v_{n}$ 。所以当  $\sum_{n=1}^{\infty} v_{n}$  收敛时， $\sum_{n=1}^{\infty} u_{n}$  也收敛。

(iii) 由于  $\lim_{n\to \infty}\frac{u_n}{v_n} = +\infty$  ，对  $M = 1$  ，存在  $N^{\prime}\in \mathbb{N}^{+}$  ，当  $n > N$  时，有

$$
\frac {u _ {n}}{v _ {n}} > 1,
$$

即  $u_{n} > v_{n}$  .所以当  $\sum_{n = 1}^{\infty}v_n$  发散时，  $\sum_{n = 1}^{\infty}u_{n}$  也发散

例11.2.3 判别下列级数的敛散性：

(1)  $\sum_{n = 1}^{\infty}\ln \left(1 + \frac{1}{n^2}\right)$ ;

(2)  $\sum_{n = 1}^{\infty}\sin {\frac{1}{n}};$

(3)  $\sum_{n = 1}^{\infty}\left(1 - \cos \frac{1}{n}\right).$

解 (1) 因为

$$
\lim  _ {n \rightarrow \infty} \frac {\ln \left(1 + \frac {1}{n ^ {2}}\right)}{\frac {1}{n ^ {2}}} = \lim  _ {n \rightarrow \infty} \ln \left(1 +. \frac {1}{n ^ {2}}\right) ^ {n ^ {2}} = \ln \left(\lim  _ {n \rightarrow \infty} \left(1 + \frac {1}{n ^ {2}}\right) ^ {n ^ {2}}\right) = \ln e = 1,
$$

而级数  $\sum_{n=1}^{\infty} \frac{1}{n^{2}}$  收敛, 所以级数  $\sum_{n=1}^{\infty} \ln \left(1 + \frac{1}{n^{2}}\right)$  收敛.

(2) 因为  $\lim_{n\to \infty}\frac{\sin\frac{1}{n}}{\frac{1}{n}} = 1$ ，而级数  $\sum_{n=1}^{\infty}\frac{1}{n}$  发散，所以级数  $\sum_{n=1}^{\infty}\sin\frac{1}{n}$  发散.

(3) 因为

$$
\lim  _ {n \to \infty} \frac {1 - \cos \frac {1}{n}}{\frac {1}{n ^ {2}}} = \lim  _ {n \to \infty} \frac {2 \sin^ {2} \frac {1}{2 n}}{\frac {1}{n ^ {2}}} = \lim  _ {n \to \infty} \frac {1}{2} \left(\frac {\sin \frac {1}{2 n}}{\frac {1}{2 n}}\right) ^ {2} = \frac {1}{2},
$$

所以  $\sum_{n=1}^{\infty}\left(1 - \cos \frac{1}{n}\right)$  收敛.

# 11.2.3 比式判别法和根式判别法

使用比较判别法的困难是要找到一个可供比较的已知敛散性的级数, 从使用的角度讲, 能根据级数一般项本身的性质直接判定级数是否收敛比较方便.

定理11.2.3（比式判别法）设  $\sum_{n=1}^{\infty} u_n$  为正项级数, 如果  $\lim_{n \to \infty} \frac{u_{n+1}}{u_n} = \rho$ , 则当  $\rho < 1$  时, 级数收敛; 当  $\rho > 1$  (或  $\rho = +\infty$ ) 时, 级数发散.

证 当  $\rho < 1$  时, 取  $\varepsilon = \frac{1 - \rho}{2} > 0$ . 由于  $\lim_{n \to \infty} \frac{u_{n+1}}{u_n} = \rho$ , 存在  $N \in \mathbb{N}^{+}$ , 当  $n > N$  时, 有

$$
\frac {u _ {n + 1}}{u _ {n}} <   \rho + \varepsilon = \frac {1 + \rho}{2} = q <   1.
$$

由此可以得到

$$
\begin{array}{l} u _ {N + 2} <   q u _ {N + 1}, \\ u _ {N + 3} <   q u _ {N + 2} <   q ^ {2} u _ {N + 1}, \\ \dots \dots \dots \dots \dots \dots \dots \\ u _ {N + k} <   q ^ {k} u _ {N + 1}. \\ \end{array}
$$

而级数

$$
u _ {N + 1} + q u _ {N + 1} + q ^ {2} u _ {N + 1} + \dots + q ^ {k} u _ {N + 1} + \dots = \sum_ {k = 1} ^ {\infty} u _ {N + 1} q ^ {k}
$$

是公比  $|q| < 1$  的正项几何级数, 是收敛的, 所以根据比较判别法知  $\sum_{n=1}^{\infty} u_n$  收敛.

当  $\lim_{n\to \infty}\frac{u_{n + 1}}{u_n} = \rho >1$  或  $\lim_{n\to \infty}\frac{u_{n + 1}}{u_n} = +\infty$  时，根据极限的保号性，存在 $N\in \mathbb{N}^{+}$  ，当  $n > N$  时,有

$$
\frac {u _ {n + 1}}{u _ {n}} > 1 \quad \text {即} \quad u _ {n + 1} > u _ {n} > 1.
$$

因此当  $n \to +\infty$  时,  $u_{n}$  不可能趋于0,于是  $\sum_{n = 1}^{\infty}u_n$  发散.

比式判别法也称为达朗贝尔(d'Alembert)判别法

特别注意, 当  $\rho = 1$  时, 比式判别法无法确定级数  $\sum_{n=1}^{\infty} u_n$  的敛散性. 但是如果存在  $N$ , 当  $n > N$  时, 有  $\frac{u_{n+1}}{u_n} \geqslant 1$ , 则级数  $\sum_{n=1}^{\infty} u_n$  发散 (请读者自己证明).

由于比式判别法的实质是与几何级数进行比较，而几何级数的一般项收敛速度比较快，所以当被考察的级数收敛速度较慢时，比式判别法就失效了，如  $p$  级数  $\sum_{n=1}^{\infty} \frac{1}{n^p}$  对任何  $p > 0$  都有

$$
\lim _ {n \to \infty} \frac {u _ {n + 1}}{u _ {n}} = \lim _ {n \to \infty} \left(\frac {n}{n + 1}\right) ^ {p} = 1.
$$

例11.2.4 判别下列级数的敛散性：

(1)  $\sum_{n=1}^{\infty} \frac{1}{n!} = 1 + \frac{1}{2!} + \frac{1}{3!} + \dots + \frac{1}{n!} + \dots$ ;

(2)  $\sum_{n=1}^{\infty} \frac{n!}{10^n} = \frac{1}{10} + \frac{2!}{10^2} + \dots + \frac{n!}{10^n} + \dots$ ;

(3)  $\sum_{n = 1}^{\infty}\frac{(n!)^2}{(2n)!}.$

解 (1) 由于

$$
\lim  _ {n \to \infty} \frac {u _ {n + 1}}{u _ {n}} = \lim  _ {n \to \infty} \frac {\frac {1}{(n + 1) !}}{\frac {1}{n !}} = \lim  _ {n \to \infty} \frac {1}{n + 1} = 0,
$$

所以级数  $\sum_{n = 1}^{\infty}\frac{1}{n!}$  收敛

(2) 因为

$$
\lim  _ {n \to \infty} \frac {u _ {n + 1}}{u _ {n}} = \lim  _ {n \to \infty} \frac {\frac {(n + 1) !}{1 0 ^ {n + 1}}}{\frac {n !}{1 0 ^ {n}}} = \lim  _ {n \to \infty} \frac {n + 1}{1 0} = + \infty ,
$$

所以级数  $\sum_{n = 1}^{\infty}\frac{n!}{10^n}$  发散

(3) 因为

$$
\lim  _ {n \to \infty} \frac {u _ {n + 1}}{u _ {n}} = \lim  _ {n \to \infty} \frac {\frac {[ (n + 1) ! ] ^ {2}}{[ 2 (n + 1) ] !}}{\frac {(n !) ^ {2}}{(2 n) !}} = \lim  _ {n \to \infty} \frac {(n + 1) ^ {2}}{(2 n + 1) (2 n + 2)} = \frac {1}{4} <   1,
$$

所以级数  $\sum_{n = 1}^{\infty}\frac{(n!)^2}{(2n)!}$  收敛.

定理11.2.4（根式判别法）设  $\sum_{n=1}^{\infty} u_n$  是正项级数, 如果

$$
\lim  _ {n \rightarrow \infty} \sqrt [ n ]{u _ {n}} = \rho ,
$$

则当  $\rho < 1$  时, 级数收敛; 当  $\rho > 1$  (或  $\rho = +\infty$ ) 时, 级数发散.

证 当  $\lim_{n\to \infty}\sqrt[n]{u_n} = \rho < 1$  时, 对  $\varepsilon = \frac{1 - \rho}{2} >0,$  存在  $N\in \mathbb{N}^{+}$  ，当  $n > N$  时，有

$$
\sqrt [ n ]{u _ {n}} <   \rho + \varepsilon = \frac {1 + \rho}{2} = q <   1,
$$

或  $u_{n} < q^{n}(n = N + 1,N + 2,\dots)$  ，而级数  $\sum_{n = N + 1}^{\infty}q^{n}$  是公比  $|q| < 1$  的收敛几何级数，所以  $\sum_{n = 1}^{\infty}u_n$  也收敛.

当  $\lim_{n\to \infty}\sqrt[n]{u_n} = \rho >1$  或  $\lim_{n\to \infty}\sqrt[n]{u_n} = +\infty$  时,根据极限的保号性,存在  $N^{\cdot}\in \mathbb{N}^{+}$  当  $n > N$  时，有

$$
\sqrt [ n ]{u _ {n}} > 1 \quad \text {即} \quad u _ {n} > 1.
$$

因此当  $n \to +\infty$  时,  $u_{n}$  不可能趋于0,于是  $\sum_{n = 1}^{\infty}u_n$  发散.

根式判别法也称为柯西判别法

与比式判别法一样, 当  $\rho = 1$  时, 根式判别法无法判别级数的敛散性.

例11.2.5 判别下列级数的敛散性：

(1)  $\sum_{n = 1}^{\infty}\frac{1}{(\ln n)^n};$

(2)  $\sum_{n = 1}^{\infty}\left(\frac{n}{2n + 1}\right)^{n}.$

解 (1) 因为

$$
\lim  _ {n \rightarrow \infty} \sqrt [ n ]{u _ {n}} = \lim  _ {n \rightarrow \infty} \sqrt [ n ]{\frac {1}{(\ln n) ^ {n}}} = \lim  _ {n \rightarrow \infty} \frac {1}{\ln n} = 0,
$$

所以级数  $\sum_{n = 1}^{\infty}\frac{1}{(\ln n)^n}$  收敛.

(2) 因为

$$
\lim  _ {n \to \infty} \sqrt [ n ]{u _ {n}} = \lim  _ {n \to \infty} \sqrt [ n ]{\left(\frac {n}{2 n + 1}\right) ^ {n}} = \lim  _ {n \to \infty} \frac {n}{2 n + 1} = \frac {1}{2} <   1,
$$

所以级数  $\sum_{n=1}^{\infty}\left(\frac{n}{2n+1}\right)^{n}$  收敛.

比较例11.2.4与例11.2.5中的例子，不难找到使用比式和根式判别法的级数类型.另外，在通常情况下，级数发散其一般项也可以趋于0．但如果用比式或根式判别法判定级数发散时，该级数的一般项一定不趋于0，而这个性质在判别非正项级数时将起重要作用.

# 习题 11.2

1. 用比较判别法判别下列级数的敛散性：

(1)  $\sum_{n = 1}^{\infty}\frac{1}{n^2 + a^2};$

(2)  $\sum_{n = 1}^{\infty}\sin {\frac{\pi}{n^2}};$

(3)  $\sum_{n = 1}^{\infty}\frac{1}{\sqrt[3]{n^2 + a^2}};$

(4)  $\sum_{n = 1}^{\infty}2^{n}\sin \frac{\pi}{3^{n}};$

(5)  $\sum_{n = 1}^{\infty}\frac{n}{\sqrt{n^2 + 2n}};$

(6)  $\sum_{n=1}^{\infty} \frac{1}{1 + a^n} \quad (a > 0)$ .

2. 用比式或者根式判别法判别下列级数的敛散性：

(1)  $\sum_{n = 1}^{\infty}\frac{2^n}{n!};$

(2)  $\sum_{n = 1}^{\infty}\left(\frac{n}{2n + 1}\right)^{2n};$

(3)  $\sum_{n=1}^{\infty} \frac{3^n \cdot n!}{n^n}$ ;

(4)  $\sum_{n = 1}^{\infty}\frac{(10 + n)!}{(2n + 1)!};$

(5)  $\sum_{n = 1}^{\infty}\frac{n^2}{3^n};$

(6)  $\sum_{n=1}^{\infty} n \tan \frac{\pi}{2^{n+1}}$ ;

(7)  $\sum_{n=1}^{\infty} n^{2} \sin^{n} \frac{2}{n}$ ;

(8)  $\sum_{n=1}^{\infty}\left(\frac{b}{a_n}\right)^n$ , 其中  $a_n \to a (n \to \infty), a_n, a, b$  均为正数.

3. 判别下列级数的敛散性：

(1)  $\sum_{n = 1}^{\infty}\frac{1}{\sqrt{n(n^{2} + 1)}};$

(2)  $\sum_{n=1}^{\infty} \frac{1 \cdot 3 \cdot 5 \cdots (2n-1)}{2 \cdot 5 \cdot 8 \cdots (3n-1)}$ ;

(3)  $\sum_{n=1}^{\infty} \frac{n^{10}}{\left(2 + \frac{1}{n}\right)^{n}}$ ;

(4)  $\sum_{n=1}^{\infty} \frac{1}{1 + \alpha n^{2}}$  ( $\alpha > 0$ );

(5)  $\sum_{n = 1}^{\infty}\frac{n + 1}{n(n + 2)};$

(6)  $\sum_{n = 1}^{\infty}\sqrt{\frac{n + 1}{n}};$

(7)  $\sum_{n=1}^{\infty} \frac{1}{na + b}$ .  $(a > 0, b > 0)$ .

4. 设  $a_{n} \geqslant 0$  且  $\{na_{n}\}$  有界, 证明级数  $\sum_{n=1}^{\infty} a_{n}^{2}$  收敛.

5. 利用级数收敛的必要条件证明：

(1)  $\lim_{n\to \infty}\frac{n^n}{(n!)^2} = 0;$  (2)  $\lim_{n\to \infty}\frac{(2n)!}{a^{n!}} = 0\quad (a > 1).$

6. 设级数  $\sum_{n=1}^{\infty} \frac{1}{n^{1+\frac{1}{n}}}$ , 由于  $1 + \frac{1}{n} > 1$ , 是否能用  $p$  级数的敛散性判断该级数是收敛的?

7. 设  $\sum_{n=1}^{\infty} u_n$  是正项级数, 如果  $\frac{u_{n+1}}{u_n} < 1$ , 则级数  $\sum_{n=1}^{\infty} u_n$  收敛, 这个论断是否正确? 请说明理由.

8. 设有正项级数  $\sum_{n=1}^{\infty} u_n$ ，以下论断是否正确？

(1) 如果  $\sum_{n=1}^{\infty} u_n$  收敛, 则  $\sum_{n=1}^{\infty} u_n^2$  也收敛;

(2) 如果  $\sum_{n=1}^{\infty} u_n$  发散, 则  $\sum_{n=1}^{\infty} u_n^2$  也发散.

正确请证明, 不正确请举反例说明

9. 试证明, 对于正项级数  $\sum_{n=1}^{\infty} u_n$ , 如果存在  $N \in \mathbb{N}^{+}$ , 当  $n > N$  时, 有  $\frac{u_{n+1}}{u_n} > 1$ , 则  $\sum_{n=1}^{\infty} u_n$  发散.

# 11.3 一般项级数

前面讨论了正项级数敛散性的判别, 本节要对一般的级数进行讨论. 对于仅有有限多个负数项或有限多个正数项的级数都可以归到正项级数来讨论. 因此, 这里所讨论的一般项级数是指含有无穷多个正数项和无穷多个负数项的级数.

# 11.3.1 交错级数

在一般项级数中有一类是比较特殊的，就是正负项交替出现的级数：

$$
\sum_ {n = 1} ^ {\infty} (- 1) ^ {n - 1} u _ {n} = u _ {1} - u _ {2} + u _ {3} - \dots + (- 1) ^ {n - 1} u _ {n} + \dots \tag {11.3.1}
$$

或

$$
\sum_ {n = 1} ^ {\infty} (- 1) ^ {n} u _ {n} = - u _ {1} + u _ {2} - u _ {3} + \dots + (- 1) ^ {n} u _ {n} + \dots , \tag {11.3.1'}
$$

其中  $u_{n} > 0, n = 1,2,\dots$

这类级数称为交错级数. (11.3.1') 可以看成 (11.3.1) 的各项乘以 -1 所得, 因此只需讨论 (11.3.1) 的敛散性.

定理11.3.1(莱布尼茨(Leibniz)判别法）如果交错级数(11.3.1)满足下面条件：

(i)  $u_{n}\geqslant u_{n + 1}\quad (n = 1,2,\dots)$

(ii)  $\lim_{n\to \infty}u_n = 0,$

则交错级数 (11.3.1) 收敛, 且其和  $S$  满足  $0 \leqslant S \leqslant u_{1}$ , 其余项  $R_{n}$  满足  $|R_{n}| \leqslant u_{n+1}$ .

证 交错级数 (11.3.1) 的前  $2n$  项部分和为

$$
\begin{array}{l} S _ {2 n} = u _ {1} - u _ {2} + u _ {3} - u _ {4} + \dots + u _ {2 n - 1} - u _ {2 n} \\ = \left(u _ {1} - u _ {2}\right) + \left(u _ {3} - u _ {4}\right) + \dots + \left(u _ {2 n - 1} - u _ {2 n}\right). \\ \end{array}
$$

根据条件 (i) 知括号内每一项都是非负的, 所以  $S_{2n} \geqslant 0$ , 且  $\{S_{2n}\}$  是单调增加数列. 另一方面

$$
S _ {2 n} = u _ {1} - \left(u _ {2} - u _ {3}\right) - \left(u _ {4} - u _ {5}\right) + \dots - \left(u _ {2 n - 2} - u _ {2 n - 1}\right) - u _ {2 n}.
$$

同样由于条件 (i) 可知  $S_{2n} \leqslant u_1$ , 即  $\{S_{2n}\}$  有界, 由数列的单调有界准则, 得  $\{S_{2n}\}$  有极限  $S$ , 即

$$
\lim  _ {n \to \infty} S _ {2 n} = S \quad {\text {且}} \quad 0 \leqslant S \leqslant u _ {1}.
$$

由于

$$
S _ {2 n + 1} = S _ {2 n} + u _ {2 n + 1},
$$

根据条件 (ii), 得

$$
\lim  _ {n \rightarrow \infty} S _ {2 n + 1} = \lim  _ {n \rightarrow \infty} S _ {2 n} + \lim  _ {n \rightarrow \infty} u _ {2 n + 1} = S.
$$

综合上述两个结论, 有  $\lim_{n\to \infty}S_n = S$  . 所以级数 (11.3.1) 收敛, 其和  $S$  满足  $S\leqslant u_1$  不难得到, 这个级数的余项  $R_{n}$  可以写成

$$
R _ {n} = \pm \left(u _ {n + 1} - u _ {n + 2} + \dots\right), \quad \left| R _ {n} \right| = u _ {n + 1} - u _ {n + 2} + \dots ,
$$

$|R_{n}|$  是交错级数, 并且满足莱布尼茨判别法的条件, 因此

$$
\left| R _ {n} \right| \leqslant u _ {n + 1}.
$$

例11.3.1 判别级数  $\sum_{n = 1}^{\infty}(-1)^{n - 1}\frac{1}{n^p}$ $(p > 0)$  的敛散性

解 这是一个交错级数, 满足

(1)  $u_{n} = \frac{1}{n^{p}} >\frac{1}{(n + 1)^{p}} = u_{n + 1};$

(2)  $\lim_{n\to \infty}u_n = \lim_{n\to \infty}\frac{1}{n^p} = 0.$

所以这个级数收敛, 且它的和  $S \leqslant 1$ .

# 11.3.2 绝对收敛和条件收敛

现在来讨论一般项级数

$$
\sum_ {n = 1} ^ {\infty} u _ {n} = u _ {1} + u _ {2} + \dots + u _ {n} + \dots \tag {11.3.2}
$$

的敛散性及其判别法

称由级数 (11.3.2) 各项的绝对值构成的正项级数

$$
\sum_ {n = 1} ^ {\infty} \left| u _ {n} \right| = \left| u _ {1} \right| + \left| u _ {2} \right| + \dots + \left| u _ {n} \right| + \dots \tag {11.3.3}
$$

为对应于级数 (11.3.2) 的绝对值级数. (11.3.2) 和 (11.3.3) 的敛散性有下列关系

定理11.3.2 如果级数  $\sum_{n=1}^{\infty}|u_n|$  收敛, 则级数  $\sum_{n=1}^{\infty}u_n$  收敛

证 因为

$$
u _ {n} = \left| u _ {n} \right| - \left(\left| u _ {n} \right| - u _ {n}\right), \quad 0 \leqslant \left| u _ {n} \right| - u _ {n} \leqslant 2 \left| u _ {n} \right|,
$$

而级数  $\sum_{n=1}^{\infty}\left|u_n\right|$  收敛, 则由比较判别法知级数  $\sum_{n=1}^{\infty}\left(\left|u_n\right|-u_n\right)$  收敛, 从而级数  $\sum_{n=1}^{\infty}u_n$  收敛.

但是级数  $\sum_{n=1}^{\infty} u_n$  收敛不能得出级数  $\sum_{n=1}^{\infty} |u_n|$  收敛, 如交错级数  $\sum_{n=1}^{\infty} (-1)^{n-1} \frac{1}{n}$  收敛, 而  $\sum_{n=1}^{\infty} (-1)^{n-1} \frac{1}{n}$  发散.

定义11.3.1 如果级数  $\sum_{n=1}^{\infty}|u_n|$  收敛, 则称级数  $\sum_{n=1}^{\infty}u_n$  绝对收敛; 如果级数  $\sum_{n=1}^{\infty}u_n$  收敛, 而  $\sum_{n=1}^{\infty}|u_n|$  发散, 则称级数  $\sum_{n=1}^{\infty}u_n$  条件收敛.

定理11.3.2告诉我们：绝对收敛级数一定是收敛级数

由于  $\sum_{n=1}^{\infty}\left|u_n\right|$  是正项级数, 前面有关正项级数的判别法都可以用来判别一般项级数的绝对收敛.

例11.3.2 讨论下列级数的敛散性，收敛时指出是绝对收敛还是条件收敛：

(1)  $\sum_{n = 1}^{\infty}\frac{\sin nx}{n^2};$

(2)  $\sum_{n=1}^{\infty}(-1)^{n-1}\frac{1}{\sqrt{n}};$

(3)  $\sum_{n=1}^{\infty}(-1)^{n}\frac{1}{2^{n}}\left(1 + \frac{1}{n}\right)^{n^{2}};$

(4)  $\sum_{n = 1}^{\infty}n!\left(\frac{x}{n}\right)^{n}.$

解 (1) 由于  $\left|\frac{\sin nx}{n^2}\right| \leqslant \frac{1}{n^2}$ , 而级数  $\sum_{n=1}^{\infty} \frac{1}{n^2}$  收敛, 所以级数  $\sum_{n=1}^{\infty} \frac{\sin nx}{n^2}$  绝对收敛.

(2) 由于  $\left|(-1)^{n-1} \frac{1}{\sqrt{n}}\right| = \frac{1}{\sqrt{n}}$ ，而级数  $\sum_{n=1}^{\infty} \frac{1}{\sqrt{n}}$  发散，但由例11.3.1知  $\sum_{n=1}^{\infty} \frac{(-1)^{n-1}}{\sqrt{n}}$  收敛  $\left(p = \frac{1}{2}\right)$ ，所以级数  $\sum_{n=1}^{\infty} (-1)^{n-1} \frac{1}{\sqrt{n}}$  条件收敛。

(3) 由于  $|u_n| = \frac{1}{2^n}\left(1 + \frac{1}{n}\right)^{n^2}$ , 而  $\lim_{n\to \infty}\sqrt[n]{|u_n|} = \lim_{n\to \infty}\frac{1}{2}\left(1 + \frac{1}{n}\right)^n = \frac{\mathrm{e}}{2} > 1$ , 所以  $|u_n|$  不趋于零 ( $n\to \infty$ ), 从而级数  $\sum_{n=1}^{\infty}(-1)^n\frac{1}{2^n}\left(1 + \frac{1}{n}\right)^{n^2}$  发散.

(4) 由于

$$
| u _ {n} | = n! \left(\frac {| x |}{n}\right) ^ {n}, \quad \frac {| u _ {n + 1} |}{| u _ {n} |} = \frac {(n + 1) ! \left(\frac {| x |}{n + 1}\right) ^ {n + 1}}{n ! \left(\frac {| x |}{n}\right) ^ {n}} = \frac {| x |}{\left(1 + \frac {1}{n}\right) ^ {n}},
$$

所以

$$
\lim  _ {n \to \infty} \frac {| u _ {n + 1} |}{| u _ {n} |} = \frac {| x |}{\mathrm {e}} \left\{ \begin{array}{l l} <   1, & | x | <   \mathrm {e}, \\ > 1, & | x | > \mathrm {e}. \end{array} \right.
$$

当  $|x| < \mathrm{e}$  时, 级数  $\sum_{n=1}^{\infty} n! \left(\frac{x}{n}\right)^n$  绝对收敛.

当  $|x| > e$  时, 级数的一般项  $|u_n|$  不趋于零  $(n \to \infty)$ , 所以级数  $\sum_{n=1}^{\infty} n! \left(\frac{x}{n}\right)^n$  发散.

而当  $|x| = \mathrm{e}$  时, 注意到  $\frac{|u_{n + 1}|}{|u_n|} = \frac{\mathrm{e}}{\left(1 + \frac{1}{n}\right)^n} > 1$  (因为  $\left(1 + \frac{1}{n}\right)^n$  单调增加趋于 e), 所以  $|u_n|$  不趋于  $0 (n \to \infty)$ , 故原级数  $\sum_{n=1}^{\infty} n! \left(\frac{x}{n}\right)^n$  发散.

综合起来, 当  $|x| < \mathrm{e}$  时,  $\sum_{n=1}^{\infty} n! \left(\frac{x}{n}\right)^n$  绝对收敛; 当  $|x| \geqslant \mathrm{e}$  时,  $\sum_{n=1}^{\infty} n! \left(\frac{x}{n}\right)^n$  发散.

# 11.3.3 绝对收敛级数的乘积

前面讨论了绝对收敛和条件收敛, 从中看出条件收敛之所以能收敛是依靠各项正负抵消. 而绝对收敛有更好的性质.

定理11.3.3 绝对收敛级数的项经过重排后构成的新级数仍然收敛, 且与原级数有相同的和.

定理证明从略. 通俗地讲, 绝对收敛级数的项有交换性, 对于条件收敛级数, 上述定理不成立.

有了定理11.3.3, 就可以讨论级数的乘法. 设  $\sum_{n=1}^{\infty} u_n, \sum_{n=1}^{\infty} v_n$  都收敛, 将两个级数的项的所有可能的乘积  $u_i v_j (i,j=1,2,\cdots)$  排列如下:

$$
\begin{array}{c c c c c} u _ {1} v _ {1} & u _ {1} v _ {2} & u _ {1} v _ {3} & \dots & u _ {1} v _ {n} \dots \end{array}
$$

$$
u _ {2} v _ {1} \quad u _ {2} v _ {2} \quad u _ {2} v _ {3} \quad \dots \quad u _ {2} v _ {n} \dots
$$

$$
u _ {3} v _ {1} \quad u _ {3} v _ {2} \quad u _ {3} v _ {3} \quad \dots \quad u _ {3} v _ {n} \dots
$$

···

$$
u _ {n} v _ {1} \quad u _ {n} v _ {2} \quad u _ {n} v _ {3} \quad \dots \quad u _ {n} v _ {n} \dots
$$

···

这些乘积项可以按照一定的方法排成一列进行相加, 最常见的是对角线法:

$$
u _ {1} v _ {1} \quad u _ {1} v _ {2} \quad u _ {1} v _ {3} \quad \dots \quad u _ {1} v _ {n} \dots
$$

$$
u _ {2} v _ {1} \swarrow u _ {2} v _ {2} \swarrow u _ {2} v _ {3} \swarrow \dots u _ {2} v _ {n} \dots
$$

$$
u _ {3} v _ {1} \swarrow u _ {3} v _ {2} \swarrow u _ {3} v _ {3} \quad \dots u _ {3} v _ {n} \dots
$$

···

$$
u _ {n} v _ {1} \quad u _ {n} v _ {2} \quad u _ {n} v _ {3} \quad \dots \quad u _ {n} v _ {n} \dots
$$

·

相加后得到

$$
u _ {1} v _ {1} + \left(u _ {1} v _ {2} + u _ {2} v _ {1}\right) + \left(u _ {1} v _ {3} + u _ {2} v _ {2} + u _ {3} v _ {1}\right) + \dots . \tag {11.3.4}
$$

称按“对角线法”所构成的级数(11.3.4)为两个级数  $\sum_{n = 1}^{\infty}u_n$  和  $\sum_{n = 1}^{\infty}v_{n}$  的柯西乘积这个乘积是否也有有限和乘积一样的性质呢？

定理11.3.4 如果级数  $\sum_{n=1}^{\infty} u_n$  和  $\sum_{n=1}^{\infty} v_n$  都绝对收敛, 其和分别为  $S$  和  $T$ , 则它们的柯西乘积(11.3.4)也绝对收敛, 且其和等于  $S \cdot T$ .

对于条件收敛级数, 定理 11.3.4 的结论不一定成立, 其根本原因是条件收敛级数重排级数的项以后不能保证收敛, 也就是定理 11.3.3 的结论不能成立. 如交错级数  $\sum_{n=1}^{\infty}(-1)^{n-1}\frac{1}{\sqrt{n}}$  条件收敛, 自身相乘得到的柯西乘积  $\sum_{n=1}^{\infty}w_n$  的一般项为

$$
\begin{array}{l} w _ {n} = (- 1) ^ {n - 1} \left(\frac {1}{\sqrt {n}} \cdot 1 + \frac {1}{\sqrt {n - 1}} \cdot \frac {1}{\sqrt {2}} + \frac {1}{\sqrt {n - 2}} \cdot \frac {1}{\sqrt {3}} + \dots + 1 \cdot \frac {1}{\sqrt {n}}\right) \\ = (- 1) ^ {n - 1} \left(\frac {1}{\sqrt {n}} \cdot 1 + \frac {1}{\sqrt {2 (n - 1)}} + \frac {1}{\sqrt {3 (n - 2)}} + \dots + \frac {1}{\sqrt {n}}\right). \\ \end{array}
$$

由于  $|w_{n}| > \left\{\underbrace{\frac{1}{\sqrt{n}\cdot\sqrt{n}} + \frac{1}{\sqrt{n}\cdot\sqrt{n}} + \frac{1}{\sqrt{n}\cdot\sqrt{n}} + \cdots + \frac{1}{\sqrt{n}\cdot\sqrt{n}}}_{n\text{项}}\right\} = 1,$  所以  $\sum_{n=1}^{\infty} w_{n}$  发散.

最后对一般项级数的敛散性的判别作一些总结：

(1) 绝对收敛是原级数收敛的充分条件, 如果级数的绝对值级数发散, 不能断定原级数发散, 有可能是条件收敛.

(2) 如果用比式或根式判别法得出绝对值级数发散, 那么原级数一定发散.

(3) 所有判别法都有局限性, 不能用判别法判定收敛与否的级数只能用部分和数列的收敛与否来判别原级数是否收敛.

# 习题 11.3

1. 如果一般项级数  $\sum_{n=1}^{\infty} u_n$  满足

$$
\lim  _ {n \to \infty} \left| {\frac {u _ {n + 1}}{u _ {n}}} \right| = l > 1, \quad {\text {或 者}} \lim  _ {n \to \infty} {\sqrt [ n ]{| u _ {n} |}} = l > 1,
$$

试证级数  $\sum_{n = 1}^{\infty}u_n$  发散

2. 如果  $\sum_{n=1}^{\infty} u_n, \sum_{n=1}^{\infty} v_n$  都是绝对收敛, 则  $\sum_{n=1}^{\infty}\left(u_n + v_n\right)$  也绝对收敛.

3. 判别下列级数的敛散性, 如果收敛, 是绝对收敛还是条件收敛?

(1)  $\sum_{n = 1}^{\infty}\frac{(-1)^n}{\ln(n + 1)};$

(2)  $\sum_{n = 1}^{\infty}\frac{\cos n\pi}{\sqrt{n}};$

(3)  $\sum_{n = 1}^{\infty}\frac{\sin 3^n}{2^n};$

(4)  $\sum_{n = 1}^{\infty}\frac{(-1)^{n - 1}n}{3^n};$

(5)  $\sum_{n = 1}^{\infty}\frac{(-1)^n\ln(n + 1)}{n + 1};$

(6)  $\sum_{n=1}^{\infty}\left(\frac{n}{2n+1}\right)^{n}$ ;

(7)  $\sum_{n=1}^{\infty}(-1)^{n-1}\frac{1+(-1)^{n}}{n};$

(8)  $\sum_{n=1}^{\infty}(-1)^{n+1}\frac{2^{n^2}}{n!}$ .

4. 级数  $\sum_{n=1}^{\infty} v_n$  是一般项级数, 且有  $0 \leqslant u_n \leqslant |v_n|$ , 能根据  $\sum_{n=1}^{\infty} v_n$  收敛得出  $\sum_{n=1}^{\infty} u_n$  收敛的结论吗? 为什么?

# 11.4 幂级数

本节要讨论的级数的一般项是一个最简单的函数——幂函数。这类级数称为幂级数。

# 11.4.1 函数项级数的概念

设  $u_{n}(x)(n = 1,2,\dots)$  是定义在区间  $I$  上的一列函数，则表达式

$$
\sum_ {n = 1} ^ {\infty} u _ {n} (x) = u _ {1} (x) + u _ {2} (x) + \dots + u _ {n} (x) + \dots \quad (x \in I) \tag {11.4.1}
$$

称为定义在  $I$  上的函数项级数

对于  $I$  中的每个值  $\pmb{x}_0$ , 函数项级数 (11.4.1) 就成了数项级数

$$
\sum_ {n = 1} ^ {\infty} u _ {n} \left(x _ {0}\right) = u _ {1} \left(x _ {0}\right) + u _ {2} \left(x _ {0}\right) + \dots + u _ {n} \left(x _ {0}\right) + \dots . \tag {11.4.2}
$$

如果级数 (11.4.2) 收敛, 就称函数项级数 (11.4.1) 在点  $x_0$  处收敛,  $x_0$  称为 (11.4.1) 的收敛点. 如果函数 (11.4.2) 发散, 就称函数项级数 (11.4.1) 在点  $x_0$  处发散.

函数项级数 (11.4.1) 的收敛点的全体称为 (11.4.1) 的收敛域, 记作  $D$ .

对于 (11.4.1) 的收敛域中的一点  $x$ , 都有一个确定的和  $S(x)$  与之对应, 这样就构成了定义在收敛域  $D$  上的函数  $S(x)$ , 称为函数项级数 (11.4.1) 的和函数, 记作

$$
S (x) = u _ {1} (x) + u _ {2} (x) + \dots + u _ {n} (x) + \dots , \quad x \in D.
$$

记  $S_{n}(x)$  为函数项级数(11.4.1)的前  $\pmb{n}$  项部分和，则有

$$
S (x) = \lim  _ {n \rightarrow \infty} S _ {n} (x), \qquad x \in D.
$$

记  $R_{n}(x) = S(x) - S_{n}(x)$  为函数项级数 (11.4.1) 的余项, 则有

$$
\lim  _ {n \to \infty} R _ {n} (x) = 0, \qquad x \in D.
$$

例11.4.1 定义在  $(-\infty, +\infty)$  上的函数项级数

$$
1 + x + x ^ {2} + \dots + x ^ {n - 1} + \dots = \sum_ {n = 0} ^ {\infty} x ^ {n}.
$$

当  $|x| < 1$  时, 级数收敛, 和是  $\frac{1}{1 - x}$ ; 当  $|x| \geqslant 1$  时级数发散.

所以几何级数  $\sum_{n=0}^{\infty} x^{n}$  的收敛域是  $(-1, 1)$ , 和函数  $S(x) = \frac{1}{1 - x}$ , 即

$$
\frac {1}{1 - x} = 1 + x + x ^ {2} + \dots + x ^ {n - 1} + \dots , \quad | x | <   1.
$$

# 11.4.2 幂级数及其收敛半径

在函数项级数中, 最简单和最重要的一类是幂级数, 其一般形式为

$$
\sum_ {n = 0} ^ {\infty} a _ {n} \left(x - x _ {0}\right) ^ {n} = a _ {0} + a _ {1} \left(x - x _ {0}\right) + a _ {2} \left(x - x _ {0}\right) ^ {2} + \dots + a _ {n} \left(x - x _ {0}\right) ^ {n} + \dots , \tag {11.4.3}
$$

其中  $x_0$  和  $a_0, a_1, \dots, a_n, \dots$  都是常数， $a_0, a_1, \dots, a_n, \dots$  称为幂级数的系数。如果作变换  $y = x - x_0$ ，(11.4.3) 就化为

$$
\sum_ {n = 0} ^ {\infty} a _ {n} y ^ {n} = a _ {0} + a _ {1} y + a _ {2} y ^ {2} + \dots + a _ {n} y ^ {n} + \dots .
$$

所以, 只要讨论  $x_0 = 0$  时的情形, 即

$$
\sum_ {n = 0} ^ {\infty} a _ {n} x ^ {n} = a _ {0} + a _ {1} x + a _ {2} x ^ {2} + \dots + a _ {n} x ^ {n} + \dots . \tag {11.4.4}
$$

对于幂级数, 首先要讨论它的收敛域的形式, 一个明显的事实是, 幂级数 (11.4.4) 在  $x = 0$  处收敛, 除此之外的收敛点是怎样的呢?

定理11.4.1 如果幂级数(11.4.4)在  $\bar{x} \neq 0$  处收敛, 则对于任何满足  $|x| < |\bar{x}|$  的  $x$ , 幂级数(11.4.4)都收敛, 而且绝对收敛; 如果幂级数(11.4.4)在  $\bar{x} \neq 0$  处发散, 则对任何满足  $|x| > |\bar{x}|$  的  $x$ , (11.4.4) 都发散.

证 由于级数  $\sum_{n=0}^{\infty} a_n \bar{x}^n$  收敛, 根据收敛的必要条件, 有  $\lim_{n \to \infty} a_n \bar{x}^n = 0$ . 于是存在常数  $M > 0$ , 使得

$$
\left| a _ {n} \bar {x} ^ {n} \right| \leqslant M \quad (n = 0, 1, 2, \dots).
$$

对于满足  $|x| < |\bar{x}|$  的  $x$ , 记  $r = \left|\frac{x}{\bar{x}}\right| < 1$ , 这样级数  $\sum_{n=1}^{\infty} a_n x^n$  的一般项  $a_n x^n$  的绝对值满足

$$
\begin{array}{l} \left| a _ {n} x ^ {n} \right| = \left| a _ {n} \bar {x} ^ {n} \cdot \frac {x ^ {n}}{\bar {x} ^ {n}} \right| = \left| a _ {n} \bar {x} ^ {n} \right| \cdot \left| \frac {x ^ {n}}{\bar {x} ^ {n}} \right|, \\ \leqslant M r ^ {n}. \\ \end{array}
$$

由级数  $\sum_{n=0}^{\infty} M r^{n}$  收敛可知, 当  $|x| < |\bar{x}|$  时  $\sum_{n=0}^{\infty} a_{n} x^{n}$  绝对收敛.

如果幂级数  $\sum_{n=0}^{\infty} a_n x^n$  在  $\bar{x}$  处发散, 而在  $x_1, |x_1| > |\bar{x}|$  处收敛, 根据定理第一部分的结论, 级数  $\sum_{n=0}^{\infty} a_n x^n$  在  $\bar{x}$  处收敛, 这与假设矛盾. 从而对任何满足  $|x| > |\bar{x}|$  的  $x$ , 级数  $\sum_{n=0}^{\infty} a_n x^n$  发散.

定理11.4.1告诉我们，如果幂级数  $\sum_{n = 0}^{\infty}a_nx^n$  除  $x = 0$  外还有其他收敛点，则它的收敛域一定是一个以原点为中心的区间。这个区间有下面三种情况：

(1)幂级数的收敛域是以原点为中心，  $R$  为半径的有限区间，即幂级数在  $(-R,R)$  内收敛，在  $[-R,R]$  外一定发散，在端点  $x = \pm R$  处，可能收敛，也可能发散，此时称 $R$  为幂级数 (11.4.4)的收敛半径

(2) 幂级数的收敛域是无穷区间  $(- \infty, + \infty)$ , 此时称幂级数 (11.4.4) 的收敛半径为无穷大, 即  $R = +\infty$ .

(3) 幂级数 (11.4.4) 仅在  $x = 0$  处收敛, 此时称收敛半径  $R = 0$ .

如何找出收敛级数半径  $R$  呢？有下面的定理

定理11.4.2 对于幂级数  $\sum_{n = 0}^{\infty}a_nx^n$  ，如果

$$
\operatorname * {l i m} _ {n \to \infty} \left| \frac {a _ {n + 1}}{a _ {n}} \right| = \rho ,
$$

则

(i) 当  $0 < \rho < +\infty$  时,  $R = \frac{1}{\rho}$ ;

(ii) 当  $\rho = 0$  时,  $R = +\infty$ ;

(iii) 当  $\rho = +\infty$  时,  $R = 0$ .

证 对于幂级数  $\sum_{n=0}^{\infty} a_n x^n$  的绝对值级数  $\sum_{n=0}^{\infty} |a_n x^n|$ , 有

$$
\lim  _ {n \to \infty} \frac {\left| a _ {n + 1} x ^ {n + 1} \right|}{\left| a _ {n} x ^ {n} \right|} = \lim  _ {n \to \infty} \left| \frac {a _ {n + 1}}{a _ {n}} \right| | x | = \rho | x |.
$$

(i) 如果  $0 < \rho < +\infty$ ，根据比式判别法，当  $\rho |x| < 1$ ，即  $|x| < \frac{1}{\rho}$  时， $\sum_{n=0}^{\infty}|a_n x^n|$  收敛，从而  $\sum_{n=0}^{\infty} a_n x^n$  绝对收敛。当  $\rho |x| > 1$ ，即  $|x| > \frac{1}{\rho}$  时，级数  $\sum_{n=0}^{\infty}|a_n x^n|$  发散，而且  $\lim_{n \to \infty}|a_n x^n| \neq 0$ ，从而  $\sum_{n=0}^{\infty} a_n x^n$  发散。于是此时幂级数  $\sum_{n=0}^{\infty} a_n x^n$  的收敛半径  $R = \frac{1}{\rho}$ 。

(ii) 如果  $\rho = 0$ , 则对任何  $x$ , 都有  $\rho |x| = 0 < 1$ , 即在任何  $x$  处, 级数  $\sum_{n=0}^{\infty} |a_n x^n|$  收敛, 从而  $\sum_{n=0}^{\infty} a_n x^n$  绝对收敛, 于是  $R = +\infty$ .

(iii) 如果  $\rho = +\infty$ ，则对任何  $x \neq 0$ ， $\lim_{n \to \infty} \frac{\left|a_{n+1} x^{n+1}\right|}{\left|a_n x^n\right|} = +\infty$ ，即级数对任何  $x \neq 0$ ，都有  $\lim_{n \to \infty} |a_n x^n| \neq 0$ ，于是  $R = 0$ 。

注 定理中的  $\rho$ , 也可以用根式极限  $\lim_{n \to \infty} \sqrt[n]{|a_n|} = \rho$  得出.

例11.4.2 求幂级数  $\sum_{n=1}^{\infty} \frac{x^n}{2^n n}$  的收敛半径和收敛域

解 因为

$$
\rho = \lim  _ {n \rightarrow \infty} \frac {\left| a _ {n + 1} \right|}{\left| a _ {n} \right|} = \lim  _ {n \rightarrow \infty} \frac {\frac {1}{2 ^ {n + 1} (n + 1)}}{\frac {1}{2 ^ {n} n}} = \lim  _ {n \rightarrow \infty} \frac {n}{2 (n + 1)} = \frac {1}{2},
$$

所以这个级数的收敛半径为  $R = \frac{1}{\rho} = 2$  当  $x = 2$  时，级数为  $\sum_{n=1}^{\infty} \frac{1}{n}$  发散；当  $x = -2$  时，级数为  $\sum_{n=1}^{\infty} \frac{(-1)^n}{n}$  收敛. 于是原级数的收敛域为  $[-2,2)$ .

例11.4.3 求幂级数  $\sum_{n=0}^{\infty} n! x^n$  的收敛半径

解 这里  $0! = 1$ . 因为  $\rho = \lim_{n \to \infty} \left| \frac{a_{n+1}}{a_n} \right| = \lim_{n \to \infty} \frac{(n+1)!}{n!} = +\infty$ , 所以收敛半径  $R = 0$ , 级数仅在  $x = 0$  处收敛, 也就是级数的收敛域是  $\{0\}$ .

例11.4.4 求幂级数  $\sum_{n=0}^{\infty} \frac{x^{2n}}{4^n}$  的收敛区间

解 由于少了奇次幂的项, 不能直接用定理11.4.2, 我们直接用根式法来求收敛半径.

$$
\operatorname * {l i m} _ {n \to \infty} \sqrt [ n ]{\frac {\left| x ^ {2 n} \right|}{4 ^ {n}}} = \frac {\left| x \right| ^ {2}}{4},
$$

当  $\frac{|x|^2}{4} < 1$ , 即  $|x| < 2$  时原级数收敛. 在  $x = \pm 2$  时, 原级数为  $\sum_{n=0}^{\infty} 1$ , 是发散的, 故收敛域为  $(-2, 2)$ .

例11.4.5 求幂级数  $\sum_{n = 1}^{\infty}\frac{(x - 1)^n}{3^n n^2}$  的收敛区间

解 令  $t = x - 1$  ，代入原级数，得

$$
\sum_ {n = 1} ^ {\infty} \frac {t ^ {n}}{3 ^ {n} n ^ {2}} \quad . \tag {11.4.5}
$$

由于  $\rho = \lim_{n\to \infty}\frac{|a_{n + 1}|}{|a_n|} = \lim_{n\to \infty}\frac{\frac{1}{3^{n + 1}(n + 1)^2}}{\frac{1}{3^n n^2}} = \frac{1}{3},$  所以(11.4.5）的收敛半径为3.当  $t = 3$  时，级数（11.4.5）成为  $\sum_{n = 1}^{\infty}\frac{1}{n^2}$  ，收敛．当  $t = -3$  时，级数(11.4.5）成为 $\sum_{n = 1}^{\infty}\frac{(-1)^n}{n^2}$  ，也收敛.因此(11.4.5）的收敛域是[-3,3],根据  $t = x - 1,$  知原级数的收敛域是[-2,4].

# 11.4.3 幂级数的运算

首先给出两个幂级数的加、减、乘、除运算性质

设有两个幂级数  $\sum_{n=0}^{\infty} a_n x^n$ ,  $\sum_{n=0}^{\infty} b_n x^n$ , 它们的收敛半径分别为  $R_a$  和  $R_b$ , 令  $R = \min\{R_a, R_b\}$ , 则有以下四则运算:

$$
\sum_ {n = 0} ^ {\infty} a _ {n} x ^ {n} \pm \sum_ {n = 0} ^ {\infty} b _ {n} x ^ {n} = \sum_ {n = 0} ^ {\infty} \left(a _ {n} \pm b _ {n}\right) x ^ {n}, \quad | x | <   R,
$$

$$
\left(\sum_ {n = 0} ^ {\infty} a _ {n} x ^ {n}\right) \left(\sum_ {n = 0} ^ {\infty} b _ {n} x ^ {n}\right) = \sum_ {n = 0} ^ {\infty} c _ {n} x ^ {n}, \quad | x | <   R,
$$

其中  $c_{n} = \sum_{k = 0}^{n}a_{k}b_{n - k},$

$$
\frac {\sum_ {n = 0} ^ {\infty} a _ {n} x ^ {n}}{\sum_ {n = 0} ^ {\infty} b _ {n} x ^ {n}} = c _ {0} + c _ {1} x + c _ {2} x ^ {2} + \dots + c _ {n} x ^ {n} + \dots ,
$$

这里  $b_{0} \neq 0, c_{0}, c_{1}, c_{2}, \cdots$  由下列方程决定：

$$
a _ {0} = b _ {0} c _ {0};
$$

$$
a _ {1} = b _ {1} c _ {0} + b _ {0} c _ {1},
$$

$$
a _ {2} = b _ {2} c _ {0} + b _ {1} c _ {1} + b _ {0} c _ {2},
$$

···

根据上述方程组, 可以依顺序求出  $c_{0}, c_{1}, c_{2}, \dots, c_{n}, \dots$ .

相除后得到的幂函数的收敛半径可能比  $R = \min \{R_a, R_b\}$  小得多．如级数  $\sum_{n=0}^{\infty} a_n x^n = 1$  与  $\sum_{n=0}^{\infty} b_n x^n = 1 - x$  的收敛半径为  $+\infty$ ，而  $\frac{\sum_{n=0}^{\infty} a_n x^n}{\sum_{n=0}^{\infty} b_n x^n} = \frac{1}{1 - x} = \sum_{n=0}^{\infty} x^n$  的收敛半径仅为 1.

除上述运算性质外, 幂级数还有以下重要的分析性质 (我们略去证明, 仅列出结果).

定理11.4.3 幂级数  $\sum_{n=0}^{\infty} a_n x^n$  的和函数  $S(x)$  在其收敛区间  $(-R, R)$  上连续，即

$$
\lim  _ {x \rightarrow x _ {0}} S (x) = \lim  _ {x \rightarrow x _ {0}} \sum_ {n = 0} ^ {\infty} a _ {n} x ^ {n} = \sum_ {n = 0} ^ {\infty} a _ {n} x _ {0} ^ {n} = \sum_ {n = 0} ^ {\infty} \lim  _ {x \rightarrow x _ {0}} a _ {n} x ^ {n}. \tag {11.4.6}
$$

也就是说, 幂级数在其收敛区间内, 极限运算 “ $\lim_{x \to x_0}$ ” 与求和运算 “ $\sum_{n=0}^{\infty}$ ” 可以交换, 或称“可以逐项求极限”.

定理11.4.4 如果幂级数  $\sum_{n=0}^{\infty} a_n x^n$  的和函数为  $S(x)$ , 收敛半径为  $R$ , 则对于任意  $x, |x| < R$  都有

$$
\int_ {0} ^ {x} S (t) \mathrm {d t} = \int_ {0} ^ {x} \left(\sum_ {n = 0} ^ {\infty} a _ {n} t ^ {n}\right) \mathrm {d t} = \sum_ {n = 0} ^ {\infty} \int_ {0} ^ {x} a _ {n} t ^ {n} \mathrm {d t} = \sum_ {n = 0} ^ {\infty} \frac {a _ {n}}{n + 1} x ^ {n + 1}. \tag {11.4.7}
$$

即幂函数在其收敛区间  $(-R, R)$  内可以逐项求积分，且积分后的级数收敛半径仍为  $R$ 。

定理11.4.5 如果幂级数  $\sum_{n=0}^{\infty} a_n x^n$  的和函数为  $S(x)$ , 收敛半径为  $R$ , 则对于任意  $x, |x| < R$ , 都有

$$
S ^ {\prime} (x) = \left(\sum_ {n = 0} ^ {\infty} a _ {n} x ^ {n ^ {\prime}}\right) ^ {\prime} = \sum_ {n = 0} ^ {\infty} \left(a _ {n} x ^ {n}\right) ^ {\prime} = \sum_ {n = 1} ^ {\infty} a _ {n} n x ^ {n - 1}. \tag {11.4.8}
$$

即  $S(x)$  在收敛的区间  $(-R, R)$  内可导, 且导数可以通过逐项求导得到, 求导后的幂级数收敛半径仍为  $R$ .

推论 幂级数  $\sum_{n=0}^{\infty} a_n x^n$  的和函数  $S(x)$  在收敛区间  $(-R, R)$  上具有任意阶导数, 且

$$
S ^ {(n)} (x) = \sum_ {k = 0} ^ {\infty} \left(a _ {k} x ^ {k}\right) ^ {(n)}.
$$

另外, 还可以证明, 如果逐项求极限、逐项求导、逐项积分后所得的幂级数在  $x = R$  或  $x = -R$  处收敛, 则在  $x = R$  或  $x = -R$  处等式 (11.4.6)~(11.4.8) 仍然成立.

例11.4.6 求级数  $\sum_{n=1}^{\infty} \frac{1}{n} x^n$  的和函数, 并证明  $\ln 2 = \sum_{n=1}^{\infty} \frac{1}{2^n n}$ .

解 由于  $\rho = \lim_{n\to \infty}\frac{\frac{1}{n + 1}}{\frac{1}{n}} = 1,$  所以  $\sum_{n = 1}^{\infty}\frac{1}{n} x^{n}$  在  $(-1,1)$  内收敛.设其和函数为 $S(x),$  则  $S(x) = \sum_{n = 1}^{\infty}\frac{x^n}{n}.$  于是

$$
S ^ {\prime} (x) = \sum_ {n = 1} ^ {\infty} \left(\frac {x ^ {n}}{n}\right) ^ {\prime} = \sum_ {n = 1} ^ {\infty} x ^ {n - 1} = \sum_ {n = 0} ^ {\infty} x ^ {n} = \frac {1}{1 - x} \quad (| x | <   1),
$$

因此

$$
S (x) = \sum_ {n = 1} ^ {\infty} \frac {x ^ {n}}{n} = \int_ {0} ^ {x} \frac {1}{1 - t} \mathrm {d} t + S (0) = - \ln (1 - x), \quad - 1 \leqslant x <   1.
$$

取  $x = \frac{1}{2}$  ，代入上式得

$$
\ln 2 = \sum_ {n = 1} ^ {\infty} \frac {1}{2 ^ {n} n}.
$$

例11.4.7 求级数  $\sum_{n = 0}^{\infty}\frac{x^n}{n!}$  的和函数

解 由于  $\rho = \lim_{n\to \infty}\frac{\frac{1}{(n + 1)!}}{\frac{1}{n!}} = \lim_{n\to \infty}\frac{1}{n + 1} = 0,$  所以  $\sum_{n = 0}^{\infty}\frac{x^n}{n!}$  在  $(-\infty , + \infty)$  内收敛.设其和函数为  $S(x)$  ，则

$$
S (x) = 1 + x + \frac {x ^ {2}}{2 !} + \frac {x ^ {3}}{3 !} + \dots + \frac {x ^ {n}}{n !} + \dots ,
$$

$$
S ^ {\prime} (x) = 1 + x + \frac {x ^ {2}}{2 !} + \frac {x ^ {3}}{3 !} + \dots + \frac {x ^ {n - 1}}{(n - 1) !} + \dots ,
$$

即  $S(x) = S'(x)$ , 或  $\frac{S'(x)}{S(x)} = 1$ . 两边求不定积分得

$$
\int \frac {S ^ {\prime} (x)}{S (x)} \mathrm {d} x = \int \frac {1}{S (x)} \mathrm {d} S (x) = \ln | S (x) | = x + C _ {1},
$$

从而有  $S(x) = C\mathrm{e}^{x}$ , 其中  $C = \pm \mathrm{e}^{c_1}$ . 根据  $S(0) = 1$ , 可得  $C = 1$ , 所以所求和函数为  $S(x) = \mathrm{e}^x$ .

# 习题 11.4

1. 求下列幂级数的收敛半径和收敛域：

(1)  $\sum_{n = 1}^{\infty}nx^{n}$

(2)  $\sum_{n = 1}^{\infty}\frac{x^n}{2\cdot 4\cdots(2n)};$

(3)  $\sum_{n = 1}^{\infty}\frac{2^n}{n^2 + 1} x^n;$

(4)  $\sum_{n=1}^{\infty} \frac{(x+2)^n}{n \cdot 2^n}$ ;

(5)  $\sum_{n=1}^{\infty} (-1)^n \frac{x^{2n+1}}{2n+1}$ ;

(6)  $\sum_{n=1}^{\infty}(-1)^{n}\frac{x^{n}}{n^{p}}$ $(p > 0)$ ;

(7)  $\sum_{n = 0}^{\infty}\frac{x^{3n}}{2^n};$

(8)  $\sum_{n = 1}^{\infty}\frac{x^{4n + 1}}{\left(4 + \frac{1}{4n}\right)^n}.$

2. 应用幂级数的逐项求导和逐项求积的方法, 求下列幂级数的和函数:

(1)  $\sum_{n = 1}^{\infty}nx^{n - 1};$

(2)  $\sum_{n = 0}^{\infty}\frac{x^{2n + 1}}{2n + 1}.$

# 11.5 函数的幂级数展开式

经过前面的讨论, 我们知道一个幂级数在其收敛域上可以表示某个函数 (即和函数). 在导数应用一章, 还知道满足一定条件的函数可以表示成一个多项式及一个

余项的和 (泰勒公式). 由于幂级数形式简单且有很好的性质, 能否将泰勒公式中的多项式变成幂级数呢? 或者说满足一定条件的一个函数能否用一个收敛半径不为 0 的幂级数来表示它呢? 这是本节要解决的问题.

# 11.5.1 泰勒 (Taylor) 级数

如果函数  $f(x)$  在  $x_0$  的某个邻域  $U(x_0)$  内可用一个收敛的幂级数来表示, 即

$$
f (x) = \sum_ {n = 0} ^ {\infty} a _ {n} (x - x _ {0}) ^ {n}, \quad x \in U (x _ {0}),
$$

则称幂级数  $\sum_{n=0}^{\infty} a_n (x - x_0)^n$  为函数  $f(x)$  在点  $x = x_0$  处的幂级数展开式, 也称函数  $f(x)$  在  $x_0$  处可展开为幂级数  $\sum_{n=0}^{\infty} a_n (x - x_0)^n$ .

现在需要解决两个问题

首先函数  $f(x)$  在点  $x_0$  处可以展开为幂级数, 如何求出这个幂级数呢?

定理11.5.1 如果  $f(x)$  在点  $x_0$  处可展开为幂级数  $f(x) = \sum_{n=0}^{\infty} a_n (x - x_0)^n$ , 则

$$
a _ {n} = \frac {f ^ {(n)} \left(x _ {0}\right)}{n !}, \quad n = 0, 1, 2, \dots , \tag {11.5.1}
$$

这里约定  $f^{(0)}(x) = f(x), 0! = 1$ .

证 因为对任意  $x \in U(x_0)$ , 有

$$
f (x) = a _ {0} + a _ {1} \left(x - x _ {0}\right) + a _ {2} \left(x - x _ {0}\right) ^ {2} + a _ {3} \left(x - x _ {0}\right) ^ {3} + \dots + a _ {n} \left(x - x _ {0}\right) ^ {n} + \dots ,
$$

根据收敛幂级数可逐项求导，得

$$
f ^ {\prime} (x) = a _ {1} + 2 a _ {2} (x - x _ {0}) + 3 a _ {3} (x - x _ {0}) ^ {2} + \dots + n a _ {n} (x - x _ {0}) ^ {n - 1} + \dots ,
$$

$$
f ^ {\prime \prime} (x) = 2 a _ {2} + 3 \cdot 2 a _ {3} (x - x _ {0}) + \dots + n (n - 1) a _ {n} (x - x _ {0}) ^ {n - 2} + \dots ,
$$

·

$$
f ^ {(n)} (x) = n! a _ {n} + (n + 1) n (n - 1) \dots 2 a _ {n + 1} (x - x _ {0}) + \dots ,
$$

用  $x = x_0$  代入上面各式, 可得

$$
a _ {0} = f (x _ {0}), \quad a _ {1} = f ^ {\prime} (x _ {0}), \quad a _ {2} = \frac {f ^ {\prime \prime} (x _ {0})}{2 !}, \dots , \quad a _ {n} = \frac {f ^ {(n)} (x _ {0})}{n !}, \dots .
$$

定理11.5.1还说明，如果  $f(x)$  能展开成幂级数，其展开式是唯一的。

定义11.5.1 如果函数  $f(x)$  在点  $x_0$  处有任意阶导数, 则称级数

$$
\sum_ {n = 0} ^ {\infty} \frac {f ^ {(n)} \left(x _ {0}\right)}{n !} (x - x _ {0}) ^ {n} \tag {11.5.2}
$$

为函数  $f(x)$  在点  $x_0$  处的泰勒级数. 当  $x_0 = 0$  时, 这个级数又称为 Maclaurin(麦克劳林) 级数.

现在的问题是级数 (11.5.2) 是否在点  $x_0$  的某邻域内收敛, 如果收敛, 是否收敛到  $f(x)$ , 这是需要解决的第二个问题.

由第4章4.3节可知, 当函数  $f(x)$  在点  $x_0$  的邻域  $U(x_0)$  内有直到  $n + 1$  阶导数时, 就有泰勒公式

$$
\begin{array}{l} f (x) = f \left(x _ {0}\right) + f ^ {\prime} \left(x _ {0}\right) \left(x - x _ {0}\right) + \frac {f ^ {\prime \prime} \left(x _ {0}\right)}{2 !} \left(x - x _ {0}\right) ^ {2} + \dots \\ + \frac {f ^ {(n)} (x _ {0})}{n !} (x - x _ {0}) ^ {n} + R _ {n} (x), \\ \end{array}
$$

其中  $R_{n}(x)$  为泰勒公式在点  $x_0$  处的  $\pmb{n}$  阶拉格朗日余项，可以表示为

$R_{n}(x) = \frac{f^{(n + 1)}(\xi)}{(n + 1)!} (x - x_{0})^{n + 1}$  ，  $\xi$  介于  $x$  与  $x_0$  之间

这样, 函数  $f(x)$  与多项式

$$
p _ {n} (x) = f \left(x _ {0}\right) + f ^ {\prime} \left(x _ {0}\right) \left(x - x _ {0}\right) + \frac {f ^ {\prime \prime} \left(x _ {0}\right)}{2 !} \left(x - x _ {0}\right) ^ {2} + \dots + \frac {f ^ {n} \left(x _ {0}\right)}{n !} \left(x - x _ {0}\right) ^ {n}
$$

的差就是  $R_{n}(x) = f(x) - p_{n}(x)$

如果当  $n$  趋于  $\infty$  时,  $|R_{n}(x)|$  趋于0, 则  $f(x)$  在点  $x_0$  的某邻域  $U(x_0)$  内就可以用它的泰勒级数来表示了.

定理11.5.2 设  $f(x)$  在  $x_0$  处有任意阶导数, 则  $f(x)$  的泰勒级数 (11.5.2) 在点  $x_0$  处的某个邻域  $U(x_0)$  内收敛于  $f(x)$  的充分必要条件是对一切  $x \in U(x_0)$ , 有

$$
\lim  _ {n \to \infty} R _ {n} (x) = 0.
$$

证必要性 如果  $f(x)$  的泰勒级数(11.5.2)在  $U(x_0)$  内收敛于  $f(x)$ ，则

$$
f (x) = \sum_ {n = 0} ^ {\infty} \frac {f ^ {(n)} \left(x _ {0}\right)}{n !} (x - x _ {0}) ^ {n}, \quad x \in U (x _ {0}).
$$

记  $S_{n}(x)$  为泰勒级数的前  $_n$  项部分和，则

$$
R _ {n} (x) = f (x) - S _ {n} (x), \quad {\text {且}} \quad \lim  _ {n \to \infty} S _ {n} (x) = f (x), x \in U (x _ {0}).
$$

于是

$$
\lim  _ {n \to \infty} R _ {n} (x) = \lim  _ {n \to \infty} \left(f (x) - S _ {n} (x)\right) = 0, \qquad x \in U (x _ {0}).
$$

充分性 设对一切  $x \in U(x_0)$  有  $\lim_{n \to \infty} R_n(x) = 0$ . 因为

$$
f (x) = S _ {n} (x) + R _ {n} (x), \qquad {\text {或}} \quad S _ {n} (x) = f (x) - R _ {n} (x),
$$

于是  $\lim_{n\to \infty}S_n(x) = \lim_{n\to \infty}(f(x) - R_n(x)) = f(x)$ , 即  $f(x)$  的泰勒级数 (11.5.2) 在  $x_0$  的邻域  $U(x_0)$  内收敛于  $f(x)$ .

定理11.5.2指出, 当函数  $f(x)$  的泰勒公式的余项  $R_{n}(x)$  趋于  $0 (n \to \infty)$  时,  $f(x)$  可以展开成幂级数, 而且这种展开式根据定理11.5.1是唯一的. 下面来讨论如何将一个函数展开成幂级数.

# 11.5.2 初等函数的幂级数展开式

设  $f(x)$  在  $x_0$  处任意阶可导, 将函数  $f(x)$  在点  $x_0$  处展开成幂级数的步骤为(1)求出  $f(x)$  在点  $x_0$  处的各阶导数：

$$
f (x _ {0}), \quad f ^ {\prime} (x _ {0}), \quad f ^ {\prime \prime} (x _ {0}), \dots , f ^ {(n)} \quad (x _ {0}), \dots .
$$

(2) 写出  $f(x)$  在  $x_0$  处的泰勒级数

$$
\sum_ {n = 0} ^ {\infty} \frac {f ^ {(n)} (x _ {0})}{n !} (x - x _ {0}) ^ {n} = f (x _ {0}) + f ^ {\prime} (x _ {0}) (x - x _ {0}) + \dots + \frac {f ^ {n} (x _ {0})}{n !} (x - x _ {0}) ^ {n} + \dots ,
$$

并求出它的收敛半径

(3) 写出  $f(x)$  的拉格朗日余项

$$
R _ {n} (x) = {\frac {f ^ {(n + 1)} (\xi)}{(n + 1) !}} (x - x _ {0}) ^ {n + 1}, \quad \xi   \text {介 于}   x   \text {与}   x _ {0}   \text {之 间}.
$$

考察极限

$$
\lim  _ {n \rightarrow \infty} R _ {n} (x) = \lim  _ {n \rightarrow \infty} \frac {f ^ {(n + 1)} (\xi)}{(n + 1) !} (x - x _ {0}) ^ {n + 1}, \quad | x - x _ {0} | <   R
$$

是否为零: 如果为零, 则函数  $f(x)$  在  $(x_0 - R, x_0 + R)$  内可以展开成  $(x - x_0)$  的幂级数, 即

$$
f (x) = \sum_ {n = 0} ^ {\infty} \frac {f ^ {(n)} \left(x _ {0}\right)}{n !} (x - x _ {0}) ^ {n}, \quad x \in \left(x _ {0} - R, x _ {0} + R\right). \tag {11.5.3}
$$

上述求函数  $f(x)$  幂级数展开式的方法称为直接法

例11.5.1 将  $f(x) = \mathrm{e}^{x}$  在  $x = 0$  处展开成幂级数

解 因为  $f^{(n)}(x) = \mathrm{e}^x, f^{(n)}(0) = 1$  ( $n = 0, 1, 2, \dots$ ), 所以  $\mathrm{e}^x$  的麦克劳林级数为

$$
\sum_ {n = 0} ^ {\infty} \frac {x ^ {n}}{n !} = 1 + x + \frac {x ^ {2}}{2 !} + \dots + \frac {x ^ {n}}{n !} + \dots ,
$$

其收敛半径为  $R = +\infty$  .对于任意一个  $x\in (-\infty , + \infty)$  ，  $\mathbf{e}^x$  的拉格朗日余项为

$$
R _ {n} (x) = \frac {\mathrm {e} ^ {\xi}}{(n + 1) !} x ^ {n + 1},
$$

其绝对值

$$
| R _ {n} (x) | = \left| {\frac {\mathrm {e} ^ {\xi}}{(n + 1) !}} x ^ {n + 1} \right| \leqslant {\frac {\mathrm {e} ^ {| x |}}{(n + 1) !}} | x | ^ {n + 1} \quad (\xi   \text {在}   0   \text {与}   x   \text {之 间}).
$$

$\mathrm{e}^{|x|}$  是与  $n$  无关的实数, 而  $\frac{|x|^{n+1}}{(n+1)!}$  是收敛级数  $\sum_{n=0}^{\infty} \frac{|x|^n}{n!}$  的一般项, 故对于一切  $x \in (-\infty, +\infty)$  有

$$
\lim  _ {n \rightarrow \infty} \frac {| x | ^ {n + 1}}{(n + 1) !} = 0.
$$

从而  $\lim_{n\to \infty}R_n(x) = 0, x\in (-\infty , + \infty)$ . 于是得  $\mathbf{e}^x$  在  $x = 0$  处的幂级数展开式

$$
\mathrm {e} ^ {x} = \sum_ {n = 0} ^ {\infty} \frac {x ^ {n}}{n !}, \quad x \in (- \infty , + \infty).
$$

例11.5.2 求函数  $f(x) = \sin x$  在  $x = 0$  处的幂级数展开式

解 由于  $f^{(n)}(x) = \sin \left(x + \frac{n\pi}{2}\right)$ ,  $n = 1,2,\dots$ , 故

$$
f ^ {(2 k)} (0) = 0, f ^ {(2 k + 1)} (0) = (- 1) ^ {k}, \quad k = 0, 1, 2, \dots ,
$$

所以  $\sin x$  的麦克劳林级数为

$$
x - \frac {x ^ {3}}{3 !} + \frac {x ^ {5}}{5 !} + \dots + (- 1) ^ {k} \frac {x ^ {2 k + 1}}{(2 k + 1) !} + \dots .
$$

其收敛半径为  $R = +\infty$  ，对任意  $x \in (-\infty, +\infty)$  ，函数  $\sin x$  的拉格朗日余项的绝对值为

$$
| R _ {n} (x) | = \left| \frac {\sin \left(\xi + (n + 1) \frac {\pi}{2}\right)}{(n + 1) !} x ^ {n + 1} \right| \leqslant \frac {| x | ^ {n + 1}}{(n + 1) !}, \quad \xi \text {在} 0 \text {与} x \text {之 间}.
$$

因此  $\lim_{n\to \infty}R_n(x) = 0, x\in (-\infty , + \infty)$ . 于是得  $f(x) = \sin x$  在  $x = 0$  处的幂级数展开式

$$
\sin x = x - \frac {x ^ {3}}{3 !} + \frac {x ^ {5}}{5 !} + \dots + (- 1) ^ {k} \frac {x ^ {2 k + 1}}{(2 k + 1) !} + \dots , \quad x \in (- \infty , + \infty).
$$

例11.5.3 将函数  $f(x) = (1 + x)^{\alpha}$ $(\alpha \in \mathbb{R})$  在  $x = 0$  处展开为幂级数

解  $f(x)$  的各阶导数为

$$
f ^ {\prime} (x) = \alpha (1 + x) ^ {\alpha - 1},
$$

.

$$
f ^ {(n)} (x) = \alpha (\alpha - 1) \dots (\alpha - n + 1) (1 + x) ^ {\alpha - n} (n > 1),
$$

$$
f (0) = 1; f ^ {\prime} (0) = \alpha , \dots , f ^ {(n)} (0) = \alpha (\alpha - 1) \dots (\alpha - n + 1), \dots ,
$$

所以  $(1 + x)^{\alpha}$  的麦克劳林级数为

$$
1 + \frac {\alpha}{1 !} x + \frac {\alpha (\alpha - 1)}{2 !} x ^ {2} + \dots + \frac {\alpha (\alpha - 1) \cdots (\alpha - n + 1)}{n !} x ^ {n} + \dots .
$$

由于  $\lim_{n\to \infty}\left|\frac{a_{n + 1}}{a_n}\right| = \lim_{n\to \infty}\left|\frac{\alpha - n}{n + 1}\right| = 1,$  级数的收敛半径为  $R = 1$  可以证明在  $(-1,1)$  内级数的余项  $R_{n}(x)\rightarrow 0(n\rightarrow \infty)$  (证明从略)，于是得  $(1 + x)^{\alpha}$  在  $x = 0$  处的幂级数展开式

$$
\begin{array}{l} (1 + x) ^ {\alpha} = 1 + \frac {\alpha}{1 !} x + \frac {\alpha (\alpha - 1)}{2 !} x ^ {2} + \dots + \frac {\alpha (\alpha - 1) \cdots (\alpha - n + 1)}{n !} x ^ {n} + \dots \\ = 1 + \sum_ {n = 1} ^ {\infty} \frac {\alpha (\alpha - 1) \cdot ; \cdot (\alpha - n + 1)}{n !} x _ {i} ^ {n}, \quad x \in (- 1, 1). \tag {11.5.4} \\ \end{array}
$$

公式 (11.5.4) 称为二项展开式. 在区间端点处展开式是否成立要看  $\alpha$  的值而定, 当  $\alpha$  是正整数时, 级数成为  $x$  的  $\alpha$  次多项式, 就是代数学中的二项式公式.

当  $\alpha = \frac{1}{2}$  和  $\alpha = -\frac{1}{2}$  时, 相应的二项展开式为

$$
\begin{array}{l} \sqrt {1 + x} = 1 + \frac {1}{2} x - \frac {1}{2 \cdot 4} x ^ {2} + \frac {1 \cdot 3}{2 \cdot 4 \cdot 6} x ^ {3} + \dots + (- 1) ^ {n + 1} \frac {(2 n - 3) ! !}{(2 n) ! !} x ^ {n} + \dots , \\ \frac {1}{\sqrt {1 + x}} = 1 - \frac {1}{2} x + \frac {1 \cdot 3}{2 \cdot 4} x ^ {2} - \frac {1 \cdot 3 \cdot 5}{2 \cdot 4 \cdot 6} x ^ {3} + \dots + (- 1) ^ {n} \frac {(2 n - 1) ! !}{(2 n) ! !} x ^ {n} + \dots , \\ - 1 <   x \leqslant 1. \\ \end{array}
$$

直接法展开幂级数除了计算量比较大, 最困难的是要确定余项  $R_{n}(x)$  是否趋于 0. 如果利用幂级数展开的唯一性及幂级数运算性质, 从一些已知函数的幂级数展

开式得到所需函数的展开式, 这种方法称为间接法. 下面就是用间接法展开幂级数的几个例子.

例11.5.4 将  $f(x) = \cos x$  展开成  $x$  的幂级数

解 由于  $\sin x = \sum_{n=0}^{\infty} \frac{(-1)^n}{(2n+1)!} x^{2n+1}$ ,  $x \in (-\infty, +\infty)$ , 逐项求导, 得

$$
\cos x = \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n}}{(2 n) !} x ^ {2 n} = 1 - \frac {x ^ {2}}{2 !} + \frac {x ^ {4}}{4 !} + \cdot \cdot \cdot + (- 1) ^ {n} \frac {x ^ {2 n}}{(2 n) !} + \cdot \cdot \cdot , \quad x \in (- \infty , + \infty).
$$

例11.5.5 将函数  $f(x) = \frac{1}{1 + x^2}$  展开成  $x$  的幂级数

解 因为  $\frac{1}{1 - x} = \sum_{n=0}^{\infty} x^n, -1 < x < 1$ , 所以

$$
\frac {1}{1 + x ^ {2}} = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} x ^ {2 n}, \quad - 1 <   x <   1.
$$

例11.5.6 将函数  $f(x) = \arctan x$  展开成  $x$  的幂级数

解 因为  $(\arctan x)' = \frac{1}{1 + x^2} = \sum_{n=0}^{\infty} (-1)^n x^{2n}$ , 从 0 到  $x$  逐项积分后得

$$
\begin{array}{l} \arctan x = \int_ {0} ^ {x} \frac {1}{1 + t ^ {2}} d t + \arctan 0 \\ = x - \frac {x ^ {3}}{3} + \frac {x ^ {5}}{5} + \dots + (- 1) ^ {n} \frac {x ^ {2 n + 1}}{2 n + 1} + \dots , \quad - 1 <   x <   1, \\ \end{array}
$$

上式右边的幂级数在  $x = \pm 1$  处收敛, 所以上述展开式在区间端点  $x = \pm 1$  处也成立, 即

$$
\arctan x = x - \frac {x ^ {3}}{3} + \frac {x ^ {5}}{5} + \dots + (- 1) ^ {n} \frac {x ^ {2 n + 1}}{2 n + 1} + \dots , \quad - 1 \leqslant x \leqslant 1.
$$

特别取  $x = 1$  ，可得

$$
\frac {\pi}{4} = 1 - \frac {1}{3} + \frac {1}{5} - \frac {1}{7} + \dots .
$$

例11.5.7 将函数  $f(x) = \ln (1 + x)$  展开成  $x$  的幂级数

解 对几何级数

$$
\frac {1}{1 + x} = 1 - x + x ^ {2} + \dots + (- 1) ^ {n} x ^ {n} + \dots , \quad - 1 <   x <   1
$$

从0到  $\pmb{x}$  逐项积分，得

$$
\ln (1 + x) = x - \frac {x ^ {2}}{2} + \frac {x ^ {3}}{3} - \frac {x ^ {4}}{4} + \dots + (- 1) ^ {n - 1} \frac {x ^ {n}}{n} + \dots , \quad - 1 <   x \leqslant 1.
$$

例11.5.8 求  $f(x) = \ln \frac{1 + x}{1 - x}$  在  $x = 0$  处的幂级数的展开式

解 因为  $\ln \frac{1 + x}{1 - x} = \ln (1 + x) - \ln (1 - x)$ , 而

$$
\ln (1 + x) = x - \frac {x ^ {2}}{2} + \frac {x ^ {3}}{3} - \frac {x ^ {4}}{4} + \dots + (- 1) ^ {n - 1} \frac {x ^ {n}}{n} + \dots , \quad - 1 <   x \leqslant 1,
$$

以  $-x$  代  $x$  得

$$
\ln (1 - x) = - x - \frac {x ^ {2}}{2} - \frac {x ^ {3}}{3} - \frac {x ^ {4}}{4} - \dots - \frac {x ^ {n}}{n} + \dots , \quad - 1 \leqslant x <   1,
$$

在共同收敛域内将上述两式相减，得

$$
\ln {\frac {1 + x}{1 - x}} = 2 \left(x + \frac {x ^ {3}}{3} + \frac {x ^ {5}}{5} + \dots + \frac {x ^ {2 k - 1}}{2 k - 1} + \dots\right), \quad - 1 <   x <   1.
$$

例11.5.9 求函数  $f(x) = \sin x$  在  $x = \frac{\pi}{4}$  处的幂级数展开式

解 因为

$$
\begin{array}{l} \sin x = \sin \left(\frac {\pi}{4} + \left(x - \frac {\pi}{4}\right)\right) = \frac {1}{\sqrt {2}} \left(\cos \left(x - \frac {\pi}{4}\right) + \sin \left(x - \frac {\pi}{4}\right)\right) \\ = \frac {1}{\sqrt {2}} (\cos t + \sin t), \\ \end{array}
$$

这里  $t = x - \frac{\pi}{4}$  由

$$
\begin{array}{l} \cos t = 1 - \frac {t ^ {2}}{2 !} + \frac {t ^ {4}}{4 !} + \dots + (- 1) ^ {n} \frac {t ^ {2 n}}{2 n !} + \dots , \\ \sin t = t - \frac {t ^ {3}}{3 !} + \frac {t ^ {5}}{5 !} + \dots + (- 1) ^ {n} \frac {t ^ {2 n + 1}}{(2 n + 1) !} + \dots , \\ \end{array}
$$

得

$$
\begin{array}{l} \sin x = \frac {1}{\sqrt {2}} \left(1 + t - \frac {t ^ {2}}{2 !} - \frac {t ^ {3}}{3 !} + \frac {t ^ {4}}{4 !} + \frac {t ^ {5}}{5 !} - \dots\right) \\ = \frac {1}{\sqrt {2}} \left[ 1 + \left(x - \frac {\pi}{4}\right) - \frac {\left(x - \frac {\pi}{4}\right) ^ {2}}{2 !} - \frac {\left(x - \frac {\pi}{4}\right) ^ {3}}{3 !} + \frac {\left(x - \frac {\pi}{4}\right) ^ {4}}{4 !} + \frac {\left(x - \frac {\pi}{4}\right) ^ {5}}{5 !} - \dots \right], \\ - \infty <   x <   + \infty . \\ \end{array}
$$

上面介绍的  $\mathbf{e}^x, \ln (1 + x), \sin x, \cos x, (1 + x)^\alpha$  的展开式是很重要的基本公式，非常有用，务必记住.

# 11.5.3 近似计算

在中学学习时我们就熟悉了对数函数表和三角函数表, 这些表中的数值是怎么计算得到的? 有了函数的幂级数展开就可以解开这个谜了.

例11.5.10 计算  $\mathbf{e}$  的近似值(精确到小数点后第四位).

解 在  $\mathbf{e}$  展开式中令  $x = 1$  ，得

$$
e = 1 + 1 + \frac {1}{2 !} + \frac {1}{3 !} + \dots + \frac {1}{n !} + \dots .
$$

如果取前  $n + 1$  项作为  $\mathbf{e}$  的近似值, 其误差为

$$
\left| R _ {n} (1) \right| = \frac {\mathrm {e} ^ {\xi}}{(n + 1) !} \times 1 ^ {n + 1} <   \frac {3}{(n + 1) !}, \quad 0 <   \xi <   1.
$$

经过简单计算可以知道当  $n = 7$  时，有

$$
\left| R _ {7} (1) \right| <   \frac {3}{8 !} = \frac {3}{4 0 3 2 0} = 0. 0 0 0 0 7 4 <   0. 0 0 0 1,
$$

因此可取级数前8项的和作为  $\mathbf{e}$  的近似值：

$$
e \approx 1 + 1 + \frac {1}{2} + \frac {1}{6} + \frac {1}{2 4} + \frac {1}{1 2 0} + \frac {1}{7 2 0} + \frac {1}{5 0 4 0} \approx 2. 7 1 8 3.
$$

例11.5.11 计算  $\sqrt[5]{240}$  的近似值, 精确到小数点后第四位

解 首先对  $\sqrt[5]{240}$  进行代数变形, 使其变为熟知的函数形式:

$$
\sqrt [ 5 ]{2 4 0} = \sqrt [ 5 ]{2 4 3 - 3} = \sqrt [ 5 ]{3 ^ {5} - 3} = 3 \left(1 - \frac {1}{3 ^ {4}}\right) ^ {1 / 5},
$$

可在二项展开式中令  $\alpha = \frac{1}{5}, x = -\frac{1}{3^4}$  得

$$
\sqrt [ 5 ]{2 4 0} = 3 \left(1 - \frac {1}{5} \cdot \frac {1}{3 ^ {4}} - \frac {1 \cdot 4}{5 ^ {2} \cdot 2 !} \cdot \frac {1}{3 ^ {8}} - \frac {1 \cdot 4 \cdot 9}{5 ^ {3} \cdot 3 !} \cdot \frac {1}{3 ^ {1 2}} - \dots\right).
$$

经试算, 可取前 2 项的和作为  $\sqrt[5]{240}$  的近似值, 其误差为

$$
\begin{array}{l} \left| R _ {2} \right| = 3 \left(\frac {1 \cdot 4}{5 ^ {2} \cdot 2 !} \cdot \frac {1}{3 ^ {8}} + \frac {1 \cdot 4 \cdot 9}{5 ^ {3} \cdot 3 !} \cdot \frac {1}{3 ^ {1 2}} + \frac {1 \cdot 4 \cdot 9 \cdot 1 4}{5 ^ {4} \cdot 4 !} \cdot \frac {1}{3 ^ {1 6}} + \dots\right) \\ <   3 \cdot \frac {1 \cdot 4}{5 ^ {2} \cdot 2 !} \cdot \frac {1}{3 ^ {8}} \left[ 1 + \frac {1}{8 1} + \left(\frac {1}{8 1}\right) ^ {2} + \dots \right] \\ \approx \frac {6}{2 5} \cdot \frac {1}{3 ^ {8}} \cdot \frac {1}{1 - \frac {1}{8 1}} = \frac {1}{2 5 \cdot 2 7 \cdot 4 0} = 0. 0 0 0 0 3 7 <   0. 0 0 0 1, \\ \end{array}
$$

于是

$$
\sqrt [ 5 ]{2 4 0} \approx 3 \left(1 - \frac {1}{5} \cdot \frac {1}{3 ^ {4}}\right) \approx 3 (1 - 0. 0 0 2 4 7) \approx 2. 9 9 2 6.
$$

注 在近似计算中会产生两种误差, 一是截断误差, 是由于截断级数取有限项引起的, 由  $|R_{n}|$  给出. 二是舍入误差, 是计算中“四舍五入”引起的. 因此为了使两种误差之和小于规定的误差值 (如上面两例都是小于0.0001), 在计算时每一项都应多保留一位小数, 相加后再四舍五入.

例11.5.12 计算  $\ln 2$  的近似值，精确到0.0001

解 如果在函数  $\ln (1 + x)$  的展开式中令  $x = 1$  ，得

$$
\ln 2 = 1 - \frac {1}{2} + \frac {1}{3} - \dots + (- 1) ^ {n - 1} \frac {1}{n} + \dots ,
$$

这是交错级数, 故  $|R_{n}| < \frac{1}{n + 1}$ . 为了使误差小于 0.0001, 就必须计算级数前 10000 项的和, 计算量很大. 希望找到更快捷的方法, 由例 11.5.8, 在  $\ln \frac{1 + x}{1 - x}$  展开式中令  $\frac{1 + x}{1 - x} = 2, x = \frac{1}{3}$ , 代入展开式中, 得

$$
\ln 2 = 2 \left(\frac {1}{3} + \frac {1}{3} \cdot \frac {1}{3 ^ {3}} + \dots + \frac {1}{2 n + 1} \cdot \frac {1}{3 ^ {2 n + 1}} \neq \dots\right).
$$

如果取前  $n$  项之和作为  $\ln 2$  的近似值, 其误差为

$$
\begin{array}{l} 0 <   R _ {n} = 2 \left(\frac {1}{2 n + 1} \cdot \frac {1}{3 ^ {2 n + 1}} + \frac {1}{2 n + 3} \cdot \frac {1}{3 ^ {2 n + 3}} + \dots\right) \\ <   \frac {2}{(2 n + 1) \cdot 3 ^ {2 n + 1}} \left(1 + \frac {1}{3 ^ {2}} + \frac {1}{3 ^ {4}} + \dots\right) \\ = \frac {2}{(2 n + 1) \cdot 3 ^ {2 n + 1}} \cdot \frac {1}{1 - \frac {1}{3 ^ {2}}} = \frac {1}{4 (2 n + 1) \cdot 3 ^ {2 n - 1}}. \\ \end{array}
$$

经简单计算, 取  $n = 4$ , 得

$$
0 <   R _ {4} <   \frac {1}{4 \cdot 9 \cdot 3 ^ {7}} = \frac {1}{7 8 7 3 2} <   1 0 ^ {- 4},
$$

因此

$$
\begin{array}{l} \ln 2 \approx 2 \left(\frac {1}{3} + \frac {1}{3} \cdot \frac {1}{3 ^ {3}} + \frac {1}{5} \cdot \frac {1}{3 ^ {5}} + \frac {1}{7} \cdot \frac {1}{3 ^ {7}}\right) \\ \approx 2 (0. 3 3 3 3 3 + 0. 0 1 2 3 5 + 0. 0 0 0 8 2 + 0. 0 0 0 0 7) \\ \approx 0. 6 9 3 1. \\ \end{array}
$$

例11.5.13 计算定积分  $\frac{2}{\sqrt{\pi}}\int_{0}^{\frac{1}{2}}\mathrm{e}^{-x^{2}}\mathrm{d}x$  的近似值, 精确到0.0001.

解 用幂级数展开式来计算. 在  $\mathrm{e}^x = \sum_{n=0}^{\infty} \frac{x^n}{n!}$  中用  $-x^2$  代替  $x$ , 得

$$
\mathrm {e} ^ {- x ^ {2}} = 1 - x ^ {2} + \frac {x ^ {4}}{2 !} - \frac {x ^ {6}}{3 !} + \dots , \quad - \infty <   x <   + \infty .
$$

对上式逐项积分，得到

$$
\begin{array}{l} \frac {2}{\sqrt {\pi}} \int_ {0} ^ {\frac {1}{2}} \mathrm {e} ^ {- x ^ {2}} \mathrm {d} x = \frac {2}{\sqrt {\pi}} \int_ {0} ^ {\frac {1}{2}} \left(1 - x ^ {2} + \frac {x ^ {4}}{2 !} - \frac {x ^ {6}}{3 !} + \dots\right) \mathrm {d} x \\ = \frac {1}{\sqrt {\pi}} \left(1 - \frac {1}{2 ^ {2} \cdot 3} + \frac {1}{2 ^ {4} \cdot 5 \cdot 2 !} - \frac {1}{2 ^ {6} \cdot 7 \cdot 3 !} + \dots\right). \\ \end{array}
$$

括号内是交错级数, 满足莱布尼茨收敛条件, 因此其余项

$$
\left| R _ {n} \right| <   \frac {1}{\sqrt {\pi}} \cdot \frac {1}{2 ^ {2 n} \cdot (2 n + 1) \cdot n !}.
$$

经简单计算, 当  $n = 4$  时

$$
\left| R _ {4} \right| <   \frac {1}{\sqrt {\pi}} \cdot \frac {1}{2 ^ {8} \cdot 9 \cdot 4 !} = \frac {1}{\sqrt {\pi}} \times \frac {1}{5 5 2 9 6} <   1 0 ^ {- 4},
$$

因此，可取级数的前4项作为积分的近似值：

$$
\begin{array}{l} \frac {2}{\sqrt {\pi}} \int_ {0} ^ {\frac {1}{2}} \mathrm {e} ^ {- x ^ {2}} \mathrm {d} x \approx \frac {1}{\sqrt {\pi}} \left(1 - \frac {1}{2 ^ {2} \cdot 3} + \frac {1}{2 ^ {4} \cdot 5 \cdot 2 !} - \frac {1}{2 ^ {6} \cdot 7 \cdot 3 !}\right) \\ \approx 0. 5 6 4 1 9 \times (1 - 0. 0 8 3 3 3 + 0. 0 0 6 2 5 - 0. 0 0 0 3 7) \\ \approx 0. 5 2 0 5. \\ \end{array}
$$

积分  $\Phi(a) = \frac{2}{\sqrt{\pi}} \int_{0}^{a} \mathrm{e}^{-x^2} \, \mathrm{d}x$  称为概率积分，有关  $\Phi(a)$  的积分表可以查阅。例11.5.3给出了这个积分表的制作方法。

# 11.5.4 欧拉公式

设有复数项级数

$$
\left(u _ {1} + \mathrm {i} v _ {1}\right) + \left(u _ {2} + \mathrm {i} v _ {2}\right) + \dots + \left(u _ {3} + \mathrm {i} v _ {3}\right) + \dots , \tag {11.5.5}
$$

其中  $u_{n}, v_{n}(n = 1,2,\dots)$  是实数或实函数. 如果实部组成的级数  $\sum_{n=1}^{\infty} u_{n}$  和虚部组成的级数  $\sum_{n=1}^{\infty} v_{n}$  都收敛, 且其和分别为  $u$  和  $v$ , 则称级数 (11.5.5) 收敛且其和为  $u + \mathrm{i}v$ .

如果由级数 (11.5.5) 各项的模构成的级数  $\sum_{n=1}^{\infty} \sqrt{u_n^2 + v_n^2}$  收敛, 则称级数 (11.5.5) 绝对收敛. 当 (11.5.5) 绝对收敛时, 由于

$$
\left| u _ {n} \right| \leqslant \sqrt {u _ {n} ^ {2} + v _ {n} ^ {2}}, \quad \left| v _ {n} \right| \leqslant \sqrt {u _ {n} ^ {2} + v _ {n} ^ {2}} \quad (n = 1, 2, \dots), \tag {11.5.6}
$$

则级数 (11.5.5) 的实部级数  $\sum_{n=1}^{\infty} u_n$  和虚部级数  $\sum_{n=1}^{\infty} v_n$  都绝对收敛, 从而级数 (11.5.5) 也收敛.

利用  $\mathbf{e}^x$  的幂级数展开

$$
\mathrm {e} ^ {x} = 1 + x + \frac {x ^ {2}}{2 !} + \dots + \frac {x ^ {n}}{n !} + \dots , - \infty <   x <   + \infty ,
$$

将  $x$  换成复数  $z$ , 就可以定义复平面上的指数函数  $\mathbf{e}^z$ , 即

$$
e ^ {z} = 1 + z + \frac {z ^ {2}}{2 !} + \dots + \frac {z ^ {n}}{n !} + \dots , \quad | z | <   \infty . \tag {11.5.7}
$$

容易证明级数 (11.5.7) 的右端在整个复平面上绝对收敛. 特别当  $z = \mathrm{i}y$  时, (11.5.7) 式变为

$$
\begin{array}{l} \mathrm {e} ^ {\mathrm {i} y} = 1 + \mathrm {i} y + \frac {1}{2 !} (\mathrm {i} y) ^ {2} + \dots + \frac {1}{n !} (\mathrm {i} y) ^ {n} + \dots \\ = 1 + \mathrm {i} y - \frac {y ^ {2}}{2 !} - \mathrm {i} \frac {y ^ {3}}{3 !} + \frac {y ^ {4}}{4 !} + \mathrm {i} \frac {y ^ {5}}{5 !} - \dots \\ = \left(1 - \frac {y ^ {2}}{2 !} + \frac {y ^ {4}}{4 !} - \dots\right) + \mathrm {i} \left(y - \frac {y ^ {3}}{3 !} + \frac {y ^ {5}}{5 !} - \dots\right) \\ = \cos y + i \sin y, \\ \end{array}
$$

或

$$
\mathrm {e} ^ {\mathrm {i} x} = \cos x + \mathrm {i} \sin x. \tag {11.5.8}
$$

这就是有名的欧拉 (Euler) 公式

利用公式 (11.5.8), 复数  $z$  可以表示为指数形式

$$
z = r \left(\cos \theta + \mathrm {i} \sin \theta\right) = r \mathrm {e} ^ {\mathrm {i} \theta}, \tag {11.5.9}
$$

其中  $r^{\cdot} = |z|$  是复数的模,  $\theta = \arg z$  是  $z$  的主辐角. 用  $-x$  代  $x$ , 公式 (11.5.8) 变为

$$
e ^ {- i x} = \cos x - i \sin x. \tag {11.5.10}
$$

从 (11.5.8), (11.5.10) 两式可得

$$
\cos x = \frac {\mathrm {e} ^ {\mathrm {i} x} + \mathrm {e} ^ {- \mathrm {i} x}}{2}, \quad \sin x = \frac {\mathrm {e} ^ {\mathrm {i} x} - \mathrm {e} ^ {- \mathrm {i} x}}{2 \mathrm {i}}.
$$

利用幂级数的乘法, 有

$$
\mathrm {e} ^ {z _ {1} + z _ {2}} = \mathrm {e} ^ {z _ {1}} \mathrm {e} ^ {z _ {2}},
$$

于是

$$
\mathrm {e} ^ {z} = \mathrm {e} ^ {x + \mathrm {i} y} = \mathrm {e} ^ {x} \mathrm {e} ^ {\mathrm {i} y} = \mathrm {e} ^ {x} (\cos y + \mathrm {i} \sin y).
$$

# 习题 11.5

1. 用间接法求下列函数在点  $x = 0$  处的幂级数展开式：

(1)  $f(x) = \mathrm{e}^{2x}$

(2)  $f(x) = \mathrm{sh}x$

(3)  $f(x) = \ln (3 + x)$

(4)  $f(x) = \sin^2 x$

(5)  $f(x) = \arctan x$ ;

(6)  $f(x) = \frac{1}{(1 + x)^2} \quad (x \neq -1)$ ;

(7)  $f(x) = \frac{x}{\sqrt{1 + x^2}}$

(8)  $f(x) = \int_0^x\frac{\arctan t}{t}\mathrm{d}t.$

2. 求下列函数在指定点处的幂级数展开式：

(1)  $f(x) = \frac{1}{x}$ , 在  $x = 3$  处;

(2)  $f(x) = \cos x$  ，在  $x = -\frac{\pi}{3}$  处；

(3)  $f(x) = \frac{1}{x^2 + 3x + 2}$ , 在  $x = -4$  处;

(4)  $f(x) = \sqrt{x^3}$ , 在  $x = 1$  处.

3. 利用幂级数展开, 求近似值 (精确到 0.0001):

(1)  $\sqrt{\mathsf{e}}$

(2)  $\cos 5^{\circ}$ ;

(3) ln 3;

(4)  $\sqrt[3]{500}$ ;

(5)  $\int_0^1\frac{\sin t}{t}\mathrm{d}t;$

(6)  $\int_0^{\frac{1}{2}}\frac{1}{1 + x^4}\mathrm{d}x.$

# 11.6 傅里叶级数

在前面讨论函数的幂级数展开时知道, 一个函数能够展开成幂级数要求是很高的, 如任意阶可导, 余项随  $n$  增大趋于零等. 如果函数没有这么好的性质, 我们还是希望能够用一些熟知的函数组成的级数来表示该函数; 这就是本节要讨论的傅里叶级数, 即将一个周期函数展开成三角函数级数. 傅里叶级数在物理学中有非常重要的应用.

# 11.6.1 三角级数, 三角函数系的正交性

在物理学中常常要研究一些非正弦函数的周期函数, 如电子技术中常用矩形波, 反映的是一种复杂的周期运动. 下面讨论复杂的周期函数在什么情况下能展开成三角函数组成的级数 (简称三角级数).

三角级数的一般形式是

$$
\frac {a _ {0}}{2} + \sum_ {n = 1} ^ {\infty} \left(a _ {n} \cos n x + b _ {n} \sin n x\right). \tag {11.6.1}
$$

显然, 如果三角级数 (11.6.1) 收敛, 其和函数也是周期函数. 反过来, 一个周期函数  $f(x)$  是否能展开成三角级数? 如果能够展开成三角级数, 如何由  $f(x)$  确定系数  $a_{n}, b_{n}$ , 这些系数确定后, 三角级数是否一定都收敛于  $f(x)$  呢? 下面我们来一一解决这些问题.

首先介绍三角函数系的正交性

三角函数系

$$
1, \cos x, \sin x, \cos 2 x, \sin 2 x; \dots , \cos n x, \sin n x, \dots \tag {11.6.2}
$$

有两个重要的性质：

(1) 每一个函数自身平方在长度为  $2\pi$  的区间上的积分为正；

(2) 任何两个不同函数的乘积在长度为  $2\pi$  的区间上积分为零. 具有这两个性质的函数系通常称为在所述区间上具有正交性.

不失一般性, 在区间  $[- \pi, \pi]$  上对三角函数系验证上述两个性质.

$$
\int_ {- \pi} ^ {\pi} 1 ^ {2} d x = 2 \pi \neq 0,
$$

$$
\int_ {- \pi} ^ {\pi} \sin^ {2} k x \mathrm {d} x = \int_ {- \pi} ^ {\pi} \cos^ {2} k x \mathrm {d} x = \pi \neq 0 (k = 1, 2, \dots),
$$

$$
\begin{array}{l} \int_ {- \pi} ^ {\pi} \cos k x \cdot \cos l x d x = \frac {1}{2} \int_ {- \pi} ^ {\pi} [ \cos (k + l) x + \cos (k - l) x ] d x \\ = \frac {1}{2} \left[ \frac {\sin (k + l) x}{k + l} + \frac {\sin (k - l) x}{k - l} \right] \Bigg | _ {- \pi} ^ {\pi} \\ = 0 \quad (k, l = 1, 2, 3, \dots , k \neq l). \\ \end{array}
$$

类似可得

$$
\int_ {- \pi} ^ {\pi} \sin k x \cdot \cos l x d x = 0 \quad (k, l = 1, 2, 3, \dots),
$$

$$
\int_ {- \pi} ^ {\pi} \sin k x \cdot \sin l x d x = 0 \quad (k, l = 1, 2, 3, \dots , k \neq l),
$$

所以三角函数系 (11.6.2) 是正交的

# 11.6.2 周期为  $2\pi$  的函数的傅里叶级数

设  $f(x)$  是周期为  $2\pi$  的周期函数，且能展开成三角级数：

$$
f (x) = \frac {a _ {0}}{2} + \sum_ {n = 1} ^ {\infty} \left(a _ {n} \cos n x + b _ {n} \sin n x\right). \tag {11.6.3}
$$

如果三角级数 (11.6.3) 可以逐项积分, 于是有

$$
\int_ {- \pi} ^ {\pi} f (x) d x = \int_ {- \pi} ^ {\pi} \frac {a _ {0}}{2} d x + \sum_ {n = 1} ^ {\infty} \int_ {- \pi} ^ {\pi} \left(a _ {n} \cos n x + b _ {n} \sin n x\right) d x = \pi a _ {0},
$$

所以

$$
a _ {0} = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f (x) \mathrm {d} x. \tag {11.6.4}
$$

用  $\cos nx$  乘(11.6.1)式两端,再从  $-\pi$  到  $\pi$  逐项积分可得

$$
\begin{array}{l} \int_ {- \pi} ^ {\pi} f (x) \cos n x \mathrm {d} x = \int_ {- \pi} ^ {\pi} \frac {a _ {0}}{2} \cos n x \mathrm {d} x + \sum_ {k = 1} ^ {\infty} \int_ {- \pi} ^ {\pi} \left(a _ {k} \cos k x + b _ {k} \sin k x\right) \cos n x \mathrm {d} x \\ = \pi a _ {n}, \\ \end{array}
$$

所以

$$
a _ {n} = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f (x) \cos n x d x. \tag {11.6.5}
$$

类似可得

$$
b _ {n} = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f (x) \sin n x \mathrm {d} x. \tag {11.6.6}
$$

公式 (11.6.4) 可以看作公式 (11.6.5) 当  $n = 0$  时的特殊情形

由公式 (11.6.4)~(11.6.6) 所确定的实数  $a_{n}, b_{n}$  称为函数  $f(x)$  的傅里叶系数. 将这些系数代入 (11.6.3) 式右端所得的三角级数称为函数  $f(x)$  的傅里叶级数, 记作

$$
f (x) \sim \frac {a _ {0}}{2} + \sum_ {n = 1} ^ {\infty} \left(a _ {n} \cos n x + b _ {n} \sin n x\right).
$$

以上的计算过程中有很多假定，首先假定所给函数可以展开成三角级数，其次假定级数可以逐项积分，但这些假定是否合理现在尚且不知，是我们要解决的重要的问题。下面定理给出了这个问题的一个重要结论。

定理11.6.1（收敛定理）设以  $2\pi$  为周期的函数  $f(x)$  在区间  $[- \pi, \pi]$  上满足下列条件：

(1) 连续或只有有限个第一类间断点;

(2) 最多只有有限个极值点.

则  $f(x)$  的傅里叶级数收敛, 而且当  $x$  是  $f(x)$  的连续点时, 级数收敛于  $f(x)$ ; 当  $x$  是  $f(x)$  的间断点时, 级数收敛于  $\frac{1}{2} [f(x - 0) + f(x + 0)]$ .

证明略去.

德国数学家狄利克雷 (G. L. Dirichlet) 首先提出了这个定理并给出了严格的证明, 因此定理中所述的条件常称为狄利克雷条件.

例11.6.1 设  $f(x)$  是周期为  $2\pi$  的周期函数, 其在  $[- \pi, \pi]$  上的表达式为 (图11.1)

$$
f (x) = \left\{ \begin{array}{l l} - \frac {\pi}{4}, & - \pi \leqslant x \leqslant 0, \\ \frac {\pi}{4}, & 0 <   x <   \pi , \end{array} \right.
$$

试将  $f(x)$  展开成傅里叶级数

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/f83657f2ce03dd030b5e63edd17a2f3f92a39d19740f41fc5280d9576c304f96.jpg)



图11.1


解  $a_0 = \frac{1}{\pi}\int_{-\pi}^{\pi}f(x)\mathrm{d}x = \frac{1}{\pi}\left[\int_{-\pi}^{0}\left(-\frac{\pi}{4}\right)\mathrm{d}x + \int_{0}^{\pi}\frac{\pi}{4}\mathrm{d}x\right] = 0,$

$$
a _ {n} = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f (x) \cos n x \mathrm {d} x = \frac {1}{\pi} \left[ \int_ {- \pi} ^ {0} \left(- \frac {\pi}{4}\right) \cos n x \mathrm {d} x + \int_ {0} ^ {\pi} \frac {\pi}{4} \cos n x \mathrm {d} x \right] = 0
$$

$$
\begin{array}{l} b _ {n} = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f (x) \sin n x \mathrm {d} x = \frac {1}{\pi} \left[ \int_ {- \pi} ^ {0} \left(- \frac {\pi}{4}\right) \sin n x \mathrm {d} x + \int_ {0} ^ {\pi} \frac {\pi}{4} \sin n x \mathrm {d} x \right] \\ = \frac {1}{4} \left(\left. \frac {1}{n} \cos n x \right| _ {- \pi} ^ {0} - \left. \frac {1}{n} \cos n x \right| _ {0} ^ {\pi}\right) = \frac {1}{2 n} (1 - \cos n \pi) \\ = \left\{ \begin{array}{l l} \frac {1}{n}, & n = 1, 3, 5, \dots , \\ 0, & n = 2, 4, 6, \dots , \end{array} \right. \\ \end{array}
$$

故

$$
f (x) \sim \sin x + \frac {1}{3} \sin 3 x + \frac {1}{5} \sin 5 x + \dots + \frac {1}{2 n - 1} \sin (2 n - 1) x + \dots .
$$

根据收敛定理, 知  $f(x)$  的傅里叶级数在  $x \neq k\pi$  ( $k = 0, \pm 1, \dots$ ) 处收敛于  $f(x)$ , 在  $x = k\pi$  ( $k = 0, \pm 1, \dots$ ) 处, 收敛于 0.

例11.6.2 将示波器、电视和雷达中扫描用的周期为  $2\pi$  的锯齿波的波形函数 (图11.2) 展开成傅里叶级数.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/04e31f878402a3e52cfdc4f40e2b77b0d7ea343604ec895072101b10dc1d8c2c.jpg)



图11.2


解 锯齿波函数在  $[0,2\pi)$  内的表达式为  $f(x) = \frac{Ax}{2\pi}$ ，所以

$$
\begin{array}{l} a _ {0} = \frac {1}{\pi} \int_ {0} ^ {2 \pi} \frac {A x}{2 \pi} \mathrm {d} x = A, \\ a _ {n} = \frac {1}{\pi} \int_ {0} ^ {2 \pi} \frac {A x}{2 \pi} \cos n x \mathrm {d} x = 0 (n = 1, 2, \dots), \\ b _ {n} = \frac {1}{\pi} \int_ {0} ^ {2 \pi} \frac {A x}{2 \pi} \sin n x \mathrm {d} x = - \frac {A}{n \pi} (n = 1, 2, \dots), \\ \end{array}
$$

故

$$
f (x) \sim \frac {A}{2} - \frac {A}{\pi} \sum_ {n = 1} ^ {\infty} \frac {\sin n x}{n}.
$$

根据收敛定理, 当  $x \neq 2k\pi$  ( $k$  为整数) 时,  $f(x)$  的傅里叶级数收敛于  $f(x)$ ; 当  $x = 2k\pi$  ( $k$  为整数) 时, 收敛于  $\frac{A}{2}$ .

如果周期为  $2\pi$  的函数  $f(x)$  是奇函数, 那么  $f(x) \cos nx$  是奇函数,  $f(x) \sin nx$  是偶函数. 根据奇、偶函数在对称区间上的积分性质可知, 此时傅里叶系数为

$$
\begin{array}{l} a _ {n} = 0 \quad (n = 0, 1, 2, \dots), \\ b _ {n} = \frac {2}{\pi} \int_ {0} ^ {\pi} f (x) \sin n x \mathrm {d} x \quad (n = 1, 2, \dots), \\ f (x) \sim \sum_ {n = 1} ^ {\infty} b _ {n} \sin n x, \\ \end{array}
$$

我们将只含正弦项的傅里叶级数称为正弦级数

同样, 当周期为  $2\pi$  的函数  $f(x)$  是偶函数时,

$$
b _ {n} = 0 \quad (n = 1, 2, \dots),
$$

$$
a _ {n} = \frac {2}{\pi} \int_ {0} ^ {\pi} f (x) \cos n x d x \quad (n = 0, 1, 2, \dots),
$$

$$
f (x) \sim \frac {a _ {0}}{2} + \sum_ {n = 1} ^ {\infty} a _ {n} \cos n x,
$$

称只含常数项和余弦项的傅里叶级数为余弦级数

如果函数  $f(x)$  只在区间  $[- \pi, \pi]$  上有定义并满足收敛定理的条件，可将  $f(x)$  周期延拓到整个实数轴上，即在  $(-\infty, +\infty)$  上作周期为  $2\pi$  的函数  $F(x)$ ，使  $F(x)$  在  $[- \pi, \pi)$ （或  $(- \pi, \pi]$ ）上等于  $f(x)$ ，即

$$
F (x) = \left\{ \begin{array}{l l} f (x), & x \in [ - \pi , \pi), \\ f (x - 2 k \pi), & x \in [ (2 k - 1) \pi , (2 k + 1) \pi) \end{array} \right. \quad (k = 0, \pm 1, \pm 2, \dots).
$$

将  $F(x)$  展开成傅里叶级数, 则在  $(- \pi, \pi)$  上, 由于  $F(x) \equiv f(x)$ , 所以  $F(x)$  的傅里叶级数收敛到  $f(x)$ , 并且在区间端点处收敛到  $\frac{1}{2} [f(\pi - 0) + f(-\pi + 0)]$ .

如果函数  $f(x)$  定义在区间  $[0, \pi]$  上且满足收敛定理的条件，那么根据需要可把它展开为正弦级数或者余弦级数。首先在区间  $[- \pi, 0]$  上补充函数  $f(x)$  的定义，得到定义在  $[- \pi, \pi]$  上为奇（偶）函数的  $F(x)$ ，这个过程称为奇（偶）延拓；然后将奇（偶）延拓后的函数  $F(x)$  按前面所讲方法展开成傅里叶级数，该级数必定是正弦（余弦）级数，限制在  $(0, \pi]$  上便是  $f(x)$  的正弦（余弦）级数。

例11.6.3 将函数  $f(x) = \mathrm{e}^{2x}$  在区间  $[0,\pi ]$  上展开为余弦级数

解 先对  $f(x)$  进行偶延拓, 得到  $[- \pi, \pi]$  上的偶函数  $F(x)$ , 于是

$$
\begin{array}{l} a _ {0} = \frac {2}{\pi} \int_ {0} ^ {\pi} \mathrm {e} ^ {2 x} \mathrm {d} x = \left. \frac {2}{\pi} \left(\frac {1}{2} \mathrm {e} ^ {2 x}\right) \right| _ {0} ^ {\pi} = \frac {1}{\pi} \left(\mathrm {e} ^ {2 \pi} - 1\right), \\ a _ {n} = \frac {2}{\pi} \int_ {0} ^ {\pi} \mathrm {e} ^ {2 x} \cos n x \mathrm {d} x = \frac {2}{\pi} \left[ \frac {\mathrm {e} ^ {2 x} (2 \cos n x + n \sin n x)}{2 ^ {2} + n ^ {2}} \right] \Bigg | _ {0} ^ {\pi} \\ = \frac {2}{\pi (4 + n ^ {2})} \left(\mathrm {e} ^ {2 \pi} \cdot 2 \cos n \pi - 2\right), \\ \end{array}
$$

故

$$
\mathrm {e} ^ {2 x} = \frac {1}{2 \pi} (\mathrm {e} ^ {2 \pi} - 1) + \frac {4}{\pi} \sum_ {n = 1} ^ {\infty} \frac {(- 1) ^ {n} \mathrm {e} ^ {2 \pi} - 1}{4 + n ^ {2}} \cos n x, \quad x \in [ 0, \pi ].
$$

注 如果将  $f(x) = \mathrm{e}^{2x}$  作奇延拓, 就可以将其展开成正弦函数

由于展开傅里叶级数只要考虑函数在区间  $[0, 2\pi)$  (或  $(0, 2\pi]$ ) 上的函数值, 因此非周期函数一样能展开成傅里叶级数.

# 11.6.3 周期为  $2l$  的函数的傅里叶级数

对于周期为  $2l$  的函数可以通过变量代换将其转变为周期为  $2\pi$  的函数.

设周期为  $2l$  的函数  $f(x)$  满足收敛定理条件. 作变量替代  $t = \frac{\pi x}{l}$ , 则  $g(t) = f(x) = f\left(\frac{lt}{\pi}\right)$  是周期为  $2\pi$  的函数, 且满足收敛定理条件. 于是

$$
g (t) \sim \frac {a _ {0}}{2} + \sum_ {n = 1} ^ {\infty} \left(a _ {n} \cos n t + b _ {n} \sin n t\right),
$$

其中

$$
a _ {n} = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} g (t) \cos n t \mathrm {d} t \quad (n = 0, 1, 2, \dots),
$$

$$
b _ {n} = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} g (t) \sin n t d t \quad (n = 1, 2, \dots).
$$

用  $t = \frac{\pi x}{l}$  将变量代回  $x$  ，得到

$$
f (x) \sim \frac {a _ {0}}{2} + \sum_ {n = 1} ^ {\infty} \left(a _ {n} \cos \frac {n \pi x}{l} + b _ {n} \sin \frac {n \pi x}{l}\right), \tag {11.6.7}
$$

其中

$$
a _ {n} = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f \left(\frac {l t}{\pi}\right) \cos n t d t = \frac {1}{l} \int_ {- l} ^ {l} f (x) \cos \frac {n \pi x}{l} d x \quad (n = 0, 1, 2, \dots),
$$

$$
b _ {n} = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f \left(\frac {l t}{\pi}\right) \sin n t \mathrm {d} t = \frac {1}{l} \int_ {- l} ^ {l} f (x) \sin \frac {n \pi x}{l} \mathrm {d} x \quad (n = 1, 2, \dots).
$$

(11.6.7)式就是周期为  $2l$  的函数的傅里叶级数

类似于前面的讨论可得, 当  $f(x)$  为奇函数时

$$
a _ {n} = 0 \quad (n = 0, 1, 2, \dots),
$$

$$
b _ {n} = \frac {2}{l} \int_ {0} ^ {l} f (x) \sin {\frac {n \pi x}{l}} \mathrm {d} x \quad (n = 1, 2, \dots).
$$

当  $f(x)$  为偶函数时，

$$
b _ {n} = 0 \quad (n = 1, 2, \dots),
$$

$$
a _ {n} = \frac {2}{l} \int_ {0} ^ {l} f (x) \cos {\frac {n \pi x}{l}} \mathrm {d} x \quad (n = 0, 1, 2, \dots).
$$

例11.6.4 设  $f(x)$  是周期为4的周期函数, 它在  $(-2, 2]$  上的表达式为

$$
f (x) = \left\{ \begin{array}{l l} x + 1, & - 2 <   x \leqslant 0, \\ - x + 1, & 0 \leqslant x \leqslant 2, \end{array} \right.
$$

将  $f(x)$  展开成傅里叶级数

解 这时  $l = 2$  ，因为  $f(x)$  是偶函数，所以

$$
b _ {n} = 0 \quad (n = 1, 2, \dots),
$$

$$
a _ {0} = \frac {2}{2} \int_ {0} ^ {2} (1 - x) \mathrm {d} x = 0,
$$

$$
\begin{array}{l} a _ {n} = \frac {2}{2} \int_ {0} ^ {2} (1 - x) \cos \frac {n \pi x}{2} d x \\ = \left\{ \begin{array}{l l} \frac {8}{(2 k - 1) ^ {2} \pi^ {2}}, & n = 2 k - 1, \\ 0, & n = 2 k \end{array} \right. (k = 1, 2, \dots), \\ \end{array}
$$

于是

$$
f (x) \sim \frac {8}{\pi^ {2}} \sum_ {k = 1} ^ {\infty} \frac {1}{(2 k - 1) ^ {2}} \cos \frac {(2 k - 1) \pi x}{2}.
$$

由于  $f(x)$  是连续函数, 因此  $f(x)$  的傅里叶级数在  $(-2, 2]$  内处处收敛于  $f(x)$ .

如果令  $x = 0$  ，得到

$$
\frac {\pi^ {2}}{8} = \sum_ {k = 1} ^ {\infty} \frac {1}{(2 k - 1) ^ {2}}.
$$

这给出了求圆周率  $\pi$  的一个方法

注 对于定义在区间  $[a, b]$  上的函数, 如果满足收敛定理的条件, 用上述方法同样可以展开成三角级数.

# 习题 11.6

1. 将下列以  $2\pi$  为周期的函数  $f(x)$  展开为傅里叶级数, 如果  $f(x)$  在  $[- \pi, \pi]$  上的表达式为

(1)  $f(x) = |x|$ $(-\pi \leqslant x < \pi)$ ;

(2)  $f(x) = \sin^2 x$ $(-\pi \leqslant x <   \pi)$

(3)  $f(x) = 3x^{2} + 1$ $(-\pi \leqslant x <   \pi)$

(4)  $f(x) = \sin ax$  (a不是整数);

(5)  $f(x) = \mathrm{e}^{2x}$ $(-\pi \leqslant x <   \pi)$

(6)  $f(x) = \left\{ \begin{array}{ll}bx, & -\pi \leqslant x < 0,\\ ax, & 0\leqslant x <   \pi \end{array} \right.$ $(a > b > 0)$

2. 证明周期为  $2\pi$  的函数  $f(x)$  的傅里叶级数的系数为

$$
a _ {n} = \frac {1}{\pi} \int_ {0} ^ {2 \pi} f (x) \cos n x \mathrm {d} x, \quad b _ {n} = \frac {1}{\pi} \int_ {0} ^ {2 \pi} f (x) \sin n x \mathrm {d} x.
$$

3. 求函数  $f(x) = |\sin x|$  的傅里叶展开式, 并求级数  $\sum_{n=1}^{\infty} \frac{1}{4n^2 - 1}$  的和.

4. 将函数  $f(x) = x^{2}$  （ $0 \leqslant x \leqslant \pi$ ）分别展开成正弦级数和余弦级数

5. 将下列各周期函数  $f(x)$  展开成傅里叶级数, 如果  $f(x)$  在一个周期的表达式为

(1)  $f(x) = \left\{ \begin{array}{ll} 1, & 1 < x \leqslant 2, \\ 3 - x, & 2 < x \leqslant 3; \end{array} \right.$

(2)  $f(x) = |x| \quad (-1 < x \leqslant 1)$ ;

(3)  $f(\dot{x}) = \left\{ \begin{array}{ll}x, & 0\leqslant x\leqslant 1,\\ 0, & 1 <   x <   2. \end{array} \right.$

6. 将  $f(x) = \left\{ \begin{array}{ll} x, & 0 \leqslant x \leqslant 1, \\ 1, & 1 < x < 2 \end{array} \right.$  展开为正弦级数和余弦级数

7. 设  $f(x) = \left\{ \begin{array}{ll} -1, & -\pi < x \leqslant 0, \\ 1 + x^2, & 0 < x \leqslant \pi, \end{array} \right.$ $f(x)$  为以  $2\pi$  为周期的傅里叶级数在  $x = \pi$  处收敛于  $A$ , 求  $A$  的值.

8. 设  $f(x) = x^{2}$ ,  $S(x) = \sum_{n=1}^{\infty} b_{n} \sin n\pi x$ $(- \infty < x < +\infty)$ , 其中

$$
b _ {n} = 2 \int_ {0} ^ {1} f (x) \sin n \pi x \mathrm {d} x, \quad n = 1, 2, 3, \dots ,
$$

求  $S\left(-\frac{1}{2}\right)$

# 第11章总练习题

1. 判别下列正项级数的敛散性：

(1)  $\sum_{n = 2}^{\infty}\frac{1}{\ln^2n};$

(2)  $\sum_{n = 1}^{\infty}\frac{1}{n\sqrt[n]{n}};$

(3)  $\sum_{n = 1}^{\infty}\frac{n^{s}}{a^{n}} (a > 1,s > 1);$

(4)  $\sum_{n = 1}^{\infty}\frac{n^n}{(n!)^2};$

(5)  $\sum_{n=1}^{\infty} \frac{n \cos^2 \frac{n\pi}{3}}{2^n}$ .

2. 设正项级数  $\sum_{n=1}^{\infty} u_n, \sum_{n=1}^{\infty} v_n$  都收敛，试证级数  $\sum_{n=1}^{\infty} (u_n + v_n)^2$  也收敛

3. 判别下列级数的敛散性 (指出绝对收敛、条件收敛或发散):

(1)  $\sum_{n = 1}^{\infty}\frac{(-1)^n}{n^p};$

(2)  $\sum_{n = 1}^{\infty}\frac{n^{10}}{(-3)^n};$

(3)  $\sum_{n=1}^{\infty} (-1)^{n} \ln \frac{n+1}{\dot{n}}$ ;

(4)  $\sum_{n=1}^{\infty}(-1)^{n}\frac{(n+1)!}{n^{n+1}}$ .

4. 求下列幂级数的收敛域：

(1)  $\sum_{n = 1}^{\infty}\frac{x^{2n}}{(2n - 1)!};$

(2)  $\sum_{n = 1}^{\infty}\frac{(x + 4)^n}{n};$

(3)  $\sum_{n = 1}^{\infty}\frac{3^n + 5^n}{n} x^n;$

(4)  $\sum_{n = 0}^{\infty}10^{n}(x - 1)^{n};$

(5)  $\sum_{n=1}^{\infty}\left(1 + \frac{1}{n}\right)^{n^{2}}x^{n};$

(6)  $\sum_{n=1}^{\infty} \frac{n}{2^n} x^{2n}$ .

5. 求下列幂级数的收敛域并求和函数：

(1)  $\sum_{n = 1}^{\infty}nx^{n + 1}$

(2)  $\sum_{n = 1}^{\infty}ne^{-nx}$

(3)  $\sum_{n = 1}^{\infty}\frac{2n - 1}{2^n} x^{2(n - 1)};$

(4)  $\sum_{n = 1}^{\infty}\frac{x^n}{n(n + 1)}.$

6. 证明等式

$$
\sum_ {n = 1} ^ {\infty} n ^ {2} x ^ {n} = \frac {x + x ^ {2}}{(1 - x) ^ {3}}, \quad | x | <   1.
$$

提示：利用几何级数的求和公式  $\sum_{n=0}^{\infty} x^n = \frac{1}{1 - x}$ 。

7. 求数项级数  $\sum_{n=1}^{\infty} \frac{n^{2}}{n!}$  的和.

8. 求下列函数的幂级数展开：

(1)  $f(x) = \int_0^x\frac{\sin t}{t}\mathrm{d}t,$  在  $x = 0$  处;

(2)  $f(x) = \ln \left(x + \sqrt{1 + x^2}\right)$ , 在  $x = 0$  处;

(3)  $f(x) = \sqrt{x}$ , 在  $x = 4$  处.

9. 将以  $2\pi$  为周期的函数  $f(x)$  展开成傅里叶级数, 其中  $f(x)$  在  $[- \pi, \pi]$  上的表达式为

$$
f (x) = \left\{ \begin{array}{l l} 0, & x \in [ - \pi , 0), \\ \mathrm {e} ^ {x}, & x \in [ 0, \pi). \end{array} \right.
$$

# 第12章 微分方程

在研究自然现象和社会现象，或解决工程技术问题时，往往需要寻求与问题有关的那些变量之间的函数关系。这种函数关系有时可以直接找到，有时却难以找到，而只能根据问题所提供的情况列出含有问题中的未知函数及其导数或微分的关系式，这种关系式就是所谓的“微分方程”。微分方程建立以后，对它进行研究，求出未知函数，就是解微分方程。

本章主要介绍微分方程的一些基本概念和几种常见的微分方程及其解法.

# 12.1 微分方程的概念

下面先通过一些具体的例子来说明微分方程的基本概念

例12.1.1 某市人口统计资料表明, 在没有人员迁入或迁出的情况下, 该市的人口出生率 (即单位时间内出生的人数) 和死亡率 (即单位时间内死亡的人数) 均与总人数成正比, 且它们的比例系数分别为  $m$  (出生率) 和  $n$  (死亡率). 又设某初始时刻的人口数为  $P_{0}$ , 试求人口数  $P$  与时间  $t$  的函数关系  $P(t)$ .

解 在时刻  $t$ , 人口的变化率为  $\frac{\mathrm{d}P}{\mathrm{d}t}$ , 由题意可知,  $P(t)$  应满足关系式

$$
\frac {\mathrm {d} P}{\mathrm {d} t}, = r P (t), \tag {12.1.1}
$$

其中  $r = m - n$  为常数, 表示人口的自然增长率. 另外, 由题设  $P(t)$  还应满足条件

$$
P (0) = P _ {0}. \tag {12.1.2}
$$

不难验证, 函数

$$
P (t) = C \mathrm {e} ^ {r t} \quad (C \text {是 任 意 常 数}) \tag {12.1.3}
$$

满足关系式(12.1.1)，即将(12.1.3)式中的函数代入(12.1.1)后，(12.1.1)式成为恒等式.为满足条件(12.1.2)，可把  $t = 0$  ，  $P(0) = P_0$  同时代入(12.1.3)式，求得  $C = P_{0}$  于是所求的函数关系为

$$
P (t) = P _ {0} \mathrm {e} ^ {r t}. \tag {12.1.4}
$$

例12.1.2 一质量为  $m$  的物体只受重力的作用, 从静止开始自由下落, 求该物体在时刻  $t$  的位移  $s(t)$ .

解 取物体开始下落处为原点, 作  $x$  轴铅直向下. 由于加速度是位移的二阶导数  $s''(t)$ , 因此由牛顿定律知,  $s(t)$  应满足关系式

$$
m \frac {\mathrm {d} ^ {2} s}{\mathrm {d} t ^ {2}} = m g,
$$

即

$$
\frac {\mathrm {d} ^ {2} s}{\mathrm {d} t ^ {2}} = g, \tag {12.1.5}
$$

其中  $g$  是常数. 又因为该物体的初始位移和初速度都为零, 所以  $s(t)$  还需满足条件

$$
s (0) = 0, \tag {12.1.6}
$$

$$
s ^ {\prime} (0) = 0. \tag {12.1.7}
$$

为求  $s(t)$  ，可把(12.1.5)式两边对  $t$  积分两次即得

$$
s ^ {\prime} (t) = \int g \mathrm {d} t = g t + C _ {1},
$$

$$
s (t) = \int \left(g t + C _ {1}\right) \mathrm {d} t = \frac {1}{2} g t ^ {2} + C _ {1} t + C _ {2}, \tag {12.1.8}
$$

其中  $C_1, C_2$  都是任意常数. 把条件 (12.1.6)、(12.1.7) 分别代入上面两式, 得  $C_1 = 0$ ,  $C_2 = 0$ . 于是所求位移

$$
s (t) = \frac {1}{2} g t ^ {2}. \tag {12.1.9}
$$

上述两个例子中的关系式 (12.1.1) 和 (12.1.5) 都含有未知函数的导数, 它们都是微分方程.

定义12.1.1 含有未知函数的导数或微分的等式称为微分方程。当未知函数是一元函数时，称为常微分方程；当未知函数是多元函数时，称为偏微分方程（这时出现在方程中的是未知函数的各阶偏导数）。

本章只讨论常微分方程，在不致混淆的情况下，也称常微分方程为微分方程或方程.

在微分方程中出现的未知函数的导数之最高阶数称为该微分方程的阶. 例如, 例 12.1.1 的方程 (12.1.1) 是一阶微分方程; 例 12.1.2 的方程 (12.1.5) 是二阶微分方程.

一般地,  $n$  阶微分方程的形式为

$$
F (x, y (x), y ^ {\prime} (x), \dots , y ^ {(n)} (x)) = 0,
$$

其中  $x$  是自变量,  $y(x)$  是未知函数. 注意这里的  $y^{(n)}(x)$  必须出现

若函数  $y = \phi(x)$  满足微分方程, 即用  $\phi(x)$  代替微分方程中的未知函数  $y(x)$  后使方程成为恒等式, 则  $y = \phi(x)$  称为微分方程的解.

例如, 例 12.1.1 中的函数 (12.1.3) 和 (12.1.4) 都是微分方程 (12.1.1) 的解; 例 12.1.2 中的函数 (12.1.8) 和 (12.1.9) 都是微分方程 (12.1.5) 的解.

若微分方程的解中含有任意常数, 且所含独立的任意常数的个数与微分方程的阶数相同, 则称这样的解为该方程的通解.

例如, 例 12.1.1 中的函数 (12.1.3) 是方程 (12.1.1) 的通解; 例 12.1.2 中的函数 (12.1.8) 是方程 (12.1.5) 的通解.

由于通解中含有任意常数, 所以它还不能完全确定地反映某客观事物的规律性. 要完全地反映客观事物的规律性, 必须确定这些常数的值. 为此, 要根据问题的实际情况列出未知函数及其导数在某些特殊点上应该满足的条件, 这种条件称为定解条件. 当由定解条件确定了通解中的所有任意常数时, 得到的解称为特解.

例如, 例 12.1.1 中的函数 (12.1.4) 是方程 (12.1.1) 的一个特解; 例 12.1.2 中的函数 (12.1.9) 是方程 (12.1.5) 的一个特解.

定解条件的形式有很多, 其中最基本的一种称为初始条件, 其形式为

$$
y | _ {x = x _ {0}} = y _ {0}, \quad y ^ {\prime} | _ {x = x _ {0}} = y _ {1}, \dots , \quad y ^ {(n - 1)} \bigg | _ {x = x _ {0}} = y _ {n - 1},
$$

其中  $y_0, y_1, \dots, y_{n-1}$  都是已知常数

例如, 例12.1.1中的条件(12.1.2)是方程(12.1.1)的初始条件; 例12.1.2中的条件(12.1.6)，(12.1.7)是方程(12.1.5)的初始条件.

下面讨论一阶微分方程  $F(x,y,y^{\prime}) = 0$  的解的几何意义

因为一阶微分方程的通解含有一个任意常数  $C$ ，所以其通解的形式为

$$
y = \phi (x, C) \quad {\text {或}} \quad \Phi (x, y, C) = 0. \qquad \qquad (*)
$$

对每一确定的  $C, (*)$  式表示平面上的一条曲线，称为微分方程  $F(x,y,y^{\prime}) = 0$  的一条积分曲线.当  $C$  变动时，  $(*)$  式就表示平面上的一族曲线.在这个曲线族中，每一条曲线在其上任意点  $(x,y)$  处的切线斜率  $y^\prime$  都满足方程  $F(x,y,y^{\prime}) = 0.$  这族曲线称为微分方程  $F(x,y,y^{\prime}) = 0$  的积分曲线族.该方程满足初始条件

$$
\left. y \right| _ {x = x _ {0}} = y _ {0}
$$

的特解表示族中过点  $(x_0,y_0)$  的积分曲线

# 习题 12.1

1. 指出下列微分方程的阶数：

(1)  $\frac{\mathrm{dy}}{\mathrm{dx}} = 3x^2 +y;$

(2)  $y^{\prime \prime} + 5y^{\prime} + 6y = \mathrm{e}^{x}\sin x;$

(3)  $yy'' - (y')^2 + (y')^3 = 0$ ;

(4)  $(x + 2y)\mathrm{d}x + (3x + y)\mathrm{d}y = 0;$

(5)  $\frac{\mathrm{d}^4y}{\mathrm{d}x^4} - 2\frac{\mathrm{d}y^2}{\mathrm{d}x^2} + y = x^5 - 3;$

(6)  $y^{3}y^{\prime \prime} + 1 = 0$

2. 验证函数  $y = 2 + C \mathrm{e}^{-x^2}$  (其中  $C$  是任意常数) 是微分方程  $\frac{\mathrm{d}y}{\mathrm{d}x} + 2xy = 4x$  的通解, 并求满足初始条件  $y(0) = 1$  的特解.

3. 验证下列函数都是微分方程  $y'' - 2y' + y = 0$  的解：

(1)  $y = \mathrm{e}^{x}$

(2)  $y = x\mathrm{e}^{x}$

(3)  $y = C_{1} \mathrm{e}^{x} + C_{2} x \mathrm{e}^{x}$  (其中  $C_{1}, C_{2}$  为任意常数).

4. 求下列微分方程的通解：

(1)  $\frac{\mathrm{dy}}{\mathrm{dx}} = 2x$ ;

(2)  $\frac{\mathrm{dy}}{\mathrm{dx}} = \tan x$ ;

(3)  $\frac{\mathrm{d}^2y}{\mathrm{d}x^2} = 6;$

(4)  $\mathrm{e}^x\frac{\mathrm{d}^2y}{\mathrm{d}x^2} +1 = 0.$

5. 求下列微分方程满足所给初始条件的特解：

(1)  $\frac{\mathrm{d}y}{\mathrm{d}x} = \frac{1}{x}, y|_{x=1} = 1;$

(2)  $\frac{\mathrm{d}^2y}{\mathrm{d}x^2} = \sin x + 2, y|_{x=0} = 2, \frac{\mathrm{d}y}{\mathrm{d}x}|_{x=0} = 1.$

6. 已知函数  $y = \mathrm{e}^{rx}$  是微分方程  $y'' + 3y' + 2y = 0$  的解, 求常数  $r$  的值.

7. 已知一条曲线通过坐标原点, 并且在该曲线上任一点  $M(x,y)$  处的切线斜率为  $3x^{2}$ , 求这曲线的方程.

# 12.2 一阶微分方程

设一阶微分方程  $F(x,y,y^{\prime}) = 0$  可以表示为

$$
y ^ {\prime} = f (x, y), \tag {12.2.1}
$$

本节讨论方程(12.2.1)的一些解法.注意方程(12.2.1)也可以写成如下的对称形式：

$$
P (x, y) \mathrm {d} x + Q (x, y) \mathrm {d} y = 0.
$$

在这个方程中, 变量  $x$  与  $y$  对称, 它可以看作是以  $x$  为自变量、 $y$  为未知函数的方程

$$
\frac {\mathrm {d} y}{\mathrm {d} x} = - \frac {P (x , y)}{Q (x , y)}
$$

(这里  $Q(x,y)\neq 0$  ), 同时也可以看作是以  $\mathcal{V}$  为自变量、  $\pmb{x}$  为未知函数的方程

$$
\frac {\mathrm {d} x}{\mathrm {d} y} = - \frac {Q (x , y)}{P (x , y)}
$$

(这里  $P(x,y)\neq 0$

# 12.2.1 可分离变量型微分方程

若一阶微分方程 (12.2.1) 可以写为

$$
\frac {\mathrm {d} y}{\mathrm {d} x} = f (x) g (y), \tag {12.2.2}
$$

则称方程 (12.2.2) 为可分离变量型微分方程, 其中  $f(x)$  和  $g(y)$  分别是  $x, y$  的连续函数.

当  $g(y)\neq 0$  时，方程(12.2.2)可改写为

$$
\frac {\mathrm {d} y}{g (y)} = f (x) \mathrm {d} x, \tag {12.2.3}
$$

即把未知函数  $y$  及其微分  $\mathrm{d}y$  与自变量  $x$  及其微分  $\mathrm{d}x$  分离在等号的两边

若函数  $y = \phi (x)$  是方程(12.2.3)的任意一个解,则  $y = \phi (x)$  满足方程(12.2.3),即

$$
\frac {\phi^ {\prime} (x)}{g [ \phi (x) ]} \mathrm {d} x = \stackrel {.} {f} (x) \mathrm {d} x.
$$

将上式两边积分得

$$
\int \frac {\phi^ {\prime} (x)}{g [ \phi (x) ]} \mathrm {d} x = \int f (x) \mathrm {d} x,
$$

由  $y = \phi (x)$  引进变量  $y$  ，得

$$
\int \frac {1}{g (y)} \mathrm {d} y = \int f (x) \mathrm {d} x.
$$

设  $F(x)$  和  $G(y)$  分别是  $f(x)$  和  $\frac{1}{g(y)}$  的原函数, 于是有

$$
G (y) = F (x) + C. \tag {12.2.4}
$$

因此, 方程 (12.2.2) 或 (12.2.3) 的解满足关系式 (12.2.4). 反之, 若  $y = \phi(x)$  是由关系式 (12.2.4) 所确定的隐函数, 则得恒等式

$$
G (\phi (x)) = F (x) + C.
$$

由隐函数的求导法则, 可得

$$
\dot {\phi} ^ {\prime} (x) = f (x) g (\phi (x)) \quad \text {或} \quad \frac {\mathrm {d} \phi (x)}{g (\phi (x))} = f (x) \mathrm {d} x,
$$

这说明由关系式 (12.2.4) 所确定的隐函数是方程 (12.2.2) 或 (12.2.3) 的解。又由于关系式 (12.2.4) 中含有任意常数，所以 (12.2.4) 式所确定的隐函数是方程 (12.2.2) 或 (12.2.3) 的通解。

可分离变量型方程的这种求解方法称为分离变量法

例12.2.1 求微分方程  $y' = 2x\sqrt{1 - y^2}$  的通解

解 这是可分离变量型微分方程, 分离变量后得

$$
\frac {\mathrm {d} y}{\sqrt {1 - y ^ {2}}} = 2 x \mathrm {d} x \qquad (y \neq \pm 1).
$$

两边分别积分，得

$$
\arcsin y = x ^ {2} + C,
$$

或

$$
y = \sin (x ^ {2} + C).
$$

这就是原方程的通解

注意,  $y = 1$ ,  $y = -1$  也是原方程的解, 这些解并不包含在通解之中. 此例说明通解不一定包含所有的解.

例12.2.2 求微分方程

$$
\frac {\mathrm {d} y}{\mathrm {d} x} = \frac {y}{1 + x ^ {2}} \tag {12.2.5}
$$

的通解和满足初始条件  $y(0) = 1$  的特解

解 方程(12.2.5)是可分离变量型微分方程，分离变量后得

$$
{\frac {\mathrm {d} y}{y}} = {\frac {\mathrm {d} x}{1 + x ^ {2}}} \qquad (y \neq 0),
$$

两边分别积分，得

$$
\ln | y | = \arctan x + C _ {1},
$$

即

$$
| y | = \mathrm {e} ^ {\arctan x + C _ {1}}
$$

或

$$
y = \pm \mathrm {e} ^ {C _ {1}} \mathrm {e} ^ {\arctan x}.
$$

因为  $\pm \mathrm{e}^{C_1}$  仍然是任意常数, 把它记为  $C$ , 便得方程 (12.2.5) 的通解

$$
y = C \mathrm {e} ^ {\arctan x}. \tag {12.2.6}
$$

再把  $y(0) = 1$  代入通解 (12.2.5), 得  $C = 1$ , 于是得所求的特解为

$$
y = \mathrm {e} ^ {\arctan x}.
$$

# 12.2.2 齐次型微分方程

若一阶微分方程 (12.2.1) 可以写为

$$
\frac {\mathrm {d} y}{\mathrm {d} x} = \phi \left(\frac {y}{x}\right), \tag {12.2.7}
$$

其中  $\phi (u)$  为一元连续函数, 则称方程(12.2.7)为一阶齐次型微分方程

为了求解齐次型方程(12.2.7)，引进新的未知函数

$$
u (x) = \frac {y (x)}{x}.
$$

由变换  $y(x) = xu(x)$  得

$$
\frac {\mathrm {d} y}{\mathrm {d} x} = u + x \frac {\mathrm {d} u}{\mathrm {d} x},
$$

代入方程(12.2.7)，得

$$
x \frac {\mathrm {d} u}{\mathrm {d} x} = \phi (u) - u.
$$

这是关于  $u(x)$  的可分离变量型微分方程. 用分离变量法解这个方程以后, 再以  $\frac{y(x)}{x}$  代替  $u(x)$ , 便得到齐次型方程 (12.2.7) 的通解.

例12.2.3 求微分方程  $\frac{\mathrm{dy}}{\mathrm{dx}} = \left(\frac{x}{y}\right)^2 +\frac{y}{x}$  的通解

解 这是齐次型微分方程. 令  $u(x) = \frac{y(x)}{x}$ , 方程可化为

$$
u + x \frac {\mathrm {d} u}{\mathrm {d} x} = u ^ {- 2} + u,
$$

即

$$
x \frac {\mathrm {d} u}{\mathrm {d} x} = u ^ {- 2}.
$$

这是可分离变量型方程，分离变量后得

$$
u ^ {2} \mathrm {d} u = \frac {\mathrm {d} x}{x}.
$$

两边积分，得

$$
u ^ {3} = 3 \ln | x | + C,
$$

其中  $C$  是任意常数. 再以  $u(x) = \frac{y(x)}{x}$  代回, 便得原方程的通解

$$
\left(\frac {y}{x}\right) ^ {3} = 3 \ln | x | + C,
$$

即

$$
y ^ {3} = x ^ {3} (3 \ln | x | + C).
$$

# 12.2.3 可化为齐次型的微分方程

形如

$$
\frac {\mathrm {d} y}{\mathrm {d} x} = \frac {a _ {1} x + b _ {1} y + c _ {1}}{a _ {2} x + b _ {2} y + c _ {2}} \tag {12.2.8}
$$

的方程可以通过变量替换化为齐次型的微分方程，其中  $a_1, a_2, b_1, b_2, c_1, c_2$  都是常数.

(i) 当  $c_{1} = c_{2} = 0$  时, 方程 (12.2.8) 是齐次型微分方程

(ii) 当  $c_{1}, c_{2}$  不同时为零时, 可以通过下列变换把它化为齐次型的微分方程: 令

$$
x = \xi + \alpha , \qquad y = \eta + \beta ,
$$

其中  $\alpha$  和  $\beta$  都是待定的常数, 则方程 (12.2.8) 成为

$$
\frac {\mathrm {d} \eta}{\mathrm {d} \xi} = \frac {a _ {1} \xi + b _ {1} \eta + a _ {1} \alpha + b _ {1} \beta + c _ {1}}{a _ {2} \xi + b _ {2} \eta + a _ {2} \alpha + b _ {2} \beta + c _ {2}}.
$$

如果  $\left| \begin{array}{ll}a_{1} & b_{1}\\ a_{2} & b_{2} \end{array} \right|\neq 0,$  即  $\frac{a_1}{a_2}\neq \frac{b_1}{b_2},$  那么由代数方程组

$$
\left\{ \begin{array}{l l} a _ {1} x + b _ {1} y + c _ {1} = 0, \\ a _ {2} x + b _ {2} y + c _ {2} = 0 \end{array} \right.
$$

可以定出  $\alpha$  和  $\beta$ , 使它们满足上面的代数方程组. 这样方程 (12.2.8) 就化为齐次型微分方程

$$
\frac {\mathrm {d} \eta}{\mathrm {d} \xi} = \frac {a _ {1} \xi + b _ {1} \eta}{a _ {2} \xi + b _ {2} \eta}.
$$

求出这齐次型微分方程的通解后, 再用变量  $\xi = x - \alpha, \eta = y - \beta$  代回, 便得方程 (12.2.8) 的通解.

当  $\left| \begin{array}{ll}a_{1} & b_{1}\\ a_{2} & b_{2} \end{array} \right| = 0,$  即  $\frac{a_1}{a_2} = \frac{b_1}{b_2}$  时，令  $\frac{a_1}{a_2} = \frac{b_1}{b_2} = k,$  则方程(12.2.8）可写为

$$
\frac {\mathrm {d} y}{\mathrm {d} x} = \frac {k (a _ {2} x + b _ {2} y) + c _ {1}}{a _ {2} x + b _ {2} y + c _ {2}} \triangleq f (a _ {2} x + b _ {2} y).
$$

于是令  $u = a_{2}x + b_{2}y$  之后, 方程 (12.2.8) 成为

$$
\frac {\mathrm {d} u}{\mathrm {d} x} = a _ {2} + b _ {2} f (u),
$$

这是可分离变量型微分方程

上述方法也适用于比方程(12.2.8)更一般的如下方程：

$$
\frac {\mathrm {d} y}{\mathrm {d} x} = f \left(\frac {a _ {1} x + b _ {1} y + c _ {1}}{a _ {2} x + b _ {2} y + c _ {2}}\right).
$$

例12.2.4 求解方程

$$
\frac {\mathrm {d} y}{\mathrm {d} x} = \frac {x - y + 1}{x + y - 3}.
$$

解 (1) 求出代数方程组

$$
\left\{ \begin{array}{l l} x - y + 1 = 0, \\ x + y - 3 = 0 \end{array} \right.
$$

的解  $x = 1, y = 2$

(2) 令  $x = \xi + 1, y = \eta + 2$ . 将此代入原方程得

$$
\frac {\mathrm {d} \eta}{\mathrm {d} \xi} = \frac {\xi - \eta}{\xi + \eta}.
$$

再令  $u = \frac{\eta}{\xi}$  ，则

$$
{\frac {\mathrm {d} u}{\mathrm {d} \xi}} = {\frac {1 - 2 u - u ^ {2}}{(1 + u) \xi}}.
$$

这是可分离变量型微分方程, 分离变量, 两边积分得 (设  $u^2 + 2u - 1 \neq 0$ )

$$
\ln \xi^ {2} = - \ln | u ^ {2} + 2 u - 1 | + \tilde {c},
$$

再以  $u = \frac{\eta}{\xi}$  及  $\xi = x - 1, \eta = y - 2$  代回，便得原方程的通解

$$
y ^ {2} + 2 x y - x ^ {2} - 6 y - 2 x = C,
$$

其中  $C$  为任意常数

# 12.2.4 一阶线性微分方程

若一阶微分方程关于未知函数  $y(x)$  及其导数  $y^\prime (x)$  是线性的, 则称此方程为一阶线性微分方程, 它的一般形式为

$$
\frac {\mathrm {d} y}{\mathrm {d} x} + p (x) y = q (x), \tag {12.2.9}
$$

其中  $p(x)$  和  $q(x)$  都是已知的连续函数

当  $q(x)\equiv 0$  时，方程(12.2.9)变为

$$
\frac {\mathrm {d} y}{\mathrm {d} x} + p (x) y = 0, \tag {12.2.10}
$$

方程 (12.2.10) 称为方程 (12.2.9) 所对应的线性齐次方程. 当  $q(x) \neq 0$  时, 方程 (12.2.9) 又称为线性非齐次方程, 习惯上把  $q(x)$  称为方程 (12.2.9) 的非齐次项

# 1. 一阶线性齐次方程的解法

方程 (12.2.10) 实际上是一个可分离变量型方程, 将它分离变量后, 得

$$
\frac {\mathrm {d} y}{y} = - p (x) \mathrm {d} x,
$$

两边积分后得

$$
\ln y = - \int p (x) \mathrm {d} x + \ln C,
$$

其中  $\int p(x)\mathrm{d}x$  是  $p(x)$  的某个确定的原函数.因此，一阶线性齐次方程(12.2.10)的通解为

$$
y = C \mathrm {e} ^ {- \int p (x) \mathrm {d} x}, \tag {12.2.11}
$$

其中  $C$  是任意常数

# 2. 一阶线性非齐次方程的解法

现在我们用所谓的常数变易法来求线性非齐次方程(12.2.9)的通解，该方法是把对应的齐次方程的通解(12.2.11)中的任意常数  $C$  变易成待定函数  $C(x)$ ，即设方程(12.2.9)的解具有形式

$$
y = C (x) \mathrm {e} ^ {- \int p (x) \mathrm {d} x}, \tag {12.2.12}
$$

于是

$$
y ^ {\prime} = C ^ {\prime} (x) \mathrm {e} ^ {- \int p (x) \mathrm {d} x} - p (x) C (x) \mathrm {e} ^ {- \int p (x) \mathrm {d} x}. \tag {12.2.13}
$$

将(12.2.12)和(12.2.13)代入方程(12.2.9)得

$$
C ^ {\prime} (x) \mathrm {e} ^ {- \int p (x) \mathrm {d} x} - p (x) C (x) \mathrm {e} ^ {- \int p (x) \mathrm {d} x} + p (x) C (x) \mathrm {e} ^ {- \int p (x) \mathrm {d} x} = q (x),
$$

即

$$
C ^ {\prime} (x) = q (x) \mathrm {e} ^ {\int p (x) \mathrm {d} x},
$$

两边积分，得

$$
C (x) = \int q (x) \mathrm {e} ^ {\int p (x) \mathrm {d} x} \mathrm {d} x + C,
$$

其中  $\int q(x)\mathrm{e}^{\int p(x)\mathrm{d}x}\mathrm{d}x$  是  $q(x)\mathrm{e}^{\int p(x)\mathrm{d}x}$  的某个确定的原函数.将上式代入(12.2.12),便得线性非齐次方程(12.2.9)的通解

$$
y = \mathrm {e} ^ {- \int p (x) \mathrm {d} x} \left(\int q (x) \mathrm {e} ^ {\int p (x) \mathrm {d} x} \mathrm {d} x + C\right). \tag {12.2.14}
$$

把(12.2.14)写成两项之和

$$
\dot {y} = C \mathrm {e} ^ {- \int p (x) \mathrm {d} x} + \mathrm {e} ^ {- \int p (x) \mathrm {d} x} \int q (x) \mathrm {e} ^ {\int p (x) \mathrm {d} x} \mathrm {d} x.
$$

上式右边第一项是对应的线性齐次方程 (12.2.10) 的通解, 第二项是线性非齐次方程 (12.2.9) 的一个特解 (在 (12.2.9) 的通解 (12.2.14) 中取  $C = 0$  便得到这个特解). 因此, 一阶线性非齐次方程的通解等于它的一个特解与它所对应的齐次方程的通解之和.

例12.2.5 求微分方程  $\frac{\mathrm{dy}}{\mathrm{dx}} - 2xy = 3x^2\mathrm{e}^{x^2}$  的通解

解 这是一阶线性非齐次方程. 先用分离变量法求得对应齐次方程  $\frac{\mathrm{dy}}{\mathrm{dx}} - 2xy = 0$  的通解为

$$
y = C \mathrm {e} ^ {x ^ {2}}.
$$

然后用常数变易法. 把其中的任意常数  $C$  换成待定函数  $C(x)$ , 即令

$$
y = C (x) \mathrm {e} ^ {x ^ {2}}, \tag {12.2.15}
$$

把(12.2.15)式及其导数代入原方程，得

$$
C ^ {\prime} (x) \mathrm {e} ^ {x ^ {2}} + C (x) \mathrm {e} ^ {x ^ {2}} 2 x - 2 x C (x) \mathrm {e} ^ {x ^ {2}} = 3 x ^ {2} \mathrm {e} ^ {x ^ {2}},
$$

即

$$
C ^ {\prime} (x) = 3 x ^ {2}.
$$

两边积分，得

$$
C (x) = x ^ {3} + C.
$$

再把上式代入(12.2.15)式，便得原方程的通解为

$$
y = (x ^ {3} + C) \mathrm {e} ^ {x ^ {2}}.
$$

注意, 这个解也可以直接由公式 (12.2.14) 求得

3. 伯努利 (Bernoulli) 方程

方程

$$
\frac {\mathrm {d} y}{\mathrm {d} x} + p (x) y = q (x) y ^ {\alpha}, \tag {12.2.16}
$$

称为伯努利方程, 其中  $\alpha$  是常数, 且  $\alpha \neq 0,1$ . 注意当  $\alpha = 0$  或  $\alpha = 1$  时, (12.2.16) 是线性方程, 不再是伯努利方程. 尽管伯努利方程不是线性方程, 但通过变量代换, 可以把它化为一阶线性微分方程. 事实上, 在方程 (12.2.16) 两边同乘  $y^{-\alpha}$ , 得

$$
y ^ {- \alpha} \frac {\mathrm {d} y}{\mathrm {d} x} + p (x) y ^ {1 - \alpha} = q (x),
$$

即

$$
\frac {1}{1 - \alpha} \cdot \frac {\mathrm {d}}{\mathrm {d} x} (y ^ {1 - \alpha}) + p (x) y ^ {1 - \alpha} = q (x).
$$

因此, 若令  $z = y^{1 - \alpha}$ , 则得到关于  $z(x)$  的线性方程

$$
\frac {\mathrm {d} z}{\mathrm {d} x} + (1 - \alpha) p (x) _ {!} z = (1 - \alpha) q (x).
$$

对于这个方程, 我们可以利用前面的一阶线性非齐次方程的解法求出它的通解, 并以  $z = y^{1 - \alpha}$  代回, 便得到伯努利方程 (12.2.16) 的通解.

例12.2.6 求微分方程  $4xy\mathrm{d}x + (y - x^2)\mathrm{d}y = 0$  的通解

解 若将  $y$  看成  $x$  的函数, 则方程不是前面所见的类型, 不便求解.

若将  $x$  看成  $y$  的函数, 则原方程可改写为

$$
\frac {\mathrm {d} x}{\mathrm {d} y} - \frac {x}{4 y} = - \frac {1}{4} x ^ {- 1},
$$

这是伯努利方程. 令  $z = x^{2}$ , 则上式可化为线性方程

$$
\frac {\mathrm {d} z}{\mathrm {d} y} - \frac {1}{2 y} z = - \frac {1}{2}.
$$

此线性方程的通解为

$$
z = - y + C y ^ {\frac {1}{2}},
$$

再以  $z = x^{2}$  代回, 便得原方程的通解为

$$
x ^ {2} = - y + C y ^ {\frac {1}{2}}.
$$

# 12.2.5 全微分方程

我们知道，一阶微分方程可以写成

$$
P (x, y) \mathrm {d} x + Q (x, y) \mathrm {d} y = 0 \tag {12.2.17}
$$

的形式, 若它的左边恰好是某个函数  $u(x,y)$  的全微分, 即

$$
\mathrm {d} u (x, y) = P (x, y) \mathrm {d} x + Q (x, y) \mathrm {d} y, \tag {12.2.18}
$$

则称方程 (12.2.17) 为全微分方程. 这里

$$
\frac {\partial u}{\partial x} = P (x, y), \quad \frac {\partial u}{\partial y} = Q (x, y),
$$

而方程(12.2.17)等同于

$$
\mathrm {d} u (x, y) = 0.
$$

由此可知, 全微分方程 (12.2.17) 的通解是方程

$$
u (x, y) = C \quad (\text {其 中} C \text {为 任 意 常 数})
$$

所确定的隐函数

由第二型曲线积分与路径无关的等价条件可知, 当  $P(x,y), Q(x,y)$  在某平面区域  $D$  上具有连续的一阶偏导数时, 方程 (12.2.17) 是全微分方程的充要条件为

$$
\frac {\partial P}{\partial y} = \frac {\partial Q}{\partial x}. \tag {12.2.19}
$$

而且满足 (12.2.18) 的原函数可由积分

$$
u (x, y) = \int_ {x _ {0}} ^ {x} P (x, y _ {0}) \mathrm {d} x + \int_ {y _ {0}} ^ {y} Q (x, y) \mathrm {d} y \tag {12.2.20}
$$

或

$$
u (x, y) = \int_ {y _ {0}} ^ {y} Q \left(x _ {0}, y\right) \mathrm {d} y + \int_ {x _ {0}} ^ {x} P (x, y) \mathrm {d} x \tag {12.2.21}
$$

求得, 其中  $(x_0, y_0)$  为  $D$  中任意选定的点.

例12.2.7 求微分方程  $(2x + \mathrm{e}^{y^2})\mathrm{d}x + (2xy\mathrm{e}^{y^2} - 2y)\mathrm{d}y = 0$  的通解

解 因为

$$
\frac {\partial}{\partial y} (2 x + \mathrm {e} ^ {y ^ {2}}) = 2 y \mathrm {e} ^ {y ^ {2}} = \frac {\partial}{\partial x} (2 x y \mathrm {e} ^ {y ^ {2}} - 2 y),
$$

所以这是全微分方程. 在 (12.2.20) 式中取  $x_0 = y_0 = 0$ , 则

$$
\begin{array}{l} u (x, y) = \int_ {0} ^ {x} (2 x + 1) \mathrm {d} x + \int_ {0} ^ {y} (2 x y \mathrm {e} ^ {y ^ {2}} - 2 y) \mathrm {d} y \\ = x ^ {2} + x + x \mathrm {e} ^ {y ^ {2}} - x - y ^ {2} = x ^ {2} + x \mathrm {e} ^ {y ^ {2}} - y ^ {2}. \\ \end{array}
$$

因此, 原方程的通解为

$$
x ^ {2} + x \mathrm {e} ^ {y ^ {2}} - y ^ {2} = C.
$$

当条件(12.2.19)不满足时，方程(12.2.17)就不是全微分方程.这时如果存在连续可微函数  $\mu = \mu (x,y)$ $(\mu (x,y)\neq 0)$  ，使得

$$
\mu (x, y) M (x, y) \mathrm {d} x + \mu (x, y) N (x, y) \mathrm {d} y = 0 \tag {*}
$$

为全微分方程，亦即存在函数  $v = v(x,y)$  使得

$$
\mathrm {d} v (x, y) = \mu (x, y) M (x, y) \mathrm {d} x + \mu (x, y) N (x, y) \mathrm {d} y,
$$

则称  $\mu (x,y)$  为方程(12.2.17)的积分因子.这时  $v(x,y) = C$  是方程  $(\ast)$  的通解，也是方程(12.2.17)的通解

一般来说, 不容易求到积分因子  $\mu$ . 但是在一些特殊情况下, 可以通过观察得到.

例如, 方程

$$
x \mathrm {d} x + y \mathrm {d} y + \left(x ^ {2} + y ^ {2}\right) x \mathrm {d} x = 0
$$

不是全微分方程. 但是由

$$
\mathrm {d} [ \ln (x ^ {2} + y ^ {2}) + x ^ {2} ] = \frac {x \mathrm {d} x + y \mathrm {d} y}{x ^ {2} + y ^ {2}} + x \mathrm {d} x
$$

知,  $\frac{1}{x^2 + y^2}$  是积分因子. 若方程两边同乘  $\mu(x,y) = \frac{1}{x^2 + y^2}$ , 便得所求方程的通解为

$$
x ^ {2} + \ln (x ^ {2} + y ^ {2}) = C.
$$

本节介绍了一些重要类型的一阶微分方程的求解方法，总结如下：

(1) 可分离变量型微分方程, 若方程分离变量后为  $\dot{g}(y)\mathrm{d}y = f(x)\mathrm{d}x$ , 则两边积分可得它的通解

$$
\int g (y) \mathrm {d} y = \int f (x) \mathrm {d} x + C,
$$

其中  $\int f(x)\mathrm{d}x,\int g(y)\mathrm{d}y$  分别表示  $f(x)$  和  $g(y)$  的一个原函数

(2) 齐次型微分方程  $\frac{\mathrm{d}y}{\mathrm{d}x} = f\left(\frac{y}{x}\right)$ , 可用变量代换  $u = \frac{y}{x}$  化为新未知函数的可分离变量型微分方程, 注意求解后还应再代回原来的变量.

(3) 一阶线性微分方程  $y' + p(x)y = q(x)$ ，可用常数变易法求得它的通解

$$
y = \mathrm {e} ^ {- \int p (x) \mathrm {d} x} \left(\int q (x) \mathrm {e} ^ {\int p (x) \mathrm {d} x} \mathrm {d} x + C\right),
$$

这里积分后取积分常数为零. 在求一阶线性微分方程的通解时, 可以直接使用这个公式, 也可以使用常数变易法求得, 常数变易法以后还有更广泛的应用.

(4) 伯努利方程  $\frac{\mathrm{dy}}{\mathrm{dx}} + p(x)y = q(x)y^{\alpha}$  可通过变量代换  $z = y^{1 - \alpha}$  化为新未知函数的一阶线性微分方程, 注意求解后也要再代回原来的变量.

(5) 对全微分方程  $P(x,y)\mathrm{d}x + Q(x,y)\mathrm{d}y = 0$  ，只要用积分

$$
u (x, y) = \int_ {x _ {0}} ^ {x} P (x, y _ {0}) \mathrm {d} x + \int_ {y _ {0}} ^ {y} Q (x, y) \mathrm {d} y
$$

或

$$
u (x, y) = \int_ {y _ {0}} ^ {y} Q (x _ {0}, y) \mathrm {d} y + \int_ {x _ {0}} ^ {x} P (x, y) \mathrm {d} x
$$

求得  $u(x,y)$  ，就可得全微分方程的通解为  $u(x,y) = C$

# 习题 12.2

1. 用分离变量法求下列微分方程的通解：

(1)  $2y\mathrm{d}x - x\mathrm{d}y = 0;$

(2)  $\tan x\frac{\mathrm{d}y}{\mathrm{d}x} = y\ln y;$

(3)  $2yy' = (1 + y^2)\mathrm{e}^x$

(4)  $\mathrm{e}^x \sin y \, \mathrm{d}x + (1 - \mathrm{e}^x) \cos y \, \mathrm{d}y = 0$ ;

(5)  $y' = \mathrm{e}^{2x + y}$ ;

(6)  $(x^{2} + 1)\frac{\mathrm{d}y}{\mathrm{d}x} -2x = 2xe^{y}$

2. 求下列齐次型微分方程的通解：

(1)  $\frac{\mathrm{d}y}{\mathrm{d}x} = \frac{xy}{x^2 + y^2}$ ;

(2)  $x\frac{\mathrm{dy}}{\mathrm{dx}} - x\mathrm{e}^{\frac{y}{x}} - y - x = 0;$

(3)  $\frac{\mathrm{dy}}{\mathrm{dx}} = \left(\frac{y}{x}\right)^2 +\frac{y}{x};$

(4)  $\frac{\mathrm{dy}}{\mathrm{dx}} = \frac{y - x}{x + 4y}$ ;

(5)  $xyy' = x^2 + y^2$ ;

(6)  $2xy\mathrm{d}x + (y^2 -3x^2)\mathrm{d}y = 0.$

3. 求下列线性微分方程的通解：

(1)  $\frac{\mathrm{dy}}{\mathrm{dx}} - y = \mathrm{e}^x$ ;

(2)  $y^\prime -2y = -2x + 3;$

(3)  $y^\prime +y\sin x = 2xe^{\cos x};$

(4)  $(x + 2)\frac{\mathrm{d}y}{\mathrm{d}x} = 4y + \mathrm{e}^x (x + 2)^6;$

(5)  $\frac{\mathrm{dy}}{\mathrm{dx}} - y\cot x = \sin 2x;$

(6)  $xy' - (x + 2)y = x^3$ .

4. 求下列伯努利方程的通解：

(1)  $\frac{\mathrm{dy}}{\mathrm{dx}} -xy = x^3 y^3;$

(2)  $\frac{\mathrm{dy}}{\mathrm{dx}} -\frac{1}{x} y = x^5 y^{-3};$

(3)  $xy' + 2y = x^3\mathrm{e}^x y^2;$

(4)  $\frac{\mathrm{dy}}{\mathrm{dx}} +\frac{2}{x + 1} y = 3(x + 1)^2 y^{\frac{4}{3}}.$

5. 判别下列方程中哪些是全微分方程，并求全微分方程的通解：

(1)  $(2x + y)\mathrm{d}x + (x + 4y)\mathrm{d}y = 0;$

(2)  $\left(\frac{1}{y}\sin \frac{x}{y} -\frac{y}{x^2}\cos \frac{y}{x}\right)\mathrm{d}x + \left(\frac{1}{x}\cos \frac{y}{x} -\frac{x}{y^2}\sin \frac{x}{y}\right)\mathrm{d}y = 0;$

(3)  $(\mathrm{e}^x + y^2)\mathrm{d}x + 6xy\mathrm{d}y = 0;$

(4)  $y\sin (x + y)\mathrm{d}x + [y\sin (x + y) - \cos (x + y)]\mathrm{d}y = 0.$

6. 求下列微分方程满足所给初始条件的特解：

(1)  $xy' - y \ln y = 0, \quad y|_{x=1} = \mathrm{e};$

(2)  $\frac{\mathrm{dy}}{\mathrm{dx}} = \frac{y}{2x} +\frac{x}{2y},\quad y|_{x = -1} = 2;$

(3)  $\left(x + y\cos \frac{y}{x}\right)\mathrm{d}x - x\cos \frac{y}{x}\mathrm{d}y = 0,\quad y|_{x = 1} = 0;$

(4)  $y' = 2xy + \mathrm{e}^{x^2}\sin x, \quad y|_{x=0} = 1.$

7. 选择适当的方法求下列微分方程的通解：

(1)  $\frac{\mathrm{d}y}{\mathrm{d}x} = \frac{y}{x + y^6}$ ; (2)  $(1 + y^{2})\mathrm{d}x - (xy + x^{3}y)\mathrm{d}y = 0;$

(3)  $(x^{2} - y)\mathrm{d}x + (3y^{2} - x)\mathrm{d}y = 0;$  (4)  $xy^{2}y^{\prime} = x^{3} + y^{3};$

(5)  $xy' = y - x^2y^2$ ; (6)  $y(xy + 1)\mathrm{d}x + \mathrm{d}y = 0$ .

# 12.3 高阶微分方程

# 12.3.1 可降阶的微分方程

二阶以及二阶以上的微分方程称为高阶微分方程. 一般来说, 微分方程的阶数越高, 求解的难度越大. 求解高阶方程的一个常用方法就是降低阶数. 就二阶方程

$$
y ^ {\prime \prime} = f (x, y, y ^ {\prime})
$$

而言, 如果能用变量代换把它化成一阶方程, 那么就可以用前面所讲的方法来求它的解了. 下面对二阶方程的三种容易降阶的情形进行讨论.

# 1.  $y^{\prime \prime} = f(x)$  型微分方程

这类方程的左边是未知函数的二阶导数, 右边只是自变量  $x$  的函数, 只要对方程接连积分两次, 便得到原方程的含有两个任意常数的通解.

例12.3.1 求微分方程  $y'' = \mathrm{e}^{2x} - \sin x$  的通解

解 对所给方程接连积分两次，得

$$
y ^ {\prime} = \frac {1}{2} \mathrm {e} ^ {2 x} + \cos x + C _ {1},
$$

$$
y = \frac {1}{4} \mathrm {e} ^ {2 x} + \sin x + C _ {1} x + C _ {2}.
$$

# 2.  $y^{\prime \prime} = f(x,y^{\prime})$  型微分方程

在这类方程中不显含未知函数  $y$ . 若设  $z(x) = y'$ ，则

$$
y ^ {\prime \prime} = \frac {\mathrm {d} z}{\mathrm {d} x} = z ^ {\prime}.
$$

把这些代入原方程后, 就得到一个关于  $z(x)$  的一阶方程

$$
z ^ {\prime} = f (x, z).
$$

若能求得它的通解

$$
z = \phi (x, C _ {1}),
$$

则又得到关于  $y(x)$  的一阶方程

$$
y ^ {\prime} = \phi (x, C _ {1}),
$$

对它进行积分，便得到原方程的通解

$$
y = \int \phi (x, C _ {1}) \mathrm {d} x + C _ {2}.
$$

例12.3.2 求微分方程  $y^{\prime \prime} - 4y^{\prime} = 3\mathrm{e}^{x}$  的通解

解 所给方程是  $y'' = f(x, y')$  型的. 令  $z = y'$ , 代入方程后, 得

$$
z ^ {\prime} - 4 z = 3 \mathrm {e} ^ {x},
$$

这是关于  $z(x)$  的一阶线性非齐次方程，它的通解为

$$
z = - \mathrm {e} ^ {x} + \bar {C} _ {1} \mathrm {e} ^ {4 x},
$$

即

$$
y ^ {\prime} = - \mathrm {e} ^ {x} + \bar {C} _ {1} \mathrm {e} ^ {4 x}.
$$

两边积分，便得原方程的通解为

$$
y = - \mathrm {e} ^ {x} + C _ {1} \mathrm {e} ^ {4 x} + C _ {2},
$$

其中  $C_1 = \frac{1}{4}\bar{C}_1$

3.  $y^{\prime \prime} = f(y,y^{\prime})$  型微分方程

在这类方程中不显含自变量  $x$ 。为了求出它的解，令  $z(y) = y'$ ，利用复合函数求导法则把  $y''$  表示为  $z$  对  $y$  的导数，即

$$
y ^ {\prime \prime} = \frac {\mathrm {d} z}{\mathrm {d} x} = \frac {\mathrm {d} z}{\mathrm {d} y} \cdot \frac {\mathrm {d} y}{\mathrm {d} x} = \frac {\mathrm {d} z}{\mathrm {d} y} \cdot z,
$$

这样, 原方程就化为关于  $z(y)$  的一阶方程

$$
z \frac {\mathrm {d} z}{\mathrm {d} y} = f (y, z).
$$

若能求得它的通解

$$
z = \phi (y, C _ {1}),
$$

则又得到关于  $y(x)$  的一阶方程

$$
y ^ {\prime} = \phi (y, C _ {1}).
$$

再通过分离变量法就可以求得原方程的通解为

$$
x = \int \frac {\mathrm {d} y}{\phi (y , C _ {1})} + C _ {2}.
$$

例12.3.3 求微分方程  $y'' = 2y^3$  满足初始条件  $y|_{x=1} = 2, y'|_{x=1} = -4$  的特解.

解 所给方程是  $y'' = f(y, y')$  型的. 设  $y' = z$ , 则  $y'' = z \frac{\mathrm{d}z}{\mathrm{d}y}$ , 把这些代入方程并分离变量, 就有

$$
z \mathrm {d} z = 2 y ^ {3} \mathrm {d} y.
$$

两边积分，得

$$
z ^ {2} = y ^ {4} + C _ {1},
$$

即

$$
(y ^ {\prime}) ^ {2} = y ^ {4} + C _ {1}.
$$

把条件  $y|_{x=1} = 2, y'|_{x=1} = -4$  代入上式，得  $C_1 = 0$ . 注意到  $y'|_{x=1} = -4 < 0$ ，于是有

$$
y ^ {\prime} = - y ^ {2}.
$$

再分离变量并两边积分，得

$$
\frac {1}{y} = x + C _ {2}.
$$

再由条件  $y|_{x = 1} = 2$  ，得  $C_2 = -\frac{1}{2}$  因此所求的特解为

$$
y = \frac {2}{2 x - 1}.
$$

# 12.3.2 线性微分方程解的性质

若  $n$  阶微分方程关于未知函数及其各阶导数都是线性的，则称此方程为  $\pmb{n}$  阶线性微分方程，它的一般形式为

$$
y ^ {(n)} + p _ {1} (x) y ^ {(n - 1)} + p _ {2} (x) y ^ {(n - 2)} + \dots + p _ {n} (x) y = q (x), \tag {12.3.1}
$$

其中  $p_1(x), p_2(x), \dots, p_n(x)$  和  $q(x)$  都是已知的连续函数

当  $q(x)\equiv 0$  时，方程(12.3.1)变为

$$
y ^ {(n)} + p _ {1} (x) y ^ {(n - 1)} + p _ {2} (x) y ^ {(n - 2)} + \dots + p _ {n} (x) y = 0, \tag {12.3.2}
$$

方程 (12.3.2) 称为方程 (12.3.1) 所对应的  $n$  阶线性齐次方程. 当  $q(x) \neq 0$  时, 方程 (12.3.1) 又称为  $n$  阶线性非齐次方程, 习惯上把  $q(x)$  称为方程 (12.3.1) 的非齐次项

当  $n = 1$  时, (12.3.1) 就是前面讨论过的一阶线性微分方程; 当  $n = 2$  时, 方程(12.3.1)和(12.3.2)分别成为

$$
y ^ {\prime \prime} + p _ {1} (x) y ^ {\prime} + p _ {2} (x) y = q (x), \tag {12.3.3}
$$

$$
y ^ {\prime \prime} + p _ {1} (x) y ^ {\prime} + p _ {2} (x) y = 0. \tag {12.3.4}
$$

下面讨论二阶线性微分方程的解的一些性质, 这些性质可以推广到  $n$  阶线性微分方程. 关于二阶线性齐次微分方程 (12.3.4) 有如下定理.

定理12.3.1 设  $y_{1}(x)$  与  $y_{2}(x)$  是二阶线性齐次微分方程(12.3.4)的两个特解, 则

$$
y (x) = C _ {1} y _ {1} (x) + C _ {2} y _ {2} (x) \tag {12.3.5}
$$

也是方程 (12.3.4) 的解, 其中  $C_1, C_2$  是两个任意常数

证 由  $y = C_{1}y_{1} + C_{2}y_{2}$  可知，

$$
y ^ {\prime} = C _ {1} y _ {1} ^ {\prime} + C _ {2} y _ {2} ^ {\prime}, \quad y ^ {\prime \prime} = C _ {1} y _ {1} ^ {\prime \prime} + C _ {2} y _ {2} ^ {\prime \prime}.
$$

代入方程 (12.3.4) 的左边, 得

$$
\begin{array}{l} C _ {1} y _ {1} ^ {\prime \prime} + C _ {2} y _ {2} ^ {\prime \prime} + p _ {1} (x) \left(C _ {1} y _ {1} ^ {\prime} + C _ {2} y _ {2} ^ {\prime}\right) + p _ {2} (x) \left(C _ {1} y _ {1} + C _ {2} y _ {2}\right) \\ = C _ {1} \left[ y _ {1} ^ {\prime \prime} + p _ {1} (x) y _ {1} ^ {\prime} + p _ {2} (x) y _ {1} \right] + C _ {2} \left[ y _ {2} ^ {\prime \prime} + p _ {1} (x) y _ {2} ^ {\prime} + p _ {2} (x) y _ {2} \right]. \\ \end{array}
$$

因为  $y_{1}$  和  $y_{2}$  都是方程 (12.3.4) 的解, 所以上式右边方括号中的表达式都恒等于零, 从而整个式子恒等于零, 因此  $y(x) = C_{1}y_{1}(x) + C_{2}y_{2}(x)$  也是方程 (12.3.4) 的解.

从(12.3.5)式的形式上来看，它含有  $C_1, C_2$  两个任意常数，读者自然要问：它是不是方程(12.3.4)的通解？例如，可以直接验证  $y_1 = \mathrm{e}^x$  与  $y_2 = \mathrm{e}^{2x}$  都是二阶线性微分方程

$$
y ^ {\prime \prime} - 3 y ^ {\prime} + 2 y = 0
$$

的解. 由定理12.3.1可知, 对于两个任意常数  $C_1$  和  $C_2$ ,  $y = C_1 \mathrm{e}^x + C_2 \mathrm{e}^{2x}$  一定是方程  $y'' - 3y' + 2y = 0$  的解. 由于这个解中含有两个互相独立的任意常数  $C_1$  和  $C_2$ , 所以  $y = C_1 \mathrm{e}^x + C_2 \mathrm{e}^{2x}$  是这个方程的通解. 然而, 对于这个方程的任意两个解  $y_1, y_2, y = C_1 y_1 + C_2 y_2$  就不一定是方程的通解. 例如, 取方程  $y'' - 3y' + 2y = 0$  的两个解  $y_1 = \mathrm{e}^x$ ,  $y_2 = 2 \mathrm{e}^x$ , 因为

$$
y = C _ {1} y _ {1} + C _ {2} y _ {2} = (C _ {1} + 2 C _ {2}) \mathrm {e} ^ {x},
$$

其中  $(C_1 + 2C_2)$  可以合并为一个任意常数. 所以解  $y(x)$  中不含两个互相独立的任意常数, 因此它不是方程  $y'' - 3y' + 2y = 0$  的通解. 由此可以看出, 当  $y_1(x), y_2(x)$  是二阶齐次线性微分方程 (12.3.4) 的解时, 对于两个任意常数  $C_1, C_2, y = C_1y_1 + C_2y_2$  一定是方程 (12.3.4) 的解, 但不一定是方程 (12.3.4) 的通解.  $y = C_1y_1 + C_2y_2$  是不是方程 (12.3.4) 的通解与函数  $y_1(x), y_2(x)$  有关. 从上面的分析可以看出, 若

$$
y _ {1} (x) \equiv k y _ {2} (x) \quad (k \text {是 常 数}),
$$

则  $y = C_{1}y_{1} + C_{2}y_{2}$  不是方程(12.3.4)的通解 (此时函数  $y_{1}(x), y_{2}(x)$  称为线性相关); 若对任意常数  $k$

$$
y _ {1} (x) \neq k y _ {2} (x)
$$

(此时函数  $y_{1}(x), y_{2}(x)$  称为线性无关), 则  $y = C_{1}y_{1} + C_{2}y_{2}$  中的两个任意常数是独立的, 它们不能合并成一个任意常数, 所以  $y = C_{1}y_{1} + C_{2}y_{2}$  是方程 (12.3.4) 的通解. 一般,  $n$  个函数的线性相关与线性无关的定义叙述如下:

设  $y_{1}(x), y_{2}(x), \dots, y_{n}(x)$  是定义在区间  $I$  上的  $n$  个函数, 若存在不全为零的常数  $k_{1}, k_{2}, \dots, k_{n}$ , 使得在  $I$  上有

$$
k _ {1} y _ {1} (x) + k _ {2} y _ {2} (x) + \dots + k _ {n} y _ {n} (x) \equiv 0,
$$

则称这  $n$  个函数在区间  $I$  上线性相关, 否则称为线性无关. 也就是说, 如果由在区间  $I$  上

$$
k _ {1} y _ {1} (x) + k _ {2} y _ {2} (x) + \dots + k _ {n} y _ {n} (x) \equiv 0,
$$

可得  $k_{1} = k_{2} = \dots = k_{n} = 0$  ，那么这  $\pmb{n}$  个函数在区间  $I$  上线性无关

设  $y_{1}(x), y_{2}(x), \dots, y_{n}(x)$  在区间  $I$  上线性相关, 则存在不全为零的常数  $k_{1}, k_{2}, \dots, k_{n}$ , 使得

$$
k _ {1} y _ {1} (x) + k _ {2} y _ {2} (x) + \dots + k _ {n} y _ {n} (x) = 0,
$$

不妨设  $k_{n}\neq 0$  ，那么

$$
y _ {n} (x) = - \frac {k _ {1}}{k _ {n}} y _ {1} (x) - \frac {k _ {2}}{k _ {n}} y _ {2} (x) - \dots - \frac {k _ {n - 1}}{k _ {n}} y _ {n - 1} (x).
$$

反之, 若  $n$  个函数  $y_{1}(x), y_{2}(x), \dots, y_{n}(x)$  中有一个函数, 如  $y_{n}(x)$ , 可由其他  $n - 1$  个函数的线性组合来表示:

$$
y _ {n} (x) = k _ {1} y _ {1} (x) + k _ {2} y _ {2} (x) + \dots + k _ {n - 1} y _ {n - 1} (x),
$$

其中  $k_{1}, k_{2}, \dots, k_{n-1}$  都是常数，则

$$
k _ {1} y _ {1} (x) + k _ {2} y _ {2} (x) + \dots + k _ {n - 1} y _ {n - 1} (x) + (- 1) y _ {n} = 0,
$$

所以  $y_{1}(x), y_{2}(x), \dots, y_{n}(x)$  在区间  $I$  上线性相关

由此可知,  $n$  个函数线性相关的充要条件是其中一个函数可表示成其他  $n - 1$  个函数的线性组合.

例如, 由  $\cos 2x = \cos^2 x - \sin^2 x$  可知, 函数  $\cos 2x, \sin^2 x, \cos^2 x$  在  $(- \infty, + \infty)$  上线性相关.

又例如, 函数  $1, x, x^{2}, \dots, x^{n-1}$  在  $(- \infty, +\infty)$  上线性无关. 事实上, 若存在常数  $k_{1}, k_{2}, \dots, k_{n}$ , 使得

$$
k _ {1} + k _ {2} x + k _ {3} x ^ {2} + \dots + k _ {n} x ^ {n - 1} = 0,
$$

对  $(- \infty, + \infty)$  内的所有  $x$  都成立, 则根据代数学基本定理,  $n - 1$  次多项式至多只有  $n - 1$  个零点, 可得  $k_{1} = k_{2} = \dots = k_{n} = 0$ . 因此函数  $1, x, x^{2}, \dots, x^{n - 1}$  在  $(- \infty, + \infty)$  上线性无关.

特别对于两个函数来说, 如果一个函数是另一个函数的常数倍, 那么这两个函数线性相关; 否则, 线性无关. 也可以说, 如果两个函数的商恒等于一个常数, 那么这两个函数线性相关; 否则, 线性无关. 因此考察两个函数是否线性相关, 只要看它们的商是否恒等于一个常数.

例如, 上面提到的  $y_{1} = \mathrm{e}^{x}$  与  $y_{2} = 2\mathrm{e}^{x}$ , 因为

$$
\frac {y _ {1}}{y _ {2}} \equiv \text {常 数},
$$

所以  $y_{1} = \mathrm{e}^{x}$  与  $y_{2} = 2\mathrm{e}^{x}$  线性相关; 又如, 对于  $y_{1} = \mathrm{e}^{x}$  与  $y_{2} = \mathrm{e}^{2x}$ , 由于

$$
\frac {y _ {1}}{y _ {2}} = \mathrm {e} ^ {- x},
$$

其中  $\mathrm{e}^{-x}$  不是常数, 因此  $y_{1} = \mathrm{e}^{x}$  与  $y_{2} = \mathrm{e}^{2x}$  线性无关.

有了线性无关的概念以后, 我们有如下关于二阶线性齐次微分方程通解的定理.

定理12.3.2 设  $y_{1}(x)$  和  $y_{2}(x)$  是二阶线性齐次微分方程(12.3.4)的两个线性无关的特解，则

$$
y (x) = C _ {1} y _ {1} (x) + C _ {2} y _ {2} (x)
$$

是方程(12.3.4)的通解,其中  $C_1,C_2$  是任意常数

由定理12.3.2可知，只要求出二阶线性齐次微分方程的两个线性无关的特解，就可以得到该方程的通解

在本章 12.2 节中已经看到, 一阶线性非齐次微分方程的通解是对应的齐次方程的通解加上非齐次方程本身的一个特解. 实际上, 不仅一阶线性非齐次微分方程的通解具有这样的结构, 而且二阶及更高阶的线性非齐次微分方程的通解也具有这样的结构.

定理12.3.3 设  $\tilde{y}(x)$  是二阶线性非齐次方程(12.3.3)的一个特解,  $Y(x) = C_{1}y_{1}(x) + C_{2}y_{2}(x)$  是相应的线性齐次方程(12.3.4)的通解, 则

$$
y (x) = Y (x) + \tilde {y} (x) = C _ {1} y _ {1} (x) + C _ {2} y _ {2} (x) + \tilde {y} (x)
$$

是二阶线性非齐次方程(12.3.3)的通解

证 由定理假设可知

$$
\tilde {y} ^ {\prime \prime} + p _ {1} (x) \tilde {y} ^ {\prime} + p _ {2} (x) \tilde {y} \equiv q (x),
$$

$$
Y ^ {\prime \prime} + p _ {1} (x) Y ^ {\prime} + p _ {2} (x) Y \equiv 0.
$$

把  $y = Y + \tilde{y}$  代入方程(12.3.3)的左边，得

$$
\begin{array}{l} y ^ {\prime \prime} + p _ {1} (x) y ^ {\prime} + p _ {2} (x) y \\ = Y ^ {\prime \prime} + \tilde {y} ^ {\prime \prime} + p _ {1} (x) \left(Y ^ {\prime} + \tilde {y} ^ {\prime}\right) + p _ {2} (x) \left(Y + \tilde {y}\right) \\ = \left[ Y ^ {\prime \prime} + p _ {1} (x) Y ^ {\prime} + p _ {2} (x) Y \right] + \left[ \tilde {y} ^ {\prime \prime} + p _ {1} (x) \tilde {y} ^ {\prime} + p _ {2} (x) \tilde {y} \right] \\ \equiv q (x), \\ \end{array}
$$

所以  $y = Y + \tilde{y}$  是方程(12.3.3)的解．又因为其中含有两个独立的任意常数，所以 $y = Y + \tilde{y}$  是方程(12.3.3)的通解

类似可以证明如下线性微分方程解的叠加原理

定理12.3.4 设  $y_{1}(x), y_{2}(x)$  分别是二阶线性非齐次方程

$$
y ^ {\prime \prime} + p _ {1} (x) y ^ {\prime} + p _ {2} (x) y = q _ {1} (x)
$$

和

$$
y ^ {\prime \prime} + p _ {1} (x) y ^ {\prime} + p _ {2} (x) y = q _ {2} (x)
$$

的解, 则  $y(x) = ay_{1}(x) + by_{2}(x)$  是非齐次方程

$$
y ^ {\prime \prime} + p _ {1} (x) y ^ {\prime} + p _ {2} (x) y = a q _ {1} (x) + b q _ {2} (x)
$$

的解, 其中  $a, b$  是常数

以上结果可以推广到  $n$  阶线性微分方程

定理12.3.1' 设  $y_{1}(x), y_{2}(x), \dots, y_{n}(x)$  是  $n$  阶线性齐次微分方程(12.3.2)的  $n$  个解，则

$$
y (x) = C _ {1} y _ {1} (x) + C _ {2} y _ {2} (x) + \dots + C _ {n} y _ {n} (x) \tag {12.3.6}
$$

也是方程(12.3.2)的解,其中  $C_1,C_2,\dots ,C_n$  是  $\pmb{n}$  个任意常数

定理12.3.2' 设  $y_{1}(x), y_{2}(x), \dots, y_{n}(x)$  是  $n$  阶线性齐次微分方程(12.3.2)的  $n$  个线性无关的特解，则

$$
y (x) = C _ {1} y _ {1} (x) + C _ {2} y _ {2} (x) + \dots + C _ {n} y _ {n} (x)
$$

是方程(12.3.2)的通解,其中  $C_1,C_2,\dots ,C_n$  是任意常数

定理  $12.3.3^{\prime}$  设  $\tilde{y} (x)$  是  $_n$  阶线性非齐次方程(12.3.1)的一个特解，  $Y(x) = C_{1}y_{1}(x) + C_{2}y_{2}(x) + \dots +C_{n}y_{n}(x)$  是相应的线性齐次方程(12.3.2)的通解，则

$$
y (x) = Y (x) + \tilde {y} (x) = C _ {1} y _ {1} (x) + C _ {2} y _ {2} (x) + \dots + C _ {n} y _ {n} (x) + \tilde {y} (x)
$$

是  $n$  阶线性非齐次方程(12.3.1)的通解

定理12.3.4' 设  $y_{1}(x), y_{2}(x)$  分别是  $n$  阶线性非齐次方程

$$
y ^ {(n)} + p _ {1} (x) y ^ {(n - 1)} + p _ {2} (x) y ^ {(n - 2)} + \dots + p _ {n} (x) y = q _ {1} (x)
$$

和

$$
y ^ {(n)} + p _ {1} (x) y ^ {(n - 1)} + p _ {2} (x) y ^ {(n - 2)} + \dots + p _ {n} (x) y = q _ {2} (x)
$$

的解, 则  $y(x) = ay_{1}(x) + by_{2}(x)$  是非齐次方程

$$
y ^ {(n)} + p _ {1} (x) y ^ {(n - 1)} + p _ {2} (x) y ^ {(n - 2)} + \dots + p _ {n} (x) y = a q _ {1} (x) + b q _ {2} (x)
$$

的解, 其中  $a, b$  是常数.

# 12.3.3 二阶常系数线性齐次方程的解

在  $n$  阶线性微分方程 (12.3.2) 中, 若未知函数及其导数的系数都是常数, 即 (12.3.2) 成为

$$
y ^ {(n)} + p _ {1} y ^ {(n - 1)} + p _ {2} y ^ {(n - 2)} + \dots + p _ {n} y = 0, \tag {12.3.7}
$$

其中  $p_1, p_2, \dots, p_n$  都是常数，则称(12.3.7)为  $\pmb{n}$  阶常系数线性齐次微分方程。我们先讨论二阶常系数线性齐次微分方程

$$
y ^ {\prime \prime} + p _ {1} y ^ {\prime} + p _ {2} y = 0. \tag {12.3.8}
$$

由定理12.3.2可知, 若能求得方程(12.3.8)的两个线性无关特解  $y_{1}(x)$  和  $y_{2}(x)$ , 则  $y(x) = C_{1}y_{1}(x) + C_{2}y_{2}(x)$  就是它的通解

对一阶常系数线性齐次微分方程  $y' + p_1y = 0$  来说, 可以用分离变量法求得它的通解  $y = Ce^{-p_1x}$ , 从而得到它的一个特解  $y = \mathrm{e}^{-p_1x}$ . 因此自然想知道, 二阶常系数线性齐次微分方程 (12.3.8) 是否也有指数函数形式的特解? 为此, 我们用指数函数  $y = \mathrm{e}^{rx}$  来尝试, 看是否能够找到适当的常数  $r$ , 使得  $y = \mathrm{e}^{rx}$  满足方程 (12.3.8).

将

$$
y = \mathrm {e} ^ {r x}, \quad y ^ {\prime} = r \mathrm {e} ^ {r x} \quad \text {及} \quad y ^ {\prime \prime} = r ^ {2} \mathrm {e} ^ {r x}
$$

代入方程(12.3.8)，得到

$$
(r ^ {2} + p _ {1} r + p _ {2}) \mathrm {e} ^ {r x} = 0.
$$

因为  $\mathrm{e}^{rx}\neq 0$  ，所以

$$
r ^ {2} + p _ {1} r + p _ {2} = 0. \tag {12.3.9}
$$

因此, 函数  $y = \mathrm{e}^{rx}$  是微分方程 (12.3.8) 解的充要条件为  $r$  是二次代数方程 (12.3.9) 的根. 代数方程 (12.3.9) 称为微分方程 (12.3.8) 的特征方程

由代数学知道, 特征方程 (12.3.9) 有两个根, 分别记为  $r_1$  和  $r_2$ . 它们有三种不同的情形:

1.  $r_1, r_2$  为两个不同的实根

这时  $y_{1} = \mathrm{e}^{r_{1}x}$  和  $y_{2} = \mathrm{e}^{r_{2}x}$  是微分方程(12.3.8)的两个解，并且  $\frac{y_2}{y_1} = \frac{\mathrm{e}^{r_2x}}{\mathrm{e}^{r_1x}} =$ $\mathrm{e}^{(r_2 - r_1)x}$  不是常数，所以它们是线性无关的，因此微分方程(12.3.8)的通解为

$$
y = C _ {1} \mathrm {e} ^ {r _ {1} x} + C _ {2} \mathrm {e} ^ {r _ {2} x}.
$$

2.  $r_1 = r_2 = r$  为两个相同的实根

这时只得到方程(12.3.8)的一个特解

$$
y _ {1} = \mathrm {e} ^ {r x}.
$$

为了得到方程(12.3.8)的通解，还需要找出与  $y_{1}$  线性无关的另一个特解  $y_{2}$ ，这就要求  $\frac{y_2}{y_1}$  不是常数。为此，设

$$
y _ {2} = u (x) \mathrm {e} ^ {r x},
$$

其中  $u(x)$  是一个待定的函数, 则

$$
y _ {2} ^ {\prime} = \left[ u ^ {\prime} (x) + r u (x) \right] e ^ {r x},
$$

$$
y _ {2} ^ {\prime \prime} = \left[ u ^ {\prime \prime} (x) + 2 r u ^ {\prime} (x) + r ^ {2} u (x) \right] e ^ {r x}.
$$

把  $y_{2}, y_{2}^{\prime}$  和  $y_{2}^{\prime \prime}$  代入方程 (12.3.8), 得到

$$
[ u ^ {\prime \prime} (x) + 2 r u ^ {\prime} (x) + r ^ {2} u (x) ] \mathrm {e} ^ {r x} + p _ {1} [ u ^ {\prime} (x) + r u (x) ] \mathrm {e} ^ {r x} + p _ {2} u (x) \mathrm {e} ^ {r x} = 0,
$$

即

$$
u ^ {\prime \prime} (x) + (2 r + p _ {1}) u ^ {\prime} (x) + (r ^ {2} + p _ {1} r + p _ {2}) u (x) = 0.
$$

由于  $r$  是特征方程 (12.3.9) 的重根, 可得  $r^2 + p_1 r + p_2 = 0$ , 而且  $2r + p_1 = 0$ , 所以

$$
u ^ {\prime \prime} (x) = 0.
$$

因此, 只要找一个满足这个条件而且既简单又不是常数的函数即可. 例如, 可取  $u(x) = x$ . 由此可得微分方程 (12.3.8) 的另一个特解

$$
y _ {2} = x \mathrm {e} ^ {r x},
$$

它与  $y_{1} = \mathrm{e}^{rx}$  线性无关. 于是方程 (12.3.8) 的通解为

$$
y = C _ {1} \mathrm {e} ^ {r x} + C _ {2} x \mathrm {e} ^ {r x},
$$

即

$$
y = \left(C _ {1} + C _ {2} x\right) \mathrm {e} ^ {r x}.
$$

3.  $r_{1,2} = \alpha \pm \beta \mathrm{i}$  为一对共轭复根  $(\beta \neq 0)$

这时得到方程(12.3.8)的两个复值函数形式的解

$$
y _ {1} = \mathrm {e} ^ {(\alpha + \mathrm {i} \beta) x} \quad {\text {和}} \quad y _ {2} = \mathrm {e} ^ {(\alpha - \mathrm {i} \beta) x}.
$$

为了得到实值函数形式的解, 利用欧拉公式  $\mathrm{e}^{\mathrm{i}\theta} = \cos \theta +\mathrm{i}\sin \theta$  把  $y_{1},y_{2}$  改写成

$$
\begin{array}{l} y _ {1} = \mathrm {e} ^ {(\alpha + \mathrm {i} \beta) x} = \mathrm {e} ^ {\alpha x} \cdot \mathrm {e} ^ {\mathrm {i} \beta x} = \mathrm {e} ^ {\alpha x} (\cos \beta x + \mathrm {i} \sin \beta x), \\ y _ {2} = \mathrm {e} ^ {(\alpha - \mathrm {i} \beta) x} = \mathrm {e} ^ {\alpha x} \cdot \mathrm {e} ^ {- \mathrm {i} \beta x} = \mathrm {e} ^ {\alpha x} (\cos \beta x - \mathrm {i} \sin \beta x). \\ \end{array}
$$

由线性微分方程解的叠加原理 (定理 12.3.4) 可知

$$
\frac {1}{2} (y _ {1} + y _ {2}) = \mathrm {e} ^ {\alpha x} \cos \beta x \quad \text {和} \quad \frac {1}{2 \mathrm {i}} (y _ {1} - y _ {2}) = \mathrm {e} ^ {\alpha x} \sin \beta x
$$

也是方程 (12.3.8) 的解, 而且由  $\frac{\mathrm{e}^{\alpha x} \cos \beta x}{\mathrm{e}^{\alpha x} \sin \beta x} = \frac{\cos \beta x}{\sin \beta x}$  不是常数知, 它们是线性无关的. 因此方程 (12.3.8) 的通解为

$$
y = C _ {1} \mathrm {e} ^ {\alpha x} \dot {\cos} \beta x + C _ {2} \mathrm {e} ^ {\alpha x} \sin \beta x,
$$

即

$$
y = \mathrm {e} ^ {\alpha x} \left(C _ {1} \cos \beta x + C _ {2} \sin \beta x\right).
$$

例12.3.4 求方程  $y^{\prime \prime} - 2y^{\prime} + y = 0$  的通解

解 所给方程的特征方程为

$$
r ^ {2} - 2 r + 1 = 0,
$$

它的根是  $r_1 = r_2 = 1$  ，于是所求的通解为

$$
y = \mathrm {e} ^ {x} (C _ {1} + C _ {2} x).
$$

例12.3.5 求方程  $y^{\prime \prime} - 4y^{\prime} + 5y = 0$  的通解

解 所给方程的特征方程为

$$
r ^ {2} - 4 r + 5 = 0,
$$

它的根是  $r_{1,2} = 2 \pm \mathrm{i}$ . 于是所求的通解为

$$
y = \mathrm {e} ^ {2 x} \left(C _ {1} \cos x + C _ {2} \sin x\right).
$$

上述方法可以推广到  $n$  阶常系数线性齐次方程

$$
y ^ {(n)} + p _ {1} y ^ {(n - 1)} + p _ {2} y ^ {(n - 2)} + \dots + p _ {n} y = 0,
$$

其中  $p_1, p_2, \dots, p_n$  都是常数，它的特征方程为

$$
r ^ {n} + p _ {1} r ^ {n - 1} + p _ {2} r ^ {n - 2} + \dots + p _ {n} = 0.
$$

由定理  $12.3.2^{\prime}$  可知, 只要求得方程的  $n$  个线性无关的特解, 就可以得到方程的通解. 根据特征方程的  $n$  个根的各种情况, 可以写出相应的  $n$  个线性无关的特解:

(1) 若特征方程有  $n$  个不同的实根  $r_1, r_2, \dots, r_n$ , 则  $\mathrm{e}^{r_1x}, \mathrm{e}^{r_2x}, \dots, \mathrm{e}^{r_nx}$  是  $n$  个线性无关的特解.

(2) 若特征方程的相异实根为  $r_1, r_2, \dots, r_k$ ，重数分别为  $n_1, n_2, \dots, n_k (n_1 + n_2 + \dots + n_k = n)$ ，则

$$
\mathrm {e} ^ {r _ {1} x}, \quad x \mathrm {e} ^ {r _ {1} x}, \quad \dots , \quad x ^ {n _ {1} - 1} \mathrm {e} ^ {r _ {1} x},
$$

$$
\mathrm {e} ^ {r _ {2} x}, \quad x \mathrm {e} ^ {r _ {2} x}, \quad \dots , \quad x ^ {n _ {2} - 1} \mathrm {e} ^ {r _ {2} x},
$$

···

$$
\mathrm {e} ^ {r _ {k} x}, \quad x \mathrm {e} ^ {r _ {k} x}, \quad \dots , \quad x ^ {n _ {k} - 1} \mathrm {e} ^ {r _ {k} x}
$$

是  $n$  个线性无关的特解

(3) 若特征方程相异实根为  $r_1, r_2, \dots, r_k$ , 重数分别为  $n_1, n_2, \dots, n_k$ , 相异复根为  $\alpha_1 \pm \mathrm{i}\beta_1, \alpha_2 \pm \mathrm{i}\beta_2, \dots, \alpha_l \pm \mathrm{i}\beta_l$ , 重数分别为  $m_1, m_2, \dots, m_l$  ( $n_1 + n_2 + \dots + n_k + 2m_1 + 2m_2 + \dots + 2m_l = n$ ), 则

$$
\begin{array}{l} \mathrm {e} ^ {r _ {s} x}, \quad x \mathrm {e} ^ {r _ {s} x}, \quad \dots , \quad x ^ {n _ {s} - 1} \mathrm {e} ^ {r _ {s} x} \quad (s = 1, 2, \dots , k), \\ \mathrm {e} ^ {\alpha_ {j} x} \cos \beta_ {j} x, \quad x \mathrm {e} ^ {\alpha_ {j} x} \cos \beta_ {j} x, \quad \dots , \quad x ^ {m _ {j} - 1} \mathrm {e} ^ {\alpha_ {j} x} \cos \beta_ {j} x, \\ \mathrm {e} ^ {\alpha_ {j} x} \sin \beta_ {j} x, \quad x \mathrm {e} ^ {\alpha_ {j} x} \sin \beta_ {j} x, \quad \dots , \quad x ^ {m _ {j} - 1} \mathrm {e} ^ {\alpha_ {j} x} \sin \beta_ {j} x \quad (j = 1, 2, \dots , l) \\ \end{array}
$$

是  $n$  个线性无关的特解

例12.3.6 求方程  $y^{(4)} - 2y^{\prime \prime \prime} + y^{\prime \prime} = 0$  的通解

解 所给方程的特征方程为

$$
r ^ {4} - 2 r ^ {3} + r ^ {2} = 0,
$$

它的根是  $r_1 = r_2 = 1$  ，  $r_3 = r_4 = 0$  .于是所求的通解为

$$
y = C _ {1} \mathrm {e} ^ {x} + C _ {2} x \mathrm {e} ^ {x} + C _ {3} + C _ {4} x.
$$

例12.3.7 求方程  $y^{(4)} + 5y'' - 36y = 0$  的通解

解 所给方程的特征方程为

$$
r ^ {4} + 5 r ^ {2} - 3 6 = 0,
$$

它的根是  $r_1 = 2, r_2 = -2, r_{3,4} = \pm 3\mathrm{i}$ . 于是所求的通解为

$$
y = C _ {1} \mathrm {e} ^ {2 x} + C _ {2} \mathrm {e} ^ {- 2 x} + C _ {3} \cos 3 x + C _ {4} \sin 3 x.
$$

# 12.3.4 二阶常系数线性非齐次方程的解

$n$  阶常系数线性非齐次微分方程的一般形式为

$$
y ^ {(n)} + p _ {1} y ^ {(n - 1)} + p _ {2} y ^ {(n - 2)} + \dots + p _ {n} y = q (x),
$$

其中  $p_1, p_2, \dots, p_n$  都是常数. 同样先讨论二阶常系数线性非齐次微分方程

$$
y ^ {\prime \prime} + p _ {1} y ^ {\prime} + p _ {2} y = q (x). \tag {12.3.10}
$$

由定理12.3.3可知，只要求出相应的齐次方程

$$
y ^ {\prime \prime} + p _ {1} y ^ {\prime} + p _ {2} y = 0
$$

的通解

$$
Y (x) = C _ {1} y _ {1} (x) + C _ {2} y _ {2} (x)
$$

与非齐次方程(12.3.10)的一个特解  $\tilde{y} (x)$  ，把两者相加，即

$$
y = Y (x) + \tilde {y} (x),
$$

就可以得到非齐次方程(12.3.10)的通解

现在我们来介绍当非齐次项  $q(x)$  取两种特殊形式时求  $\tilde{y}(x)$  的方法. 这种方法称为待定系数法, 它的特点是不用积分就可以求出  $\tilde{y}(x)$ .

1.  $q(x) = \mathrm{e}^{\lambda x}P_{m}(x)$  ，其中  $\lambda$  是实数，  $P_{m}(x)$  为  $x$  的  $m$  次实系数多项式，即

$$
P _ {m} (x) = a _ {0} x ^ {m} + a _ {1} x ^ {m - 1} + \dots + a _ {m}.
$$

由一阶线性微分方程解的表达式((12.2.14)式)可知，一阶常系数线性非齐次方程

$$
y ^ {\prime} + p _ {1} y = \mathrm {e} ^ {\lambda x} P _ {m} (x)
$$

有一个特解

$$
\tilde {y} (x) = \mathrm {e} ^ {- p _ {1} x} \int \mathrm {e} ^ {(\lambda + p _ {1}) x} P _ {m} (x) \mathrm {d} x,
$$

这里积分后取积分常数为零. 由不定积分的计算方法知, 当被积函数是指数函数与多项式的乘积时, 运用分部积分法就可求得结果, 其结果也是指数函数与多项式的乘积的形式. 因此多次运用分部积分法后, 得

$$
\tilde {y} (x) = \mathrm {e} ^ {\lambda x} \tilde {Q} (x),
$$

其中  $\tilde{Q}(x)$  是某个多项式. 由此可以猜想二阶非齐次方程 (12.3.10) 的特解也具有形式

$$
\tilde {y} (x) = \mathrm {e} ^ {\lambda x} Q (x),
$$

其中  $Q(x)$  是一个系数待定的多项式. 把  $\tilde{y}(x)$  和它的导数

$$
\tilde {y} ^ {\prime} (x) = \mathrm {e} ^ {\lambda x} [ \lambda Q (x) + Q ^ {\prime} (x) ],
$$

$$
\tilde {y} ^ {\prime \prime} (x) = \mathrm {e} ^ {\lambda x} [ \lambda^ {2} Q (x) + 2 \lambda Q ^ {\prime} (x) + Q ^ {\prime \prime} (x) ]
$$

代入方程(12.3.10)并消去  $\mathrm{e}^{\lambda x}$  ，得

$$
Q ^ {\prime \prime} (x) + (2 \lambda + p _ {1}) Q ^ {\prime} (x) + (\lambda^ {2} + p _ {1} \lambda + p _ {2}) Q (x) = P _ {m} (x). \tag {12.3.11}
$$

(i) 如果  $\lambda$  不是相应齐次方程的特征方程  $r^2 + p_1 r + p_2 = 0$  的根, 即

$$
\lambda^ {2} + p _ {1} \lambda + p _ {2} \neq 0,
$$

由于  $P_{m}(x)$  是一个  $m$  次多项式, 那么要使 (12.3.11) 式成为恒等式,  $Q(x)$  必须是一个  $m$  次多项式:

$$
Q (x) = Q _ {m} (x) = b _ {0} x ^ {m} + b _ {1} x ^ {m - 1} + \cdot \cdot \cdot + b _ {m}.
$$

把它代入(12.3.11)式，比较等式两边  $x$  同次幂的系数，求解  $m + 1$  元一次方程组就可确定  $b_{0}, b_{1}, \dots, b_{m}$  的值，从而得到非齐次方程(12.3.10)的特解为

$$
\tilde {y} (x) = \mathrm {e} ^ {\lambda x} Q _ {m} (x).
$$

(ii) 如果  $\lambda$  是相应齐次方程的特征方程  $r^2 + p_1 r + p_2 = 0$  的单根, 即

$$
\lambda^ {2} + p _ {1} \lambda + p _ {2} = 0, 2 \lambda + p _ {1} \neq 0,
$$

那么 (12.3.11) 式成为

$$
Q ^ {\prime \prime} (x) + (2 \lambda + p _ {1}) Q ^ {\prime} (x) = P _ {m} (x).
$$

要使上式两边恒等,  $Q^{\prime}(x)$  必须是一个  $m$  次多项式. 不妨取

$$
Q (x) = x Q _ {m} (x) = b _ {0} x ^ {m + 1} + b _ {1} x ^ {m} + \dots + b _ {m} x,
$$

并用与 (i) 同样的方法确定其中的系数  $b_{0}, b_{1}, \dots, b_{m}$ , 从而得到非齐次方程 (12.3.10) 的特解为

$$
\tilde {y} (x) = \mathrm {e} ^ {\lambda x} x Q _ {m} (x).
$$

(iii) 如果  $\lambda$  是相应齐次方程的特征方程  $r^2 + p_1 r + p_2 = 0$  的重根, 即

$$
\lambda^ {2} + p _ {1} \lambda + p _ {2} = 0, \quad 2 \lambda + p _ {1} = 0,
$$

那么 (12.3.11) 式成为

$$
Q ^ {\prime \prime} (x) = P _ {m} (x).
$$

要使上式两边恒等,  $Q''(x)$  必须是一个  $m$  次多项式, 不妨取

$$
Q (x) = x ^ {2} Q _ {m} (x) = b _ {0} x ^ {m + 2} + b _ {1} x ^ {m + 1} + \cdot \cdot \cdot + b _ {m} x ^ {2},
$$

并确定其中的系数  $b_{0}, b_{1}, \dots, b_{m}$ , 从而得到非齐次方程 (12.3.10) 的特解为

$$
\tilde {y} (x) = \mathrm {e} ^ {\lambda x} x ^ {2} Q _ {m} (x).
$$

综上所述, 当

$$
q (x) = \mathrm {e} ^ {\lambda x} P _ {m} (x)
$$

时, 二阶常系数线性非齐次方程 (12.3.10) 具有如下形式的特解:

$$
\tilde {y} (x) = \mathrm {e} ^ {\lambda x} x ^ {k} Q _ {m} (x),
$$

其中  $Q_{m}(x)$  是与  $P_{m}(x)$  同次  $(m$  次)的待定多项式, 而  $k$  则依据  $\lambda$  不是特征方程的根、是特征方程的单根或是特征方程的二重根而分别取值为0、1或2.

2.  $q(x) = \mathrm{e}^{\lambda x}[P_l(x)\cos \omega x + P_n(x)\sin \omega x]$ , 其中  $\lambda, \omega (\omega \neq 0)$  是实常数,  $P_{l}(x)$ ,  $P_{n}(x)$  分别是  $l$  次和  $n$  次多项式

由欧拉公式  $\mathrm{e}^{\mathrm{i}\theta} = \cos \theta +\mathrm{i}\sin \theta$  ，可得

$$
\cos \omega x = \frac {\mathrm {e} ^ {\mathrm {i} \omega x} + \mathrm {e} ^ {- \mathrm {i} \omega x}}{2}, \quad \sin \omega x = \frac {\mathrm {e} ^ {\mathrm {i} \omega x} - \mathrm {e} ^ {- \mathrm {i} \omega x}}{2 \mathrm {i}},
$$

所以

$$
\begin{array}{l} q (x) = \mathrm {e} ^ {\lambda x} \left[ P _ {l} (x) \cos \omega x + P _ {n} (x) \sin \omega x \right] \\ = \mathrm {e} ^ {\lambda x} \left[ P _ {l} (x) \frac {\mathrm {e} ^ {\mathrm {i} \omega x} + \mathrm {e} ^ {- \mathrm {i} \omega x}}{2} + P _ {n} (x) \frac {\mathrm {e} ^ {\mathrm {i} \omega x} - \mathrm {e} ^ {- \mathrm {i} \omega x}}{2 \mathrm {i}} \right] \\ = \mathrm {e} ^ {(\lambda + \mathrm {i} \omega) x} \left(\frac {1}{2} P _ {l} (x) + \frac {1}{2 \mathrm {i}} P _ {n} (x)\right) + \mathrm {e} ^ {(\lambda - \mathrm {i} \omega) x} \left(\frac {1}{2} P _ {l} (x) - \frac {1}{2 \mathrm {i}} P _ {n} (x)\right) \\ = \mathrm {e} ^ {(\lambda + \mathrm {i} \omega) x} P (x) + \mathrm {e} ^ {(\lambda - \mathrm {i} \omega) x} \bar {P} (x), \\ \end{array}
$$

其中

$$
P (x) = \frac {1}{2} P _ {l} (x) + \frac {1}{2 i} P _ {n} (x) \quad \text {和} \quad \bar {P} (x) = \frac {1}{2} P _ {l} (x) - \frac {1}{2 i} P _ {n} (x)
$$

是互为共轭的  $m$  次多项式 (即它们的同次幂系数是共轭复数),  $m = \max \{l, n\}$ .

由前面的结果, 方程

$$
y ^ {\prime \prime} + p _ {1} y ^ {\prime} + p _ {2} y = \mathrm {e} ^ {(\lambda + \mathrm {i} \omega) x} P (x)
$$

具有形如

$$
\tilde {y} _ {1} (x) = \mathrm {e} ^ {(\lambda + \mathrm {i} \omega) x} x ^ {k} Q _ {m} (x)
$$

的特解, 其中  $Q_{m}(x)$  是  $m$  次多项式, 而  $k$  则依据  $\lambda + \mathrm{i}\omega$  不是或者是特征方程的根而分别取0或1. 由于函数  $\mathrm{e}^{(\lambda - \mathrm{i}\omega)x}\bar{P}(x)$  是函数  $\mathrm{e}^{(\lambda + \mathrm{i}\omega)x}P(x)$  的共轭函数, 所以  $\tilde{y}_{1}(x)$  的共轭函数  $\tilde{y}_{2}(x) = \mathrm{e}^{(\lambda - \mathrm{i}\omega)x}x^{k}\bar{Q}_{m}(x)$  必然是方程

$$
y ^ {\prime \prime} + p _ {1} y ^ {\prime} + p _ {2} y = \mathrm {e} ^ {(\lambda - \mathrm {i} \omega) x} \bar {P} (x)
$$

的特解, 这里  $\bar{Q}_m(x)$  是与  $Q_{m}(x)$  互为共轭的  $m$  次多项式. 因此由定理12.3.4可知, 函数

$$
\tilde {y} (x) = \mathrm {e} ^ {(\lambda + \mathrm {i} \omega) x} x ^ {k} Q _ {m} (x) + \mathrm {e} ^ {(\lambda - \mathrm {i} \omega) x} x ^ {k} \bar {Q} _ {m} (x)
$$

是方程 (12.3.10) 的特解. 注意, 上式又可以写成

$$
\begin{array}{l} \tilde {y} (x) = \mathrm {e} ^ {\lambda x} x ^ {k} [ \mathrm {e} ^ {\mathrm {i} \omega x} Q _ {m} (x) + \mathrm {e} ^ {- \mathrm {i} \omega x} \bar {Q} _ {m} (x) ] \\ = \mathrm {e} ^ {\lambda x} x ^ {k} \left[ (\cos \omega x + \mathrm {i} \sin \omega x) Q _ {m} (x) + (\cos \omega x - \mathrm {i} \sin \omega x) \bar {Q} _ {m} (x) \right] \\ = \mathrm {e} ^ {\lambda x} x ^ {k} \left[ \left(Q _ {m} (x) + \bar {Q} _ {m} (x)\right) \cos \omega x + \mathrm {i} \left(Q _ {m} (x) - \bar {Q} _ {m} (x)\right) \sin \omega x \right] \\ = \mathrm {e} ^ {\lambda x} x ^ {k} \left[ A _ {m} (x) \cos \omega x + B _ {m} (x) \sin \omega x \right], \\ \end{array}
$$

这里

$$
A _ {m} (x) = Q _ {m} (x) + \bar {Q} _ {m} (x), \quad B _ {m} (x) = \mathrm {i} (Q _ {m} (x) - \bar {Q} _ {m} (x)).
$$

因为  $Q_{m}(x),\bar{Q}_{m}(x)$  是互为共轭的  $m$  次多项式,所以  $A_{m}(x),B_{m}(x)$  是实系数的  $m$  次多项式.因此，二阶常系数线性非齐次方程(12.3.10)具有如下形式的特解：

$$
\tilde {y} (x) = \mathrm {e} ^ {\lambda x} x ^ {k} \left[ A _ {m} (x) \cos \omega x + B _ {m} (x) \sin \omega x \right],
$$

其中  $A_{m}(x), B_{m}(x)$  是  $m$  次的待定多项式,  $m = \max \{l, n\}$ , 而  $k$  则依据  $\lambda + \mathrm{i}\omega$  不是或者是特征方程的根而分别取 0 或 1.

例12.3.8 求方程  $y^{\prime \prime} + 4y^{\prime} + 3y = x - 2$  的通解

解 (1) 相应齐次方程  $y'' + 4y' + 3y = 0$  的特征方程

$$
r ^ {2} + 4 r + 3 = 0
$$

有根  $r_1 = -1, r_2 = -3$ , 所以齐次方程的通解为

$$
Y (x) = C _ {1} \mathrm {e} ^ {- x} + C _ {2} \mathrm {e} ^ {- 3 x}.
$$

(2) 原方程的非齐次项可写为

$$
q (x) = \mathrm {e} ^ {\lambda x} (x - 2),
$$

其中  $\lambda = 0$  不是特征方程的根, 所以应设原方程的特解为

$$
\tilde {y} = b _ {0} x + b _ {1}.
$$

把它代入原方程, 得

$$
3 b _ {0} x + 4 b _ {0} + 3 b _ {1} = x - 2.
$$

令等式两边同次幂项的系数相等，得

$$
\left\{ \begin{array}{l} 3 b _ {0} = 1, \\ 4 b _ {0} + 3 b _ {1} = - 2. \end{array} \right.
$$

由此解得  $b_{0} = \frac{1}{3}, b_{1} = -\frac{10}{9}$ . 因此原方程有一个特解  $\tilde{y} = \frac{1}{3} x - \frac{10}{9}$ , 从而原方程的通解为

$$
y = C _ {1} \mathrm {e} ^ {- x} + C _ {2} \mathrm {e} ^ {- 3 x} + \frac {1}{3} x - \frac {1 0}{9}.
$$

例12.3.9 求方程  $y^{\prime \prime} - y = 4xe^{x}$  的通解

解 (1) 相应齐次方程  $y'' - y = 0$  的特征方程

$$
r ^ {2} - 1 = 0
$$

有根  $r_1 = 1, r_2 = -1$ ，所以齐次方程的通解为

$$
Y (x) = C _ {1} \mathrm {e} ^ {x} + C _ {2} \mathrm {e} ^ {- x}.
$$

(2) 原方程的非齐次项可写为

$$
q (x) = \mathrm {e} ^ {\lambda x} P _ {m} (x),
$$

其中  $\lambda = 1$  是特征方程的单根,  $P_{m}(x) = 4x$  是一次多项式, 所以应设原方程的特解为

$$
\tilde {y} = x \left(b _ {0} x + b _ {1}\right) \mathrm {e} ^ {x}.
$$

把它代入原方程, 得

$$
\mathrm {e} ^ {x} \left[ b _ {0} x ^ {2} + (b _ {1} + 4 b _ {0}) x + 2 b _ {1} + 2 b _ {0} \right] - (b _ {0} x ^ {2} + b _ {1} x) \mathrm {e} ^ {x} = 4 x \mathrm {e} ^ {x}.
$$

经整理, 得

$$
4 b _ {0} x + 2 b _ {0} + 2 b _ {1} = 4 x.
$$

令等式两边同次幂项的系数相等, 得

$$
\left\{ \begin{array}{l} 4 b _ {0} = 4, \\ 2 b _ {0} + 2 b _ {1} = 0. \end{array} \right.
$$

由此解得  $b_{0} = 1, b_{1} = -1$ . 因此原方程有一个特解  $\tilde{y} = x(x - 1)\mathrm{e}^{x}$ , 从而原方程的通解为

$$
y = C _ {1} \mathrm {e} ^ {x} + C _ {2} \mathrm {e} ^ {- x} + x (x - 1) \mathrm {e} ^ {x}.
$$

例12.3.10 求方程  $y^{\prime \prime} - 2y^{\prime} + 5y = \mathrm{e}^{x}\sin 2x$  的通解

解 (1) 相应齐次方程  $y'' - 2y' + 5y = 0$  的特征方程

$$
r ^ {2} - 2 r + 5 = 0
$$

有根  $r_{1,2} = 1 \pm 2\mathrm{i}$ , 所以齐次方程的通解为

$$
Y (x) = \mathrm {e} ^ {x} \left(C _ {1} \cos 2 x + C _ {2} \sin 2 x\right).
$$

(2) 原方程的非齐次项可写为

$$
\mathrm {e} ^ {\lambda x} \left[ P _ {l} (x) \cos \omega x + P _ {n} (x) \sin \omega x \right],
$$

其中  $\lambda = 1, \omega = 2, P_l(x) = 0, P_n(x) = 1, \lambda + \omega \mathrm{i} = 1 + 2\mathrm{i}$  是特征方程的根，所以应设原方程的特解为

$$
\tilde {y} = x \mathrm {e} ^ {x} [ a \cos 2 x + b \sin 2 x ].
$$

把它代入原方程, 得

$$
\mathrm {e} ^ {x} [ 4 b \cos 2 x - 4 a \sin 2 x ] = \mathrm {e} ^ {x} \sin 2 x.
$$

令等式两边同类项的系数相等, 得  $a = -\frac{1}{4}, b = 0$ . 因此原方程有一个特解  $\tilde{y} = -\frac{x}{4}\mathrm{e}^{x}\cos 2x$ , 从而原方程的通解为

$$
y = \mathrm {e} ^ {x} \bigl (C _ {1} \cos 2 x + C _ {2} \sin 2 x \bigr) - \frac {x}{4} \mathrm {e} ^ {x} \cos 2 x.
$$

上面讨论的求二阶常系数线性非齐次微分方程特解的待定系数法也可以推广到  $n$  阶常系数线性非齐次微分方程上去, 对此我们不再详细讨论, 只简单叙述如下:

$n$  阶常系数线性非齐次微分方程的一般形式是

$$
y ^ {(n)} + p _ {1} y ^ {(n - 1)} + p _ {2} y ^ {(n - 2)} + \dots + p _ {n} y = q (x),
$$

其中  $p_1, p_2, \dots, p_n$  都是常数

(1) 若  $q(x) = \mathrm{e}^{\lambda x}P_{m}(x)$ , 其中  $\lambda$  是实数,  $P_{m}(x)$  为  $x$  的  $m$  次实系数多项式, 则方程有特解

$$
\tilde {y} (x) = \mathrm {e} ^ {\lambda x} x ^ {k} Q _ {m} (x),
$$

其中  $Q_{m}(x)$  是与  $P_{m}(x)$  同次  $(m$  次)的待定多项式, 而  $k$  则依据  $\lambda$  不是特征方程的根或是特征方程的  $s$  重根而分别取值为0或  $s$ $(1\leqslant s\leqslant n)$

(2) 若  $q(x) = \mathrm{e}^{\lambda x}[P_l(x)\cos \omega x + P_n(x)\sin \omega x]$ , 其中  $\lambda, \omega (\omega \neq 0)$  是实常数,  $P_l(x), P_n(x)$  分别是  $l$  次和  $n$  次多项式, 则方程有特解

$$
\tilde {y} (x) = \mathrm {e} ^ {\lambda x} x ^ {k} [ A _ {m} (x) \cos \omega x + B _ {m} (x) \sin \omega x ],
$$

其中  $A_{m}(x),B_{m}(x)$  是  $m$  次的待定多项式，  $m = \max \{l,n\}$  ，而  $k$  则依据  $\lambda +\mathrm{i}\omega$  不是特征方程的根或者是特征方程的  $s$  重根而分别取0或  $s$ $(1\leqslant s\leqslant n)$

这里再提一下, 前面讨论的求二阶常系数线性非齐次微分方程特解的待定系数法, 往往比较繁琐, 这是因为当  $q(x) = \mathrm{e}^{\lambda x}P_{m}(x)$  ( $P_{m}(x)$  为  $x$  的  $m$  次多项式)时, 需要解一个  $m + 1$  元的联立方程组, 所以当  $m$  较大时, 计算量非常大. 下面介绍两种方法, 可省去解联立方程组的计算.

考虑二阶常系数线性非齐次微分方程

$$
y ^ {\prime \prime} + p _ {1} y ^ {\prime} + p _ {2} y = q (x), \tag {12.3.12}
$$

相应齐次方程的特征方程为

$$
r ^ {2} + p _ {1} r + p _ {2} = 0, \tag {12.3.13}
$$

其中  $p_1, p_2$  是实数， $q(x)$  是已知函数

第一种方法：设  $r_1, r_2$  是特征方程 (12.3.13) 的两个根，则方程 (12.3.12) 有一个特解

$$
\tilde {y} (x) = \mathrm {e} ^ {r _ {2} x} \int g (x) \mathrm {e} ^ {- r _ {2} x} \mathrm {d} x, \tag {12.3.14}
$$

其中

$$
g (x) = \mathrm {e} ^ {r _ {1} x} \int q (x) \mathrm {e} ^ {- r _ {1} x} \mathrm {d} x,
$$

这里积分后取积分常数为零

第二种方法：如果  $q(x)$  是  $m$  次多项式，则当  $p_2 \neq 0$  时，方程 (12.3.12) 有一个特解

$$
\tilde {y} (x) = a _ {0} q (x) + a _ {1} q ^ {\prime} (x) + a _ {2} q ^ {\prime \prime} (x) + \dots + a _ {m} q ^ {(m)} (x), \tag {12.3.15}
$$

其中

$$
a _ {0} = \frac {1}{p _ {2}}, \quad a _ {1} = - \frac {p _ {1}}{p _ {2} ^ {2}}, \quad a _ {k} = - \frac {1}{p _ {2}} a _ {k - 2} - \frac {p _ {1}}{p _ {2}} a _ {k - 1} \quad (k = 2, 3, \dots , m).
$$

当  $p_2 = 0$  且  $p_1 \neq 0$  时, 方程 (12.3.12) 有一个特解

$$
\tilde {y} (x) = \sum_ {i = 1} ^ {m + 1} \int \frac {(- 1) ^ {i - 1}}{p _ {1} ^ {i}} q ^ {(i - 1)} (x) d x, \tag {12.3.16}
$$

这里积分后积分常数也取为零

当  $p_1 = p_2 = 0$  时, 对  $q(x)$  进行二次积分后可得方程 (12.3.12) 的一个特解

如果  $q(x) = \mathrm{e}^{\lambda x}P_{m}(x)$ , 其中  $P_{m}(x)$  是  $m$  次多项式, 则方程 (12.3.12) 有一个特解  $\tilde{y} (x) = \mathrm{e}^{\lambda x}Q(x)$ , 而  $Q(x)$  满足

$$
Q ^ {\prime \prime} (x) + (2 \lambda + p _ {1}) Q ^ {\prime} (x) + (\lambda^ {2} + p _ {1} \lambda + p _ {2}) Q (x) = P _ {m} (x).
$$

于是当  $\lambda$  不是特征方程(12.3.13)的根（即  $\lambda^2 +p_1\lambda +p_2\neq 0)$  时，可用(12.3.15)式求得  $Q(x)$  ；当  $\lambda$  是特征方程(12.3.13)的单根(即  $\lambda^2 +p_1\lambda +p_2 = 0,2\lambda +p_1\neq 0)$  时，可用(12.3.16)式求得  $Q(x)$  ；当  $\lambda$  是特征方程(12.3.13)的二重根(即  $\lambda^2 +p_1\lambda +p_2 = 0,2\lambda +p_1 = 0)$  时，对  $P_{m}(x)$  进行二次积分后就可以求得  $Q(x)$

当  $q(x) = P_{m}(x)\mathrm{e}^{\alpha x}\sin \beta x$  或  $q(x) = P_{m}(x)\mathrm{e}^{\alpha x}\cos \beta x$  时，由于  $\mathrm{e}^{\alpha x}\sin \beta x$  是 $\mathrm{e}^{(\alpha +\mathrm{i}\beta)x}$  的虚部,  $\mathrm{e}^{\alpha x}\cos \beta x$  是  $\mathrm{e}^{(\alpha +\mathrm{i}\beta)x}$  的实部,所以用上面的第一种或第二种方法可求出方程

$$
y ^ {\prime \prime} + p _ {1} y ^ {\prime} + p _ {2} y = \mathrm {e} ^ {(\alpha + \mathrm {i} \beta) x} P _ {m} (x)
$$

的特解, 这个特解的实部就是方程 (12.3.12) 当  $q(x) = P_m(x)\mathrm{e}^{\alpha x}\cos \beta x$  时的特解, 虚部就是方程 (12.3.12) 当  $q(x) = P_m(x)\mathrm{e}^{\alpha x}\sin \beta x$  时的特解.

读者可以自己验证用上面第一种方法和第二种方法求得的函数  $\tilde{y}(x)$  确实是方程 (12.3.12) 的解。

例如, 用上面的方法可以求得前面例 12.3.8 中的方程  $y'' + 4y' + 3y = x - 2$  有一个特解  $\tilde{y}(x) = \frac{1}{3} x - \frac{10}{9}$ . 前面几个例子也可以用上面的方法求得非齐次方程的特解, 读者自己练习一下, 并与前面的结果进行比较.

# 12.3.5 欧拉 (Euler) 方程

所谓欧拉方程是指如下的变系数线性微分方程

$$
x ^ {n} \frac {\mathrm {d} ^ {n} y}{\mathrm {d} x ^ {n}} + p _ {1} x ^ {n - 1} \frac {\mathrm {d} ^ {n - 1} y}{\mathrm {d} x ^ {n - 1}} + \dots + p _ {n - 1} x \frac {\mathrm {d} y}{\mathrm {d} x} + p _ {n} y = f (x),
$$

其中  $p_1, p_2, \dots, p_n$  都是常数. 变系数线性微分方程, 一般来说, 都不容易求解. 但对于欧拉方程, 可以通过变量替换:

$$
x = \mathrm {e} ^ {t} \quad {\text {或}} \quad t = \ln x
$$

把它变成以  $t$  为自变量、 $y$  为未知函数的常系数线性微分方程, 因而可以求解.

例12.3.11 求方程  $x^{2}y^{\prime \prime} - 4xy^{\prime} + 6y = x\ln x$  的通解

解 这是欧拉方程. 令  $t = \ln x$ , 则

$$
{\frac {\mathrm {d} y}{\mathrm {d} x}} = {\frac {\mathrm {d} y}{\mathrm {d} t}} {\frac {\mathrm {d} t}{\mathrm {d} x}} = {\frac {1}{x}} {\frac {\mathrm {d} y}{\mathrm {d} t}},
$$

$$
\frac {\mathrm {d} ^ {2} y}{\mathrm {d} x ^ {2}} = \frac {1}{x ^ {2}} \left(\frac {\mathrm {d} ^ {2} y}{\mathrm {d} t ^ {2}} - \frac {\mathrm {d} y}{\mathrm {d} t}\right),
$$

于是原方程化为

$$
\frac {\mathrm {d} ^ {2} y}{\mathrm {d} t ^ {2}} - 5 \frac {\mathrm {d} y}{\mathrm {d} t} + 6 y = t \mathrm {e} ^ {t}.
$$

这是常系数线性非齐次微分方程，它的通解为

$$
y = C _ {1} \mathrm {e} ^ {2 t} + C _ {2} \mathrm {e} ^ {3 t} + \left(\frac {1}{2} t + \frac {3}{4}\right) \mathrm {e} ^ {t}.
$$

再把  $t = \ln x$  代回，便得原方程的通解：

$$
y = C _ {1} x ^ {2} + C _ {2} x ^ {3} + x \left(\frac {1}{2} \ln x + \frac {3}{4}\right).
$$

本节主要讨论了可降阶的二阶微分方程和常系数线性微分方程的求解问题，总结如下：

# 1. 可降阶的二阶微分方程

(a)  $y'' = f(x)$ , 积分两次可得它的通解

(b)  $y'' = f(x, y')$ , 令  $y' = z$ , 则  $y'' = z'$ , 原方程降阶为  $z' = f(x, z)$ . 若能求得它的通解  $z = \phi(x, C_1)$ , 即  $y' = \phi(x, C_1)$ , 对它进行积分, 便得到原方程的通解  $y = \int \phi(x, C_1) \mathrm{d}x + C_2$ .

(c)  $y'' = f(y, y')$ , 令  $y' = z$ , 则  $y'' = z \frac{\mathrm{d}z}{\mathrm{d}y}$ , 原方程降阶为  $z \frac{\mathrm{d}z}{\mathrm{d}y} = f(y, z)$ . 若能求得它的通解  $z = \phi(y, C_1)$ , 即  $y' = \phi(y, C_1)$ . 再通过分离变量法就可以求得原方程的通解为  $x = \int \frac{\mathrm{d}y}{\phi(y, C_1)} + C_2$ .

一般来说, 要求出可降阶二阶微分方程的通解需要积分两次, 每积分一次就会出现一个任意常数, 这样就有两个任意常数. 在求解可降阶二阶微分方程的初值问题时, 先用初始条件把积分出现的第一个任意常数定出来, 然后积分再用初始条件把第二个任意常数再定出来, 这样做往往简便些.

# 2.二阶常系数线性微分方程

(a) 二阶常系数线性齐次方程  $y'' + p_1y' + p_2y = 0$ , 它的特征方程为  $r^2 + p_1r + p_2 = 0$ , 特征根为  $r_{1,2} = \frac{-p_1 \pm \sqrt{p_1^2 - 4p_2}}{2}$ .

(i) 当特征方程有实根  $r_1 \neq r_2$  时, 通解为  $y = C_1 \mathrm{e}^{r_1 x} + C_2 \mathrm{e}^{r_2 x}$ ;

(ii) 当特征方程有实根  $r_1 = r_2$  时, 通解为  $y = (C_1 + C_2x)\mathrm{e}^{rx}$ ;

(iii) 当特征方程有复根  $\alpha \pm \beta \mathrm{i}$  时, 通解为  $y = \mathrm{e}^{\alpha x}(C_1\cos \beta x + C_2\sin \beta x)$ .

以上结论可以推广到  $n$  阶常系数线性齐次方程

(b) 二阶常系数线性非齐次方程  $y'' + p_1y' + p_2y = q(x)$ ，由线性方程解的结构  $y = Y(x) + \tilde{y}(x)$  知，主要是求出特解  $\tilde{y}(x)$ . 求  $\tilde{y}(x)$  一般用待定系数法.

(i) 若  $q(x) = \mathrm{e}^{\lambda x}P_{m}(x)$ , 则设

$$
\tilde {y} (x) = \mathrm {\dot {e}} ^ {\lambda x} x ^ {k} Q _ {m} (x),
$$

其中  $Q_{m}(x)$  是与  $P_{m}(x)$  同次  $(m$  次)的待定多项式, 而  $k$  则依据  $\lambda$  不是特征方程的根、是特征方程的单根或是特征方程的二重根而分别取值为0、1或2.

(ii) 若  $q(x) = \mathrm{e}^{\lambda x}[P_l(x)\cos \omega x + P_n(x)\sin \omega x]$ , 则设

$$
\tilde {y} (x) = \mathrm {e} ^ {\lambda x} x ^ {k} [ A _ {m} (x) \cos \omega x + B _ {m} (x) \sin \omega x ],
$$

其中  $A_{m}(x),B_{m}(x)$  是  $m$  次的待定多项式，  $m = \max \{l,n\}$  ，而  $k$  则依据  $\lambda +\mathrm{i}\omega$  不是或者是特征方程的根而分别取0或1.

以上结论也可以推广到  $n$  阶常系数线性非齐次方程，并当情形 (i) 中的  $\lambda$  或情形 (ii) 中的  $\lambda + \mathrm{i}\omega$  是特征方程的  $s$  重根时，则相应  $\tilde{y}(x)$  中的  $k$  取  $s$ .

另外, 欧拉方程可以通过变量代换  $x = \mathrm{e}^{t}$  或  $t = \ln x$  化为以  $t$  为自变量、 $y$  为未知函数的常系数线性微分方程. 常系数线性微分方程初值问题求解的一般方法是先求通解, 再根据初始条件定出通解中的任意常数.

# 习题 12.3

1. 求下列微分方程的通解：

(1)  $y^{\prime \prime} = x\sin x;$

(2)  $y^{\prime \prime \prime} = x + \mathrm{e}^{x}$

(3)  $xy'' - y' \ln y' = 0$ ;

(4)  $y^{\prime \prime} - y^{\prime} - 2x = 0;$

(5)  $y^{\prime \prime} = \sqrt{1 - (y^{\prime})^{2}}$

(6)  $yy'' + 2(y')^2 - (y')^3 = 0$ ;

(7)  $y'' + \frac{1}{2 - y} (y')^2 = 0;$

(8)  $yy'' + 3(y')^2 = 0$ .

2. 求下列微分方程满足所给初始条件的特解：

(1)  $y^{\prime \prime \prime} = \cos 2x$  ，  $y|_{x = \pi} = y'|_{x = \pi} = y'^{\prime}|_{x = \pi} = 0;$

(2)  $y'' = \frac{4xy'}{x^2 + 1}, y|_{x=0} = 0, y'|_{x=0} = 1;$

(3)  $2x^{2}y^{\prime \prime} - (y^{\prime})^{3} = 0$ $y|_{x = 1} = y_{x = 1}^{\prime} = 1;$

(4)  $y^{\prime \prime} - (y^{\prime})^{2} = 1$  ，  $y|_{x = 0} = y'|_{x = 0} = 0;$

(5)  $y'' = \frac{1}{\sqrt{y}}, y|_{x=0} = 1, y'|_{x=0} = 2.$

3. 判别下列各函数组是线性相关还是线性无关？

(1)  $x, 2x$ ;

(2)  $\mathrm{e}^{-x}\cos x,\mathrm{e}^{-x}\sin x;$

(3)  $\ln \frac{1}{x^2}, \ln x^3 (x > 0)$

(4)  $0, x^{2}, \mathrm{e}^{2x}$ ;

(5)  $\cos^2 x, \sin^2 x, \cos 2x$ ;

(6)  $x^{2}$  ，  $x|x|$

4. 证明：函数  $y_{1} = \mathrm{e}^{2x}$  和  $y_{2} = x\mathrm{e}^{2x}$  是方程

$$
y ^ {\prime \prime} - 4 y ^ {\prime} + 4 y = 0
$$

的两个线性无关解，并求该方程的通解

5. 求下列线性齐次微分方程的通解或特解：

(1)  $y^{\prime \prime} + 2y^{\prime} - 3y = 0;$

(2)  $y^{\prime \prime} - 4y^{\prime} + 4y = 0;$

(3)  $y^{\prime \prime} + 16y = 0$

(4)  $y'' - 4y' + 13y = 0$ ;

(5)  $9y^{\prime \prime} - 6y^{\prime} + y = 0;$

(6)  $y^{(4)} - 4y'' = 0;$

(7)  $y^{\prime \prime \prime} - 3y^{\prime \prime} + 3y^{\prime} - y = 0;$

(8)  $y^{(4)} + 2y'' + y = 0$ ;

(9)  $y^{\prime \prime} - y^{\prime} - 2y = 0$ $y(0) = 2$ $y^\prime (0) = 1;$

(10)  $y^{\prime \prime} - 2y^{\prime} + 5y = 0$  ，  $y\left(\frac{\pi}{2}\right) = -2\mathrm{e}^{\frac{\pi}{2}},y^{\prime}\left(\frac{\pi}{2}\right) = 0;$

(11)  $y^{\prime \prime} - 2y^{\prime} + y = 0,\quad y(0) = 3,\quad y^{\prime}(0) = 0;$

(12)  $4y^{\prime \prime} + y = 0$  ，  $y(\pi) = 1$  ，  $y^\prime (\pi) = 2$

6. 求下列线性非齐次微分方程的通解或特解：

(1)  $y^{\prime \prime} - 4y^{\prime} + 3y = x;$

(2)  $y^{\prime \prime} + 3y^{\prime} = 1 + 2x;$

(3)  $y^{\prime \prime} + y = \sin x$

(4)  $y^{\prime \prime} - 2y^{\prime} + 3y = \mathrm{e}^{-x}\cos x;$

(5)  $y^{\prime \prime} - 3y^{\prime} + 2y = \mathrm{e}^{-x} + \mathrm{e}^{2x}$

(6)  $y^{\prime \prime} + y = \cos x + \sin 2x;$

(7)  $y'' + 9y = \cos 3x, y\left(\frac{\pi}{3}\right) = -1, y'\left(\frac{\pi}{3}\right) = -\frac{\pi}{6};$

(8)  $y^{\prime \prime} - y = \mathrm{e}^{x} + \sin x, y(0) = 1, y^{\prime}(0) = 3.$

7. 求下列欧拉方程的通解：

(1)  $x^{2}y^{\prime \prime} + 2xy^{\prime} - 2y = 0;$

(2)  $y^{\prime \prime} + \frac{y^{\prime}}{x} +\frac{y}{x^{2}} = 0;$

(3)  $x^{2}y^{\prime \prime} + xy^{\prime} - y = \ln^{2}x - 2\ln x;$

(4)  $x^{2}y^{\prime \prime} - xy^{\prime} + 4y = x + x^{2}\ln x.$

# 12.4 一些简单的常系数线性微分方程组

前面讨论了微分方程的一些解法, 即由一个微分方程确定一个未知函数. 然而在许多实际问题中, 遇到的未知函数往往不止一个, 它们都是同一个自变量的函数, 要确定这些未知函数常常导致几个联立的微分方程. 这些联立的微分方程称为微分方程组.

# 12.4.1 消元法

求微分方程组的解, 如一阶微分方程组

$$
\left\{ \begin{array}{l} \frac {\mathrm {d} y _ {1}}{\mathrm {d} x} = f _ {1} \left(x, y _ {1}, y _ {2}, \dots , y _ {n}\right), \\ \frac {\mathrm {d} y _ {2}}{\mathrm {d} x} = f _ {2} \left(x, y _ {1}, y _ {2}, \dots , y _ {n}\right), \\ \dots \dots \\ \frac {\mathrm {d} y _ {n}}{\mathrm {d} x} = f _ {n} \left(x, y _ {1}, y _ {2}, \dots , y _ {n}\right), \end{array} \right. \tag {12.4.1}
$$

就是要求出  $\bar{n}$  个函数：

$$
y _ {1} = y _ {1} (x), y _ {2} = y _ {2} (x), \dots , y _ {n} = y _ {n} (x),
$$

使它们同时满足 (12.4.1) 中的各个方程

若微分方程组中的每个方程都是常系数线性微分方程, 则称这样的微分方程组为常系数线性微分方程组.

对于常系数线性微分方程组, 可以把它化为高阶方程去求解. 这种解法与代数学中方程组的解法类似, 都是采用消元法, 消元的结果, 就导致了一个高阶方程, 然后用 12.3 节所述的方法求解.

例12.4.1 求微分方程组

$$
\left\{ \begin{array}{l l} {\frac {\mathrm {d} x}{\mathrm {d} t}} = x + y, \\ {\frac {\mathrm {d} y}{\mathrm {d} t}} = - 2 x + 3 y \end{array} \right.
$$

的通解.

解 设法消去  $y$ . 由第一个方程得

$$
y = \frac {\mathrm {d} x}{\mathrm {d} t} - x. \tag {12.4.2}
$$

对上式两边求导，得

$$
\frac {\mathrm {d} y}{\mathrm {d} t} = \frac {\mathrm {d} ^ {2} x}{\mathrm {d} t ^ {2}} - \frac {\mathrm {d} x}{\mathrm {d} t}. \tag {12.4.3}
$$

把(12.4.2)式和(12.4.3)式代入第二个方程并整理，得

$$
{\frac {\mathrm {d} ^ {2} x}{\mathrm {d} t ^ {2}}} - 4 {\frac {\mathrm {d} x}{\mathrm {d} t}} + 5 x = 0.
$$

这是一个二阶常系数线性齐次微分方程，它的通解为

$$
x = \mathrm {e} ^ {2 t} \left(C _ {1} \cos t + C _ {2} \sin t\right).
$$

求未知函数  $y$  无须积分, 把上式代入 (12.4.2) 式, 得

$$
y = \mathrm {e} ^ {2 t} \left[ \left(C _ {1} + C _ {2}\right) \cos t + \left(C _ {2} - C _ {1}\right) \sin t \right].
$$

因此所求的通解为

$$
\left\{ \begin{array}{l} x = \mathrm {e} ^ {2 t} \left(C _ {1} \cos t + C _ {2} \sin t\right) \\ y = \mathrm {e} ^ {2 t} \left[ \left(C _ {1} + C _ {2}\right) \cos t + \left(C _ {2} - C _ {1}\right) \sin t \right] \end{array} \right.
$$

例12.4.2 求微分方程组

$$
\left\{ \begin{array}{l} \frac {\mathrm {d} x}{\mathrm {d} t} = - x - 5 y + 1, \\ \frac {\mathrm {d} y}{\mathrm {d} t} = x + y + t \end{array} \right.
$$

满足初始条件  $x(0) = y(0) = 1$  的特解

解 设法消去  $x$ . 由第二个方程得

$$
x = \frac {\mathrm {d} y}{\mathrm {d} t} - y - t. \tag {12.4.4}
$$

在(12.4.4)式两边求导，得

$$
\frac {\mathrm {d} x}{\mathrm {d} t} = \frac {\mathrm {d} ^ {2} y}{\mathrm {d} t ^ {2}} - \frac {\mathrm {d} y}{\mathrm {d} t} - 1. \tag {12.4.5}
$$

把(12.4.4)式和(12.4.5)式代入第一个方程并整理，得

$$
{\frac {\mathrm {d} ^ {2} y}{\mathrm {d} t ^ {2}}} + 4 y = t + 2.
$$

这是一个二阶常系数线性非齐次微分方程，它的通解为

$$
y = C _ {1} \cos 2 t + C _ {2} \sin 2 t + \frac {1}{4} t + \frac {1}{2}. \tag {12.4.6}
$$

注意求未知函数  $x$  无须积分, 把上式代入 (12.4.4) 式并整理, 得

$$
x = \left(- 2 C _ {1} - C _ {2}\right) \sin 2 t + \left(2 C _ {2} - C _ {1}\right) \cos 2 t - \frac {5}{4} t - \frac {1}{4}. \tag {12.4.7}
$$

再把初始条件  $x(0) = y(0) = 1$  代入 (12.4.7) 式和 (12.4.6) 式, 得

$$
\left\{ \begin{array}{l l} 1 = 2 C _ {2} - C _ {1} - \frac {1}{4}, \\ 1 = C _ {1} + \frac {1}{2}. \end{array} \right.
$$

由此得  $C_1 = \frac{1}{2}, C_2 = \frac{7}{8}$ . 因此所求的特解为

$$
\left\{ \begin{array}{l l} x = \frac {5}{4} \cos 2 t - \frac {1 5}{8} \sin 2 t - \frac {5}{4} t - \frac {1}{4}, \\ y = \frac {1}{2} \cos 2 t + \frac {7}{8} \sin 2 t + \frac {1}{4} t + \frac {1}{2}. \end{array} \right.
$$

# *12.4.2 首次积分

除了把微分方程组化为高阶方程求解外，还可以用所谓的首次积分来求解，即先把微分方程组经过适当的组合，化成一个可求解的微分方程，这个方程的未知函数可能是微分方程组中的几个未知函数的组合，解这个方程得到一个函数，然后从几个这样的函数中求出微分方程组中的未知函数。

例12.4.3 解微分方程组

$$
\left\{ \begin{array}{l} \frac {\mathrm {d} y}{\mathrm {d} x} = z + 1, \\ \frac {\mathrm {d} z}{\mathrm {d} x} = y + 2. \end{array} \right. \tag {12.4.8}
$$

解 把两个方程相加, 得

$$
\frac {\mathrm {d} (y + z)}{\mathrm {d} x} = y + z + 3,
$$

即

$$
\frac {\mathrm {d} (y + z + 3)}{y + z + 3} = \mathrm {d} x.
$$

积分得

$$
y + z + 3 = C _ {1} \mathrm {e} ^ {x}. \tag {12.4.9}
$$

把两个方程相减，得

$$
\frac {\mathrm {d} (y - z)}{\mathrm {d} x} = z - y - 1,
$$

即

$$
\frac {\mathrm {d} (y - z + 1)}{y - z + 1} = - \mathrm {d} x.
$$

积分得

$$
y - z + 1 = C _ {2} \mathrm {e} ^ {- x}. \tag {12.4.10}
$$

从(12.4.9)式和(12.4.10)式中解出  $y$  与  $z$  ，得

$$
\left\{ \begin{array}{l l} y = \frac {1}{2} C _ {1} \mathrm {e} ^ {x} + \frac {1}{2} C _ {2} \mathrm {e} ^ {- x} - 2, \\ z = \frac {1}{2} C _ {1} \mathrm {e} ^ {x} - \frac {1}{2} C _ {2} \mathrm {e} ^ {- x} - 1. \end{array} \right.
$$

可以验证, 这就是所求方程组的解

注 由方程组 (12.4.8) 导出的关系式 (12.4.9) 和 (12.4.10) 称为方程组 (12.4.8) 的首次积分.

一般来说, 若函数  $\phi(x, y_1, y_2, \dots, y_n)$  连续, 且一阶偏导数也连续, 当方程组 (12.4.1) 的任一解

$$
y _ {i} = y _ {i} (x) \quad (i = 1, 2, \dots , n)
$$

代入, 使  $\phi(x, y_1(x), y_2(x), \dots, y_n(x))$  恒等于常数, 则称  $\phi(x, y_1, y_2, \dots, y_n) = C$  为方程组 (12.4.1) 的一个首次积分.

如果能求得方程组 (12.4.1) 的  $n$  个首次积分

$$
\phi_ {i} (x, y _ {1}, y _ {2}, \dots , y _ {n}) = C _ {i} \quad (i = 1, 2, \dots , n),
$$

并且能从它们确定

$$
y _ {i} = y _ {i} \left(x, C _ {1}, C _ {2}, \dots , C _ {n}\right) \quad (i = 1, 2, \dots , n),
$$

那么这就是方程组(12.4.1)的通解

为了求方程组的首次积分, 常常把方程组 (12.4.1) 写成如下的对称形式:

$$
\begin{array}{l} \frac {\mathrm {d} x}{1} = \frac {\mathrm {d} y _ {1}}{f _ {1} \left(x , y _ {1} , y _ {2} , \cdots , y _ {n}\right)} = \frac {\mathrm {d} y _ {2}}{f _ {2} \left(x , y _ {1} , y _ {2} , \cdots , y _ {n}\right)} = \dots \\ = \frac {\mathrm {d} y _ {n}}{f _ {n} (x , y _ {1} , y _ {2} , \cdots , y _ {n})}. \\ \end{array}
$$

对称形式的特点是使所有的变量都处于平等地位, 即任何一个变量都可看作自变量, 而其他变量作为未知函数. 另外, 把方程组写成对称形式后, 还可以利用有关比例的一些性质来求首次积分.

例12.4.4 解方程组

$$
\left\{ \begin{array}{l l} {\frac {\mathrm {d} y}{\mathrm {d} x}} = \frac {z}{z ^ {2} - y ^ {2}}, \\ {\frac {\mathrm {d} z}{\mathrm {d} x}} = \frac {- y}{z ^ {2} - y ^ {2}}. \end{array} \right.
$$

解 把方程组写成对称形式

$$
\frac {\mathrm {d} x}{z ^ {2} - y ^ {2}} = \frac {\mathrm {d} y}{z} = \frac {\mathrm {d} z}{- y}.
$$

由后两式得

$$
y d y + z d z = 0,
$$

由此得首次积分

$$
y ^ {2} + z ^ {2} = C _ {1}.
$$

为了求得另外一个首次积分, 利用比例性质, 把后两个关系式的分子相加作分子, 分母相加作分母, 得

$$
\frac {\mathrm {d} x}{z ^ {2} - y ^ {2}} = \frac {\mathrm {d} y + \mathrm {d} z}{z - y},
$$

即

$$
\frac {\mathrm {d} x}{y + z} = \mathrm {d} (y + z).
$$

积分得

$$
(y + z) ^ {2} - 2 x = C _ {2}.
$$

把这两个首次积分联立起来, 就得到原方程组的解 (隐函数形式):

$$
\left\{ \begin{array}{l l} y ^ {2} + z ^ {2} = C _ {1}, \\ (y + z) ^ {2} - 2 x = C _ {2}. \end{array} \right.
$$

# 习题 12.4

1. 求下列微分方程组的通解或特解：

(1)  $\left\{ \begin{array}{l} \frac{\mathrm{d}y}{\mathrm{d}x} = z, \\ \frac{\mathrm{d}z}{\mathrm{d}x} = -z - y; \end{array} \right.$

(2)  $\left\{ \begin{array}{l} \frac{\mathrm{d}^2x}{\mathrm{d}t^2} + y = 0, \\ \frac{\mathrm{d}^2y}{\mathrm{d}t^2} + x = 0; \end{array} \right.$

(3)  $\left\{ \begin{array}{ll} \frac{\mathrm{d}x}{\mathrm{d}t} = 2x + y, \\ \frac{\mathrm{d}y}{\mathrm{d}t} = x + 2y; \end{array} \right.$

(4)  $\left\{ \begin{array}{ll} \frac{\mathrm{d}x}{\mathrm{d}t} = x + y, \\ \frac{\mathrm{d}y}{\mathrm{d}t} = x - y - 2; \end{array} \right.$

(5)  $\left\{ \begin{array}{ll} \frac{\mathrm{d}^2x}{\mathrm{d}t^2} - 2\frac{\mathrm{d}y}{\mathrm{d}t} + x = 0, & x(0) = 0, \\ \frac{\mathrm{d}y}{\mathrm{d}t} - x = 0, & y(0) = 1; \end{array} \right.$

$$
(6) \left\{ \begin{array}{l l} \frac {\mathrm {d} x}{\mathrm {d} t} + \frac {\mathrm {d} y}{\mathrm {d} t} + x + 3 y = 2, & x (0) = \frac {1}{4}, \\ \frac {\mathrm {d} y}{\mathrm {d} t} + x + y = t, & y (0) = \frac {5}{4}. \end{array} \right.
$$

$2^{*}$  用首次积分解下列微分方程组：

$$
\begin{array}{l} (1) \frac {\mathrm {d} x}{(z - y) ^ {2}} = \frac {\mathrm {d} y}{z} = \frac {\mathrm {d} z}{y}; \\ \left\{ \begin{array}{l} \frac {\mathrm {d} y}{\mathrm {d} x} = \frac {3 x - 4 z}{2 z - 3 y}, \\ \frac {\mathrm {d} z}{\mathrm {d} x} = \frac {4 y - 2 x}{2 z - 3 y}; \end{array} \right. (2) \\ \frac {\mathrm {d} x}{2 + \sqrt {z - x - y}} = \frac {\mathrm {d} y}{1} = \frac {\mathrm {d} z}{3}; (3) \\ (4) \frac {\mathrm {d} x}{\mathrm {e} ^ {x} + z} = \frac {\mathrm {d} y}{\mathrm {e} ^ {y} + z} = \frac {\mathrm {d} z}{z ^ {2} - \mathrm {e} ^ {x + y}}. \\ \end{array}
$$

# 12.5 微分方程的幂级数解法

当微分方程的解不能用初等函数或者其积分表示时，常常利用幂级数来求它们的解，也就是用幂级数来表达满足方程的函数。下面通过例子来简单讨论幂级数解法的大意。

例12.5.1 求方程  $\frac{\mathrm{dy}}{\mathrm{dx}} = y - x^2$  满足初始条件  $y|_{x=0} = 1$  的特解

解 设所求的特解可以展开成幂级数：

$$
y = a _ {0} + a _ {1} x + a _ {2} x ^ {2} + a _ {3} x ^ {3} + \dots + a _ {n} x ^ {n} + \dots .
$$

由初始条件  $y|_{x = 0} = 1$  得  $a_0 = 1$  ，因此

$$
\begin{array}{l} y = 1 + a _ {1} x + a _ {2} x ^ {2} + a _ {3} x ^ {3} + \dots + a _ {n} x ^ {n} + \dots , \\ y ^ {\prime} = a _ {1} + 2 a _ {2} x + 3 a _ {3} x ^ {2} + \dots + n a _ {n} x ^ {n - 1} + \dots , \\ \end{array}
$$

代入原方程, 得

$$
\begin{array}{l} a _ {1} + 2 a _ {2} x + 3 a _ {3} x ^ {2} + \dots + n a _ {n} x ^ {n - 1} + \dots \\ = 1 + a _ {1} x + (a _ {2} - 1) x ^ {2} + a _ {3} x ^ {3} + \dots + a _ {n} x ^ {n} + \dots . \\ \end{array}
$$

令等式两边  $x$  的各同次幂系数相等, 得

$$
\begin{array}{l} a _ {1} - 1 = 0, \quad 2 a _ {2} - a _ {1} = 0, \quad 3 a _ {3} - a _ {2} - 1 = 0, \quad 4 a _ {4} - a _ {3} = 0, \dots , \\ n a _ {n} - a _ {n - 1} = 0, \dots , \\ \end{array}
$$

由此解得

$$
a _ {1} = 1, \quad a _ {2} = \frac {1}{2}, \quad a _ {3} = - \frac {1}{3 !}, \quad a _ {4} = - \frac {1}{4 !}, \dots .
$$

一般地,

$$
a _ {n} = - \frac {1}{n !} (n = 3, 4, \dots).
$$

于是所求的特解为

$$
y = 1 + x + \frac {1}{2} x ^ {2} - \frac {1}{3 !} x ^ {3} - \dots - \frac {1}{n !} x ^ {n} - \dots .
$$

一般, 求微分方程

$$
\frac {\mathrm {d} y}{\mathrm {d} x} = f (x, y) \tag {12.5.1}
$$

满足初始条件  $y|_{x = x_0} = y_0$  的特解, 其中函数  $f(x,y)$  是多项式

$$
f (x, y) = a _ {0 0} + a _ {1 0} x + a _ {0 1} y + \dots + a _ {s t} x ^ {s} y ^ {t}.
$$

不失一般性, 可设  $x_0 = 0$ ; 否则, 引进新变量  $t = x - x_0$ . 经此变换, 方程 (12.5.1) 的形式不变, 但此时对应于  $x = x_0$  的是  $t_0 = 0$ . 因此, 可以假定  $x_0 = 0$ .

第一步 设所求特解可以展开成  $x$  的幂级数：

$$
y = a _ {0} + a _ {1} x + a _ {2} x ^ {2} + \dots + a _ {n} x ^ {n} + \dots , \tag {12.5.2}
$$

其中  $a_0, a_1, \dots, a_n, \dots$  都是待定的常数

第二步 把(12.5.2)式代入方程(12.5.1)，便得到一个恒等式

第三步 令恒等式两边  $x$  的各同次幂系数相等, 就可定出常数  $a_0, a_1, a_2, \dots$ , 以这些常数为系数的幂级数 (12.5.2) 在其收敛区间内就是方程 (12.5.1) 满足初始条件  $y|_{x=0} = y_0$  的特解.

对于二阶线性齐次方程

$$
y ^ {\prime \prime} + a (x) y ^ {\prime} + b (x) y = 0, \tag {12.5.3}
$$

也可以求其幂级数形式的解. 为此, 我们不加证明地引用下面的定理:

定理12.5.1 如果方程(12.5.3)的  $a(x)$  与  $b(x)$  都能展开成  $\pmb{x}$  的幂级数，且收敛区间为  $|x| < R$  ，那么方程(12.5.3)有形如

$$
y = \sum_ {n = 0} ^ {\infty} a _ {n} x ^ {n}
$$

的解, 且也以  $|x| < R$  为收敛区间.

例12.5.2 求方程  $y'' + xy = 0$  满足初始条件  $y(0) = 1, y'(0) = 0$  的特解

解 因为  $a(x) = 0, b(x) = x$  在整个数轴上满足定理12.5.1的条件，所以由定理12.5.1可知，方程有形如

$$
y = a _ {0} + a _ {1} x + a _ {2} x ^ {2} + a _ {3} x ^ {3} + \dots + a _ {n} x ^ {n} + \dots
$$

的解. 由初始条件  $y(0) = 1, y'(0) = 0$ , 得  $a_0 = 1, a_1 = 0$ . 因而

$$
y = 1 + a _ {2} x ^ {2} + a _ {3} x ^ {3} + \dots + a _ {n} x ^ {n} + \dots . \tag {12.5.4}
$$

对级数 (12.5.4) 逐项求导, 得

$$
\begin{array}{l} y ^ {\prime} = 2 a _ {2} x + 3 a _ {3} x ^ {2} + \dots + n a _ {n} x ^ {n - 1} + \dots , \\ y ^ {\prime \prime} = 2 a _ {2} + 3 \cdot 2 a _ {3} x + \dots + n (n - 1) a _ {n} x ^ {n - 2} + \dots . \tag {12.5.5} \\ \end{array}
$$

把(12.5.4)和(12.5.5)代入原方程，得

$$
\begin{array}{l} 2 a _ {2} + (3 \cdot 2 a _ {3} + 1) x + (4 \cdot 3 a _ {4} + a _ {1}) x ^ {2} + (5 \cdot 4 a _ {5} + a _ {2}) x ^ {3} + \dots \\ + [ (n + 2) (n + 1) a _ {n + 2} + a _ {n - 1} ] x ^ {n} + \dots = 0. \\ \end{array}
$$

上式对所有的  $x$  都成立，因此必须每一项的系数都等于零，即

$$
\begin{array}{l} 2 a _ {2} = 0, \quad 3 \cdot 2 a _ {3} + 1 = 0, \quad 4 \cdot 3 a _ {4} + a _ {1} = 0, \quad 5 \cdot 4 a _ {5} + a _ {2} = 0, \dots , \\ (n + 2) (n + 1) a _ {n + 2} + a _ {n - 1} = 0, \dots . \\ \end{array}
$$

由此解得

$$
a _ {3} = - \frac {1}{3 \cdot 2}, \quad a _ {4} = 0, \quad a _ {5} = 0, \quad a _ {6} = (- 1) ^ {2} \frac {1}{6 \cdot 5 \cdot 3 \cdot 2}, \dots .
$$

一般地,

$$
\begin{array}{l} a _ {3 m} = (- 1) ^ {m} \frac {1}{3 m (3 m - 1) \cdots 6 \cdot 5 \cdot 3 \cdot 2}, \\ a _ {3 m + 1} = a _ {3 m + 2} = 0 \quad (m = 1, 2, \dots). \\ \end{array}
$$

因此所求的特解为

$$
\begin{array}{l} y = 1 - \frac {x ^ {3}}{3 \cdot 2} + \frac {x ^ {6}}{6 \cdot 5 \cdot 3 \cdot 2} + \dots \\ + (- 1) ^ {m} \frac {x ^ {3 m}}{3 m (3 m - 1) \cdots 9 \cdot 8 \cdot 6 \cdot 5 \cdot 3 \cdot 2} + \dots . \\ \end{array}
$$

# 习题 12.5

1. 利用幂级数求下列微分方程的通解：

(1)  $y^\prime = xy + 2$

(2)  $y^{\prime \prime} - xy^{\prime} - y = 0;$

(3)  $(1 + x)y' = x^2 + y$ ;

(4)  $y^{\prime \prime} - 2xy^{\prime} - 4y = 0.$

2. 利用幂级数求下列微分方程满足所给初始条件的特解：

(1)  $y' = y^2 + x^2$ ,  $y(0) = 1$ ;

(2)  $y^{\prime \prime} + xy^{\prime} + y = 0$ $y(0) = 1$ $y^\prime (0) = 0;$

(3)  $y^{\prime \prime} - y\mathrm{e}^{x} = 0$ $y(0) = a$ $y^\prime (0) = b$

# 12.6 微分方程的简单应用

微分方程有着广泛的应用，用微分方程解决应用问题的一般步骤如下：

(1) 分析问题的特点, 建立微分方程, 并提出定解条件;

(2) 求出微分方程的通解;

(3) 根据定解条件求出微分方程的特解

可以用微分方程求解的应用问题包括几何问题、混合问题、电路问题、力学问题等.

# 12.6.1 几何问题

用微分方程解几何问题的一般方法是：根据所给的几何事实画出曲线，并运用微积分中有关曲线的一些结论列出微分方程，然后求出方程的解，即得所求的曲线方程.

例12.6.1 求  $xOy$  平面上过点  $(1,1)$  的曲线，使其上任一点  $(x,y)$  处的切线斜率等于  $x - y$ .

解 根据条件, 可得微分方程:

$$
{\frac {\mathrm {d} y}{\mathrm {d} x}} = x - y,
$$

这是一阶线性微分方程, 用本章12.2节(12.2.14)式可求得它的通解为

$$
y = C \mathrm {e} ^ {- x} + x - 1,
$$

把初始条件  $x = 1, y = 1$  代入，得  $C = \mathbf{e}$ ，因此所求的曲线方程为

$$
y = \mathrm {e} ^ {1 - x} + x - 1.
$$

在用微分方程解几何问题时，常常会用到曲线的以下性质：

设在直角坐标下，曲线的方程表示为

$$
y = \phi (x) \quad {\text {或}} \quad \phi (x, y) = 0,
$$

则

(1)  $\frac{\mathrm{dy}}{\mathrm{dx}}$  和  $-\frac{\mathrm{dx}}{\mathrm{dy}}$  分别是切线和法线的斜率;

(2)  $K = \frac{|y^{\prime\prime}|}{[1 + (y^{\prime})^{2}]^{\frac{3}{2}}}$  表示曲线的曲率;

(3)  $x - y\frac{\mathrm{d}x}{\mathrm{d}y}$  和  $y - x\frac{\mathrm{d}y}{\mathrm{d}x}$  分别表示切线在  $x$  轴上和  $y$  轴上的截距;

(4)  $x + y\frac{\mathrm{d}y}{\mathrm{d}x}$  和  $y + x\frac{\mathrm{d}x}{\mathrm{d}y}$  分别表示法线在  $x$  轴上和  $y$  轴上的截距;

(5)  $|y|\sqrt{1 + \left(\frac{\mathrm{d}x}{\mathrm{d}y}\right)^2}$  和  $|x|\sqrt{1 + \left(\frac{\mathrm{d}y}{\mathrm{d}x}\right)^2}$  分别表示切线在切点  $(x,y)$  与  $x$  轴和  $y$  轴交点之间的那一部分的长；

(6)  $|y|\sqrt{1 + \left(\frac{\mathrm{dy}}{\mathrm{dx}}\right)^2}$  和  $|x|\sqrt{1 + \left(\frac{\mathrm{dx}}{\mathrm{dy}}\right)^2}$  分别表示法线在切点  $(x,y)$  与  $x$  轴和  $y$  轴交点之间的那一部分的长；

(7)  $\mathrm{ds} = \sqrt{(\mathrm{dx})^2 + (\mathrm{dy})^2} = \sqrt{1 + \left(\frac{\mathrm{dy}}{\mathrm{dx}}\right)^2}\mathrm{dx} = \sqrt{1 + \left(\frac{\mathrm{dx}}{\mathrm{dy}}\right)^2}\mathrm{dy}$  表示弧长的微分；

(8)  $y \mathrm{~d} x$  或  $x \mathrm{~d} y$  表示面积元素.

在极坐标下, 曲线的方程可写为

$$
r = f (\theta) \quad {\text {或}} \quad F (r, \theta) = 0.
$$

则有

(9)  $\tan \phi = r\frac{\mathrm{d}\theta}{\mathrm{d}r}$ , 其中  $\phi$  表示向径与点  $(r,\theta)$  处的切线间的夹角;

(10)  $\mathrm{ds} = \sqrt{(\mathrm{dr})^2 + r^2(\mathrm{d}\theta)^2} = \sqrt{1 + r^2\left(\frac{\mathrm{d}\theta}{\mathrm{d}r}\right)^2}\mathrm{dr} = \sqrt{\left(\frac{\mathrm{d}r}{\mathrm{d}\theta}\right)^2 + r^2}\mathrm{d}\theta$  表示弧长的微分；

(11)  $\frac{1}{2} r^2\mathrm{d}\theta$  表示面积元素

例12.6.2 已知某曲线经过点  $(1, -1)$ , 它的切线  $PT$  从切点  $P$  到  $y$  轴交点  $T$  的长度等于切线在  $y$  轴上的截距  $OT$ , 求这曲线的方程.

解 由 (5) 知, 线段  $PT$  之长为  $x \sqrt{1 + \left(\frac{\mathrm{dy}}{\mathrm{dx}}\right)^2}$ , 而由 (3) 知, 切线在  $y$  轴上的截距  $OT = y - x \frac{\mathrm{dy}}{\mathrm{dx}}$ . 因此根据题意, 有

$$
x \sqrt {1 + \left(\frac {\mathrm {d} y}{\mathrm {d} x}\right) ^ {2}} = y - x \frac {\mathrm {d} y}{\mathrm {d} x},
$$

整理得

$$
\frac {\mathrm {d} y}{\mathrm {d} x} = \frac {1}{2} \left(\frac {y}{x} - \frac {x}{y}\right).
$$

这是齐次型微分方程, 令  $u = \frac{y}{x}$ , 则

$$
x \frac {\mathrm {d} u}{\mathrm {d} x} = - \frac {1 + u ^ {2}}{2 u},
$$

分离变量、两边积分，便得

$$
\ln (1 + u ^ {2}) + \ln x = \ln C,
$$

再把  $u = \frac{y}{x}$  代回, 得

$$
x \left(1 + {\frac {y ^ {2}}{x ^ {2}}}\right) = C \quad {\text {或}} \quad x ^ {2} + y ^ {2} = C x.
$$

最后再由初始条件  $x = 1, y = -1$  得  $C = 2$ , 于是所求的曲线方程为

$$
x ^ {2} + y ^ {2} = 2 x.
$$

例12.6.3 设曲线  $L$  的极坐标方程为  $r = r(\theta), M(r, \theta)$  为  $L$  上任一点,  $M_0(2,0)$  为  $L$  上定点. 若极径  $OM_0, OM$  与曲线  $L$  所围成的曲边扇形面积值等于  $M_0, M$  两点间弧长的一半, 求曲线  $L$  的方程

解 根据(10)、(11)及所给条件得方程

$$
\frac {1}{2} \int_ {0} ^ {\theta} r ^ {2} (t) \mathrm {d} t = \frac {1}{2} \int_ {0} ^ {\theta} \sqrt {r ^ {2} (t) + [ r ^ {\prime} (t) ] ^ {2}} \mathrm {d} t,
$$

上式两边关于  $\theta$  求导，便得函数  $r = r(\theta)$  应满足的微分方程：

$$
r ^ {2} (\theta) = \sqrt {r ^ {2} (\theta) + [ r ^ {\prime} (\theta) ] ^ {2}},
$$

即

$$
r ^ {\prime} = \pm r \sqrt {r ^ {2} - 1}.
$$

用分离变量法求得它的通解为  $r = \sec (C\pm \theta)$  .再由初始条件  $r(0) = 2$  ，得  $C = \frac{\pi}{3}$  因此所求曲线  $L$  的方程为

$$
r = \sec \left(\frac {\pi}{3} \pm \theta\right).
$$

例12.6.4 设函数  $y(x)(x \geqslant 0)$  二阶可导且  $y'(x) > 0, y(0) = 1$ , 过曲线  $y = y(x)$  上任意一点  $P(x, y)$  作该曲线的切线及  $x$  轴的垂线, 上述两直线与  $x$  轴所围成的三角形的面积记为  $S_{1}$ , 区间  $[0, x]$  上以  $y = y(x)$  为曲边的曲边梯形面积记为  $S_{2}$ , 并设  $2S_{1} - S_{2}$  恒为 1, 求此曲线  $y = y(x)$  的方程.

解 由(3)知, 曲线  $y = y(x)$  在点  $P(x,y)$  处的切线与  $x$  轴的交点为  $\left(x - \frac{y}{y'},0\right)$ . 由  $y'(x) > 0, y(0) = 1$  知,  $y(x) > y(0) = 1 > 0 (x > 0)$ , 所以

$$
S _ {1} = \frac {1}{2} | y | \left| x - \left(x - \frac {y}{y ^ {\prime}}\right) \right| = \frac {y ^ {2}}{2 y ^ {\prime}}.
$$

又因为

$$
S _ {2} = \int_ {0} ^ {x} y (t) \mathrm {d} t,
$$

所以由条件  $2S_{1} - S_{2} = 1$  ，得

$$
\frac {y ^ {2}}{y ^ {\prime}} - \int_ {0} ^ {x} y (t) \mathrm {d} t = 1.
$$

在上式中代入  $x = 0$  并注意到  $y(0) = 1$ , 得  $y'(0) = 1$ . 另外, 在上式两边关于  $x$  求导并化简得

$$
y y ^ {\prime \prime} = (y ^ {\prime}) ^ {2}.
$$

令  $p = y'$ ，则上述方程可化为

$$
y p \frac {\mathrm {d} p}{\mathrm {d} y} = p ^ {2}.
$$

因为  $y^\prime >0$  ，即  $p > 0$  ，所以

$$
y \frac {\mathrm {d} p}{\mathrm {d} y} = p,
$$

即

$$
\frac {\mathrm {d} p}{p} = \frac {\mathrm {d} y}{y},
$$

解之得

$$
p = C _ {1} y.
$$

由初值条件  $y = 1, p = 1$  ，得  $C_1 = 1$  ，所以

$$
\frac {\mathrm {d} y}{\mathrm {d} x} = y.
$$

由此解得

$$
y = C _ {2} \mathrm {e} ^ {x}.
$$

再由初始条件  $y(0) = 1$  ，得  $C_2 = 1$  因此所求曲线的方程为

$$
y = \mathrm {e} ^ {x}.
$$

# 12.6.2 混合问题

设一容器内盛有含某种物质A的溶液, 现以速率  $v_{1}$  注入含物质A的浓度为  $c_{1}$  的液体, 在新注入的溶液与原溶液经搅拌而迅速成为均匀的浓度为  $c_{2}$  的混合物后, 又以速率  $v_{2}$  流出容器. 试建立容器内物质A的含量应满足的微分方程

设在时刻  $t$ , 容器内物质  $\mathrm{A}$  的含量为  $\dot{x}(t)$ . 则从  $t$  到  $t + \Delta t$  这段时间内,

容器内物质A的增量  $\triangle x = x(t + \triangle t) - x(t)$

注入容器的溶液内物质A的含量  $= c_{1}v_{1}\triangle t,$

流出容器的溶液内物质A的含量  $= c_{2}v_{2}\triangle t$

根据物质守恒定律, 有

$$
\triangle x = \dot {c} _ {1} v _ {1} \triangle t - c _ {2} v _ {2} \triangle t.
$$

两边同除以  $\triangle t$  ，并令  $\triangle t\to 0$  ，得微分方程

$$
\frac {\mathrm {d} x}{\mathrm {d} t} = c _ {1} v _ {1} - c _ {2} v _ {2}. \tag {12.6.1}
$$

例12.6.5 设一容器内开始时装有100升盐水, 其中含有10克的盐. 现在以每分钟5升的速率注入浓度为6克/升的浓盐水, 同时以每分钟4升的速率抽出混合均匀的盐水. 问在任意时刻  $t$  容器内的含盐量是多少? 在30分钟末容器内的含盐量是多少?

解 设  $t$  时刻容器内含盐量为  $x(t)$ 。则注入盐水的速率  $v_{1} = 5$  升/分，浓度  $c_{1} = 6$  克/升，抽出盐水的速率  $v_{2} = 4$  升/分。由于每分钟注入容器的盐水比抽出容器的盐水多1升，所以在  $t$  时刻容器内的盐水为  $100 + t$ ，从而抽出盐水的浓度  $c_{2} = \frac{x(t)}{100 + t}$  克/升。因此由方程 (12.6.1) 得

$$
{\frac {\mathrm {d} x}{\mathrm {d} t}} = 3 0 - {\frac {4 x (t)}{1 0 0 + t}},
$$

即

$$
{\frac {\mathrm {d} x}{\mathrm {d} t}} + {\frac {4 x}{1 0 0 + t}} = 3 0.
$$

这是一阶线性微分方程，可求得它的通解为

$$
x (t) = 6 (1 0 0 + t) + \frac {C}{(1 0 0 + t) ^ {4}}.
$$

再由初始条件  $x(0) = 10$  ，得  $C = -59 \times 10^{9}$ . 因此在时刻  $t$  容器内的含盐量为

$$
x (0) = 6 (1 0 0 + t) - \frac {5 9 \times 1 0 ^ {9}}{(1 0 0 + t) ^ {4}}.
$$

最后以  $t = 30$  代入上式, 得30分钟末容器内的含盐量为

$$
x (3 0) = 6 \times 1 3 0 - {\frac {5 9 \times 1 0 ^ {9}}{(1 0 0 + 3 0) ^ {4}}} \approx 5 7 3. 4 3 ({\mathrm {克}}).
$$

# 12.6.3 电路问题

电路问题中常常要用到基尔霍夫 (Kirchhoff) 定律, 基尔霍夫第一定律是: “在任一节点处, 流向节点的电流之和等于流出节点的电流之和”. 基尔霍夫第二定律是: “沿电路上的任一闭合回路的电压降之代数和等于零”. 注意, 还要熟悉用导数

表示的物理量, 如电流  $I = \frac{\mathrm{d}Q}{\mathrm{d}t}$  等.

例12.6.6 如图12.1所示的  $R - C$  电路, 把电容器  $C$  与电阻  $R$  串联结于电源  $E$  的两端, 当开关  $K$  拨到  $a$  点时电容器被充电, 充好电以后, 将开关拨到  $b$  点, 电容器通过电阻  $R$  而放电. 现在要求找出充、放电过程中, 电容器上的电荷  $Q$  随时间  $t$  的变化规律.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/e91c7962a199543c828cccd37d183c2cb4dfef5a3365fd964af9204013678a74.jpg)



图12.1


解 (1) 充电过程 设开始时电容器上电荷  $Q = 0$ , 把开关拨到  $a$ , 此时通过电阻  $R$  的电压降为  $RI$ , 通过电容器  $C$  的电压降为  $\frac{Q}{C}$ , 电源电动势为  $E$ . 由基尔霍夫第二定律, 得

$$
R I + \frac {Q}{C} = E.
$$

把  $I = \frac{\mathrm{d}Q}{\mathrm{d}t}$  代入上式, 得微分方程

$$
R \frac {\mathrm {d} Q}{\mathrm {d} t} + \frac {Q}{C} = E.
$$

它的通解为

$$
Q (t) = E C + C _ {1} \mathrm {e} ^ {- \frac {1}{R C} t}.
$$

再由初始条件  $Q(0) = 0$  ，得  $C_1 = -EC$  所以

$$
Q = E C \left(1 - \mathrm {e} ^ {- \frac {1}{R C} t}\right).
$$

这就是  $R - C$  电路充电过程中电容器上电荷的变化规律

(2) 放电过程 设充电至  $Q = Q_{0}$  时, 把开关拨到  $b$ , 电容器开始放电. 由基尔霍夫定律, 得

$$
R I + \frac {Q}{C} = 0,
$$

即

$$
R \frac {\mathrm {d} Q}{\mathrm {d} t} + \frac {Q}{C} = 0.
$$

它的通解为

$$
Q = C _ {2} \mathrm {e} ^ {- \frac {1}{R C} t}.
$$

把初始条件为  $Q(0) = Q_{0}$  代入上式，得

$$
Q = Q _ {0} \mathrm {e} ^ {- \frac {1}{r c} t}.
$$

这就是  $R - C$  电路放电过程中电容器上电荷的变化规律

# 12.6.4 力学问题

用微分方程求物体的运动规律常常要用到牛顿第二定律、牛顿万有引力定律、胡克定律等. 另外, 还要熟悉用导数表示的各种常见的变化率, 例如:

(1) 速度  $v = \frac{\mathrm{d}x}{\mathrm{d}t}$ ;

(2) 加速度  $a = \frac{\mathrm{d}v}{\mathrm{d}t} = \frac{\mathrm{d}^2x}{\mathrm{d}t^2}$ ;

(3) 角速度  $\omega = \frac{\mathrm{d}\theta}{\mathrm{d}t}$ ;

(4) 角加速度  $\beta = \frac{\mathrm{d}\omega}{\mathrm{d}t} = \frac{\mathrm{d}^2\theta}{\mathrm{d}t^2}$  等.

例12.6.7 一质量为  $m$  的物体在空气中从静止开始下落, 若空气阻力与物体下落的速度成正比, 比例系数为  $k$ , 求物体下落速度随时间的变化规律.

解 取物体下落的那条铅直线为  $Ox$  轴, 且设当  $t = 0$  时,  $x = 0, v = \frac{\mathrm{d}x}{\mathrm{d}t}$ . 由于物体在下降过程中受两个力的作用, 一个是向下的重力, 等于  $mg$ ; 另一个是向上的阻力, 等于  $kv$ . 根据牛顿第二定律, 得

$$
m \frac {\mathrm {d} v}{\mathrm {d} t} = m g - k v.
$$

这是一阶线性微分方程，也是可分离变量型微分方程，任选一种方法可求得它的通解为

$$
v = \frac {m g}{k} + C \mathrm {e} ^ {- \frac {k}{m} t}.
$$

再以初始条件  $v|_{t=0} = 0$  代入上式, 得  $C = -\frac{mg}{k}$ , 于是

$$
v = \frac {m g}{k} \left(1 - \mathrm {e} ^ {- \frac {k}{m} t}\right).
$$

这就是落体运动的速度  $v$  与时间  $t$  的函数关系

例12.6.8 设有一个弹簧, 它的上端固定, 下端挂一个质量为  $m$  的重物, 在点  $O$  处达到平衡. 如图12.2所示, 把重物向下拉至与点  $O$  相距  $s_0$  处, 然后以初速度  $v_0$  使重物发生振动. 又设重物在振动过程中所受的空气阻力与其运动速度成正比. 试求重物偏离平衡位置的位移  $x$  与时间  $t$  的关系 (弹簧本身的重量忽略不计).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/64e57fd916d7dec0bc2661e010c27496a33403a8a12045fb20928a6a213326d6.jpg)



图12.2


解 建立坐标系如图12.2所示。由于坐标原点位于重物的平衡点，所以重力和在平衡点处弹簧的弹性恢复力互相抵消。因此，对重物的振动过程中只需分析两个力的作用：一个力是使重物回到平衡位置  $O$  的弹性恢复力  $F_{1}$ ，另一个力是空气阻力  $F_{2}$ 。

由胡克(Hooke)定律知，弹簧使重物回到平衡位置的弹性恢复力和重物离开平衡位置的位移  $\pmb{x}$  成正比，即

$$
F _ {1} = - c x,
$$

其中  $c > 0$  为弹簧的弹性系数

由题设, 空气阻力  $F_{2}$  与重物运动的速度  $\mathcal{V}$  成正比, 方向与重物的运动方向相反, 即

$$
F _ {2} = - \mu v = - \mu \frac {\mathrm {d} x}{\mathrm {d} t},
$$

其中  $\mu > 0$  为阻尼系数

由牛顿第二定律得

$$
m \frac {\mathrm {d} ^ {2} x}{\mathrm {d} t ^ {2}} = - \mu \frac {\mathrm {d} x}{\mathrm {d} t} - c x,
$$

即

$$
\frac {\mathrm {d} ^ {2} x}{\mathrm {d} t ^ {2}} + 2 n \frac {\mathrm {d} x}{\mathrm {d} t} + k ^ {2} x = 0, \tag {12.6.2}
$$

其中  $2n = \frac{\mu}{m}, k^2 = \frac{c}{m}$ . 由题设初始条件为

$$
x (0) = s _ {0}, \quad x ^ {\prime} (0) = v _ {0}. \tag {12.6.3}
$$

方程 (12.6.2) 是二阶常系数线性微分方程, 它所反映的振动称为自由振动

方程 (12.6.2) 的特征方程为  $\lambda^2 + 2n\lambda + k^2 = 0$ ，其根为

$$
\lambda_ {1, 2} = - n \pm \sqrt {n ^ {2} - k ^ {2}}.
$$

以下按无阻尼  $(n = 0)$  、小阻尼  $(0 < n < k)$  、大阻尼  $(n > k > 0)$  、临界阻尼  $(n = k > 0)$  四种情形来分析系统的运动特征.

# 1. 无阻尼自由振动  $(n = 0)$

方程(12.6.2)变为

$$
\frac {\mathrm {d} ^ {2} x}{\mathrm {d} t ^ {2}} + k ^ {2} x = 0, \tag {12.6.4}
$$

它的通解为

$$
x = C _ {1} \cos k t + C _ {2} \sin k t.
$$

由初始条件(12.6.3)，可定出  $C_1 = s_0,C_2 = \frac{v_0}{k}$  于是无阻尼自由振动为

$$
x = s _ {0} \cos k t + \frac {v _ {0}}{k} \sin k t. \tag {12.6.5}
$$

为了便于说明 (12.6.5) 式所反映的振动现象, 令

$$
A = \sqrt {s _ {0} ^ {2} + \left(\frac {v _ {0}}{k}\right) ^ {2}}, \quad \tan \phi = \frac {k s _ {0}}{v _ {0}},
$$

则(12.6.5)式成为

$$
x = A \sin (k t + \phi). \tag {12.6.6}
$$

当  $s_0, v_0$  不全为零时,  $A > 0$ , 此时函数 (12.6.6) 所反映的振动就是简谐振动. 这个振动的振幅为  $A$ , 即重物离开平衡位置的最大距离. 振动的周期  $T = \frac{2\pi}{k}$ , 即重物两次达到最高点 (或最低点) 所需经过的时间.  $k$  称为角频率,  $\phi$  称为初相 (图 12.3).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/5e32abd86d3d1ed3a99cd3263e472e9f13e3e09fc13ac96d4eb71a127803b083.jpg)



图12.3


当  $s_0 = v_0 = 0$  时,  $x \equiv 0$ . 这说明系统 (12.6.4) 只有在非零初始能量的激励下才能引起振动; 否则, 既无外力作用, 又无初始能量激励, 该系统只能永远处于静止状态.

2. 小阻尼振动  $(0 < n < k)$

特征方程的根  $\lambda_{1,2} = -n\pm \mathrm{i}\omega$  （  $\omega = \sqrt{k^2 - n^2}$  ）是一对共轭复根，所以方程(12.6.2)的通解为

$$
x = \mathrm {e} ^ {- n t} \left(C _ {1} \cos \omega t + C _ {2} \sin \omega t\right).
$$

由初始条件(12.6.3)，可定出  $C_1 = s_0,C_2 = \frac{v_0 + ns_0}{\omega}$  于是小阻尼自由振动为

$$
x = \mathrm {e} ^ {- n t} \left(s _ {0} \cos \omega t + \frac {v _ {0} + n s _ {0}}{\omega} \sin \omega t\right).
$$

和无阻尼自由振动相仿, 上述解可写为

$$
x = A \mathrm {e} ^ {- n t} \sin (\omega t + \phi), \tag {12.6.7}
$$

其中

$$
A = \sqrt {s _ {0} ^ {2} + \frac {(v _ {0} + n s _ {0}) ^ {2}}{\omega^ {2}}}, \quad \tan \phi = \frac {s _ {0} \omega}{(n s _ {0} + v _ {0})}.
$$

从(12.6.7)式可以看出：一方面，由于函数(12.6.7)中含正弦函数  $\sin (\omega t + \phi)$ ，所以物体的运动是振荡的；另一方面，物体运动的振幅  $A\mathrm{e}^{-nt}$  随时间  $t$  的增大而减小。因此，物体随时间  $t$  的增大而作上下振动，最终趋于平衡位置(图12.4)。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/e18ba84024f225bdda9d47a4a6be6a5ab86b857fb856e833b3b37715ddd16b6c.jpg)



图12.4


3. 大阻尼振动  $(n > k)$

特征方程的根为

$$
\lambda_ {1} = - n + \sqrt {n ^ {2} - k ^ {2}}, \quad \lambda_ {2} = - n - \sqrt {n ^ {2} - k ^ {2}},
$$

于是方程(12.6.2)满足初始条件(12.6.3)的特解为

$$
x = C _ {1} \mathrm {e} ^ {\lambda_ {1} t} + C _ {2} \mathrm {e} ^ {\lambda_ {2} t}, \tag {12.6.8}
$$

其中

$$
\begin{array}{l} C _ {1} = \frac {\left(n + \sqrt {n ^ {2} - k ^ {2}}\right) s _ {0} + v _ {0}}{2 \sqrt {n ^ {2} - k ^ {2}}}, \\ C _ {2} = - \frac {\left(n - \sqrt {n ^ {2} - k ^ {2}}\right) s _ {0} + v _ {0}}{2 \sqrt {n ^ {2} - k ^ {2}}}. \\ \end{array}
$$

因为  $\lambda_1 < 0, \lambda_2 < 0$ , 所以解 (12.6.8) 右边的每一项都随时间  $t$  的无限增大而趋于零. 因此在大阻尼情形, 物体的运动按指数函数规律迅速衰减, 不会产生振动, 物体随时间  $t$  的增加而趋于平衡位置 (图 12.5).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/e2a0733d032c2b200e76616e07470811464e6e49bd798707811782339e42075b.jpg)



图12.5


4.临界阻尼振动  $(n = k)$

特征方程有重根  $\lambda_{1} = \lambda_{2} = -n,$  于是方程（12.6.2）的通解为

$$
x = \left(C _ {1} + C _ {2} t\right) \mathrm {e} ^ {- n t}.
$$

由初始条件 (12.6.3), 可定出  $C_1 = s_0, C_2 = v_0 + ns_0$ . 于是临界阻尼振动为

$$
x = \left[ s _ {0} + \left(v _ {0} + n s _ {0}\right) t \right] e ^ {- n t}. \tag {12.6.9}
$$

从(12.6.9)式可以看出, 物体在临界阻尼情况下也是按指数函数规律作衰减运动, 不具有振动性质, 物体也随时间  $t$  的增加而趋于平衡位置. 数值  $n = \omega$  称为阻尼的临界值, 意指物体处于振动状态和不振动状态的阻尼分界值.

例12.6.9 追线 设一动点  $p$  从原点出发沿  $y$  轴正方向移动, 同时有点  $M$  从点  $(c,0)$ $(c > 0)$  出发以速度  $b$  追赶动点  $p$ . 设动点  $p$  的速度为  $a$ , 求点  $M$  的运动曲线 (图12.6).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/b153af8cdc0a4e6c049c7dd9f1332062eec3e50a22fc50e5b406a5b7095ca1dc.jpg)



图12.6


解 (1) 为了求点  $M$  的运动曲线, 先建立曲线所满足的微分方程. 设在时刻  $t$ , 点  $M$  的坐标为  $(x, y)$ ,  $p$  的坐标为  $(X, Y)$ . 由题意, 得

$$
Y = a t, \tag {12.6.10}
$$

$$
\left(\frac {\mathrm {d} x}{\mathrm {d} t}\right) ^ {2} + \left(\frac {\mathrm {d} y}{\mathrm {d} t}\right) ^ {2} = b ^ {2}, \tag {12.6.11}
$$

$$
\frac {\mathrm {d} y}{\mathrm {d} x} = \frac {y - Y}{x}. \tag {12.6.12}
$$

把(12.6.10)代入(12.6.12)，得

$$
\frac {\mathrm {d} y}{\mathrm {d} x} = \frac {y - a t}{x},
$$

即

$$
x y ^ {\prime} = y - a t.
$$

上式两边关于  $x$  求导，得

$$
x y ^ {\prime \prime} = - a \frac {\mathrm {d} t}{\mathrm {d} x}. \tag {12.6.13}
$$

由(12.6.11)可以得到（取负号）

$$
\frac {\mathrm {d} t}{\mathrm {d} x} = - \frac {1}{b} \sqrt {1 + \left(y ^ {\prime}\right) ^ {2}}. \tag {12.6.14}
$$

由(12.6.13)和(12.6.14)，得

$$
x y ^ {\prime \prime} = \frac {a}{b} \sqrt {1 + \left(y ^ {\prime}\right) ^ {2}}. \tag {12.6.15}
$$

这就是追线所满足的微分方程, 初始条件为

$$
y (c) = 0, \quad y ^ {\prime} (c) = 0.
$$

(2)解方程，令  $y^\prime = z$  ，则方程(12.6.15)化为

$$
x z ^ {\prime} = \frac {a}{b} \sqrt {1 + z ^ {2}},
$$

分离变量, 得

$$
\frac {\mathrm {d} z}{\sqrt {1 + z ^ {2}}} = \frac {a}{b x} \mathrm {d} x,
$$

两边积分，得

$$
\ln (z + \sqrt {1 + z ^ {2}}) = \frac {a}{b} \ln x + \ln C _ {1}.
$$

由初始条件  $y(c) = 0, y'(c) = 0$  得  $C_1 = \left(\frac{1}{c}\right)^{\frac{a}{b}}$ , 所以

$$
z + \sqrt {z ^ {2} + 1} = \left(\frac {x}{c}\right) ^ {\frac {a}{b}}. \tag {12.6.16}
$$

因为  $\left(\sqrt{z^2 + 1} + z\right)\left(\sqrt{z^2 + 1} - z\right) = 1$ ，所以用  $\left(\sqrt{z^2 + 1} - z\right)$  乘 (12.6.16) 两边，得

$$
- z + \sqrt {z ^ {2} + 1} = \left(\frac {x}{c}\right) ^ {- \frac {a}{b}}. \tag {12.6.17}
$$

把(12.6.16)、(12.6.17)两式相减，得

$$
2 z = \left(\frac {x}{c}\right) ^ {\frac {a}{b}} - \left(\frac {x}{c}\right) ^ {- \frac {a}{b}},
$$

即

$$
\frac {\mathrm {d} y}{\mathrm {d} x} = \frac {1}{2} \left\{\left(\frac {x}{c}\right) ^ {\frac {a}{b}} - \left(\frac {x}{c}\right) ^ {- \frac {a}{b}} \right\}. \tag {12.6.18}
$$

下面分两种情况讨论：

(i) 当  $a \neq b$  时, 积分 (12.6.18) 式, 并利用初始条件  $y(c) = 0$ , 便得所求的追线方程为

$$
y = \frac {c}{2 \left(1 + \frac {a}{b}\right)} \left(\frac {x}{c}\right) ^ {1 + \frac {a}{b}} - \frac {c}{2 \left(1 - \frac {a}{b}\right)} \left(\frac {x}{c}\right) ^ {1 - \frac {a}{b}} + \frac {a b c}{b ^ {2} - a ^ {2}}.
$$

当  $a > b$  时, 因为  $1 - \frac{a}{b} < 0$ , 所以  $x$  不能取得零值, 这表明  $M$  点永远追不上  $p$  点;  $a < b$  时,  $1 - \frac{a}{b} > 0$ , 此时追线与  $y$  轴相交, 这表明  $M$  点可以追上  $p$  点. 令  $x = 0$  便得相遇点的纵坐标为

$$
y _ {1} = \frac {a b c}{b ^ {2} - a ^ {2}},
$$

所以  $M$  点追上  $\pmb{p}$  点所需要的时间为

$$
T = \frac {b c}{b ^ {2} - a ^ {2}}.
$$

(ii) 当  $a = b$  时, 方程 (12.6.18) 成为

$$
{\frac {\mathrm {d} y}{\mathrm {d} x}} = {\frac {1}{2}} \left({\frac {x}{c}} - {\frac {c}{x}}\right),
$$

积分, 并利用初始条件  $y(c) = 0$ , 便得所求的追线方程为

$$
y = \frac {x ^ {2} - c ^ {2}}{4 c} - \frac {c}{2} \ln \frac {x}{c}.
$$

此时追线与  $y$  轴不相交, 这表明  $M$  点永远追不上  $p$  点.

# 习题 12.6

1. 已知某曲线经过点  $(1,1)$ , 它的切线  $PT$  从切点  $P$  到  $x$  轴交点  $T$  的长度等于切线在  $x$  轴上的截距  $OT$ , 求这曲线的方程.

2. 设有连接点  $A(1,0)$  和点  $B(2,1)$  的一段向下凸的曲线弧  $\widehat{AB}$ , 对  $\widehat{AB}$  上的任一点  $P(x,y)$ , 曲线弧  $\widehat{AP}$  与直线  $\overline{AP}$  所围图形的面积为  $(x - 1)^3$ , 求曲线弧  $\widehat{AB}$  的方程.

3. 一容器内盛有盐水8升, 含盐2克. 现以4升/分的流速将含3克/升的盐水注入容器内, 同时以同样的速度抽出混合均匀的盐水.

(a) 求容器内在任意时刻的含盐量；

(b) 求在 8 分钟后容器内盐水的浓度;

(c) 问经过相当长时间后, 容器内的含盐量是多少?

4. 一容器内盛盐水200升，含盐600克。现以4升/分的流速注入1克/升的盐水，并以同样的速度抽出混合均匀的盐水，问经过几小时后容器内盐水浓度为1.01克/升？

5. 有一车间容积为  $10800\mathrm{m}^3$ ，开始时空气中含有  $0.12\%$  的二氧化碳。用一台风量为  $1500\mathrm{m}^3/\mathrm{min}$  的鼓风机鼓入含有  $0.04\%$  二氧化碳的新鲜空气，同时用一台排风机以相同风量将混合均匀的空气排出。问经过多少时间，才能使车间内空气所含二氧化碳的含量不超过  $0.06\%$ ？

6. 摩托艇以 5 米/秒的速度在静水上运动, 全速时停止了发动机, 过了 20 秒后, 艇的速度减至  $v_{1} = 3$  米/秒. 试确定发动机停止 2 分钟后艇的速度. 假定水的阻力与艇的运动速度成正比.

7. 一质量为  $m$  的质点作直线运动, 从速度等于零的时刻起, 有一个和时间成正比 (比例系数为  $k_{1}$ ) 的力作用在它上面. 此外质点又受到介质的阻力, 这阻力和速度成正比 (比例系数为  $k_{2}$ ). 试求质点的速度与时间的关系.

8. 位于坐标原点的我舰向位于点  $A(1,0)$  处的敌舰发射制导鱼雷，使鱼雷永远对准敌舰，已知敌舰以最大速度  $v_{0}$  在直线  $x = 1$  上行使。设鱼雷的速度大小是  $5v_{0}$ ，求鱼雷的航迹曲线的方程，又敌舰行驶多远时将被鱼雷击中？

# 第12章总练习题

1. 求下列微分方程的通解：

(1)  $y' + \frac{1}{x}y = \frac{1}{x(x^2 + 1)}$ ;

(2)  $(y - x^3)\mathrm{d}x - 2x\mathrm{d}y = 0;$

(3)  $y^{\prime \prime} + 4y^{\prime} + 4y = \mathrm{e}^{-2x}$

(4)  $y^{\prime \prime} + y^{\prime} = x^{2}$

(5)  $y^{\prime \prime} - 3y^{\prime} + 2y = xe^{x}$

(6)  $y^{\prime \prime} + 2y^{\prime} - 3y = \mathrm{e}^{-3x};$

(7)  $y^{\prime \prime} + 2y^{\prime} + y = xe^{x}$

(8)  $y^{\prime \prime} + y = x + \cos x$

2. 求下列微分方程满足所给初始条件的特解：

(1)  $x\frac{\mathrm{d}y}{\mathrm{d}x} = x - y,\quad y\Big|_{x = \sqrt{2}} = 0;$

(2)  $xy' + (1 - x)y = \mathrm{e}^{2x} \quad (0 < x < +\infty), \quad y(1) = 0$ ;

(3)  $x\ln x\mathrm{d}y + (y - \ln x)\mathrm{d}x = 0,\quad y\bigg|_{x = \mathrm{e}} = 1;$

(4)  $xy' + y = x\mathrm{e}^x$ ,  $y(1) = 1$ ;

(5)  $x^{2}y^{\prime} + xy = y^{2},\quad y\Big|_{x = 1} = 1;$

(6)  $(x^{2} - 1)\mathrm{d}y + (2xy - \cos x)\mathrm{d}x = 0,\quad y|_{x = 0} = 1.$

3. 通过适当的变换把下列微分方程化为变量可分离方程或线性方程, 并求解方程:

(1)  $\frac{\mathrm{d}y}{\mathrm{d}x} = (x + y)^2;$

(2)  $y' = (x - y)^2 + 1$ ;

(3)  $\frac{\mathrm{d}y}{\mathrm{d}x} + x \tan(y - x) = 1$ ;

(4)  $xy' + x + \sin(x + y) = 0$ ;

(5)  $y^\prime = ax + by + c;$

(6)  $\frac{1}{y} y' - \frac{1}{x}\ln y = x^2;$

(7)  $\mathrm{e}^y y' - \frac{1}{x}\mathrm{e}^y = x^2;$

(8)  $2xyy' = y^2 + x \tan \frac{y^2}{x}$ ;

(9)  $\frac{\mathrm{dy}}{\mathrm{dx}} = \frac{y^2 - x}{2y(x + 1)};$

(10)  $xy' + y = y \ln(xy)$ .

(11)  $(3x^{2} + 2xy - y^{2})\mathrm{d}x + (x^{2} - 2xy)\mathrm{d}y = 0.$

4. 求微分方程  $y''' + 6y'' + (9 + a^2)y' = 1$  的通解, 其中常数  $a > 0$ .

5. 设函数  $y = y(x)$  满足微分方程  $y'' - 3y' + 2y = 2\mathrm{e}^x$ ，其图形在点 (0,1) 处的切线与曲线  $y = x^2 - x + 1$  在该点处的切线重合，求函数  $y$  的解析表达式

6. 求微分方程  $y'' + 4y' + 4y = \mathrm{e}^{ax}$  之通解, 其中  $a$  为实数

7. 设有微分方程  $y' - 2y = \phi(x)$ ，其中  $\phi(x) = \left\{ \begin{array}{ll} 2, & \text{若 } x < 1, \\ 0, & \text{若 } x > 1. \end{array} \right.$  试求在  $(-\infty, +\infty)$  内的连续函数，使之在  $(-\infty, 1)$  和  $(1, +\infty)$  内都满足所给方程，且满足条件  $y(0) = 0$ .

8. 已知连续函数  $f(x)$  满足  $f(x) = \int_{0}^{3x} f\left(\frac{t}{3}\right) \, \mathrm{d}t + \mathrm{e}^{2x}$ ，求  $f(x)$ .

9. 设  $f(x) = \sin x - \int_0^x (x - t)f(t)\mathrm{d}t$ ，其中  $f$  有二阶连续导数，求  $f(x)$ .

10. 求微分方程  $y'' + a^2 y = \sin x$  的通解, 其中常数  $a > 0$ .

11. 利用代换  $y = \frac{u}{\cos x}$  将方程

$$
y ^ {\prime \prime} \cos x - 2 y ^ {\prime} \sin x + 3 y \cos x = e ^ {x}
$$

化简，并求出原方程的通解

12. 设  $y = \mathrm{e}^{x}$  是微分方程  $xy' + p(x)y = x$  的一个解, 求此微分方程满足条件  $y|_{x = \ln 2} = 0$  的特解.

13. 设  $f(x)$  具有二阶连续导数,  $f(0) = 0, f'(0) = 1$ , 且

$$
[ x y (x + y) - f (x) y ] \mathrm {d} x + [ f ^ {\prime} (x) + x ^ {2} y ] \mathrm {d} y = 0
$$

为一全微分方程, 求  $f(x)$  及此全微分方程的通解

14. 设函数  $f(x)$  在  $[0, +\infty)$  上可导， $f(0) = 0$ ，且反函数为  $g(x)$ . 若

$$
\int_ {0} ^ {f (x)} g (t) \mathrm {d} t = x ^ {2} \mathrm {e} ^ {x},
$$

求  $f(x)$

15. 设函数  $f(u)$  具有二阶连续导数, 而  $z = f(\mathrm{e}^{x}\sin y)$  满足方程

$$
\frac {\partial^ {2} z}{\partial x ^ {2}} + \frac {\partial^ {2} z}{\partial y ^ {2}} = e ^ {2 x} z,
$$

求  $f(u)$

16. 已知函数  $f(x)$  在  $(0, +\infty)$  内可导， $f(x) > 0$ ， $\lim_{x \to +\infty} f(x) = 1$ ，且满足

$$
\lim  _ {h \rightarrow 0} \left(\frac {f (x + h x)}{f (x)}\right) ^ {\frac {1}{h}} = \mathrm {e} ^ {\frac {1}{x}},
$$

求  $f(x)$

17. 设二阶常系数线性微分方程  $y'' + \alpha y' + \beta y = \gamma \mathrm{e}^x$  的一个特解为  $y = \mathrm{e}^{2x} + (1 + x)\mathrm{e}^x$ , 试确定常数  $\alpha, \beta, \gamma$ , 并求该方程的通解.

18. 已知

$$
y _ {1} = x \mathrm {e} ^ {x} + \mathrm {e} ^ {2 x}, \quad y _ {2} = x \mathrm {e} ^ {x} + \mathrm {e} ^ {- x}, \quad y _ {3} = x \mathrm {e} ^ {x} + \mathrm {e} ^ {2 x} - \mathrm {e} ^ {- x}
$$

是某二阶线性非齐次微分方程的三个解，求此微分方程

19. 求初值问题

$$
\left\{ \begin{array}{l} (y + \sqrt {x ^ {2} + y ^ {2}}) \mathrm {d} x - x \mathrm {d} y = 0 \quad (x > 0), \\ y \Big | _ {x = 1} = 0 \end{array} \right.
$$

的解.

20. 设  $f(x)$  为连续函数,

(1) 求初值问题  $\left\{ \begin{array}{l} y' + ay = f(x), \\ y|_{x=0} = 0 \end{array} \right.$  的解  $y(x)$ ，其中  $a$  是正常数；

(2) 若  $|f(x)| \leqslant k$  ( $k$  为常数), 证明: 当  $x \geqslant 0$  时, 有  $|y(x)| \leqslant \frac{k}{a} (1 - \mathrm{e}^{-ax})$ .

21. 在上半平面求一条向上凹的曲线, 其上任一点  $P(x,y)$  处的曲率等于此曲线在该点的法线段  $PQ$  长度的倒数 (  $Q$  是法线与  $\pmb{x}$  轴的交点), 且曲线在点(1,1)处的切线与  $\pmb{x}$  轴平行.

22. 设曲线  $L$  位于  $xOy$  平面的第一象限内,  $L$  上任一点  $M$  处的切线与  $y$  轴总相交, 交点记为  $A$ . 已知  $|\overrightarrow{MA}| = |\overrightarrow{OA}|$ , 且  $L$  过点  $\left(\frac{3}{2}, \frac{3}{2}\right)$ , 求  $L$  的方程.

23. 设对任意  $x > 0$ , 曲线  $y = f(x)$  上点  $(x, f(x))$  处的切线在  $y$  轴上的截距等于  $\frac{1}{x} \int_{0}^{x} f(t) \mathrm{d}t$ , 求  $f(x)$  的一般表达式.

24. 设  $y = y(x)$  是一向上凸的连续曲线, 其上任意一点  $(x, y)$  处的曲率为  $\frac{1}{\sqrt{1 + (y')^2}}$ , 且此曲线上点  $(0, 1)$  处的切线方程为  $y = x + 1$ , 求该曲线的方程, 并求函数  $y = y(x)$  的极值.

25. 设  $L$  是一条平面曲线, 其上任意一点  $P(x,y)(x > 0)$  到坐标原点的距离, 恒等于该点处的切线在  $y$  轴上的截距, 且  $L$  经过点  $\left(\frac{1}{2},0\right)$ .

(1) 试求曲线  $L$  的方程;

(2) 求  $L$  位于第一象限部分的一条切线, 使该切线与  $L$  及两坐标轴所围成图形的面积最小.

26. 求微分方程  $x \mathrm{d}y + (x - 2y) \mathrm{d}x = 0$  的一个解  $y = y(x)$ , 使得由曲线  $y = y(x)$  与直线  $x = 1, x = 2$  及  $x$  轴所围成的平面图形绕  $x$  轴旋转一周的旋转体体积最小.

27. 设函数  $f(x)$  在  $[1, +\infty)$  上连续, 若有曲线  $y = f(x)$ , 直线  $x = 1, x = t (t > 1)$  与  $x$  轴所围成的平面图形绕  $x$  轴旋转一周所成的旋转体体积为

$$
V (t) = \frac {\pi}{3} [ t ^ {2} f (t) - f (1) ].
$$

试求  $y = f(x)$  所满足的微分方程, 并求该微分方程满足条件  $y|_{x=2} = \frac{2}{9}$  的解.

28. 湖泊的水量为  $V$ , 每年排入湖泊内含污染物 A 的污水量为  $\frac{V}{6}$ , 流入湖泊内不含 A 的水量为  $\frac{V}{6}$ , 流出湖泊的水量为  $\frac{V}{3}$ . 已知 1999 年底湖中 A 的含量为  $5m_{0}$ , 超过国家规定指标, 为了治理污染, 从 2000 年初起, 限定排入湖泊中含 A 污水的浓度不超过  $\frac{m_{0}}{V}$ . 问至多需经过多少年, 湖泊中污染物 A 的含量降至  $m_{0}$  以内? (注: 设湖水中 A 的浓度是均匀的.)

29. 一个半球体状的雪堆, 其体积融化的速率与半球面面积  $S$  成正比, 比例常数  $K > 0$ . 假设在融化过程中雪堆始终保持半球体状, 已知半径为  $r_0$  的雪堆在开始融化的 3 小时内, 融化了其体积的  $\frac{7}{8}$ , 问雪堆全部融化需要多少小时?

30. 在某一人群中推广新技术是通过其中已掌握新技术的进行的。设该人群的总人数为  $N$ ，在  $t = 0$  时刻已掌握新技术的人数为  $x_0$ ，在任意时刻  $t$  已掌握新技术的人数为  $x(t)$ （将  $x(t)$  视为连续变量），其变化率与已掌握新技术和未掌握新技术人数之积成正比，比例常数  $k > 0$ ，求  $x(t)$ 。

31. 设物体  $A$  从点  $(0,1)$  出发，以速度大小为常数  $v$  沿  $y$  轴正向运动。物体  $B$  从点  $(-1,0)$  与  $A$  同时出发，其速度大小为  $2v$ ，方向始终指向  $A$ ，试建立物体  $B$  的运动轨迹所满足的微分方程，并写出初始条件。

32. 设单位质点在水平面内作直线运动, 初始速度  $v \bigg|_{t=0} = v_0$ . 已知阻力与速度成正比 (比例常数为 1), 问  $t$  为多少时此质点的速度为  $\frac{v_0}{3}$ ? 并求到此时刻该质点所经过的路程.

33. 从船上向海中沉放某种探测仪器, 按探测要求, 需确定仪器的下沉深度  $y$  (从海平面算起) 与下沉速度  $v$  之间的函数关系. 设仪器在重力作用下, 从海平面由静止开始铅直下沉, 在下沉过程中还受到阻力和浮力的作用. 设仪器的质量为  $m$ , 体积为  $B$ , 海水比重为  $\rho$ , 仪器所受的阻力与下沉速度成正比, 比例系数为  $k (k > 0)$ . 试建立  $y$  与  $v$  所满足的微分方程, 并求出函数关系式  $y = y(v)$ .

# 第13章 差分方程

到目前为止, 我们研究的变量基本上都是连续变化的. 但在生命科学、化学、物理、经济、管理等领域里有不少现象只能用在不同取值点上的各离散变量之间的关系来描述, 如递推关系等. 这种描述各离散变量之间的关系式就是所谓的“差分方程”.

本章主要介绍差分方程的基本概念和一些常系数线性差分方程的解法.

# 13.1 差分与差分方程的概念

# 13.1.1 差分的概念

设定义在整数集上的函数

$$
y _ {n} = f (n), \quad n = \dots , - 2, - 1, 0, 1, 2, \dots ,
$$

则函数  $y_{n} = f(n)$  的一阶差分定义为

$$
\nabla y _ {n} = y _ {n + 1} - y _ {n} = f (n + 1) - f (n),
$$

函数  $y_{n} = f(n)$  的二阶差分定义为一阶差分的差分，即

$$
\begin{array}{l} \nabla^ {2} y _ {n} = \nabla y _ {n + 1} - \nabla y _ {n} = y _ {n + 2} - 2 y _ {n + 1} + y _ {n} \\ = f (n + 2) - 2 f (n + 1) + f (n). \\ \end{array}
$$

由此可以看出, 当  $\nabla y_{n} > 0$  时,  $y_{n}$  随着  $n$  的增大在逐渐增加; 当  $\nabla y_{n} < 0$  时,  $y_{n}$  随着  $n$  的增大在逐渐减少. 可以证明, 若  $\nabla y_{n}$  为常数, 则  $y_{n}$  是  $n$  的一次多项式; 若  $\nabla^{2}y_{n}$  为常数, 则  $y_{n}$  是  $n$  的二次多项式.

类似, 三阶差分定义为二阶差分的差分. 一般地,  $k$  阶差分定义为  $k - 1$  阶差分的差分, 即

$$
\begin{array}{l} \nabla^ {k} y _ {n} = \nabla (\nabla^ {k - 1} y _ {n}) = \nabla^ {k - 1} y _ {n + 1} - \nabla^ {k - 1} y _ {n} \\ = \sum_ {i = 0} ^ {k} (- 1) ^ {i} C _ {k} ^ {i} y _ {n + k - i}, \quad k = 2, 3, \dots , \\ \end{array}
$$

其中  $\mathrm{C}_k^i = \frac{k!}{i!(k - i)!}$

例13.1.1 设  $y_{n} = 5n^{2} + 2n$  ，求  $\nabla y_{n}$  和  $\nabla^2 y_n$

解  $\nabla y_{n} = 5(n + 1)^{2} + 2(n + 1) - (5n^{2} + 2n) = 10n + 7,$

$$
\nabla^ {2} y _ {n} = \nabla (\nabla y _ {n}) = 1 0 (n + 1) + 7 - (1 0 n + 7) = 1 0.
$$

# 13.1.2 差分方程

我们知道, 微分方程是含有未知函数及其导数或微分的等式. 与微分方程类似, 差分方程也可以看成含有未知函数  $y_{n}$  及其差分  $\nabla y_{n}, \nabla^{2}y_{n}, \cdots$  的等式. 也就是说, 等式

$$
F (n, y _ {n}, \nabla y _ {n}, \dots , \nabla^ {k} y _ {n}) = 0
$$

就是差分方程. 利用差分公式, 可以将上式转化为函数  $y_{n}$  在不同取值点上的关系式. 于是差分方程的定义可以写为

定义13.1.1 含有未知函数两个或两个以上的函数值  $y_{n}, y_{n+1}, \cdots$  的等式称为常差分方程.

本章只讨论常差分方程，在不至于混淆的情况下，也称常差分方程为差分方程或方程.

在差分方程中出现的未知函数下标的最大差称为该差分方程的阶. 根据定义,  $k$  阶差分方程的一般形式为

$$
F (n, y _ {n}, y _ {n + 1}, \dots , y _ {n + k}) = 0,
$$

其中  $n$  是自变量,  $y_{n}$  是未知函数. 注意这里的  $y_{n}$  和  $y_{n + k}$  一定要出现

例如, 方程  $y_{n+1} - 3y_n = 0$  是一阶差分方程; 方程  $y_{n+2} + y_{n+1} - 2y_n = 3 \cdot 2^n$  是二阶差分方程. 注意, 方程  $y_{n+2} + 2y_{n+1} = 3n^2$  是一阶差分方程.

若将函数  $y_{n} = \phi (n)$  代入差分方程, 使其成为恒等式, 则称  $y_{n} = \phi (n)$  为该差分方程的解.

若差分方程的解中含有任意常数，且所含独立的任意常数的个数与差分方程的阶数相同，则称这样的解为该差分方程的通解。

由于通解中含有任意常数, 所以在应用时还需要确定这些常数的条件. 这种条件称为定解条件. 由定解条件确定了通解中的所有任意常数后所得到的解称为特解. 对  $k$  阶差分方程, 常见的定解条件是初始条件:

$$
y _ {0} = a _ {0}, y _ {1} = a _ {1}, \dots , y _ {k - 1} = a _ {k - 1},
$$

其中  $a_0, a_1, \dots, a_{k-1}$  都是已知常数

例13.1.2 验证  $y_{n} = C2^{n} + (n - 3)3^{n}$  是差分方程  $y_{n + 1} - 2y_{n} = n\cdot 3^{n}$  的通解, 并求满足初始条件  $y_0 = 1$  的特解.

解 (1) 将  $y_{n} = C2^{n} + (n - 3)3^{n}$  代入所给的方程, 得

$$
\begin{array}{l} \text {左 边} = C 2 ^ {n + 1} + (n - 2) 3 ^ {n + 1} - 2 \left(C 2 ^ {n} + (n - 3) 3 ^ {n}\right). \\ = n \cdot 3 ^ {n} = \text {右 边}, \\ \end{array}
$$

所以  $y_{n} = C2^{n} + (n - 3)3^{n}$  是所给方程的解. 又因为它含有一个任意常数而且给定的方程是一阶方程, 因此它是通解.

(2) 将初始条件  $y_0 = 1$  代入上面的通解, 得  $C = 4$ . 于是所求的特解为

$$
y _ {n} = 4 \cdot 2 ^ {n} + (n - 3) 3 ^ {n}.
$$

注意, 学习差分方程时应注意与微分方程的有关概念进行对比.

# 习题 13.1

1. 计算下列函数的差分：

(1)  $y_{n} = \ln (n + 2)$ , 求  $\nabla y_{n}$ ;

(2)  $y_{n} = (n + 2)^{2} + 1$  ，求  $\nabla^2 y_n$

(3)  $y_{n} = n^{3} + 2$  ，求  $\nabla^3 y_n$

(4)  $y_{n} = 3^{n}$ , 求  $\nabla^2 y_n$ .

2. 指出下列差分方程的阶数：

(1)  $ny_{n}^{2} - y_{n + 1}y_{n} + n = 0$ ;

(2)  $n^2 y_{n + 1} - ny_n = 2$

(3)  $y_{n + 2} + 5y_{n + 1} = n^3$ ;

(4)  $y_{n + 1} - y_{n - 1} = n + 2;$

(5)  $y_{n + 3} + 5y_{n + 2} + 6y_{n + 1} + 2y_n = 2^n$ ;

(6)  $y_{n + 2} + (n + 3)y_{n + 1} + 2ny_n + y_{n - 1} = 0.$

3. 试证下列各题中的函数是所给差分方程的解：

(1)  $(1 + y_{n})y_{n + 1} = y_{n},y_{n} = \frac{1}{n + 3};$

(2)  $y_{n + 2} + y_n = 0, y_n = 2\sin \frac{\pi}{2} n + 4\cos \frac{\pi}{2} n;$

(3)  $y_{n + 2} - 6y_{n + 1} + 9y_n = 0, y_n = n\cdot 3^n;$

(4)  $y_{n + 2} - (a + b)y_{n + 1} + aby_n = 0$ ,  $y_n = C_1a^n + C_2b^n$ .

4. 已知函数  $y_{n} = d^{n}$  是差分方程  $y_{n + 2} - 6y_{n + 1} - 16y_{n} = 0$  的解, 求常数  $d$  的值.

# 13.2 常系数线性差分方程

若  $k$  阶差分方程关于未知函数的函数值  $y_{n}, y_{n+1}, \cdots, y_{n+k}$  都是线性的, 则称此方程为  $k$  阶线性差分方程, 它的一般形式为

$$
y _ {n + k} + p _ {1} (n) y _ {n + k - 1} + \dots + p _ {k} (n) y _ {n} = q (n), \tag {13.2.1}
$$

其中  $p_1(n), p_2(n), \dots, p_k(n)$  和  $q(n)$  是已知函数，而且  $p_k(n) \neq 0$

当  $q(n)\equiv 0$  时，方程(13.2.1)变为

$$
y _ {n + k} + p _ {1} (n) y _ {n + k - 1} + \dots + p _ {k} (n) y _ {n} = 0, \tag {13.2.2}
$$

方程 (13.2.2) 称为方程 (13.2.1) 所对应的  $k$  阶线性齐次差分方程. 当  $q(n) \neq 0$  时, 方程 (13.2.1) 又称为  $k$  阶线性非齐次差分方程, 习惯上把  $q(n)$  称为方程 (13.2.1) 的非齐次项.

# 13.2.1 线性差分方程解的性质

由于线性差分方程的结构与线性常微分方程的结构类似，所以线性差分方程也有类似于线性常微分方程的性质.这里我们不加证明地叙述如下：

定理13.2.1 设  $y_{1}(n), y_{2}(n), \dots, y_{k}(n)$  是  $k$  阶线性齐次差分方程 (13.2.2) 的  $k$  个线性无关的特解，则

$$
y (n) = C _ {1} y _ {1} (n) + C _ {2} y _ {2} (n) + \dots + C _ {k} y _ {k} (n)
$$

是方程(13.2.2)的通解,其中  $C_1,C_2,\dots ,C_k$  是任意常数

由定理13.2.1可知, 只要求出  $k$  阶线性齐次差分方程的  $k$  个线性无关的特解, 就可以得到该方程的通解

定理13.2.2 设  $\tilde{y}(n)$  是  $k$  阶线性非齐次差分方程(13.2.1)的一个特解,  $Y(n) = C_{1}y_{1}(n) + C_{2}y_{2}(n) + \dots + C_{k}y_{k}(n)$  是相应的线性齐次差分方程(13.2.2)的通解, 则

$$
y (n) = Y (n) + \tilde {y} (n) = C _ {1} y _ {1} (n) + C _ {2} y _ {2} (n) + \dots + C _ {k} y _ {k} (n) + \tilde {y} (n)
$$

是  $k$  阶线性非齐次差分方程(13.2.1)的通解

定理13.2.3 设  $y_{1}(n), y_{2}(n)$  分别是  $k$  阶线性非齐次差分方程

$$
y _ {n + k} + p _ {1} (n) y _ {n + k - 1} + \dots + p _ {k} (n) y _ {n} = q _ {1} (n)
$$

和

$$
y _ {n + k} + p _ {1} (n) y _ {n + k - 1} + \dots + p _ {k} (n) y _ {n} = q _ {2} (n)
$$

的解, 则  $y(n) = ay_{1}(n) + by_{2}(n)$  是线性非齐次差分方程

$$
y _ {n + k} + p _ {1} (n) y _ {n + k - 1} + \dots + p _ {k} (n) y _ {n} = a q _ {1} (n) + b q _ {2} (n)
$$

的解, 其中  $a, b$  是常数.

# 13.2.2 常系数线性齐次差分方程的解

如果  $k$  阶线性差分方程(13.2.2)可以写成

$$
y _ {n + k} + p _ {1} y _ {n + k - 1} + \dots + p _ {k} y _ {n} = 0, \tag {13.2.3}
$$

其中  $p_1, p_2, \dots, p_k$  都是已知常数，且  $p_k \neq 0$ ，则称方程 (13.2.3) 为  $\pmb{k}$  阶常系数线性齐次差分方程。

下面讨论一阶常系数线性齐次差分方程和二阶常系数线性齐次差分方程的解法.

1. 一阶常系数线性齐次差分方程

当  $k = 1$  时，方程(13.2.3)成为

$$
y _ {n + 1} + p y _ {n} = 0, \tag {13.2.4}
$$

其中  $p$  是已知的非零常数. 对于一阶常系数线性差分方程 (13.2.4), 直接运用迭代方法或等比数列通项公式就可以得到

$$
y _ {n} = (- p) ^ {n} y _ {0}.
$$

由此得到方程(13.2.4)的通解

$$
y _ {n} = C (- p) ^ {n},
$$

其中  $C$  是任意常数

2. 二阶常系数线性齐次差分方程

二阶常系数线性齐次差分方程的一般形式为

$$
y _ {n + 2} + p _ {1} y _ {n + 1} + p _ {2} y _ {n} = 0, \tag {13.2.5}
$$

其中  $p_1, p_2$  是已知常数，且  $p_2 \neq 0$ .

由定理13.2.1知，求二阶常系数线性齐次差分方程(13.2.5)的通解，归结为求方程(13.2.5）的两个线性无关解．前面我们得到一阶方程(13.2.4）的通解  $y_{n} = C(-p)^{n}$  ，从而得到它的一个特解  $y_{n} = (-p)^{n}$  .与微分方程的情形类似，我们用指数函数  $y_{n} = \lambda^{n}(\lambda \neq 0)$  来尝试，看是否能找到适当的常数  $\lambda$  ，使得函数  $y_{n} = \lambda^{n}$  满足方程(13.2.5).为此，将  $y_{n} = \lambda^{n}$  代入方程(13.2.5)，得到

$$
\lambda^ {n} \left(\lambda^ {2} + p _ {1} \lambda + p _ {2}\right) = 0.
$$

由于  $\lambda^n \neq 0$ , 所以  $y_n = \lambda^n$  是方程 (13.2.5) 解的充要条件是  $\lambda$  满足代数方程

$$
\lambda^ {2} + p _ {1} \lambda + p _ {2} = 0. \tag {13.2.6}
$$

代数方程 (13.2.6) 称为差分方程 (13.2.5) 的特征方程

与微分方程的情形类似, 根据特征方程 (13.2.6) 根的情况, 可以得到差分方程 (13.2.5) 的两个线性无关解, 从而得到它的通解.

由代数学知道, 特征方程 (13.2.6) 有两个根, 分别记为  $\lambda_{1}$  和  $\lambda_{2}$ . 它们有三种不同的情形:

(1) 当  $\lambda_1, \lambda_2$  为两个不同的实根  $(\lambda_1 \neq \lambda_2)$  时，方程 (13.2.5) 的通解为

$$
y (n) = C _ {1} \lambda_ {1} ^ {n} + C _ {2} \lambda_ {2} ^ {n}.
$$

(2) 当  $\lambda_1 = \lambda_2 = \lambda$  为两个相同的实根时, 方程 (13.2.5) 的通解为

$$
y (n) = C _ {1} \lambda^ {n} + C _ {2} n \lambda^ {n},
$$

即

$$
y (n) = \left(C _ {1} + C _ {2} n\right) \lambda^ {n}.
$$

(3) 当  $\lambda_1, \lambda_2$  为一对共轭复根时，把这对复根写成指数形式：

$$
\lambda_ {1} = r \mathrm {e} ^ {\mathrm {i} \beta}, \quad \lambda_ {2} = r \mathrm {e} ^ {- \mathrm {i} \beta},
$$

其中  $\beta \in (0,\pi)$  .则方程(13.2.5)的通解为

$$
y (n) = r ^ {n} \left(C _ {1} \cos \beta n + C _ {2} \sin \beta n\right).
$$

例13.2.1 求方程  $y_{n + 2} + 6y_{n + 1} + 9y_n = 0$  的通解

解 所给方程的特征方程为

$$
\lambda^ {2} + 6 \lambda + 9 = 0,
$$

它的根是  $\lambda_1 = \lambda_2 = -3$ . 于是所求的通解为

$$
y _ {n} = C _ {1} (- 3) ^ {n} + C _ {2} n (- 3) ^ {n}.
$$

例13.2.2 求方程  $y_{n + 2} - 2y_{n + 1} + 2y_n = 0$  的通解

解 所给方程的特征方程为

$$
\lambda^ {2} - 2 \lambda + 2 = 0,
$$

它的根是  $\lambda_{1,2} = 1 \pm \mathrm{i}$ . 把这对复根写成指数形式:  $\lambda_1 = \sqrt{2}\mathrm{e}^{\frac{\pi}{4}\mathrm{i}},\lambda_2 = \sqrt{2}\mathrm{e}^{-\frac{\pi}{4}\mathrm{i}}$  ，于是所求的通解为

$$
y _ {n} = (\sqrt {2}) ^ {n} \left(C _ {1} \cos {\frac {\pi}{4}} n + C _ {2} \sin {\frac {\pi}{4}} n\right).
$$

上述结果可以推广到  $k$  阶常系数线性齐次差分方程

$$
y _ {n + k} + p _ {1} y _ {n + k - 1} + \dots + p _ {k} y _ {n} = 0, \tag {13.2.7}
$$

其中  $p_1, p_2, \dots, p_k$  都是已知常数，且  $p_k \neq 0$ 。它的特征方程为

$$
\lambda^ {k} + p _ {1} \lambda^ {k - 1} + p _ {2} \lambda^ {k - 2} + \dots + p _ {k} = 0. \tag {13.2.8}
$$

根据特征方程 (13.2.8) 的  $k$  个根的各种情况, 可以求出方程 (13.2.7) 的  $k$  个线性无关的特解, 再由定理 13.2.1 就可以得到方程 (13.2.8) 的通解

# 13.2.3 常系数线性非齐次差分方程的解

$k$  阶常系数线性非齐次差分方程的一般形式为

$$
y _ {n + k} + p _ {1} y _ {n + k - 1} + \dots + p _ {k} y _ {n} = q (n), \tag {13.2.9}
$$

其中  $p_1, p_2, \dots, p_k$  都是已知常数，且  $p_k \neq 0$ 。由定理13.2.2可知，只要求出相应的齐次方程

$$
y _ {n + k} + p _ {1} y _ {n + k - 1} + \dots + p _ {k} y _ {n} = 0
$$

的通解

$$
Y (n) = C _ {1} y _ {1} (n) + \dots + C _ {k} y _ {k} (n)
$$

与非齐次方程 (13.2.9) 的一个特解  $\tilde{y}(n)$ , 把两者相加, 即

$$
y (n) = Y (n) + \tilde {y} (n)
$$

就可以得到非齐次方程(13.2.9)的通解

对于非齐次项  $q(n)$  的两种特殊形式，可以用类似于线性常微分方程的待定系数法求得非齐次方程(13.2.9)的一个特解  $\tilde{y} (n)$

(1) 若  $q(n) = d^{n}P_{m}(n)$ , 其中  $d$  是已知的非零常数,  $P_{m}(n)$  为  $n$  的  $m$  次实系数多项式, 则方程有特解

$$
\tilde {y} (n) = n ^ {k} d ^ {n} Q _ {m} (n),
$$

其中  $Q_{m}(n)$  是与  $P_{m}(n)$  同次  $(m$  次)的待定多项式, 而  $k$  则依据  $d$  不是特征方程的根或是特征方程的  $s$  重根而分别取值为0或  $s(1\leqslant s\leqslant k)$

(2) 若  $q(n) = d^{n}[P_{l}(n)\cos \beta n + P_{s}(n)\sin \beta n]$ , 其中  $d$  是非零实数,  $\beta$  不是  $\pi$  的整数倍,  $P_{l}(n)$  和  $P_{s}(n)$  分别是  $l$  次和  $s$  次多项式, 则方程有特解

$$
\tilde {y} (n) = n ^ {k} d ^ {n} [ A _ {m} (n) \cos \beta n + B _ {m} (n) \sin \beta n ],
$$

其中  $A_{m}(n), B_{m}(n)$  是  $m$  次的待定多项式,  $m = \max \{l,s\}$ , 而  $k$  则依据  $d_{1} = d\mathrm{e}^{\mathrm{i}\beta} = d(\cos \beta +\mathrm{i}\sin \beta)$  不是特征方程的根或者是特征方程的  $s$  重根而分别取0或1.  $s(1\leqslant s\leqslant k)$ .

特别对一阶常系数线性非齐次差分方程  $(k = 1)$

$$
y _ {n + 1} + p y _ {n} = q (n),
$$

其中  $p$  是非零常数

当  $q(n) = d^{n}P_{m}(n)$  时, 其中  $d$  是已知的非零常数,  $P_{m}(n)$  为  $n$  的  $m$  次实系数多项式, 则方程有特解

$$
\tilde {y} (n) = n ^ {k} d ^ {n} Q _ {m} (n),
$$

其中  $Q_{m}(n)$  是与  $P_{m}(n)$  同次  $(m$  次)的待定多项式.当  $d\neq -p$  时，  $k = 0;$  而当 $d = -p$  时，  $k = 1$

当  $q(n) = d^{n}[P_{l}(n)\cos \beta n + P_{s}(n)\sin \beta n]$  时, 其中  $d$  是非零实数,  $\beta$  不是  $\pi$  的整数倍,  $P_{l}(n)$  和  $P_{s}(n)$  分别是  $l$  次和  $s$  次多项式, 则方程有特解

$$
\tilde {y} (n) = d ^ {n} [ A _ {m} (n) \cos \beta n + B _ {m} (n) \sin \beta n ],
$$

其中  $A_{m}(n),B_{m}(n)$  是  $m$  次的待定多项式，  $m = \max \{l,s\}$

例13.2.3 求方程  $y_{n + 1} + 5y_n = n^2 +1$  的通解

解 (1) 相应齐次方程  $y_{n+1} + 5y_n = 0$  的特征方程

$$
\lambda + 5 = 0
$$

的根  $\lambda = -5$  ，所以齐次方程的通解为

$$
Y (n) = C (- 5) ^ {n}.
$$

(2) 原方程的非齐次项可写为

$$
q (n) = d ^ {n} P _ {m} (n),
$$

其中  $d = 1$  不是特征方程的根,  $P_{m}(n) = n^{2} + 1$  是2次多项式, 所以应设原方程的特解为

$$
\tilde {y} (n) = b _ {0} n ^ {2} + b _ {1} n + b _ {2}.
$$

把它代入原方程, 得

$$
b _ {0} (n + 1) ^ {2} + b _ {1} (n + 1) + b _ {2} + 5 (b _ {0} n ^ {2} + b _ {1} n + b _ {2}) = n ^ {2} + 1,
$$

即

$$
6 b _ {0} n ^ {2} + (2 b _ {0} + 6 b _ {1}) n + b _ {0} + b _ {1} + 6 b _ {2} = n ^ {2} + 1.
$$

令等式两边同次幂项的系数相等, 得  $b_{0} = \frac{1}{6}, b_{1} = -\frac{1}{18}, b_{2} = \frac{4}{27}$ . 因此原方程有一个特解  $\tilde{y}(n) = \frac{1}{6} n^{2} - \frac{1}{18} n + \frac{4}{27}$ , 从而原方程的通解为

$$
y _ {n} = C (- 5) ^ {n} + \frac {1}{6} n ^ {2} - \frac {1}{1 8} n + \frac {4}{2 7}.
$$

例13.2.4 求方程  $y_{n + 2} + 5y_{n + 1} + 6y_n = n + 2$  的通解

解 (1) 相应齐次方程  $y_{n+2} + 5y_{n+1} + 6y_n = 0$  的特征方程

$$
\lambda^ {2} + 5 \lambda + 6 = 0
$$

有根  $\lambda_{1} = -2, \lambda_{2} = -3$ ，所以齐次方程的通解为

$$
Y (n) = C _ {1} (- 2) ^ {n} + C _ {2} (- 3) ^ {n}.
$$

(2) 原方程的非齐次项可写为

$$
q (n) = d ^ {n} P _ {m} (n),
$$

其中  $d = 1$  不是特征方程的根,  $P_{m}(n) = n + 2$  是1次多项式, 所以应设原方程的特解为

$$
\tilde {y} (n) = b _ {0} n + b _ {1}.
$$

把它代入原方程, 得

$$
b _ {0} (n + 2) + b _ {1} + 5 \left[ b _ {0} (n + 1) + b _ {1} \right] + 6 \left[ b _ {0} n + b _ {1} \right] = n + 2,
$$

即

$$
1 2 b _ {0} n + 7 b _ {0} + 1 2 b _ {1} = n + 2.
$$

令等式两边同次幂项的系数相等，得  $b_{0} = \frac{1}{12}, b_{1} = \frac{17}{144}$  因此原方程有一个特解  $\tilde{y}(n) = \frac{1}{12} n + \frac{7}{144}$ ，从而原方程的通解为

$$
y _ {n} = C _ {1} (- 2) ^ {n} + C _ {2} (- 3) ^ {n} + \frac {1}{1 2} n + \frac {1 7}{1 4 4}.
$$

例13.2.5 求方程  $y_{n + 2} - 4y_{n + 1} + 4y_n = 2^n$  的通解

解 (1) 相应齐次方程  $y_{n+2} - 4y_{n+1} + 4y_n = 0$  的特征方程

$$
\lambda^ {2} - 4 \lambda + 4 = 0
$$

有根  $\lambda_1 = \lambda_2 = 2$  ，所以齐次方程的通解为

$$
Y (n) = C _ {1} 2 ^ {n} + C _ {2} n 2 ^ {n}.
$$

(2) 原方程的非齐次项可写为

$$
q (n) = d ^ {n} P _ {m} (n),
$$

其中  $d = 2$  是特征方程的二重根,  $P_{m}(n) = 1$  是零次多项式, 所以应设原方程的特解为

$$
\tilde {y} (n) = b n ^ {2} 2 ^ {n}.
$$

把它代入原方程, 得

$$
(n + 2) ^ {2} b 2 ^ {n + 2} - 4 (n + 1) ^ {2} b 2 ^ {n + 1} - 4 n ^ {2} b 2 ^ {n} = 2 ^ {n}.
$$

经整理, 得  $8b = 1$ , 即  $b = \frac{1}{8}$ . 因此原方程有一个特解  $\tilde{y}(n) = \frac{1}{8} n^2 2^n$ , 从而原方程的通解为

$$
y _ {n} = C _ {1} 2 ^ {n} + C _ {2} n 2 ^ {n} + \frac {1}{8} n ^ {2} 2 ^ {n}.
$$

例13.2.6 求方程  $y_{n + 2} + 4y_n = 2^n\sin \frac{\pi}{2} n$  的通解

解 (1) 相应齐次方程  $y_{n+2} + 4y_n = 0$  的特征方程

$$
\lambda^ {2} + 4 = 0
$$

有根  $\lambda_{1} = 2\mathrm{i},\lambda_{2} = -2\mathrm{i}$  .把这对复根写成指数形式：  $\lambda_1 = 2\mathrm{e}^{\frac{\pi}{2}\mathrm{i}},\lambda_2 = 2\mathrm{e}^{-\frac{\pi}{2}\mathrm{i}}$  ，于是齐次方程的通解为

$$
Y (n) = 2 ^ {n} \left(C _ {1} \cos {\frac {\pi}{2}} n + C _ {2} \sin {\frac {\pi}{2}} n\right).
$$

(2) 原方程的非齐次项可写为

$$
q (n) = d ^ {n} \left[ P _ {l} (n) \cos \beta n + P _ {s} (n) \sin \beta n \right],
$$

其中  $d = 2, \beta = \frac{\pi}{2}, P_l(n) = 0, P_s(n) = 1$  都是零次多项式. 因为  $d_1 = d\mathrm{e}^{\mathrm{i}\beta} = 2\mathrm{i}$  是特征方程的根，所以应设原方程的特解为

$$
\tilde {y} (n) = n 2 ^ {n} \left(a \cos \frac {\pi}{2} n + b \sin \frac {\pi}{2} n\right).
$$

把它代入原方程, 得

$$
- 8 \left(a \cos {\frac {\pi}{2}} n + b \sin {\frac {\pi}{2}} n\right) = \sin {\frac {\pi}{2}} n.
$$

令等式两边同类项的系数相等, 得  $a = 0, b = -\frac{1}{8}$ . 因此原方程有一个特解  $\tilde{y}(n) = -\frac{1}{8} n2^n \sin \frac{\pi}{2} n$ , 从而原方程的通解为

$$
y _ {n} = 2 ^ {n} \left(C _ {1} \cos \frac {\pi}{2} n + C _ {2} \sin \frac {\pi}{2} n\right) - \frac {1}{8} n 2 ^ {n} \sin \frac {\pi}{2} n.
$$

本节介绍了二阶常系数线性差分方程的求解方法，总结如下：

(1) 二阶常系数线性齐次差分方程  $y_{n+2} + p_1y_{n+1} + p_2y_n = 0$ , 它的特征方程为  $\lambda^2 + p_1\lambda + p_2 = 0$ , 特征根为  $\lambda_{1,2} = \frac{-p_1 \pm \sqrt{p_1^2 - 4p_2}}{2}$ .

(i) 当特征方程有实根  $\lambda_1 \neq \lambda_2$  时, 通解为  $y = C_1\lambda_1^n + C_2\lambda_2^n$ ;

(ii) 当特征方程有实根  $\lambda_1 = \lambda_2 = \lambda$  时, 通解为  $y = (C_1 + C_2 n) \lambda^n$ ;

(iii) 当  $\lambda_1, \lambda_2$  为一对共轭复根时, 把这对复根写成指数形式:  $\lambda_1 = r\mathrm{e}^{\mathrm{i}\beta}, \lambda_2 = r\mathrm{e}^{-\mathrm{i}\beta}$ , 其中  $\beta \in (0,\pi)$ . 通解为  $y(n) = r^{n}(C_{1}\cos \beta n + C_{2}\sin \beta n)$ .

以上结论可以推广到  $k$ $(k\geqslant 1)$  阶常系数线性齐次差分方程

(2) 二阶常系数线性非齐次差分方程  $y_{n+2} + p_1y_{n+1} + p_2y_n = q(n)$ , 由线性方程解的结构  $y = Y(n) + \tilde{y}(n)$  知, 主要是求出特解  $\tilde{y}(n)$ . 求  $\tilde{y}(n)$  一般用待定系数法.

(i) 若  $q(n) = d^{n}P_{m}(n)$ , 则设

$$
\tilde {y} (n) = n ^ {k} d ^ {n} \dot {Q} _ {m} (n),
$$

其中  $Q_{m}(n)$  是与  $P_{m}(n)$  同次  $(m$  次)的待定多项式, 而  $k$  则依据  $d$  不是特征方程的根、是特征方程的单根或是特征方程的二重根而分别取值为0、1或2.

(ii) 若  $q(n) = d^{n}[P_{l}(n)\cos \beta n + P_{s}(n)\sin \beta n]$ , 则设

$$
\tilde {y} (n) = n ^ {k} d ^ {n} \left[ A _ {m} (n) \cos \beta n + B _ {m} (n) \sin \beta n \right],
$$

其中  $A_{m}(n), B_{m}(n)$  是  $m$  次的待定多项式,  $m = \max \{l,s\}$ , 而  $k$  则依据  $d_{1} = d(\cos \beta + \mathrm{i}\sin \beta)$  不是或者是特征方程的根而分别取 0 或 1.

# 习题 13.2

1. 证明函数  $y_{1}(n) = (-1)^{n}$  和  $y_{2}(n) = 2^{n}$  是差分方程

$$
y _ {n + 2} - y _ {n + 1} - 2 y _ {n} = 0
$$

的两个线性无关的特解，并求该方程的通解

2. 求下列二阶线性齐次差分方程的通解或特解：

(1)  $y_{n + 2} + 3y_{n + 1} - 10y_n = 0$ ;

(2)  $y_{n+2} + 2y_{n+1} - 8y_n = 0$ ;

(3)  $y_{n + 2} - y_n = 0$

(4)  $y_{n + 2} + y_n = 0$

(5)  $y_{n + 2} - 2y_{n + 1} + 5y_n = 0;$

(6)  $4y_{n + 2} - 12y_{n + 1} + 9y_n = 0.$

(7)  $y_{n+2} - 2y_{n+1} - 3y_n = 0, y_0 = 0, y_1 = 1$ ;

(8)  $y_{n + 2} - y_{n + 1} + y_n = 0, y_0 = 1, y_1 = 2.$

3. 求下列二阶线性非齐次差分方程的通解或特解：

(1)  $y_{n + 2} - 10y_{n + 1} + 25y_n = 2^n;$

(2)  $y_{n + 2} + 4y_{n + 1} - 5y_n = 2n - 3$ ;

(3)  $y_{n + 2} - 3y_{n + 1} + 2y_n = 1 - 2n;$

(4)  $y_{n + 2} + 4y_{n + 1} + 4y_n = (-2)^n (n + 1)$ ;

(5)  $y_{n + 2} - 10y_{n + 1} + 25y_n = 3^n +2n + 5;$

(6)  $y_{n + 2} + y_n = 3\cos \frac{\pi}{2} n, y_0 = \frac{3}{2}, y_1 = 2.$

4. 求下列线性差分方程的通解或特解：

(1)  $y_{n + 2} + 3y_{n + 1} = 0;$

(2)  $y_{n + 1} - 2y_n = 2n^2 -1;$

(3)  $y_{n + 1} - y_n = n + 3$

(4)  $y_{n + 1} - 3y_n = 3^n$

(5)  $y_{n + 1} - 2y_n = -\cos 2n;$

(6)  $y_{n + 1} + 2y_n = 2n - 1 + \mathrm{e}^n$

(7)  $y_{n + 1} + 2y_n = 3\cdot 2^n$  ，  $y_0 = 4$

# 13.3 差分方程应用举例

差分方程在经济、管理等领域里有广泛的应用，用差分方程解决实际问题的一般步骤如下：

(1) 分析问题的特点, 设定好实际问题中的未知函数, 建立差分方程并提出定解条件;

(2) 根据定解条件求出差分方程的特解;

(3) 用所得到的解给实际问题一个满意的答复

例13.3.1 一年开始时买来一对雌雄各一的幼兔，在它们长成一对成兔一个月后每月生一对异性幼兔，而每对幼兔在一个月后长成成兔。如果这样一代一代繁殖下去，问第  $n$  个月开始时兔子的对数是多少？

解 记第  $n$  个月开始时, 有  $y_{n} = y(n)$  对兔子, 其中成兔的对数为  $a(n)$ , 幼兔的对数为  $b(n)$ , 则  $y(0) = y(1) = 1$ , 而且

$$
y (n) = a (n) + b (n).
$$

一个月以后, 原先的幼兔长成成兔,  $a(n)$  对成兔生  $a(n)$  对幼兔,  $b(n)$  对幼兔长成  $b(n)$  对成兔. 因此

$$
a (n + 1) = a (n) + b (n), \quad b (n + 1) = a (n).
$$

由此可得

$$
y _ {n + 2} - y _ {n + 1} - y _ {n} = 0,
$$

这是二阶常系数线性齐次差分方程，它的特征方程

$$
\lambda^ {2} - \lambda - 1 = 0
$$

有根  $\lambda_{1} = \frac{1 + \sqrt{5}}{2},\lambda_{2} = \frac{1 - \sqrt{5}}{2}$  所以它的通解为

$$
y _ {n} = C _ {1} \left(\frac {1 + \sqrt {5}}{2}\right) ^ {n} + C _ {2} \left(\frac {1 - \sqrt {5}}{2}\right) ^ {n}.
$$

另外, 由已知  $y(0) = y(1) = 1$  得

$$
\left\{ \begin{array}{l} C _ {1} + C _ {2} = 1, \\ C _ {1} \left(\frac {1 + \sqrt {5}}{2}\right) + C _ {2} \left(\frac {1 - \sqrt {5}}{2}\right) = 1. \end{array} \right.
$$

由此解得

$$
C _ {1} = \frac {1}{\sqrt {5}} \frac {1 + \sqrt {5}}{2}, \quad C _ {2} = - \frac {1}{\sqrt {5}} \frac {1 - \sqrt {5}}{2}.
$$

因此第  $n$  个月开始时兔子的对数为

$$
y _ {n} = \frac {1}{\sqrt {5}} \left(\frac {1 + \sqrt {5}}{2}\right) ^ {n + 1} - \frac {1}{\sqrt {5}} \left(\frac {1 - \sqrt {5}}{2}\right) ^ {n + 1}.
$$

上式的前几项为

$$
1, 1, 2, 3, 5, 8, 1 3, 2 1, 3 4, 5 5, 8 9, 1 4 4, \dots
$$

这就是著名的斐波那契(Fibonacci)序列

例13.3.2 某家庭从小孩8岁起，从每月工资中拿出一部分钱存入银行，用于小孩的大学教育。计划10年后开始从该银行账户中每月支取1500元，直到4年后小孩大学毕业并全部用完该账户中的资金。假设银行的月利率为  $0.4\%$  ，问要实现这个目标，该家庭在10年内每月要在银行存入多少钱？

解 (1) 设 10 年后第  $n$  个月, 银行账户中的资金为  $y_{n}$ , 小孩 4 年的教育费用为  $x$ , 则

$$
y _ {n + 1} = (1. 0 0 4) y _ {n} - 1 5 0 0, \tag {13.3.1}
$$

而且  $y_{48} = 0, y_0 = x$ . 方程 (13.3.1) 是一阶线性差分方程, 它的通解为

$$
y _ {n} = C (1. 0 0 4) ^ {n} + 3 7 5 0 0 0.
$$

由定解条件  $y_{48} = 0, y_0 = x$  ，得

$$
\left\{ \begin{array}{l} C \cdot (1. 0 0 4) ^ {4 8} + 3 7 5 0 0 0 = 0, \\ C + 3 7 5 0 0 0 = x. \end{array} \right.
$$

由此可得  $x \approx 65391.37$

(2) 设从小孩 8 岁起到第 10 年末, 该家庭每月存入银行的钱数为  $b$ , 小孩 8 岁起的第  $n$  个月, 银行账户中的资金为  $z_{n}$ , 则

$$
z _ {n + 1} = (1. 0 0 4) z _ {n} + b, \tag {13.3.2}
$$

且  $z_0 = 0, z_{120} = 65391.37$ . 方程 (13.3.2) 的通解为

$$
z _ {n} = C (1. 0 0 4) ^ {n} - 2 5 0 b.
$$

再由定解条件  $z_0 = 0, z_{120} = 65390.75$  ，得

$$
\left\{ \begin{array}{l} C (1. 0 0 4) ^ {1 2 0} - 2 5 0 b = 6 5 3 9 1. 3 7, \\ C - 2 5 0 b = 0. \end{array} \right.
$$

由此得到  $b \approx 425.63$ . 因此要实现这个目标, 该家庭在 10 年内每月要在银行存入 425.63 元.

# 习题 13.3

1. 已知某人欠有债务 25000 元, 月利率  $1\%$ , 按月计息, 计划在 12 个月内用分期付款的方法还清债务, 问每月要还多少钱?

2. 已知某人欠有债务 50000 元, 月利率  $1\%$ , 按月计息, 计划每月还款 750 元, 问多少年才能还清这笔债务?

# 下册各章习题部分解答

# 第8章

8.1

1. (1)  $\{(x,y)|y\geqslant 0,x\geqslant \sqrt{y}\}$ ; (2)  $\{(x,y)|y > x\geqslant 0$  且  $x^{2} + y^{2} < 1\}$ ;

(3)  $\{(x,y,z)|r^2 < x^2 +y^2 +z^2\leqslant R^2\}$  (4）  $\{(x,y)||z|\leqslant \sqrt{x^2 + y^2}$  且  $x^{2} + y^{2}\neq 0\}$

2. (1)  $\ln 2$ ; (2)  $-\frac{1}{4}$ ; (3)  $5$ ; (4)  $0$ ; (5)  $1$ .

4. (1) 连续; (2) 连续; (3) 不连续

8.2

1. (1)  $\frac{\partial z}{\partial x} = y + \frac{1}{y}, \quad \frac{\partial z}{\partial y} = x - \frac{x}{y^2}$ ;

(2)  $\frac{\partial z}{\partial x} = \frac{|y|}{x^2 + y^2}, \quad \frac{\partial z}{\partial y} = \frac{-xy}{|y|(x^2 + y^2)};$

(3)  $\frac{\partial z}{\partial x} = (2x + y)\mathrm{e}^{-\arctan \left(\frac{y}{x}\right)}$ $\frac{\partial z}{\partial y} = (2y - x)\mathrm{e}^{-\arctan \left(\frac{y}{x}\right)};$

(4)  $\frac{\partial z}{\partial x} = x^{y - 1}\cdot y^x (y + x\ln y),\quad \frac{\partial z}{\partial y} = x^y\cdot y^{x - 1}(y\ln x + x);$

(5)  $\frac{\partial f}{\partial u} = \frac{1}{u + \ln v}, \quad \frac{\partial f}{\partial v} = \frac{1}{v(u + \ln v)};$

(6)  $\frac{\partial f}{\partial x} = -\mathrm{e}^{x^2}, \quad \frac{\partial f}{\partial y} = \mathrm{e}^{y^2};$

(7)  $\frac{\partial u}{\partial x} = y^z x^{y^z - 1}, \quad \frac{\partial u}{\partial y} = x^{y^z} y^{z - 1} z \ln x, \quad \frac{\partial u}{\partial z} = x^{y^z} y^z \ln x \ln y;$

(8)  $\frac{\partial u}{\partial x_k} = k\cos (x_1 + 2x_2 + \dots +nx_n)$ $(k = 1,2,\dots ,n)$

2. (1)  $\left.\frac{\partial z}{\partial x}\right|_{\substack{x = 0\\ y = 1}} = 1,\quad \left.\frac{\partial z}{\partial y}\right|_{\substack{x = 0\\ y = 1}} = 0;$

(2)  $\left.\frac{\partial z}{\partial x}\right|_{\substack{x = 1\\ y = 0}} = 2,\quad \left.\frac{\partial z}{\partial y}\right|_{\substack{x = 1\\ y = 0}} = 1.$

3.  $\frac{\pi}{4}$

5. (1)  $\frac{\partial^2 f}{\partial x^2} = y(y - 1)x^{y - 2}, \quad \frac{\partial^2 f}{\partial y^2} = x^y (\ln x)^2, \quad \frac{\partial^2 f}{\partial x \partial y} = x^{y - 1} + yx^{y - 1} \ln x;$

(2)  $\frac{\partial^2 f}{\partial x^2} = \frac{2xy}{(x^2 + y^2)^2}, \quad \frac{\partial^2 f}{\partial y^2} = \frac{-2xy}{(x^2 + y^2)^2}, \quad \frac{\partial^2 f}{\partial x \partial y} = \frac{y^2 - x^2}{(x^2 + y^2)^2};$

(3)  $\frac{\partial^2 z}{\partial x^2} = (\ln t)(\ln t - 1)x^{\ln t - 2}, \frac{\partial^2 z}{\partial t^2} = \frac{x^{\ln t}\ln x}{t^2} (\ln x - 1), \frac{\partial^2 f}{\partial x\partial t} = \frac{x^{\ln t - 1}}{t} [1 + (\ln t)(\ln x)].$

6. (1)  $\frac{\partial^3z}{\partial x^2\partial y} = 0,\quad \frac{\partial^3z}{\partial x\partial y^2} = -\frac{1}{y^2};\quad (2) abc(b - 1)(c - 1)(c - 2)x^{a - 1}y^{b - 2}z^{c - 3}.$

8.3

1. (1)  $\frac{1}{3}\mathrm{d}x + \frac{2}{3}\mathrm{d}y$ ; (2)  $\left(1 + \mathrm{e}^{\frac{\pi}{2}}\right)\mathrm{d}x + \mathrm{e}^{\frac{\pi}{2}}\mathrm{d}y$ .

2. (1)  $(-\sin (x + y) + y\cos (xy))\mathrm{d}x + (-\sin (x + y) + x\cos (xy))\mathrm{d}y;$  (2)  $\frac{-y\mathrm{d}x + x\mathrm{d}y}{x^2 + y^2};$

(3)  $\frac{x\mathrm{d}x + y\mathrm{d}y + z\mathrm{d}z}{x^2 + y^2 + z^2};$  (4)  $yzx^{yz - 1}\mathrm{d}x + (zx^{yz}\ln x)\mathrm{d}y + (yx^{yz}\ln x)\mathrm{d}z.$

4. (1) 2.95; (2) 0.502.

8.4

1. (1)  $\frac{1}{\sqrt{1 + t} + (1 + \sqrt{t})^2}\left(\frac{1}{2\sqrt{1 + t}} +\frac{1 + \sqrt{t}}{\sqrt{t}}\right);$  (2)  $-\frac{1}{x^2\sqrt{1 - x^2}};$

(3)  $\frac{\partial z}{\partial r} = 3r^2\sin \theta \cos \theta (\cos \theta -\sin \theta),\quad \frac{\partial z}{\partial\theta} = r^3 (\sin \theta +\cos \theta)(1 - 3\sin \theta \cos \theta);$

(4)  $\frac{\partial t}{\partial u} = w \sec(uv^2w) + w^2uv^2 \sec(uv^2w) \tan(uv^2w)$ ,

$$
\begin{array}{l} \frac {\partial t}{\partial v} = 2 w ^ {2} u ^ {2} v \sec (u v ^ {2} w) \tan (u v ^ {2} w), \\ {\frac {\partial t}{\partial w}} = u \sec \left(u v ^ {2} w\right) + u ^ {2} v ^ {2} w \sec \left(u v ^ {2} w\right) \tan \left(u v ^ {2} w\right). \\ \end{array}
$$

2. (1)  $\frac{\partial z}{\partial x} = yf_{1} + \frac{1}{y} f_{2}, \quad \frac{\partial z}{\partial y} = xf_{1} - \frac{x}{y^{2}} f_{2};$

(2)  $\frac{\partial z}{\partial x} = 2x f_1 + y \mathrm{e}^{xy} f_2, \quad \frac{\partial z}{\partial y} = -2y f_1 + x \mathrm{e}^{xy} f_2;$

(3)  $\frac{\partial u}{\partial x} = 2xf'$ ,  $\frac{\partial u}{\partial y} = 2yf'$ ,  $\frac{\partial u}{\partial z} = -2zf'$ ;

(4)  $\frac{\partial u}{\partial x} = f_1 + yf_2 + yzf_3,\quad \frac{\partial u}{\partial y} = xf_2 + xzf_3,\quad \frac{\partial u}{\partial z} = xyf_3.$

3.  $\frac{\partial z}{\partial x} = \left(2\mathrm{e}^{2x} + \cos x\right)\mathrm{e}^{-\left(\mathrm{e}^{2x} + \sin x\right)^2} - 2\cos x\mathrm{e}^{-4\sin^2 x}$

6.  $\frac{\partial^2z}{\partial x^2} = 2f' + 4x^2 f''$  ，  $\frac{\partial^2z}{\partial x\partial y} = 4xyf''$  ，  $\frac{\partial^2z}{\partial y^2} = 2f' + 4y^2 f''$

7. (1)  $\frac{\partial^2 z}{\partial x^2} = 2f_1 + y^2\mathrm{e}^{xy}f_2 + 4x^2 f_{11} + 4xy\mathrm{e}^{xy}f_{12} + y^2\mathrm{e}^{2xy}f_{22},$

$$
\frac {\partial^ {2} z}{\partial x \partial y} = (1 + x y) \mathrm {e} ^ {x y} f _ {2} - 4 x y f _ {1 1} + \left(2 x ^ {2} - 2 y ^ {2}\right) \mathrm {e} ^ {x y} f _ {1 2} + x y \mathrm {e} ^ {2 x y} f _ {2 2},
$$

$$
\frac {\partial^ {2} z}{\partial y ^ {2}} = - 2 f _ {1} + x ^ {2} \mathrm {e} ^ {x y} f _ {2} + 4 y ^ {2} f _ {1 1} - 4 x y \mathrm {e} ^ {x y} f _ {1 2} + x ^ {2} \mathrm {e} ^ {2 x y} f _ {2 2};
$$

(2)  $\frac{\partial^2z}{\partial x^2} = -\sin xf_1 + \mathrm{e}^{x + y}f_3 + \cos^2 xf_{11} + 2\mathrm{e}^{x + y}\cos xf_{13} + \mathrm{e}^{2(x + y)}f_{33},$

$$
\frac {\partial^ {2} z}{\partial x \partial y} = \mathrm {e} ^ {x + y} f _ {3} - \cos x \sin y f _ {1 2} + \mathrm {e} ^ {x + y} \cos x f _ {1 3} - \mathrm {e} ^ {x + y} \sin y f _ {3 2} + \mathrm {e} ^ {2 (x + y)} f _ {3 3},
$$

$$
\frac {\partial^ {2} z}{\partial y ^ {2}} = - \cos y f _ {2} + \mathrm {e} ^ {x + y} f _ {3} + \sin^ {2} y f _ {2 2} - 2 \mathrm {e} ^ {x + y} \sin y f _ {2 3} + \mathrm {e} ^ {2 (x + y)} f _ {3 3}.
$$

8.5

1. (1)  $\frac{\mathrm{dy}}{\mathrm{dx}} = \frac{y^2 + \mathrm{e}^x}{\cos y - 2xy}$ ;

(2)  $\frac{\mathrm{d}^2y}{\mathrm{d}x^2} = \frac{2(x^2 + y^2)}{(x - y)^3};$

(3)  $\frac{\mathrm{d}z}{\mathrm{d}x} = -\frac{yz\mathrm{e}^{xyz}}{xy\mathrm{e}^{xyz} - 1},\frac{\mathrm{d}z}{\mathrm{d}y} = -\frac{xz\mathrm{e}^{xyz}}{xy\mathrm{e}^{xyz} - 1};$

(4)  $\frac{\partial^2z}{\partial x\partial y} = \frac{(1 + \mathrm{e}^z)^2 - xy\mathrm{e}^z}{(1 + \mathrm{e}^z)^3}$ .

4. (1)  $\frac{\mathrm{d}y}{\mathrm{d}x} = \frac{-x(6z + 1)}{2y(3z + 1)}, \quad \frac{\mathrm{d}z}{\mathrm{d}x} = \frac{x}{3z + 1}$ ;

(2)  $\frac{\partial u}{\partial x} = \frac{4xv + uy^2}{2u^2 + 2v^2}, \quad \frac{\partial u}{\partial y} = \frac{2yv + xyu}{u^2 + v^2}, \quad \frac{\partial v}{\partial x} = \frac{4xv - vy^2}{2u^2 + 2v^2}, \quad \frac{\partial v}{\partial y} = \frac{2yu - xyzv}{u^2 + v^2};$

(3)  $\frac{\partial u}{\partial x} = \frac{-u f_1(2yv g_2 - 1) - f_2g_1}{(x f_1 - 1)(2yv g_2 - 1) - f_2g_1}, \quad \frac{\partial v}{\partial x} = \frac{g_1(x f_1 + u f_1 - 1)}{(x f_1 - 1)(2yv g_2 - 1) - f_2g_1}$ .

8.6

1.  $\frac{1 + \sqrt{3}}{6}$

2. (1)  $\frac{\sqrt{5}}{5}\left(\frac{\pi}{2} -\frac{1}{2}\right)$ ;

(2)  $\frac{2}{3}$ ;

(3)  $\frac{9}{1183}$ .

3. (1)  $(1, - 1)$  ; (2)  $(6,3,0)$  . 4.  $\sqrt{2}$

8.7

1. (1)  $\frac{x - 1}{2} = \frac{y}{0} = \frac{z - 1}{0},\quad x = 1;$

(2)  $\frac{x - x_0}{1} = \frac{y - y_0}{\frac{m}{y_0}} = \frac{z - z_0}{-\frac{1}{2z_0}}, \quad x - x_0 + \frac{m}{y_0} (y - y_0) - \frac{1}{2z_0} (z - z_0) = 0;$

(3)  $\frac{x}{0} = \frac{y}{-2a^2} = \frac{z - a}{0},\quad y = 0.$

2.  $(-1, 1, -1)$  及  $\left(-\frac{1}{3}, \frac{1}{9}, -\frac{1}{27}\right)$ .

3. (1)  $2x + z - 2 = 0$ ,  $\frac{x}{2} = \frac{y - 1}{0} = \frac{z - 2}{1}$ ;

(2)  $x - y + 2z - \frac{\pi}{2} = 0, \quad \frac{x - 1}{1} = \frac{y - 1}{-1} = \frac{z - \frac{\pi}{4}}{2}$ ;

(3)  $x - 2y + z - 1 = 0,\frac{x - 1}{1} = \frac{y - 1}{-2} = \frac{z - 2}{1}.$

4.  $2x + 2y - z - 3 = 0$

8.8

1. (1) 极大值  $f(1, 1) = 1$ ; (2) 极大值  $f(0, 0) = 2$ , 极小值  $f(0, 2) = -2$ ;

(3) 极大值  $f(2k\pi, 0) = 2$ ; (4) 无极值.

2. (1) 最大值  $f(\pm 1, 1) = 7$ , 最小值  $f(0, 0) = 4$ ;

(2) 最大值  $f(2,0) = 8$ , 最小值  $f\left(-\frac{1}{4},0\right) = -\frac{17}{8}$ ;

(3) 最大值  $f(2,4) = 3$ ，最小值  $f(-2,4) = -9$ .

3. (1) 最大值  $f\left(\pm \frac{1}{\sqrt{2}}, \mp \frac{1}{\sqrt{2}}\right) = \mathrm{e}^{\frac{1}{2}}$ , 最小值  $f\left(\pm \frac{1}{\sqrt{2}}, \pm \frac{1}{\sqrt{2}}\right) = \mathrm{e}^{-\frac{1}{2}}$ ;

(2) 最大值  $f\left(\pm \sqrt{2}, \pm 1, \sqrt{\frac{2}{3}}\right) = f\left(\mp \sqrt{2}, \pm 1, -\sqrt{\frac{2}{3}}\right) = \frac{2}{\sqrt{3}},$

最小值  $f\left(\pm \sqrt{2}, \pm 1, -\sqrt{\frac{2}{3}}\right) = f\left(\mp \sqrt{2}, \pm 1, \sqrt{\frac{2}{3}}\right) = -\frac{2}{\sqrt{3}};$

(3) 最大值  $f\left(\frac{1}{2}, \frac{1}{2}, \frac{1}{2}, \frac{1}{2}\right) = 2$ , 最小值  $f\left(-\frac{1}{2}, -\frac{1}{2}, -\frac{1}{2}, -\frac{1}{2}\right) = -2$ ;

(4) 最大值  $f\left( {1,\sqrt{2}, - \sqrt{2}}\right)  = 1 + 2\sqrt{2}$  ,最小值  $f\left( {1, - \sqrt{2},\sqrt{2}}\right)  = 1 - 2\sqrt{2}$  .

4.  $4\mathrm{m}^3$ . 5. 最长  $\sqrt{6}$ , 最短  $\frac{\sqrt{3}}{2}$ .

8.9

1.  $f(x,y) = 5 + 2(x - 1)^{2} - (x - 1)(y + 2) - (y + 2)^{2}$

2.  $y + \frac{1}{2!}\left(2xy - y^2\right) + \frac{1}{3!}\left(3x^2y - 3xy^2 + 2y^3\right) + R_3,$

$$
R _ {3} = \frac {\mathrm {e} ^ {\theta x}}{2 4} \left[ x ^ {4} \ln (1 + \theta y) + \frac {4 x ^ {3} y}{1 + \theta y} - \frac {6 x ^ {2} y ^ {2}}{(1 + \theta y) ^ {2}} + \frac {8 x y ^ {3}}{(1 + \theta y) ^ {3}} - \frac {6 y ^ {4}}{(1 + \theta y) ^ {4}} \right] \quad (0 <   \theta <   1).
$$

# 第8章总练习题

1.(1)充分非必要； (2)必要非充分；(3)既不充分又不必要； (4)必要非充分;

(5) 充分非必要；(6) 充分非必要

$$
4. f _ {x} \left(x, y\right) = \left\{ \begin{array}{l l} {\frac {2 x y ^ {3}}{\left(x ^ {2} + y ^ {2}\right) ^ {2}},} & {x ^ {2} + y ^ {2} \neq 0,} \\ {0,} & {x ^ {2} + y ^ {2} = 0,} \end{array} \right. f _ {y} \left(x, y\right) = \left\{ \begin{array}{l l} {\frac {x ^ {4} - x ^ {2} y ^ {2}}{\left(x ^ {2} + y ^ {2}\right) ^ {2}},} & {x ^ {2} + y ^ {2} \neq 0,} \\ {0,} & {x ^ {2} + y ^ {2} = 0.} \end{array} \right.
$$

5. (1)  $z_{x} = \frac{1}{x + y^{2}}$ ,  $z_{y} = \frac{2y}{x + y^{2}}$ ,  $z_{xx} = -\frac{1}{(x + y^{2})^{2}}$ ,  $z_{xy} = -\frac{2y}{(x + y^{2})^{2}}$ ,  $z_{yy} = \frac{2x - 2y^{2}}{(x + y^{2})^{2}}$ ;

(2)  $z_{x} = yx^{y - 1}$ $z_{y} = x^{y}\ln x$

$$
z _ {x x} = y (y - 1) x ^ {y - 2}, \quad z _ {x y} = x ^ {y - 1} + y x ^ {y - 1} \ln x, \quad z _ {y y} = x ^ {y} (\ln x) ^ {2}.
$$

7. 51. 8.  $f_{1} - \frac{y}{x} f_{2} + \frac{\sin(x - z) - \mathrm{e}^{x}(x - z)}{\sin(x - z)} f_{3}$ . 9.  $\left.\frac{\partial z}{\partial x}\right|_{(1,1)} = 0, \left.\frac{\partial z}{\partial y}\right|_{(1,1)} = \frac{3}{2}$ .

10.  $\frac{\partial z}{\partial x} = -\mathrm{e}^{-x} + \mathrm{e}^{2y - x} + 2x - 4y.$  11.  $\frac{x - a}{0} = \frac{y}{a} = \frac{z}{b};\quad ay + bz = 0.$

12.  $(-3, -1, 3)$ ;  $\frac{x + 3}{1} = \frac{y + 1}{3} = \frac{z - 3}{1}$ .

14.  $\frac{\partial z}{\partial \ell} = \cos \varphi + \sin \varphi$ ;  $\varphi = \frac{\pi}{4}$  时有最大值  $\sqrt{2}$ ,  $\varphi = \frac{5\pi}{4}$  时有最小值  $-\sqrt{2}$ ;

$\varphi = \frac{3\pi}{4}$  或  $\varphi = \frac{7\pi}{4}$  时为0.

15.  $n = \left(\frac{2}{\sqrt{14}},\frac{3}{\sqrt{14}},\frac{1}{\sqrt{14}}\right);\quad \frac{11}{7}.$

16.  $\left(\frac{8}{5},\frac{3}{5}\right)$

# 第9章

9.1

1.  $\iint_{D} \mu(x, y) \, \mathrm{d}\sigma$ .

2. (1) 在圆域  $x^{2} + y^{2} \leqslant 1$  上以抛物面  $z^{2} = x^{2} + y^{2} + 1$  为顶的曲顶柱体的体积; (2) 在三角形域  $D$  上以平面  $z = y$  为顶的柱体的体积.

4. (1)  $0 \leqslant \iint_{D} xy(x + y)\mathrm{d}\sigma \leqslant 2$ ; (2)  $0 \leqslant \iint_{D} \sin^2 x\sin^2 y\mathrm{d}\sigma \leqslant \pi^2$ ;

(3)  $36\pi \leqslant \iint_{D} (x^{2} + 4y^{2} + 9)\mathrm{d}\sigma \leqslant 100\pi$ ; (4)  $2 \leqslant \iint_{D} (x + y + 1)\mathrm{d}\sigma \leqslant 8$ .

9.2

1. (1)  $\int_0^1\mathrm{d}x\int_0^x f(x,y)\mathrm{d}y + \int_1^2\mathrm{d}x\int_0^{2 - x}f(x,y)\mathrm{d}y = \int_0^1\mathrm{d}y\int_y^{2 - y}f(x,y)\mathrm{d}x;$

(2)  $\int_{-1}^{1}\mathrm{d}x\int_{x^2}^{1}f(x,y)\mathrm{d}y = \int_0^1\mathrm{d}y\int_{-\sqrt{y}}^{\sqrt{y}}f(x,y)\mathrm{d}x;$

(3)  $\int_0^1\mathrm{d}x\int_{\frac{x}{2}}^{2x}f(x,y)\mathrm{d}y + \int_1^2\mathrm{d}x\int_{\frac{x}{2}}^{\frac{2}{x}}f(x,y)\mathrm{d}y$

$$
= \int_ {0} ^ {1} \mathrm {d} y \int_ {\frac {y}{2}} ^ {2 y} f (x, y) \mathrm {d} x + \int_ {1} ^ {2} \mathrm {d} y \int_ {\frac {y}{2}} ^ {\frac {2}{y}} f (x, y) \mathrm {d} x;
$$

(4)  $\int_{-a}^{a}\mathrm{d}x\int_{a - \sqrt{a^2 - x^2}}^{a + \sqrt{a^2 - x^2}}f(x,y)\mathrm{d}y = \int_0^{2a}\mathrm{d}y\int_{-\sqrt{2ay - y^2}}^{\sqrt{2ay - y^2}}f(x,y)\mathrm{d}x;$

(5)  $\int_{3}^{5}\mathrm{d}x\int_{\frac{3x + 1}{2}}^{\frac{3x + 4}{2}}f(x,y)\mathrm{d}y$

$$
= \int_ {5} ^ {\frac {1 3}{2}} \mathrm {d} y \int_ {3} ^ {\frac {2 y - 1}{3}} f (x, y) \mathrm {d} x + \int_ {\frac {1 3}{2}} ^ {8} \mathrm {d} y \int_ {\frac {2 y - 4}{3}} ^ {\frac {2 y - 1}{3}} f (x, y) \mathrm {d} x + \int_ {8} ^ {\frac {1 9}{2}} \mathrm {d} y \int_ {\frac {2 y - 4}{3}} ^ {5} f (x, y) \mathrm {d} x.
$$

2. (1)  $\int_0^3\mathrm{d}x\int_0^1 f(x,y)\mathrm{d}y;$

(2)  $\int_{-3}^{-1}\mathrm{d}x\int_{-x}^{3}f(x,y)\mathrm{d}y + \int_{-1}^{2}\mathrm{d}x\int_{1}^{3}f(x,y)\mathrm{d}y + \int_{2}^{6}\mathrm{d}x\int_{\frac{x}{2}}^{3}f(x,y)\mathrm{d}y;$

(3)  $\int_0^1\mathrm{d}y\int_{\mathbf{e}^y}^{\mathbf{e}}f(x,y)\mathrm{d}x;$  (4)  $\int_0^1\mathrm{d}y\int_{\sqrt{y}}^{3 - 2y}f(x,y)\mathrm{d}x.$

3. (1) 8; (2)  $\frac{\pi^2}{16}$ ; (3)  $\frac{p^5}{21}$ ; (4)  $\left(2\sqrt{2} - \frac{8}{3}\right)a^{\frac{3}{2}}$ ; (5)  $\frac{8}{15}$ ; (6)  $\frac{64}{15}$ ; (7)  $\frac{9}{64}$ ; (8)  $\frac{\pi}{2}$ .

4. (1)  $3\pi$ ; (2)  $\frac{3\pi - 4}{9} R^3$ ; (3)  $\frac{3\pi^2}{64}$ ; (4)  $\frac{\pi}{8} a^4$ .

5. (1)  $2\sqrt{2}$ ; (2)  $\pi + 3\sqrt{3} - 6$ ; (3)  $\left(\frac{5\pi}{4} - 2\right)a^2$ .

6. (1)  $\frac{\pi}{48}$ ; (2)  $\frac{\pi}{6}$ .

9.3

1. (1)  $\int_{1}^{2}\mathrm{d}x\int_{0}^{x}\mathrm{d}y\int_{0}^{y}f(x,y,z)\mathrm{d}z;$  (2)  $\int_0^4\mathrm{d}x\int_0^{4 - x}\mathrm{d}y\int_0^{\sqrt{y}}f(x,y,z)\mathrm{d}z;$

(3)  $\int_{-\frac{1}{2}}^{\frac{1}{2}}\mathrm{d}x\int_{-\sqrt{1 - 4x^2}}^{\sqrt{1 - 4x^2}}\mathrm{d}y\int_{3x^2 +y^2}^{1 - x^2}f(x,y,z)\mathrm{d}z.$

2. (1)  $\frac{9}{4}$ ; (2)  $\frac{1}{2} \ln 2 - \frac{5}{16}$ ; (3)  $\frac{\pi R^2 h^2}{4}$ .

3. (1)  $\int_0^{2\pi}\mathrm{d}\theta \int_0^{\frac{\sqrt{3}}{2} a}r\mathrm{d}r\int_{a - \sqrt{a^2 - r^2}}^{\sqrt{a^2 - r^2}}f(r\cos \theta ,r\sin \theta ,z)\mathrm{d}z;$

(2)  $\int_0^\pi \mathrm{d}\theta \int_0^a r\mathrm{d}r\int_0^{r^2}f(r\cos \theta ,r\sin \theta ,z)\mathrm{d}z;$

(3)  $\int_0^{2\pi}\mathrm{d}\theta \int_{\frac{1}{6}\pi}^{\frac{5}{6}\pi}\mathrm{d}\varphi \int_0^a f(\rho \sin \varphi \cos \theta ,\rho \sin \varphi \sin \theta ,\rho \cos \varphi)\rho^2\sin \varphi \mathrm{d}\rho ;$

(4)  $\int_0^{\frac{1}{2}\pi} \mathrm{d}\theta \int_0^a \mathrm{d}r \int_0^{\sqrt{a^2 - r^2}} f(r\cos \theta, r\sin \theta, z)r \mathrm{d}z$  (柱面坐标), 或  $\int_0^{\frac{\pi}{2}} \mathrm{d}\theta, \int_0^{\frac{\pi}{2}} \mathrm{d}\varphi \int_0^a f(\rho \sin \varphi \cos \theta \rho \sin \varphi \sin \theta, \rho \cos \varphi) \rho^2 \sin \varphi \mathrm{d}\rho$  (球面坐标).

4. (1)  $\frac{16}{3}\pi$ ; (2)  $\frac{\pi}{10}$ ; (3)  $\frac{8}{9}$ ; (4)  $\frac{\pi}{2}\left(\cos \frac{1}{2} - \cos 1\right)$ .

5. (1) 144; (2)  $16\pi$ ; (3)  $\frac{3}{35}$ .

9.4

1.  $\frac{\sqrt{2}}{4}\pi$ . 2.  $\frac{4}{15}$ . 3.  $\left(\frac{28a}{9\pi}, \frac{28a}{9\pi}\right)$ . 4.  $\left(0,0,\frac{2}{3}\right)$ . 5.  $\frac{1}{2}\pi ha^4$ .

# 第9章总练习题

1. (1)  $\frac{3}{2} + \cos 1 + \sin 1 - \cos 2 - 2\sin 2;$  (2)  $\pi^2 - \frac{40}{9};$  (3)  $\frac{\pi}{4} R^4 + 9\pi R^2.$

2. (1)  $\int_{-2}^{0}\mathrm{d}x\int_{2x + 4}^{4 - x^2}f(x,y)\mathrm{d}y;$

(2)  $\int_0^1\mathrm{d}y\int_0^{y^2}f(x,y)\mathrm{d}x + \int_1^2\mathrm{d}y\int_0^{\sqrt{2y - y^2}}f(x,y)\mathrm{d}x;$

(3)  $\int_0^2\mathrm{d}y\int_{-\sqrt{y}}^{\sqrt{y}}f(x,y)\mathrm{d}x + \int_2^4\mathrm{d}y\int_{-\sqrt{4 - y}}^{\sqrt{4 - y}}f(x,y)\mathrm{d}x.$

3.  $\frac{1}{2} A^2$  4.0.

5. (1)  $\frac{59}{480}\pi R^5$ ; (2)  $\frac{256}{3}\pi$ ; (3)  $\frac{4\pi}{3} abc$ .

6.  $\sqrt{\frac{2}{3}} R$  (  $R$  是圆的半径). 7.  $I = \frac{368}{105}\rho$ .

# 第10章

# 10.1

1. (1)  $\pi a^2$ ; (2)  $\frac{4}{5}\pi$ ; (3)  $\frac{1}{3}ab\frac{a^2 + ab + b^2}{a + b}$ ; (4)  $\frac{1}{12}(5\sqrt{5} + 6\sqrt{2} - 1)$ ; (5)  $2 + \sqrt{2}$ ;

(6) 64; (7) 9; (8)  $\frac{64}{15} a^3$ ; (9)  $\frac{1}{3}\left[(2 + t_0^2)^{\frac{3}{2}} - 2^{\frac{3}{2}}\right]$ .

2.  $2a^2$ . 3.  $4a^2$ .

4.  $I_{x} = \int_{L}y^{2}\mu (x,y)\mathrm{d}s,$ $I_y = \int_L x^2\mu (x,y)\mathrm{d}s,$ $\overline{x} = \frac{\int_L x\mu(x,y)\mathrm{d}s}{\int_L\mu(x,y)\mathrm{d}s},\quad \overline{y} = \frac{\int_L y\mu(x,y)\mathrm{d}s}{\int_L\mu(x,y)\mathrm{d}s}.$

# 10.2

1. (1)  $\pi a^2$ ; (2)  $-\frac{56}{15}$ ; (3) 0; (4) 0; (5) 2; (6)  $-\frac{169}{12}$ ; (7)  $-4$ ; (8)  $3\sqrt{3}$ ;

(9)  $\frac{4}{3}$ ; (10)  $-20\pi$ .

2.  $-\frac{k\sqrt{a^2 + b^2 + c^2}}{c}\ln 2.$  3.  $k\left(1 - \frac{1}{\sqrt{5}}\right)$

# 10.3

1.  $\frac{3}{8}\pi a^2$

2. (1)  $-2\pi ab$ ; (2) 12; (3) 0; (4)  $-2$ ; (5) 0; (6)  $\frac{\pi}{8} a^2$ ; (7)  $-\frac{\pi}{2} + \frac{11}{6} - \frac{\sin 2}{4}$ ;

(8) 1; (9)2e; (10)  $\pi$ .

3. (1)  $\frac{1}{2}$ ; (2)  $-\frac{3}{2}$ ; (3) 5; (4) 9.

4. (1)  $x^{2}y + C$ ; (2)  $\frac{1}{3} x^3 + x^2 y - xy^2 - \frac{1}{3} y^3 + C$ ; (3)  $-\cos 2x \sin 3y + C$ ; (4)  $\frac{\mathrm{e}^y - 1}{1 + x^2} + C$ ;

(5)  $\mathrm{e}^{x + y}(x - y + 1) + y\mathrm{e}^x +C.$

5.  $\lambda = -1$ ,  $\mu(x, y) = -\arctan \frac{y}{x^2} + C$ .

6. (2)  $I = \frac{c}{d} - \frac{a}{b}$ .

10.4

1. (1)  $2\sqrt{2}\pi$

(2)  $\frac{4}{3}\pi a^4$ ;

(3)  $\pi a(a^{2} - h^{2})$

(4)  $\frac{(\sqrt{2} + 1)\pi}{2}$ ;

(5)  $\frac{125\sqrt{5} - 1}{420}$ ;

(6)  $\frac{32}{9}\sqrt{2}.$

2.  $\frac{8}{3}\pi a^4$

3.  $\frac{2}{15}\pi (6\sqrt{3} + 1)$ .

4.  $2\pi \arctan \frac{H}{R}$

5.1143

10.5

1.  $12\pi$

2.  $\frac{2}{15}$

3.  $8\pi$

4. 0.

5.  $2\pi \mathrm{e}^2$

6.  $-\frac{15}{2}\pi$

7.  $-\frac{\pi}{4}$

8.  $-\frac{\pi}{8}$

10.6

1. (1) 0;

(2)  $\frac{\pi h^4}{2}$ ;

(3)  $\frac{12\pi a^5}{5}$ ;

(4)  $\frac{3}{2}$ ;

(5)  $\frac{12\pi a^4}{5}$ ;

(6)  $\frac{\pi}{10}$ ;

(7)  $-\frac{\pi}{2}$ .

3. (1) 0;

(2)  $\frac{x + y + z}{xyz}$ ;

(3)  $y \mathrm{e}^{xy} - x \sin (xy) - 2xz \sin (xz^2)$ .

4.  $-8\pi$

10.7

1. (1)  $\frac{3}{2}$ ;

(2)  $-\frac{a^6\pi}{8}$ ;

(3)  $-\frac{\pi a^3}{4}$ ;

(4)  $9\pi$

2.  $12\pi$

3. (1)  $[x\sin (\cos z) - xy^2\cos (xz)]i - y\sin (\cos z)\pmb {j} + [y^2 z\cos (xz) - x^2\cos y]\pmb {k};$

(2)  $2yzi + 2xj$ .

4.  $u = \mathrm{e}^{xyz} + x^2 +y^3 +z^4 +C.$

# 第10章总练习题

1. (1)  $-\frac{\pi}{2} a^2 b\sqrt{a^2 + b^2}$ ;

(2)  $-\pi a^3$

(3)  $\sqrt{5}\ln 2$

(4) 0; (5) 2e;

(6)  $\left(\frac{\pi}{2} + 2\right)a^2 b - \frac{\pi}{2} a^3;$

(7)  $-\frac{4}{\pi}$ .

2. (1)  $\frac{5a^5\pi}{32}$ ;

(2)  $\frac{3}{2}\pi$ ;

(3)  $\sqrt{2}\pi$ ;

(4)  $\pi abc^2$ ;

(5)  $\frac{3}{2}\pi$ ;

(6)  $34\pi$

(7)  $4\pi R^4$

(8)  $\frac{93\pi}{5} (2 - \sqrt{2}).$

3. (1)  $\mathrm{e}^a \cos b - 1$ ;

(2)  $-\frac{643}{12}$ ;

(3) 0.

4.  $a = 1$ ,  $b = 0$ ,  $\mu(x, y) = \frac{1}{2} \ln (x^2 + y^2) + \arctan \frac{x}{y} + C$ .

7.  $\frac{1}{6} +\frac{\pi}{16}$

8.  $\frac{3}{2}$ .

# 第11章

# 11.1

1. (1)  $\frac{1 + 1}{1 + 1^2} + \frac{1 + 2}{1 + 2^2} + \frac{1 + 3}{1 + 3^2} + \frac{1 + 4}{1 + 4^2} + \frac{1 + 5}{1 + 5^2}$ ;

(2)  $\frac{1}{5} -\frac{1}{5^2} +\frac{1}{5^3} -\frac{1}{5^4} +\frac{1}{5^5};$

(3)  $\frac{1}{2} + \frac{1 \cdot 3}{2 \cdot 4} + \frac{1 \cdot 3 \cdot 5}{2 \cdot 4 \cdot 6} + \frac{1 \cdot 3 \cdot 5 \cdot 7}{2 \cdot 4 \cdot 6 \cdot 8} + \frac{1 \cdot 3 \cdot 5 \cdot 7 \cdot 9}{2 \cdot 4 \cdot 6 \cdot 8 \cdot 10}$ ;

(4)  $\frac{1!}{1^1} + \frac{2!}{2^2} + \frac{3!}{3^3} + \frac{4!}{4^4} + \frac{5!}{5^5}$ .

2. (1)  $(-1)^{n - 1}\frac{n + 1}{2n - 1};$

(2)  $\frac{x^{\frac{n}{2}}}{2\cdot 4\cdot 6\cdots(2n)};$

(3)  $(-1)^{n - 1}\frac{a^{n + 1}}{2n + 1};$

(4)  $\frac{n!}{(n + 1)(n + 2)\cdots(2n)}$ .

3. (1) 发散; (2) 收敛; (3) 发散; (4) 发散.

4. 发散; 不一定

6.(1)发散；(2)收敛；(3)收敛；(4)收敛；(5)发散；(6)发散；(7)发散；

(8) 收敛; (9) 发散.

7. (1) 收敛; (2) 收敛

# 11.2

1. (1) 收敛; (2) 收敛; (3) 发散; (4) 收敛; (5) 发散;

(6) 当  $0 < a \leqslant 1$  时, 发散; 当  $a > 1$  时, 收敛.

2.(1)收敛；(2)收敛；(3)发散；(4)收敛；(5)收敛；(6)收敛；(7)收敛.

(8) 当  $a > b$  时, 收敛; 当  $a < b$  时, 发散; 当  $a = b$  时, 不确定.

3.(1)收敛；(2)收敛；(3)收敛；(4)收敛；(5)发散；(6)发散；(7)发散.

6. 不能. 7. 不正确. 8. (1) 正确; (2) 不正确

# 11.3

3.(1)条件收敛；(2)条件收敛；(3)绝对收敛；(4)绝对收敛；(5)条件收敛：

(6) 绝对收敛；(7) 发散；(8) 发散

4. 不能.

# 11.4

1. (1)  $R = 1, (-1, 1)$ ; (2)  $R = +\infty, (-\infty, +\infty)$ ; (3)  $R = \frac{1}{2}, \left[-\frac{1}{2}, \frac{1}{2}\right]$ ;

(4)  $R = 2,[-4,0)$ ; (5)  $R = 1,[-1,1]$ .

(6) 当  $p > 1$  时,  $R = 1, [-1, 1]$ ; 当  $0 < p \leqslant 1$  时,  $R = 1, (-1, 1]$ ;

(7)  $R = \sqrt[3]{2},\left(-\sqrt[3]{2},\sqrt[3]{2}\right);$  (8)  $R = \sqrt{2},\left(-\sqrt{2},\sqrt{2}\right).$

2. (1)  $\frac{1}{(1 - x)^2}, |x| < 1$ ; (2)  $\frac{1}{2} \ln \left|\frac{1 + x}{1 - x}\right|$ ,  $|x| < 1$ .

11.5

1. (1)  $\sum_{n=0}^{\infty} \frac{2^n}{n!} x^n$ ,  $(- \infty, +\infty)$ ; (2)  $\sum_{n=1}^{\infty} \frac{x^{2n-1}}{(2n-1)!}$ ,  $(- \infty, +\infty)$ ;

(3)  $\ln 3 + \sum_{n=1}^{\infty} \frac{(-1)^{n-1}}{n3^n} x^n, (-3,3]$ ; (4)  $\sum_{n=1}^{\infty} \frac{(-1)^{n+1} 2^{2n-1}}{(2n)!} x^{2n}, (-\infty, +\infty)$ ;

(5)  $\sum_{n=0}^{\infty}(-1)^{n}\frac{x^{2n+1}}{2n+1},[-1,1];$  (6)  $\sum_{n=0}^{\infty}(-1)^{n}(n+1)x^{n},(-1,1);$

(7)  $x + \sum_{n=1}^{\infty} \frac{(-1)^n 2(2n)!}{(n!)^2} \left(\frac{x}{2}\right)^{2n+1}, [-1,1]$ ; (8)  $\sum_{n=0}^{\infty} \frac{(-1)^n}{(2n+1)^2} x^{2n+1}, [-1,1]$ .

2. (1)  $\sum_{n=0}^{\infty} \frac{(-1)^n}{3^{n+1}} (x-3)^n$ , (0,6);

(2)  $\frac{1}{2}\sum_{n = 0}^{\infty}(-1)^{n}\left[\frac{\left(x + \frac{\pi}{3}\right)^{2n}}{(2n)!} +\frac{\sqrt{3}\left(x + \frac{\pi}{3}\right)^{2n + 1}}{(2n + 1)!}\right],(-\infty , + \infty);$

(3)  $\sum_{n=0}^{\infty}\left(\frac{1}{2^{n+1}} - \frac{1}{3^{n+1}}\right)(x + 4)^n, (-6, -2)$ ;

(4)  $1 + \frac{3}{2}(x - 1) + \sum_{n=0}^{\infty}(-1)^n\frac{(2n)!}{(n!)^2}\frac{3}{(n+1)(n+2)2^n}\left(\frac{x - 1}{2}\right)^{n+2}, [0,2]$ .

3. (1) 1.6487; (2) 0.9962; (3) 1.0986; (4) 7.9370; (5) 0.9461; (6) 0.4940.

11.6

1. (1)  $\frac{\pi}{2} -\frac{4}{\pi}\sum_{n = 1}^{\infty}\frac{\cos(2n - 1)x}{(2n - 1)^2};$  (2)  $\frac{1}{2} -\frac{1}{2}\cos 2x;$

(3)  $\pi^2 + 1 + 12\sum_{n = 1}^{\infty}\frac{(-1)^n}{n^2}\cos nx;$  (4)  $\frac{2\sin a\pi}{\pi}\sum_{n = 1}^{\infty}\frac{(-1)^n n}{a^2 - n^2}\sin nx;$

(5)  $\frac{\mathrm{e}^{2\pi} - \mathrm{e}^{-2\pi}}{\pi}\left[\frac{1}{4} +\sum_{n = 1}^{\infty}\frac{(-1)^n}{4 + n^2} (2\cos nx - n\sin nx)\right];$

(6)  $\frac{a - b}{4}\pi +\sum_{n = 1}^{\infty}\left\{\frac{[1 - (-1)^n](b - a)}{n^2\pi}\cos nx + \frac{(-1)^{n - 1}(a + b)}{n}\sin nx\right\} .$

3.  $\frac{2}{\pi} + \sum_{n=2}^{\infty} \frac{2}{\pi(n^2 - 1)} [(-1)^{n-1} - 1]\cos nx = \frac{2}{\pi} - \frac{4}{\pi} \sum_{n=1}^{\infty} \frac{1}{4n^2 - 1}\cos 2nx,$

$$
\sum_ {n = 1} ^ {\infty} \frac {1}{4 n ^ {2} - 1} = \frac {1}{2}.
$$

4.  $\frac{2}{\pi}\sum_{n = 1}^{\infty}\left\{\frac{\pi^2(-1)^{n + 1}}{n} -\frac{2[1 - (-1)^n]}{n^3}\right\} \sin nx;$ $\frac{\pi^2}{3} +4\sum_{n = 1}^{\infty}\frac{(-1)^n}{n^2}\cos nx.$

5. (1)  $\frac{3}{4} + \sum_{n=1}^{\infty}\left[\frac{1 - (-1)^n}{n^2\pi^2}\cos n\pi x + \frac{(-1)^n}{n\pi}\sin n\pi x\right]$ ; (2)  $\frac{1}{2} - \sum_{n=0}^{\infty}\frac{4\cos(2n+1)\pi x}{\pi^2(2n+1)^2}$ ;

(3)  $\frac{1}{4} -\frac{2}{\pi^2}\sum_{n = 1}^{\infty}\left[\frac{\cos(2n - 1)\pi x}{(2n - 1)^2} -\frac{(-1)^{n - 1}\pi}{2n}\sin n\pi x\right].$

6.  $\frac{2}{\pi} \sum_{n=1}^{\infty} \left[\frac{2}{n^{2}\pi} \sin \frac{n\pi}{2} + \frac{(-1)^{n+1}}{n}\right] \sin \frac{n\pi x}{2}; \quad \frac{3}{4} + \frac{4}{\pi^{2}} \sum_{n=1}^{\infty} \frac{\left(\cos \frac{n\pi}{2} - 1\right)}{n^{2}} \cos \frac{n\pi x}{2}$ .

7.  $\frac{\pi^2}{2}$  8.  $-\frac{1}{4}$

# 第11章总练习题

1.(1)发散；(2)发散；(3)收敛；(4)收敛；(5)收敛

2. (提示：当  $n$  充分大时有  $(u_{n} + v_{n})^{2}\leqslant u_{n} + v_{n})$

3. (1)  $p > 1$  绝对收敛,  $0 < p \leqslant 1$  条件收敛; (2) 绝对收敛; (3) 条件收敛;

(4) 绝对收敛.

4. (1)  $(-\infty, +\infty)$ ; (2)  $[-5, -3)$ ; (3)  $\left[-\frac{1}{5}, \frac{1}{5}\right)$ ; (4)  $\left[\frac{9}{10}, \frac{11}{10}\right)$ ; (5)  $\left(-\frac{1}{e}, \frac{1}{e}\right)$ ;

(6)  $(-\sqrt{2},\sqrt{2})$

5. (1) 收敛域  $(-1, 1)$ , 和函数  $\left(\frac{x}{1 - x}\right)^2$ ; (2)  $x > 0, \frac{\mathrm{e}^x}{(\mathrm{e}^x - 1)^2}$ ;

(3)  $(-\sqrt{2},\sqrt{2}),\frac{2 + x^2}{(2 - x^2)^2};$

(4)  $[-1, 1]$ ,  $S(x) = \left\{ \begin{array}{ll} 1 + \frac{1 - x}{x} \ln (1 - x), & x \neq 0, \\ 0, & x = 0. \end{array} \right.$

7.  $\dot{2}\mathrm{e}$  (利用  $e^x = \sum_{n = 0}^{\infty}\frac{x^n}{n!}$  进行逐项求导).

8. (1)  $\sum_{n=1}^{\infty} \frac{(-1)^{n-1}}{(2n-1)!(2n-1)} x^{2n-1}, -\infty < x < +\infty$ ;

(2)  $x + \sum_{n = 1}^{\infty}(-1)^{n}\frac{(2n - 1)!!}{(2n)!!}\frac{x^{2n + 1}}{2n + 1},x\in [-1,1]$

(3)  $2 + \frac{x - 4}{4} + 2\sum_{n = 2}^{\infty}(-1)^{n + 1}\frac{(2n - 3)!!}{(2n)!!}\left(\frac{x - 4}{4}\right)^n, [0,8].$

9.  $f(x) = \frac{\mathrm{e}^{\pi} - 1}{2\pi} +\frac{1}{\pi}\sum_{n = 1}^{\infty}\left[\frac{(-1)^{n}\mathrm{e}^{\pi} - 1}{n^{2} + 1}\cos nx + \frac{n[1 - (-1)^{n}\mathrm{e}^{\pi}]}{n^{2} + 1}\sin nx\right],$

$$
- \infty <   x + \infty   \text {且}   x \neq n \pi ,   n = 0, \pm 1, \pm 2, \dots .
$$

# 第12章

# 12.1

1.(1)一阶；(2)二阶；(3)二阶；(4)一阶；(5)四阶；(6)二阶.

2.  $y = 2 - \mathrm{e}^{-x^2}$

4. (1)  $y = x^{2} + C$ ; (2)  $y = -\ln |\cos x| + C$ ; (3)  $y = 3x^{2} + C_{1}x + C_{2}$ ;

(4)  $y = -\mathrm{e}^{-x} + C_1x + C_2.$

5. (1)  $y = \ln |x| + 1$ ; (2)  $-\sin x + x^2 + 2x + 2$ .

6.  $r = -1$  或  $-2$ .

7.  $y = x^3$

# 12.2

1. (1)  $y = Cx^{2}$ ; (2)  $y = \mathrm{e}^{C\sin x}$ ; (3)  $\ln(1 + y^2) = \mathrm{e}^x + C$ ; (4)  $\mathrm{e}^x - 1 = C\sin y$ ;

(5)  $\mathrm{e}^{-y} + \frac{1}{2}\mathrm{e}^{2x} + C = 0;$  (6)  $(1 + \mathrm{e}^{-y})(1 + x^{2}) = C.$

2. (1)  $y = C \mathrm{e}^{\frac{x^2}{2y^2}}$ ; (2)  $x(1 + \mathrm{e}^{-\frac{y}{x}}) = C$ ; (3)  $y = \frac{x}{C - \ln |x|}$ .

(4)  $\arctan \frac{2y}{x} + \ln (x^2 + 4y^2) = C$ ; (5)  $y^2 = x^2 (2 \ln |x| + C)$ ; (6)  $y^3 = C(y^2 - x^2)$ .

3. (1)  $y = \mathrm{e}^{x}(x + C)$ ; (2)  $y = C\mathrm{e}^{2x} + x - 1$ ; (3)  $y = \mathrm{e}^{\cos x}(x^2 + C)$ .

(4)  $y = C(x + 2)^{4} + \mathrm{e}^{x}(x + 1)(x + 2)^{4}; \quad (5) y = C\sin x + 2\sin^{2}x; \quad (6) y = Cx^{2}\mathrm{e}^{x} - x^{2}.$

4. (1)  $y^{2}(C\mathrm{e}^{-x^{2}} - x^{2} + 1) = 1$ ; (2)  $y^{4} = x^{4}(2x^{2} + C)$ ; (3)  $x^{2}y(C - \mathrm{e}^{x}) = 1$ .

(4)  $y^{-\frac{1}{3}} = C(x + 1)^{\frac{2}{3}} - \frac{3}{7} (x + 1)^{3}.$

5. (1) 是全微分方程,  $x^{2} + xy + 2y^{2} = C$ ; (2) 是全微分方程,  $\sin \frac{y}{x} - \cos \frac{x}{y} = C$ ;

(3) 不是全微分方程；(4) 是全微分方程， $y\cos (x + y) = C.$

6. (1)  $y = \mathrm{e}^{x}$ ; (2)  $y = \sqrt{x^2 - 3x}$ ; (3)  $x = \mathrm{e}^{\sin \frac{y}{x}}$ ; (4)  $y = \mathrm{e}^{x^2}(2 - \cos x)$ .

7. (1)  $x = \frac{1}{5} y^6 + Cy$ ; (2)  $(1 + x^2)(1 + y^2) = Cx^2$ ; (3)  $x^3 + 3y^3 - 3xy = C$ ;

(4)  $y^3 = x^3 (3\ln |x| + C)$ ; (5)  $y^{-1} = \frac{1}{3} x^2 + \frac{C}{x}$ ; (6)  $y(C\mathrm{e}^x - x - 1) = 1$ .

# 12.3

1. (1)  $y = -x \sin x - 2 \cos x + C_1 x + C_2$ ; (2)  $y = \frac{1}{24} x^4 + \mathrm{e}^x + \frac{1}{2} C_1 x^2 + C_2 x + C_3$ ;

(3)  $y = \frac{1}{C_1}\mathrm{e}^{C_1x} + C_2;$  (4)  $y = -x^2 - 2x + C_1\mathrm{e}^x + C_2;$  (5)  $y = -\cos(x + C_1) + C_2;$

(6)  $y + C_1y^3 - 2x + C_2 = 0$ ; (7)  $y = 2 + C_2 \mathrm{e}^{C_1x}$ ; (8)  $y^4 = C_1x + C_2$ .

2. (1)  $y = -\frac{1}{8}\sin 2x + \frac{1}{4} x - \frac{\pi}{4};$  (2)  $y = x + \frac{2}{3} x^3 + \frac{1}{5} x^5;$  (3)  $y = \frac{2}{3} x^{\frac{3}{2}} + \frac{1}{3};$

(4)  $y = -\ln |\cos x|$ ; (5)  $y = \left(\frac{3}{2}x + 1\right)^{\frac{4}{3}}$ .

3.(1)线性相关；(2)线性无关；(3)线性相关；(4)线性相关；(5)线性相关;

(6) 线性无关.

4.  $y = C_1\mathrm{e}^{2x} + C_2x\mathrm{e}^{2x}$

5. (1)  $y = C_1 \mathrm{e}^x + C_2 \mathrm{e}^{-3x}$ ; (2)  $y = C_1 \mathrm{e}^{2x} + C_2 x \mathrm{e}^{2x}$ ; (3)  $y = C_1 \cos 4x + C_2 \sin 4x$ ;

(4)  $y = C_1\mathrm{e}^{2x}\cos 3x + C_2\mathrm{e}^{2x}\sin 3x;$  (5)  $y = C_{1}\mathrm{e}^{\frac{1}{3} x} + C_{2}x\mathrm{e}^{\frac{1}{3} x};$

(6)  $y = C_1 + C_2x + C_3\mathrm{e}^{-2x} + C_4\mathrm{e}^{2x}$ ; (7)  $y = C_1\mathrm{e}^x +C_2x\mathrm{e}^x +C_3x^2\mathrm{e}^x$

(8)  $y = C_{1}\cos x + C_{2}x\cos x + C_{3}\sin x + C_{4}x\sin x;$  (9)  $y = \mathrm{e}^{-x} + \mathrm{e}^{2x};$

(10)  $y = 2\mathrm{e}^{x}\cos 2x - \mathrm{e}^{x}\sin 2x$ ; (11)  $y = 3\mathrm{e}^{x} - 3x\mathrm{e}^{x}$ ; (12)  $y = \sin \frac{x}{2} - 4\cos \frac{x}{2}$ .

6. (1)  $y = C_{1}\mathrm{e}^{x} + C_{2}\mathrm{e}^{3x} + \frac{1}{3} x + \frac{4}{9};$  (2)  $y = C_{1} + C_{2}\mathrm{e}^{-3x} + \frac{1}{3} x^{2} + \frac{1}{9} x;$

(3)  $y = C_{1}\cos x + C_{2}\sin x - \frac{1}{2} x\cos x;$

(4)  $y = \mathrm{e}^{x}(C_{1}\cos \sqrt{2} x + C_{2}\sin \sqrt{2} x) + \mathrm{e}^{-x}\left(\frac{5}{41}\cos x - \frac{4}{41}\sin x\right);$

(5)  $y = C_{1}\mathrm{e}^{x} + C_{2}\mathrm{e}^{2x} + \frac{1}{6}\mathrm{e}^{-x} + x\mathrm{e}^{2x};$  (6)  $y = C_{1}\cos x + C_{2}\sin x + \frac{1}{2} x\sin x - \frac{1}{3}\sin 2x;$

(7)  $y = \cos 3x + \frac{1}{6} x\sin 3x;$  (8)  $y = 2\mathrm{e}^{x} - \mathrm{e}^{-x} + \frac{1}{2} x\mathrm{e}^{x} - \frac{1}{2}\sin x.$

7. (1)  $y = C_{1}x + \frac{C_{2}}{x^{2}}$ ; (2)  $y = C_{1}\cos (\ln x) + C_{2}\sin (\ln x)$ ;

(3)  $y = C_{1}x + \frac{C_{2}}{x} -\ln^{2}x + 2\ln x - 2;$

(4)  $y = C_{1}x\cos (\sqrt{3}\ln x) + C_{2}x\sin (\sqrt{3}\ln x) + \frac{1}{3} x + \frac{1}{4} x^{2}\ln x - \frac{1}{8} x^{2}.$

12.4

1. (1)  $\left\{ \begin{array}{l} y = C_1 \mathrm{e}^{-\frac{x}{2}} \cos \frac{\sqrt{3}}{2} x + C_2 \mathrm{e}^{-\frac{x}{2}} \sin \frac{\sqrt{3}}{2} x, \\ z = \frac{\sqrt{3} C_2 - C_1}{2} \mathrm{e}^{-\frac{x}{2}} \cos \frac{\sqrt{3}}{2} x - \frac{\sqrt{3} C_1 + C_2}{2} \mathrm{e}^{-\frac{x}{2}} \sin \frac{\sqrt{3}}{2} x; \end{array} \right.$

(2)  $\left\{ \begin{array}{l} x = C_1 \mathrm{e}^t + C_2 \mathrm{e}^{-t} + C_3 \cos t + C_4 \sin t, \\ y = -C_1 \mathrm{e}^t - C_2 \mathrm{e}^{-t} + C_3 \cos t + C_4 \sin t; \end{array} \right.$

(3)  $\left\{ \begin{array}{l}x = C_1\mathrm{e}^t +C_2\mathrm{e}^{3t},\\ y = -C_1\mathrm{e}^t +C_2\mathrm{e}^{3t}; \end{array} \right.$  (4)  $\left\{ \begin{array}{ll}x = C_1\mathrm{e}^{\sqrt{2} t} + C_2\mathrm{e}^{-\sqrt{2} t} + 1,\\ y = (\sqrt{2} -1)C_1\mathrm{e}^{\sqrt{2} t} - (\sqrt{2} +1)C_2\mathrm{e}^{-\sqrt{2} t} - 1; \end{array} \right.$

(5)  $\left\{ \begin{array}{l} x = \frac{1}{2}\mathrm{e}^t - \frac{1}{2}\mathrm{e}^{-t}, \\ y = \frac{1}{2}\mathrm{e}^t + \frac{1}{2}\mathrm{e}^{-t}; \end{array} \right.$  (6)  $\left\{ \begin{array}{l} x = -\frac{2}{3}\mathrm{e}^t + \frac{2}{3}\mathrm{e}^{-2t} + \frac{3}{2}t + \frac{1}{4}, \\ y = \frac{1}{3}\mathrm{e}^t + \frac{2}{3}\mathrm{e}^{-2t} - \frac{1}{2}t + \frac{1}{4}. \end{array} \right.$

$2^{*}$  (1)  $\left\{ \begin{array}{l}y^{2} - z^{2} = C_{1},\\ x + \frac{1}{2} (z - y)^{2} = C_{2}; \end{array} \right.$

(2)  $\left\{ \begin{array}{l}x^{2} + y^{2} + z^{2} = C_{1},\\ 4x + 2y + 3z = C_{2}; \end{array} \right.$

(3)  $\left\{ \begin{array}{l} 3y - z = C_1, \\ 2\sqrt{z - x - y} + y = C_2; \end{array} \right.$

(4)  $\left\{ \begin{array}{ll}x + z\mathrm{e}^{-y} = C_1,\\ y + z\mathrm{e}^{-x} = C_2. \end{array} \right.$

12.5

1. (1)  $y = a_0 \mathrm{e}^{\frac{x^2}{2}} + \left[ 2x + \frac{2}{3!!} x^3 + \dots + \frac{2}{(2m + 1)!!} x^{2m + 1} + \dots \right]$ ;

(2)  $y = a_0 \mathrm{e}^{\frac{x^2}{2}} + a_1 \left[ x + \frac{1}{3!!} x^3 + \dots + \frac{1}{(2m + 1)!!} x^{2m + 1} + \dots \right]$ ;

(3)  $y = a_{0}(1 + x) + \frac{2}{3\cdot 2} x^{3} - \frac{2}{4\cdot 3} x^{4} + \dots +(-1)^{n - 1}\frac{2}{n\cdot(n - 1)} x^{n} + \dots ;$

(4)  $y = a_0\left[1 + 2x^2 + \frac{2^2}{3!!} x^4 + \dots + \frac{2^m}{(2m - 1)!!} x^{2m} + \dots \right] + a_1 x e^{x^2}$ .

2. (1)  $y = 1 + x + x^{2} + \frac{4}{3} x^{3} + \frac{7}{6} x^{4} + \frac{6}{5} x^{5} + \frac{37}{30} x^{6} + \dots$ ;

(2)  $y = 1 - \frac{1}{2} x^2 +\frac{1}{8} x^4 -\frac{1}{48} x^6 +\dots +\frac{(-1)^m}{(2m)!!} x^{2m} + \dots ;$

(3)  $y = a + bx + \frac{a}{2} x^2 +\frac{a + b}{6} x^3 +\frac{a + b}{12} x^4 +\frac{5a + 4b}{120} x^5 +\frac{13a + 10b}{720} x^6 +\dots .$

12.6

1.  $x^{2} + y^{2} = 2y$

2.  $y = (x - 1)(6x - 11)$

3. (a)  $x = 24 - 22\mathrm{e}^{-\frac{1}{2} t}$  (克); (b) 约为 3 克/升; (c) 24 克.

4. 4小时25分

5. 10分钟

6.  $\frac{\mathrm{d}v}{\mathrm{d}t} = kv$ $v\approx 0.233$  米/秒

7.  $m\frac{\mathrm{d}v}{\mathrm{d}t} = k_1t - k_2v$  ( $k_2 > 0$ ),  $t = 0$  时  $v = 0$ ;  $v = \frac{k_1m}{k_2^2}\mathrm{e}^{-\frac{k_2}{m} t} + \frac{k_1}{k_2}\left(t - \frac{m}{k_2}\right)$ .

8. 鱼雷的航迹曲线方程为  $y = \frac{5}{24} (1 - x)^{\frac{4}{5}} [2(1 - x)^{\frac{2}{5}} - 3] + \frac{5}{24}$ ，敌舰驶离  $A$  点  $\frac{5}{24}$  个单位距离后即被击中.

# 第12章总练习题

1. (1)  $y = \frac{1}{x} (\arctan x + C)$ ;

(2)  $y = C\sqrt{x} - \frac{1}{5} x^3;$

(3)  $y = (C_{1} + C_{2}x)\mathrm{e}^{-2x} + \frac{1}{2} x^{2}\mathrm{e}^{-2x};$

(4)  $y = C_{1} + C_{2}\mathrm{e}^{-x} + \frac{1}{3} x^{3} - x^{2} + 2x$ ;

(5)  $y = C_{1} \mathrm{e}^{x} + C_{2} \mathrm{e}^{2x} - x \left(1 + \frac{1}{2} x\right) \mathrm{e}^{x};$

(6)  $y = C_{1}\mathrm{e}^{x} + C_{2}\mathrm{e}^{-3x} - \frac{1}{4} x\mathrm{e}^{-3x};$

(7)  $y = (C_{1} + C_{2}x)\mathrm{e}^{-x} + \frac{1}{4} (x - 1)\mathrm{e}^{x};$

(8)  $y = C_{1}\cos x + C_{2}\sin x + x + \frac{1}{2} x\sin x.$

2. (1)  $y = \frac{\dot{x}}{2} - \frac{1}{x}$ ; (2)  $y = \frac{\mathrm{e}^x(\mathrm{e}^x - \mathrm{e})}{x}$ ; (3)  $y = \frac{1}{2}\left(\ln x + \frac{1}{\ln x}\right)$ ;

(4)  $y = \frac{x - 1}{x}\mathrm{e}^{x} + \frac{1}{x};$  (5)  $y = \frac{2x}{x^2 + 1};$  (6)  $y = \frac{\sin x - 1}{x^2 - 1}.$

3. (1) 设  $z = x + y$ ,  $z' = z^2 + 1$ ,  $\arctan(x + y) = x + C$ ;

(2) 设  $z = x - y, z' = -z^2, y = x - \frac{1}{x + C}$ ;

(3) 设  $z = z' = -x \tan z$ ,  $\ln \sin (y - x) + \frac{x^2}{2} = C$ ;

(4) 设  $z = x + y$ ,  $xz' + \sin z = 0$ ,  $\cot \frac{x + y}{2} = Cx$ ;

(5) 设  $z = ax + by$ ,  $z' = a + b(z + c)$ ,  $\ln [a + b(ax + by + c)] = bx + C$ ;

(6) 设  $z = \ln y, z' - \frac{1}{x} z = x^2, \ln y = \frac{1}{2} x^3 + Cx$ ;

(7) 设  $z = \mathrm{e}^{y}$ ,  $z' - \frac{1}{x} z = x^2$ ,  $\mathrm{e}^{y} = \frac{1}{2} x^3 + Cx$ ;

(8) 设  $z = \frac{y^2}{x}$ ,  $xz' = \tan z$ ,  $\sin \frac{y^2}{x} = Cx$ ;

(9) 设  $z = y^2$ ,  $z' = \frac{1}{x + 1} z - \frac{x}{x + 1}$ ,  $y^2 = -(x + 1)\ln (x + 1) - 1 - C(x + 1)$ ;

(10) 设  $z = xy, z' = \frac{z\ln z}{x}, y = \frac{1}{x}\mathrm{e}^{Cx};$

(11)  $xy^{2} - x^{2}y - x^{3} = C$ .

4.  $y = C_1 + \mathrm{e}^{-3x}\big(C_2\cos ax + C_3\sin ax\big) + \frac{x}{9 + a^2}.$

5.  $y = (1 - 2x)\mathrm{e}^x$

$$
\begin{array}{l} 6. y = \left\{ \begin{array}{l l} (C _ {1} + C _ {2} x) \mathrm {e} ^ {- 2 x} + \frac {1}{(a + 2) ^ {2}} \mathrm {e} ^ {\alpha x}, & a \neq - 2, \\ \left(C _ {1} + C _ {2} x + \frac {1}{2} x ^ {2}\right) \mathrm {e} ^ {- 2 x}, & a = - 2. \end{array} \right. \\ 7. y (x) = \left\{ \begin{array}{l l} \mathrm {e} ^ {2 x} - 1, & x \leqslant 1, \\ (1 - \mathrm {e} ^ {- 2}) \mathrm {e} ^ {2 x}, & x > 1. \end{array} \right. \\ 8. f (x) = 3 \mathrm {e} ^ {3 x} - 2 \mathrm {e} ^ {2 x}. \\ 9. f (x) = \frac {1}{2} (x \cos x + \sin x). \\ \end{array}
$$

$$
\begin{array}{l} \begin{array}{l} 1 0. y = C _ {1} \cos x + C _ {2} \sin x - \frac {1}{2} x \cos x (a = 1), \qquad y = C _ {1} \cos a x + C _ {2} \sin a x + \frac {\sin x}{a ^ {2} - 1} \\ (a \neq 1). \end{array} \\ 1 1. y = C _ {1} \frac {\cos 2 x}{\cos x} + C _ {2} \sin x + \frac {\mathrm {e} ^ {x}}{5 \cos x}. \\ 1 2. y = e ^ {x} - e ^ {x + e ^ {- x} - \frac {1}{2}}. \\ 1 3. f (x) = 2 \cos x + \sin x + x ^ {2} - 2,   \text {通 解}   x ^ {2} y ^ {2} + 2 (2 x - 2 \sin x + \cos x) y = C. \\ 1 4. f (x) = (x + 1) \mathrm {e} ^ {x} - 1. \\ 1 5. f (u) = C _ {1} \mathrm {e} ^ {u} + C _ {2} \mathrm {e} ^ {- u}. \\ 1 6. f (x) = \mathrm {e} ^ {- \frac {1}{x}}. \\ \end{array}
$$

17.  $\alpha = -3, \beta = 2, \gamma = -1,$  通解  $y = C_{1}\mathrm{e}^{2x} + C_{2}\mathrm{e}^{x} + x\mathrm{e}^{x}.$

18.  $y^{\prime \prime} - y^{\prime} - 2y = (1 - 2x)\mathrm{e}^{x}$

19.  $y = \frac{1}{2} x^2 -\frac{1}{2}$

20. (1)  $y(x) = \mathrm{e}^{-ax}\int_0^x f(t)\mathrm{e}^{at}\mathrm{d}t.$

21.  $y = \frac{\mathrm{e}^{x - 1} + \mathrm{e}^{1 - x}}{2}$

22.  $y = \sqrt{3x - x^2}$ $(0 <   x <   3)$

23.  $f(x) = C_{1}\ln x + C_{2}$  (其中  $C_1$  ，  $C_2$  为任意常数).

24.  $y = \ln \cos \left(\frac{\pi}{4} - x\right) + 1 + \frac{1}{2}\ln 2, x \in \left(-\frac{\pi}{4}, \frac{3}{4}\pi\right)$ , 当  $x = \frac{\pi}{4}$  时, 函数取得极大值  $y = 1 + \frac{1}{2}\ln 2$ .

25. (1)  $y = \frac{1}{4} - x^2$ ; (2)  $Y = -\frac{\sqrt{3}}{3} X + \frac{1}{3}$ .

26.  $y = x - \frac{75}{124} x^2$

27.  $\frac{\mathrm{dy}}{\mathrm{dx}} = 3\left(\frac{y}{x}\right)^2 - 2\left(\frac{y}{x}\right), f(x) = \frac{x}{1 + x^3}.$

28.  $t = 6\ln 3$

29.6小时.

30.  $x = \frac{Nx_0\mathrm{e}^{kNt}}{N - x_0 + x_0\mathrm{e}^{kNt}}.$

31.  $\frac{\mathrm{d}^2y}{\mathrm{d}x^2} = -\frac{1}{2x}\sqrt{1 + \left(\frac{\mathrm{d}y}{\mathrm{d}x}\right)^2}$ , 初始条件  $y|_{x=-1}=0$ ,  $y'|_{x=-1}=1$ .

32.  $t = \ln 3, s = \frac{2}{3} v_0$ .

33.  $y = -\frac{m}{k} v - \frac{m(mg - B\rho)}{k^2}\ln \frac{mg - B\rho - kv}{mg - B\rho}.$

# 第13章

13.1

1. (1)  $\nabla y_{n} = \ln \frac{n + 3}{n + 2};\quad (2)\nabla^{2}y_{n} = 2;\quad (3)\nabla^{3}y_{n} = 6;\quad (4)\nabla^{2}y_{n} = 4\cdot 3^{n}.$

2.(1)一阶； (2)一阶； (3)一阶； (4)二阶； (5)三阶； (6)三阶.

4.  $d = -2$  或8

13.2

1.  $y_{n} = C_{1}(-1)^{n} + C_{2}2^{n}$

2. (1)  $y_{n} = C_{1}2^{n} + C_{2}(-5)^{n};$  (2)  $y_{n} = C_{1}2^{n} + C_{2}(-4)^{n};$  (3)  $y_{n} = C_{1} + C_{2}(-1)^{n};$

(4)  $y_{n} = C_{1}\cos \frac{\pi}{2} n + C_{2}\sin \frac{\pi}{2} n; \quad (5) y_{n} = (\sqrt{5})^{n}(C_{1}\cos \beta n + C_{2}\sin \beta n), \beta = \arctan 2;$

(6)  $y_{n} = \left(\frac{3}{2}\right)^{n}(C_{1} + C_{2}n)$ ; (7)  $y_{n} = -\frac{1}{4} (-1)^{n} + \frac{1}{4} 3^{n}$ ; (8)  $y_{n} = \cos \frac{\pi}{3} n + \sqrt{3} \sin \frac{\pi}{3} n$ .

3. (1)  $y_{n} = (C_{1} + C_{2}n)5^{n} + \frac{1}{9}\cdot 2^{n};$  (2)  $y_{n} = C_{1} + C_{2}(-5)^{n} + \frac{1}{6} n^{\dot{2}} - \frac{13}{18} n;$

(3)  $y_{n} = C_{1} + C_{2}2^{n} + n^{2};$  (4)  $y_{n} = C_{1}(-2)^{n} + C_{2}n(-2)^{n} + \frac{1}{24} n^{3}(-2)^{n};$

(5)  $y_{n} = C_{1}5^{n} + C_{2}n5^{n} + \frac{1}{4} 3^{n} + \frac{1}{8} n + \frac{3}{8};$  (6)  $y_{n} = 2\sin \frac{\pi}{2} n + \frac{3}{2}\cos \frac{\pi}{2} n - \frac{3}{2} n\cos \frac{\pi}{2} n.$

4. (1)  $y_{n} = C(-3)^{n}$ ; (2)  $y_{n} = C2^{n} - 2n^{2} - 4n - 5$ ; (3)  $y_{n} = C + \frac{1}{2} n^{2} + \frac{5}{2} n$ ;

(4)  $y_{n} = C3^{n} + \frac{1}{3} n3^{n}$ ; (5)  $y_{n} = C2^{n} + \frac{2 - \cos 2}{5 - 4\cos 2}\cos 2n - \frac{\sin 2}{5 - 4\cos 2}\sin 2n$ ;

(6)  $y_{n} = C(-2)^{n} + \frac{2}{3} n - \frac{5}{9} + \frac{1}{e + 2}\mathrm{e}^{n};$  (7)  $y_{n} = \frac{13}{4} (-2)^{n} + \frac{3}{4} \cdot 2^{n}.$

13.3

1. 每月应还 2221.22 元

2.9年

![image](https://cdn-mineru.openxlab.org.cn/result/2026-01-30/46a96b20-d5f4-400d-867e-d7e16c60f8a1/32e2c81815e2e05b7f906bdf2b7fa10dd69b370b97c000c8e412574c40275f09.jpg)


# 普通高等教育“十一五”国家级规划教材

# 高等数学 (下册)

尊重学生思维发展规律，深入浅出，体系严密，有利教学

用直观例子加深概念理解，强调数学在其他学科中的应用

随书赠送课件光盘，提供更多教学素材

配套学习指导书，加强学生解题能力