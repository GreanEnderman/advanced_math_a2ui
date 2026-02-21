# 高等数学

# 第1章 基本知识

本章复习集合、实数和函数等一些基本概念, 介绍一些常用的逻辑符号. 这些知识很多在中学已学过, 这里作为学习大学数学的基本知识整理如下.

# 1.1 实数与实数集

# 1.1.1 集合

集合是数学的一个基本概念, 是学习现代数学的基础

集合是具有某种特征的事物或对象的全体，构成集合的事物或对象称为集合的元素。

世界上的事物各种各样, 在数学中, 并不需要知道这些事物的具体内容, 只需抽象出其特征加以研究, 这就是产生集合这一概念的缘由.

例如, 我们可以将一个班的全体学生看成是一个集合, 班里的每位学生就是这个集合的一个元素; 全体自然数构成一个集合, 称为自然数集, 常记成  $\mathbb{N}$ .

通常用大写字母  $A, B, C$  等表示集合，用小写字母  $a, b, c$  等表示集合的元素。给定一个集合，集合中的元素就确定了，任何一个事物或者是集合中的元素，或者不是集合中的元素，只有两种情况。

如果  $a$  是集合  $A$  的元素, 称  $a$  属于  $A$ , 记为  $a \in A$ ; 否则就称  $a$  不属于  $A$ , 记为  $a \notin A$ . 对于自然数集  $\mathbb{N}, 1$  是  $\mathbb{N}$  的元素, 所以  $1 \in \mathbb{N}$ ; 而  $-1$  不是  $\mathbb{N}$  的元素, 所以  $-1 \notin \mathbb{N}$ .

集合常用列举法和描述法来表示

列举法是将集合的元素一一列出，如自然数集就可以表示为

$$
\mathbb {N} = \{0, 1, 2, 3, \dots \}.
$$

描述法是通过描述集合中元素所具有的性质来表示集合，一般表示为

$$
A = \left\{a \mid a \text {具 有 性 质} P \right\},
$$

如大于根号2的实数可以表示为

$$
A = \left\{x \mid x > \sqrt {2} \right\}.
$$

有时一个集合可以用不同的方法表示, 不管用什么方法表示集合, 只要集合中的元素是一样的, 就表示同一个集合. 例如, 集合  $\{x \mid x^2 - 1 = 0\}$  与集合  $\{-1, 1\}$  是同一个集合.

只有有限个元素的集合称为有限集；不含任何元素的集合称为空集，记为  $\varnothing$  既不是有限集，又不是空集的集合称为无限集

如果集合  $A$  的元素都是集合  $B$  的元素, 就称集合  $A$  是集合  $B$  的一个子集, 记为  $A \subset B$ . 例如, 一个班级中的女生全体是这个班级组成的集合的子集. 当  $A$  是  $B$  的子集, 而  $B$  又是  $A$  的子集时, 称集合  $A$  与  $B$  相等, 记为  $A = B$ .

# 1.1.2 集合的运算

设有集合  $A$  与  $B$ ,  $A$  与  $B$  的并集记为  $A \cup B$ ,  $A$  与  $B$  的并集中的元素是集合  $A$  和集合  $B$  的元素放在一起所组成的集合, 即

$$
A \cup B = \left\{x \mid x \in A   \text {或}   x \in B \right\};
$$

集合  $A$  与  $B$  的交集记为  $A \cap B$ ,

$$
A \cap B = \left\{x \mid x \in A   \text {且}   x \in B \right\};
$$

集合  $A$  与  $B$  的差集记为  $A\backslash B$

$$
A \backslash B = \{x \mid x \in A, x \notin B \}.
$$

显然有

$$
A \backslash B \subset A \subset A \cup B, \quad A \cap B \subset A, \quad A \cap B \subset B.
$$

集合的运算有下面的规律：

(1)  $A\cup B = B\cup A,\quad A\cap B = B\cap A;$

(2)  $(A\cup B)\cup C = A\cup (B\cup C),$ $(A\cap B)\cap C = A\cap (B\cap C);$

(3)  $A\cap (B\cup C) = (A\cap B)\cup (A\cap C),\quad A\cup (B\cap C) = (A\cup B)\cap (A\cup C);$

(4)  $A\cup A = A,\quad A\cap A = A,\quad A\cup \varnothing = A,\quad A\cap \varnothing = \varnothing .$

# 1.1.3 数集的演进

在人类的进化初期, 最早认识到的是自然数, 它是一个一个数出来的. 要知道, 即便是最简单的自然数, 也是一个高度抽象的概念, 如 1 可以指一个人, 也可以指一把椅子, 是实物的抽象. 自然数集记为  $\mathbb{N}$ , 即

$$
\mathbb {N} = \left\{0, 1, 2, 3, \dots \right\}.
$$

在自然数集中可以进行加法运算 (自然也能进行乘法运算), 但是要进行减法运算就会出问题, 这是由于自然数集本身的原因造成的. 为了使减法能够进行, 人们将自然数发展到了整数. 整数集用  $\mathbb{Z}$  表示, 即

$$
\mathbb {Z} = \left\{0, \pm 1, \pm 2, \dots \right\}.
$$

自然数集有一个很好的性质, 就是它的任何一个非空子集都一定有最小数, 整数集就没有这个性质了, 这是数系扩大的必然结果.

在整数集中, 加、减、乘法都能进行运算, 除法还是不行. 一个整数除以另一个整数不一定是整数 (除不尽), 这样就出现了有理数. 有理数就是分数, 也可以表示成有限小数, 或者无限循环小数. 特别注意, 分数和小数有着完全不同的数学含义. 人们最早认识的是分数, 就是几分之几, 意义很明确. 有理数的全体称为有理数集,

记为  $\mathbb{Q}$ , 即

$$
\mathbb {Q} = \left\{\frac {p}{q}   \mid   p, q \in \mathbb {Z};   p, q   \text {互 质 且}   q \neq 0 \right\}.
$$

有理数是稠密的, 即在任何两个有理数之间一定还有有理数. 理由很简单: 设  $a, b \in \mathbb{Q}$ , 则  $c = (a + b) / 2$  在  $a, b$  之间, 且仍然是有理数. 所以有理数集不具备离散性. 从代数学的角度看, 有理数集已经是一个数域, 对加、减、乘、除运算都封闭, 尽管如此, 人们还是发现了问题, 即在有理数集中进行开方运算仍然不行, 如  $x^2 = 2$  在有理数集中就没有解. 因此有理数还有“缝隙”, 应该还存在“无理数”. 有理数与无理数的全体组成的集合称为实数, 记为  $\mathbb{R}$ .

有理数表示有限小数和无限循环小数, 而无理数则是无限不循环小数, 如  $\sqrt{2}, \pi$ , e 等都是无理数.

在引进了数轴后, 实数集就与数轴上的点一一对应了. 这样实数全体就不存在“缝隙”了, 实数集不仅对加、减、乘、除运算封闭, 对开方运算封闭, 而且以后会看到实数对极限运算也封闭. 实数的这个性质称为“完备性”.

下面的讨论都在实数集中进行. 实数中的集合通常称为数集

# 1.1.4 区间和邻域

区间是微积分中最常见的数集. 设  $a, b \in \mathbb{R}$ , 是两个实数, 且  $a < b$ . 如图1.1所示, 各类区间定义如下:

闭区间  $[a,b] = \{x\mid a\leqslant x\leqslant b\}$  (图1.1(a));

开区间  $(a,b) = \{x\mid a <   x <   b\}$  (图1.1(b));

左开右闭区间  $(a,b] = \{x\mid a < x\leqslant b\}$  (图1.1(c));

左闭右开区间  $[a,b) = \{x\mid a\leqslant x < b\}$  (图1.1(d)).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/f25612109528535dd1e73c18eb92ef73e76cf4cf964397fee3657973606c8f11.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/0cb94cbab259d1bbbf7553c4990e7459c3721f67fa479604709a06a2141577e4.jpg)



图1.1


上面这些区间统称为有限区间, 其中  $a, b$  称为这些区间的端点,  $b - a$  是这几种区间的长度. 除了有限区间, 还有无限区间, 如图1.2所示, 无限区间的定义如下:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/a8e9c0aaf05582d902c73562eedd2849227d4f9759999f2d6e6680d2bfc52748.jpg)



图1.2


$$
[ a, + \infty) = \{x \mid a \leqslant x <   + \infty \} (\text {图} 1. 2 (a));
$$

$$
(a, + \infty) = \{x \mid a <   x <   + \infty \} (\text {图} 1. 2 (b));
$$

$$
(- \infty , a ] = \{x \mid - \infty <   x \leqslant a \} (\text {图} 1. 2 (c));
$$

$$
(- \infty , a) = \left\{x \mid - \infty <   x <   a \right\} (\text {图} 1. 2 (d));
$$

$$
(- \infty , + \infty) = \{x \mid - \infty <   x <   + \infty \} = \mathbb {R}.
$$

邻域是一种特殊的区间. 如图 1.3 所示, 设  $a, \delta \in \mathbb{R}, \delta > 0$ , 称数集  $\{x \mid |x - a| < \delta\}$  为点  $a$  的  $\delta$  邻域, 记作  $U(a; \delta)$  (图 1.3(a)).  $a$  是这个邻域的中心,  $\delta$  是邻域的半径. 于是有

$$
U (a; \delta) = (a - \delta , a + \delta).
$$

称数集  $\{x|0 < |x - a| < \delta\}$  为点  $a$  的  $\delta$  去心邻域, 记作  $U^{\circ}(a;\delta)$  (图1.3(b)). 于是有

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/7a7c7e5537fe6581e6de5336473c747e985ee40ab122c68252117d8c69a61570.jpg)



图1.3


# 1.1.5 实数的完备性

实数没有“缝隙”，也就是实数是“完备”的。实数的这个完备性是建立微积分理论的基础。这里我们不讨论实数理论，有兴趣的读者可以参阅《数学分析》上册（华东师范大学数学系主编，高等教育出版社出版）。

但是在这里指出, 实数的完备性意味着实数集的任何一个有上界或下界的子集  $E$ , 一定有最小的上界或最大的下界. 首先给出数集的界的定义.

定义1.1.1 设  $E$  是一个非空数集, 如果存在常数  $K$  (或  $k$ ), 使得对一切  $x \in E$ , 有

$$
x \leqslant K \quad (\text {或} k \leqslant x),
$$

则称数集  $E$  有上界 (或下界). 而实数  $K$  (或  $k$ ) 称为数集  $E$  的一个上界 (或下界). 否则就称  $E$  没有上界 (或下界).

当数集  $E$  既有上界, 又有下界时, 称  $E$  是有界的. 否则就称  $E$  无界

这样, 数集  $E$  有界等价于存在常数  $k, K \in \mathbb{R}$ , 使得对一切  $x \in E$ , 有

$$
k \leqslant x \leqslant K;
$$

还等价于存在常数  $M > 0$  ，使得对一切  $\pmb {x}\in E$  ，有

$$
| x | \leqslant M,
$$

这与  $E \subset [-M, M]$  是一致的.

因此, 有界数集就是可以包含于一个有限闭区间中的  $\mathbb{R}$  的子集.

如果一个数集  $E$  有上界, 那么它有无限多个上界. 因为任何比上界  $K$  大的实数都是  $E$  的上界. 下界也是如此. 这样就会提醒我们想这样的问题: 上界中是否会有一个最小的上界? 这对习惯在有限集中讨论问题的一年级大学生来说不太好理解, 因为有限个数可以从中挑出其中的最大数或最小数, 无限多个数很难这样做, 如从比  $\sqrt{2}$  大的有理数中找一个最小的有理数, 能找到吗? 这就需要有上 (下) 确界的概念.

定义1.1.2 设  $E$  是非空数集, 如果存在常数  $\beta \in \mathbb{R}$ , 满足:

(1)  $\beta$  是  $E$  的上界, 即对一切  $x \in E$ , 有  $x \leqslant \beta$ ;

(2) 一切小于  $\beta$  的实数都不是  $E$  的上界, 即若  $\beta' < \beta$ , 一定存在  $x' \in E$ , 使得  $x' > \beta'$ , 则称  $\beta$  是数集  $E$  的上确界 (即最小的上界), 记为

$$
\beta = \sup  E.
$$

类似可以定义数集  $E$  的下确界,  $E$  的下确界记为  $\eta = \inf E$ . 请看几个例子.

数集  $\left\{1, \frac{1}{2}, \frac{1}{3}, \dots, \frac{1}{n}, \dots\right\}$  最小的上界自然是 1, 比 1 小的所有数都不是上界, 而最大的下界是 0, 比 0 大的数都不可能是下界.

闭区间  $[0,1]$  和开区间  $(0,1)$  有相同的上确界 1 和下确界 0.

数集  $\{x|x^2 < 2, x \in \mathbb{Q}\}$  在实数集  $\mathbb{R}$  中有上确界  $\sqrt{2}$ , 下确界  $-\sqrt{2}$ , 而在有理数集  $\mathbb{Q}$  中却没有, 因为无论  $\sqrt{2}$  还是一  $-\sqrt{2}$  都不是有理数. 实数的这个性质称为实数的完备性. 这个性质可以叙述成下面的定理.

确界原理 非空有上界的数集一定有上确界, 非空有下界的数集一定有下确界.

# 习题 1.1

1. 给出集合的表达式：

(1) 方程  $x^{2} - x - 6 = 0$  的根；

(2) 圆  $x^{2} + y^{2} = 2$  的内部的所有点.

2. 用区间表示下面的数集：

(1)  $\{x\mid x^2 >3\}$

(2)  $\{x\mid 0 <   |x - 3|\leqslant 2\}$

3. 用邻域表示下面的区间或数集：

(1) (1, 4);

(2)  $(a, b) (a < b)$ ;

(3)  $\left|x - \frac{3}{2}\right| < \frac{1}{2}$ ;

(4)  $0 < |x - 9| < 2$ .

4. 观察下列数集, 如果有上界或下界, 请指出其上确界或下确界:

(1)  $\left\{x \mid x = \sin t, -\frac{\pi}{2} < t < \frac{\pi}{2}\right\}$ ;

(2)  $\left\{0, \pm 1, \pm \frac{1}{2}, \pm \frac{1}{3}, \dots \right\}$ ;

(3)  $\{x \mid x = \mathbf{e}^t, t \geqslant 0\}$ ;

(4)  $\left\{x \mid x = \frac{1}{t}, 0 < t < 2\right\}$ .

# 1.2 函数

# 1.2.1 函数的概念

函数是研究变量之间关系的结果。在自然界中有很多量，有些量是随着时间或其他过程的变化而变化的，称为变量，变量通常用字母  $x, y, z$  表示；有些量是不发生变化的，称为常量，常量通常用字母  $a, b, c$  表示。各种变量之间会相互影响，如果两个变量之间有着确定性的依赖关系，即某个量的值可以确定另一个量的值，就是要研究的函数关系。

定义1.2.1 设有两个变量  $x$  与  $y$ , 其中变量  $x$  在数集  $D$  中取值. 如果对于每个  $x \in D$ , 按照某个确定的对应法则  $f$ , 变量  $y$  总有唯一的值与它对应, 则称对应法则  $f$  是定义在数集  $D$  上的函数, 记作

$$
f: D \to (- \infty , + \infty);
$$

或

$$
f: x \mapsto y, \quad x \in D;
$$

或

$$
y = f (x), \quad x \in D.
$$

其中  $x$  称为函数  $f$  的自变量,  $y$  称为函数  $f$  的因变量,  $D$  称为函数  $f$  的定义域. 与  $x_0 \in D$  对应的值  $y_0 = f(x_0)$  称为函数  $f$  在点  $x_0$  处的函数值, 函数值的全体可用集合  $W$  表示, 即

$$
W = \{y \mid y = f (x), x \in D \}.
$$

集合  $W$  称为函数  $f$  的值域

在不需要指出定义域时, 函数可以简写为  $y = f(x)$ , 并且约定, 若不特别指出函数  $y = f(x)$  的定义域, 则这个函数的定义域就是使函数  $f(x)$  有意义的一切  $x$ . 如  $y = \sqrt{x}$  的定义域就是  $\{x \mid x \geqslant 0\}$ .

注1 在定义1.2.1中, 我们要求对定义域中每一个  $x$ , 只有唯一的值  $y$  与之对应, 这样定义的函数称为单值函数. 如果有不止一个  $y$  值与  $x$  对应, 就是多值函数. 除非有特殊说明, 本书中涉及的都是单值函数.

注2 如果对于定义域中不同的  $x$ , 其对应的  $y$  值也不同, 即当  $x_{1}, x_{2} \in D$ ,  $x_{1} \neq x_{2}$  时,  $f(x_{1}) \neq f(x_{2})$ , 我们称这类函数为一一对应函数, 简称一一对应.

对于定义域, 除了考虑数学表达式本身的意义外, 还应考虑函数的实际意义. 例如, 圆的面积  $S$  是圆的半径  $r$  的函数:  $S = \pi r^2$ , 由于圆的半径应该大于 0, 所以定

义域是  $(0, +\infty)$ ; 一天中的气温  $T$  是时间  $t$  的函数:  $T = T(t)$ , 一天有 24 小时, 所以定义域是  $[0, 24]$ .

一个函数要涉及很多概念, 其中定义域和对应法则是最重要的, 是函数的两个要素. 因为只要有了自变量的定义域, 有了关于定义域的对应法则, 一个函数就被确定了.

有一种特殊的函数, 无论自变量如何变化, 其函数值始终取同一个常数, 这类函数称为常量函数, 如

$$
y = C, \qquad x \in D.
$$

例1.2.1 试确定下列函数的定义域：

(1)  $f(x) = \frac{4x^2 - 1}{2x - 1}$ ;

(2)  $f(x) = \ln (1 + x) + \frac{1}{\sqrt{x^2 - 4}}$ .

解 (1) 要使  $f(x) = \frac{4x^2 - 1}{2x - 1}$  有意义, 必须使分母不为零, 即  $2x - 1 \neq 0, x \neq \frac{1}{2}$ . 所以  $f(x) = \frac{4x^2 - 1}{2x - 1}$  的定义域是  $\left(-\infty, \frac{1}{2}\right) \cup \left(\frac{1}{2}, +\infty\right)$ .

(2) 要使  $f(x) = \ln (1 + x) + \frac{1}{\sqrt{x^2 - 4}}$  有意义, 必须满足

$$
\left\{ \begin{array}{l} 1 + x > 0, \\ x ^ {2} - 4 > 0. \end{array} \right.
$$

由  $1 + x > 0$  ，得  $x > -1$  ；而由  $x^{2} - 4 > 0$  ，得到  $x > 2$  或  $x < -2$  。所以函数  $f(x) = \ln (1 + x) + \frac{1}{\sqrt{x^2 - 4}}$  的定义域是  $x > 2$  ，即  $(2, +\infty)$

# 1.2.2 函数的表示法

函数有三种常用的表示法：数值法、图示法、公式法。这三种表示法各有特点，都很重要，下面一一介绍。

数值法, 也称表格法, 是将两个变量之间的对应关系通过数值对应的形式一一列出, 如我们熟知的对数表、三角函数表就是通过列表用数值对应的形式表示对数和三角函数的自变量与函数值的关系. 数值法的特点是自变量与函数值对应关系非常清楚, 便于查找. 在科学实验中, 两个变量之间的函数关系, 通常只能通过数值方法来表示.

如气象站每隔一小时测量一次气温, 如表 1.1 所示. 从表 1.1 很容易看出气温与时间的函数关系.


表 1.1 气温与时间的函数关系


<table><tr><td>时间</td><td>8:00</td><td>9:00</td><td>10:00</td><td>11:00</td><td>12:00</td><td>13:00</td><td>14:00</td><td>15:00</td><td>16:00</td><td>17:00</td></tr><tr><td>气温/°C</td><td>19.5</td><td>21.2</td><td>23.8</td><td>25.2</td><td>26.0</td><td>27.5</td><td>27.8</td><td>26.6</td><td>25.3</td><td>22.4</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/c419ccdfe34210d9ca08278be05ef57b068df4e8d8acf796140b34478bdbdeff.jpg)



图1.4


图示法是通过图形来描述函数。在一个直角坐标系中的一条曲线，当任何垂直于  $x$  轴的直线与该曲线最多只有一个交点时，这条曲线就表示一个函数。这个函数的定义域  $D$  是曲线在  $x$  轴上的投影；对应法则是：在定义域  $D$  中任取一点  $x \in D$ ，过点  $x$  与  $x$  轴的垂直的直线与曲线交于唯一

的一点  $M$ , 过  $M$  作垂直于  $y$  轴的直线, 与  $y$  轴的交点的坐标就是点  $x$  的对应值, 如图1.4所示, 表达的是一个函数  $y = f(x)$ .

图示法虽然难以得到自变量对应点 (函数值) 的精确值, 但是能直观反映变量之间的关系, 以及函数值随自变量变化的变化趋势. 这是图示法的优点.

公式法, 又称解析法, 是用数学公式表达函数关系的一种方法, 这是数学学习中用得最多的一种表示函数的方法, 它通过公式将变量联系起来, 对应关系明确, 在数学推导中非常有用, 如  $S = \pi r^2$ ,  $x = \sin t$  等.

应该指出, 以上三种函数表示方法都非常有用, 尤其是数值法, 随着计算机技术的发展, 数值计算越来越受到重视, 因而用数值法表示函数会越来越普遍.

在自变量不同的取值范围用不同的公式来表示同一个函数, 称为分段函数.

例1.2.2  $(1)y = \left\{ \begin{array}{ll} - 1, & x <   0,\\ 0, & x = 0,\\ 1, & x > 0 \end{array} \right.$  是分段函数，通常将其称为符号函数，用  $y =$  sgnx表示(图1.5(a)).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/ae75f07b262357e39a869e6170ea0edb74830d4e7284004b9a46a86e82f6e049.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/b8863a6e8a9ea8adca02e2790400e7ccd7833104ab0e1579a4a60dab24812192.jpg)



(b)



图1.5


(2)  $y = \left\{ \begin{array}{ll} x + 1, & x < 0, \\ \mathrm{e}^x, & x \geqslant 0 \end{array} \right.$  是分段函数.

(3)  $y = D(x) = \left\{ \begin{array}{ll}1, & x \text{ 是有理数}, \\ 0, & x \text{ 是无理数} \end{array} \right.$  是分段函数，称为狄利克雷 (Dirichlet) 函数

（图1.5(b)是这个函数的示意图）

除了以上三种表示法，还可以用文字来描述函数关系。例如，“ $y$  是不超过  $x$  的最大整数”就表示了“取整函数”，这个函数用  $y = [x]$  表示，它的定义域是  $(-\infty, +\infty)$ ，当  $x \in [z, z + 1)$ （ $z \in \mathbb{Z}$ ）时， $y = z$ ，其图像如图1.6所示。除了要掌握用公式描述函数关系，也应该学会用数值、图示和文字描述函数关系，这四种方法各有优点。

还有一个特殊的函数，就是取最值函数.设函数  $f(x)$  和  $g(x)$  在  $D$  上有定义，

$$
y = \max  _ {x \in D} \{f (x), g (x) \},
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/905067e42691d8db5d045f8baf7cca8d9920ecb379ccc115bf23b772e87f0696.jpg)



图1.6 取整函数


$$
y = \min  _ {x \in D} \{f (x), g (x) \}
$$

分别称为取最大值函数和取最小值函数

# 1.2.3 函数的一些特性

这里介绍函数的四个特性：有界性、单调性、奇偶性和周期性

# 1. 有界性

函数  $y = f(x)$  在数集  $D$  上有定义, 如果函数的值域  $\{y \mid y = f(x), x \in D\}$  是一个有界集, 则称函数  $f(x)$  是数集  $D$  上的有界函数, 或称  $f(x)$  在  $D$  上有界. 否则称  $f(x)$  在  $D$  上无界.

函数  $f(x)$  在  $D$  上无界就是对任何的正数  $M$ , 存在  $x_{M} \in D$ , 使得

$$
\left| f \left(x _ {M}\right) \right| > M,
$$

也就是任何有限区间都不能将函数  $f(x)$  的值域包含在内.

函数  $f(x)$  在一个区间上有界的几何解释是：函数  $y = f(x)$  在该区间上的图形位于两条直线  $y = -M$  与  $y = M$  之间 (图1.7).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/935058f5a7fdcccfce9d48f5ea9ddbf6229168bc35ef1c6899c6c99bde64d2b6.jpg)



图1.7


特别注意，函数的有界性与该函数自变量的取值范围有关，如  $y = x^3$  在  $[-1, 3]$  上有界，因为当  $x \in [-1, 3]$  时， $|x^3| \leqslant 27$ 。而在  $(-\infty, +\infty)$  上显然无界，因为对任何正数  $M (>1)$ ，只要取  $x_M = M \in (-\infty, +\infty)$ ，就有  $|x_M^3| = M^3 > M$ 。在我们熟悉的函数中， $y = \sin x$ ， $y = \cos x$  在其定义域  $(- \infty, +\infty)$  上有界，而幂函数

$y = x^{n}(n > 0)$  在任何有限区间  $I\subset (0, + \infty)$  上有界，在其定义域上无界

# 2. 单调性

单调性是单调增加和单调减少的总称.所谓单调增加(或减少)是指当自变量增加时，函数值也增加(或减少).用数学语言表述如下：

设函数  $f(x)$  在数集  $D$  上有定义, 如果对于任意两点  $x_{1}, x_{2} \in D$ , 当  $x_{1} < x_{2}$  时, 有  $f(x_{1}) \leqslant f(x_{2})$  (或  $f(x_{1}) \geqslant f(x_{2})$ ), 则称函数  $f(x)$  在  $D$  上单调增 (或单调减).

如果对于任意两点  $x_{1}, x_{2} \in D$ , 当  $x_{1} < x_{2}$  时, 有  $f(x_{1}) < f(x_{2})$  (或  $f(x_{1}) > f(x_{2})$ ), 则称函数  $f(x)$  在  $D$  上严格单调增 (或严格单调减).

同样, 函数的单调性也与所讨论的取值范围有关. 如二次函数  $y = x^{2}$ , 在  $[0, +\infty)$  上是严格单调增, 在  $(- \infty, 0]$  上是严格单调减, 而在整个定义域  $(- \infty, +\infty)$  上则没有单调性.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/c824b30e6a6b0c009ad79aaac58608ba6adda7d03fd226758056036e137a428f.jpg)



图1.8


单调性是一个很广泛的性质，一些分段函数，如符号函数，取整函数都具有单调性，我们熟知的指数函数与对数函数在它们的定义域中都具有单调性。有时一个函数在整个定义域上没有单调性，但在其定义域中的部分区间上却有单调性，这些部分区间称为该函数的单调区间。例如， $[0, +\infty)$  就是  $y = x^2$  的单调增区间； $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$  是  $y = \sin x, y = \tan x$  的单调增区间； $(0, \pi)$  是  $y = \cos x$  的单调减区间； $(- \infty, 0)$  和  $(0, +\infty)$  都是倒数函数  $y = \frac{1}{x}$  的单调减区间，但在整个定义域上， $y = \frac{1}{x}$  没有单调性（图1.8）。

# 3. 奇偶性

当函数  $y = f(x)$  的图形关于原点对称时，称为奇函数；关于  $y$  轴对称时，称为偶函数。用数学语言表述如下：

设函数  $f(x)$  在对称于原点的数集  $D$  上有定义, 如果对任何  $x \in D$ , 有

$$
f (- x) = - f (x)
$$

$$
(\text {或} f (- x) = f (x)),
$$

则称函数  $f(x)$  在数集  $D$  上是奇函数(或偶函数).

如  $y = \frac{1}{x}$  在  $(- \infty, 0) \cup (0, +\infty)$  上是奇函数， $y = x^2$  在  $(- \infty, +\infty)$  上是偶函数。符号函数  $y = \operatorname{sgn} x$  在  $(- \infty, +\infty)$  上是奇函数，而狄利克雷函数  $y = D(x)$  在  $(- \infty, +\infty)$  上则是偶函数。

当不指出函数取值范围时, 是指在函数的定义域上讨论其奇偶性.

例1.2.3 判断函数  $f(x) = \ln (x + \sqrt{1 + x^2})$  的奇偶性

解 因为  $x + \sqrt{1 + x^2} > x + |x| \geqslant 0$ , 所以  $\ln (x + \sqrt{1 + x^2})$  的定义域是  $(- \infty, + \infty)$ . 对任何  $x \in (-\infty, + \infty)$ , 有

$$
\begin{array}{l} f (- x) = \ln (- x + \sqrt {1 + (- x) ^ {2}}) = \ln \left(\frac {1}{x + \sqrt {1 + x ^ {2}}}\right) \\ = - \ln (x + \sqrt {1 + x ^ {2}}) = - f (x). \\ \end{array}
$$

因此, 函数  $f(x) = \ln (x + \sqrt{1 + x^2})$  是奇函数.

例1.2.4 设函数  $f(x)$  在对称区间  $(-l, l) (l > 0)$  上有定义，则

$$
\varphi (x) = f (x) - f (- x)
$$

在  $(-l, l)$  上是奇函数，而

$$
\psi (x) = f (x) + f (- x)
$$

在  $(-l, l)$  上是偶函数

证 因为  $\varphi(-x) = f(-x) - f(x) = -(f(x) - f(-x)) = -\varphi(x)$ , 所以  $\varphi(x) = f(x) - f(-x)$  是奇函数.

第二式留作练习.

# 4. 周期性

设函数  $f(x)$  的定义域是  $D$ ，如果存在常数  $k > 0$ ，使对任何  $x \in D$ ，有  $x \pm k \in D$  且

$$
f (x + k) = f (x),
$$

则称函数  $f(x)$  为周期函数,  $k$  称为该函数的一个周期. 显然, 如果  $k$  是  $f(x)$  的一个周期, 则  $2k, 3k, \cdots$  也是  $f(x)$  的周期. 如果在周期函数  $f(x)$  的所有周期中存在一个最小的周期, 则称这个周期为  $f(x)$  的基本周期.

三角函数是常见的周期函数,  $y = \sin x$ ,  $y = \cos x$  的基本周期都是  $2\pi$ , 而  $y = \tan x$  的基本周期是  $\pi$ . 通常所说的函数的周期都是指基本周期.

周期函数图形的特点是呈周期变化, 周而复始, 当自变量增加一个周期  $k$  后, 函数值将重复出现.

常量函数  $y = C$  是没有基本周期的周期函数

# 1.2.4 反函数与复合函数

# 1. 反函数

自变量与因变量之间的关系是相对的, 如圆的面积公式  $S = \pi r^2$ . 若将半径  $r$  当作自变量, 则面积是半径的函数; 若将面积  $S$  作为自变量, 则半径  $r$  是  $S$  的函数, 即  $r = \sqrt{\frac{S}{\pi}}$ .

定义1.2.2 设函数  $y = f(x)$  在数集  $D$  上有定义, 值域  $W = f(D)$ . 如果对任何  $y \in W$ , 在  $D$  中有唯一的数  $x$ , 使  $f(x) = y$ , 则这个对应法则定义了在数集  $W$  上的一个函数, 这个函数称为  $y = f(x)$  在  $D$  上的反函数, 记作

$$
x = f ^ {- 1} (y), \quad y \in W.
$$

为了与反函数相对应, 将原来的函数称为直接函数. 习惯上我们用  $x$  表示自变量,  $y$  表示因变量, 因此, 将反函数中两个变量位置互换一下, 得到  $y = f^{-1}(x)$ . 除非有特别的说明, 以后说函数  $y = f(x)$  的反函数就是指  $y = f^{-1}(x)$ . 反函数的定义域  $W = f(D)$ , 值域是  $D$ .

反函数的图形与直接函数的图形关于直线  $y = x$  对称 (图1.9).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/067e6f154ef7bf6cd36cee004960becd97b462442b5a5a41037abbddfd64a8f7.jpg)



图1.9


理由：设点  $P(a, f(a))$  在曲线  $y = f(x)$  上，则  $Q(f(a), a)$  在曲线  $y = f^{-1}(x)$  上，反之亦然. 所以，曲线  $y = f(x)$  与  $y = f^{-1}(x)$  关于直线  $y = x$  对称.

并不是每个函数都有反函数。我们讨论的是单值函数，因此只有当函数  $y = f(x)$  是一一对应时，才有反函数。例如，二次函数  $y = x^2$  在其定义域  $(- \infty, +\infty)$  中没有反函数，因为对于任何  $y \in [0, +\infty)$ ，有两个值  $x_1 = \sqrt{y}$ ， $x_2 = -\sqrt{y}$  与之对应。但是

在  $[0, +\infty)$  上, 是一一对应的, 有反函数  $y = \sqrt{x}$ . 由于严格单调函数是一一对应的, 所以我们可以得到下面的定理.

反函数存在定理 严格单调函数的反函数存在

例1.2.5 求下列函数的反函数：

(1)  $y = \sqrt[4]{x - 1}$

(2)  $y = \mathrm{e}^x + 1$

解 (1) 这是一个单调函数, 定义域是  $[1, +\infty)$ , 值域是  $(- \infty, 0]$ . 从  $y = -\sqrt{x - 1}$  可解出  $x$ , 得

$$
x = y ^ {2} + 1, \quad y \in (- \infty , 0 ],
$$

交换变量位置, 得到反函数

$$
y = x ^ {2} + 1, \quad x \in (- \infty , 0 ].
$$

(2) 从  $y = \mathrm{e}^x + 1$  中解出  $x$  得

$$
x = \ln (y - 1),
$$

交换变量位置, 得反函数

$$
y = \ln (x - 1), \quad x \in (1, + \infty).
$$

# 2. 复合函数

在很多情况下, 变量之间的联系不是那么直接, 一个变量与另一个变量的联系要通过第三个变量 (中间变量). 如在物体的自由落体中, 动能  $E$  与时间  $t$  之间的关系

就是要通过速度  $v$  获得：设物体的质量是  $m$ ，动能与速度的函数关系是  $E = \frac{1}{2} mv^2$ ，速度与时间的函数关系是  $v = gt$ ，所以动能  $E$  与时间  $t$  的函数关系是  $E = \frac{1}{2} mv^2 = \frac{1}{2} mg^2 t^2$ 。这个过程，我们称为函数的复合，复合函数的数学表述如下：

设有两个函数  $y = f(u)$ ， $u \in D$  及  $u = \varphi(x)$ ， $x \in D'$ ， $u = \varphi(x)$  的值域是  $W$ 。如果  $D \cap W \neq \emptyset$ ，则对任何  $x \in \Omega = \{x \mid x \in D', u = \varphi(x) \in D\}$ ，通过函数  $u = \varphi(x)$  有唯一的值  $u$  与之对应，再通过函数  $y = f(u)$  又有唯一的值  $y$  与之对应。因此对于每一个  $x \in \Omega$ ，都有唯一的值  $y$  与之对应，这样就得到了定义在  $\Omega$  上的一个函数，记作

$$
y = f (\varphi (x)), \quad x \in \Omega .
$$

这个函数称为由  $y = f(u)$  与  $u = \varphi(x)$  经复合而成的复合函数, 其中  $u$  称为中间变量,  $y = f(u)$  称为外函数,  $u = \varphi(x)$  称为内函数.

注意,  $D \cap W \neq \emptyset$  (内函数的值域与外函数的定义域的交不是空集) 很重要, 这能保证  $\Omega = \{x \mid x \in D', u = \varphi(x), u \in D\} \neq \emptyset$ , 使得复合运算能够进行. 例如,  $y = \ln u$ ,  $u = -\sqrt{x - 1}$  就不能复合. 因为  $u = -\sqrt{x - 1}$  的值域是  $(- \infty, 0]$ , 而  $y = \ln u$  的定义域则是  $(0, +\infty)$ , 两者的交集是空集.

复合运算可以进行多次, 这时可以引入多个中间变量, 如  $y = \mathrm{e}^{\sin \frac{1}{x}}$  由  $y = \mathrm{e}^{u}$ ,  $u = \sin v$ ,  $v = \frac{1}{x}$  复合而成.

# 1.2.5 初等函数

# 1. 基本初等函数

基本初等函数是指常值函数、幂函数、指数函数、对数函数、三角函数、反三角函数这六类函数. 这些函数的基本图形和简单性质如表 1.2 所示, 不再多叙.

# 2. 初等函数

将由基本初等函数经过有限次加、减、乘、除四则运算和有限次复合运算所得到的能用一个解析式表示的函数, 称为初等函数. 如  $y = \sqrt{1 + \sin x^2}$ ,  $y = \ln (\sin e^{x^3 + 1})$  都是初等函数.

多项式  $P(x) = a_{0}x^{n} + a_{1}x^{n - 1} + \dots +a_{n}$ $(a_0,a_1,\dots ,a_n$  是常数)是初等函数,有理分式

$$
y = \frac {P (x)}{Q (x)} = \frac {a _ {0} x ^ {n} + a _ {1} x ^ {n - 1} + \cdots + a _ {n}}{b _ {0} x ^ {m} + b _ {1} x ^ {m - 1} + \cdots + b _ {m}}
$$

$\left(a_{0}, a_{1}, \cdots, a_{n}; b_{0}, b_{1}, \cdots, b_{m}\right)$  是常数， $b_{0} \neq 0; n, m$  是非负整数也是初等函数.

还有一类常见的初等函数，称为双曲函数


表 1.2 基本初等函数的图形和简单性质


<table><tr><td>名称</td><td colspan="2">表达式</td><td>图形</td><td colspan="2">简单性质</td></tr><tr><td>常值函数</td><td colspan="2">y=C(C为固定的常数)</td><td>y=C</td><td colspan="2">1.定义域为(-∞,+∞)2.偶函数</td></tr><tr><td rowspan="3">幂函数</td><td rowspan="3">y=xα(α≠0)</td><td>α=p/qp,q都是奇数</td><td>y=x1y=x3x y=x-1</td><td>1.当a&gt;0时,定义域为(-∞,+∞);当a&lt;0时,定义域为x≠02.奇函数</td><td rowspan="3">1.当a&gt;0时,函数在(0,+∞)上严格递增;当a&lt;0时,函数在(0,+∞)上严格递减2.y=xα(x&gt;0)1jy=xβ(x&gt;0)互为反函数</td></tr><tr><td>α=p/qp是偶数q是奇数</td><td>y=x2y=x2y=x2y=x-2</td><td>1.当a&gt;0时,定义域为(-∞,+∞);当a&lt;0时,定义域为x≠02.偶函数</td></tr><tr><td>α为其他实数</td><td>yα-1100x</td><td>1.当a&gt;0时,定义域为[-∞,+∞);当a&lt;0时,定义域为(0,+∞)</td></tr><tr><td>指数函数</td><td colspan="2">y=a/(a&gt;0,a≠1)</td><td>a&lt;1y a&gt;1(0,1)O x</td><td colspan="2">1.定义域为(-∞,+∞)2.当a&gt;1时,函数严格递增;当a&lt;1时,函数严格递减3.y=a与jy=(1/a)的图形关于y轴对称</td></tr><tr><td>指数函数</td><td colspan="2">y=logax(a&gt;0,a≠0)</td><td>a&gt;1(1,0)x</td><td colspan="2">1.定义域为(0,+∞)2.当a&gt;1时,函数严格递增;当a&lt;1时,函数严格递减3.y=logax与y=logax的图形关于x轴对称4.y=logax(x&gt;0)y=α(-∞&lt;x&lt;+∞)互为反函数</td></tr><tr><td rowspan="4">三角函数</td><td colspan="2">y=sin x</td><td>πx</td><td colspan="2">1.定义域为(-∞,+∞)2.奇函数3.有界函数4.周期为2π5.函数在[2kπ-π/2,2kπ+π/2](k=0,±1,±2,···)上严格递增;在[2kπ+π/2,2kπ+3π/2](k=0,±1,±2,···)上严格递减</td></tr><tr><td colspan="2">y=cos x</td><td>πx</td><td colspan="2">1.定义域为(-∞,+∞)2.偶函数3.有界函数4.周期为2π5.函数在[(2k-1)π,2kπ](k=0,±1,±2,···)上严格递增;在[2kπ,(2kπ+1)π](k=0,±1,±2,···)上严格递减</td></tr><tr><td colspan="2">y=tan x</td><td>πx</td><td colspan="2">1.定义域为x≠kπ+π/2(k=0,±1,±2,···)2.奇函数3.周期为π4.函数在(kπ-π/2,kπ+π/2)(k=0,±1,±2,···)内严格递增</td></tr><tr><td colspan="2">y=cot x</td><td>πx</td><td colspan="2">1.定义域为x≠kπ(k=0,±1,±2,···)2.奇函数3.周期为π4.函数在(kπ,(k+1)π)(k=0,±1,±2,···)内严格递减</td></tr></table>


续表


<table><tr><td>名称</td><td>表达式</td><td>图形</td><td>简单性质</td></tr><tr><td rowspan="4">反三角函数</td><td>y=arcsin x</td><td>y=2x-1/2O1/2x</td><td>1.定义域为[-1,1]
2.奇函数
3.有界函数
4.在[-1,1]上严格递减
5.与y=sin x(-π/2≤x≤π/2)互为反函数</td></tr><tr><td>y=arccos x</td><td>y=π/2x-1O1x</td><td>1.定义域为[-1,1]
2.有界函数
3.在[-1,1]上严格递减
4.与y=cos x(0≤x≤π)互为反函数</td></tr><tr><td>y=arctan x</td><td>y=π/2x-1/2</td><td>1.定义域为[-∞,+∞]
2.奇函数
3.有界函数
4.在[-∞,+∞]上严格递增
5.与y=tan x(-π/2&lt;x&lt;π/2)互为反函数</td></tr><tr><td>y=arccot x</td><td>y=π/2x-1/2</td><td>1.定义域为[-∞,+∞]
2.有界函数
3.在(-∞,+∞)上严格递减
4.与y=cot x(0≤x≤π)互为反函数</td></tr></table>

双曲正弦函数  $y = \mathrm{sh}x = \frac{\mathrm{e}^x - \mathrm{e}^{-x}}{2};$

双曲余弦函数  $y = \mathrm{ch}x = \frac{\mathrm{e}^x + \mathrm{e}^{-x}}{2}$  (图1.10);

双曲正切函数  $y = \mathrm{th}x = \frac{\mathrm{sh}x}{\mathrm{ch}x} = \frac{\mathrm{e}^x - \mathrm{e}^{-x}}{\mathrm{e}^x + \mathrm{e}^{-x}}$  (图1.11).

双曲函数有一些与三角公式类似的恒等式：

$$
\operatorname {c h} ^ {2} x - \operatorname {s h} ^ {2} x = 1,
$$

$$
\mathrm {s h} 2 x = 2 \mathrm {s h} x \mathrm {c h} x,
$$

$$
\operatorname {c h} 2 x = \operatorname {c h} ^ {2} x + \operatorname {s h} ^ {2} x.
$$

双曲函数也有反函数：

反双曲正弦函数  $y = \operatorname{arsh}x = \ln (x + \sqrt{x^2 + 1}),$ $x\in (-\infty , + \infty)$  （图1.12）；

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/c07a9435e0aefdb3aa3a10014b8322d21990c73f492cf82f3107212736cefc50.jpg)



图1.10


反双曲余弦函数  $y = \operatorname{arch}x = \ln (x + \sqrt{x^2 - 1}), \quad x \in [1, +\infty)$  (图1.13); 反双曲正切  $y = \operatorname{arith}x = \frac{1}{2}\ln \frac{1 + x}{1 - x}, \quad x \in (-1, 1)$  (图1.14).

反双曲余弦函数应该有两支, 上面列出的是严格单调增加取正值的一支.

函数的四则运算与复合运算是产生新函数的途径, 大量的新函数来自函数的运算, 如上面的双曲函数就是指数函数经过运算得到的.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/160e4f12927f9829f2a118a48f1570a0ad0d0fbfde7eb2c17b48e366c35ecd0f.jpg)



图1.11


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/0eca224547067c67f7ee8eec8922c9a9bb29db5b49ea3bb868d420682b5396e6.jpg)



图1.12


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/8cc82f9f6769b15d81ff746d67ce0bdfa505e28eb1e5c17acfe4e45cfd74d381.jpg)



图1.13


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/73c9f53384d83977408263a6484ab1d05decef605dd00e6ecafc54a6e5f948e2.jpg)



图1.14


例1.2.6 分解下列复合函数为简单函数（简单函数是指基本初等函数及基本初等函数的加、减、乘、除形式）：

(1)  $y = \sqrt{1 + \sin x^2}$

(2)  $y = \ln (\sin \mathrm{e}^{x^3 +1})$

解 (1) 如果将根号中的函数看成  $u, x^2$  看成  $v$ , 于是  $y = \sqrt{1 + \sin x^2}$  就由  $y = \sqrt{u}, u = 1 + \sin v, v = x^2$  复合而成.

(2)  $y = \ln (\sin \mathrm{e}^{x^3 + 1})$  由  $y = \ln u, u = \sin v, v = \mathrm{e}^w, w = x^3 + 1$  复合而成.

例1.2.7 已知  $f\left(x + \frac{1}{x}\right) = x^2 + \frac{1}{x^2}$ ，求  $f(x)$ .

解 将  $x + \frac{1}{x}$  看成变量  $u$ , 将右端  $x^2 + \frac{1}{x^2}$  化为  $u$  的函数. 因为

$$
x ^ {2} + \frac {1}{x ^ {2}} + 2 - 2 = \left(x + \frac {1}{x}\right) ^ {2} - 2 = u ^ {2} - 2,
$$

所以

$$
f (x) = x ^ {2} - 2.
$$

最后讲述一些基本运算对函数图形的影响

平移. 设有函数  $y = f(x)$ ，则函数  $y = f(x + a)$  (  $a$  是常数) 的图形是将  $y = f(x)$  的图形沿  $x$  轴平移  $a$  个单位得到的，  $a > 0$  是向左移，  $a < 0$  是向右移.  $y = f(x) + a$

的图形是将  $y = f(x)$  的图形沿  $y$  轴平移  $a$  个单位得到的,  $a > 0$  是向上移,  $a < 0$  是向下移.

缩放.  $y = f(ax) (a > 0)$  的图形是原来函数  $y = f(x)$  的图形以  $y$  轴为中心线沿  $x$  轴压缩  $(a > 1)$  或伸长  $(a < 1)$  倍.  $y = af(x) (a > 0)$  的图形是原来函数  $y = f(x)$  的图形以  $x$  轴为中心线沿  $y$  轴压缩  $(a < 1)$  或伸长  $(a > 1)a$  倍.

对称.  $y = f(-x)$  的图形与  $y = f(x)$  的图形关于  $y$  轴对称,  $y = -f(x)$  的图形与  $y = f(x)$  的图形关于  $x$  轴对称.

# 习题 1.2

1. 求下列函数的定义域：

(1)  $y = \frac{1}{1 - x^2} + \sqrt{x + 2}$ ;

(2)  $y = \sqrt{3 - x} +\arctan {\frac{1}{x}};$

(3)  $y = \frac{1}{\ln(1 - x)}$

(4)  $y = \sqrt{\sin x} +\sqrt{16 - x^2}$

2. 设函数  $f(x)$  的定义域是  $[0, 2]$ , 求下列函数的定义域:

(1)  $f(x^{2})$

(2)  $f(\sqrt{x})$

(3)  $f(x + a) + f(x - a)$

3. 已知  $f(x) = x^{2} - 3x + 7$ ，求  $f(2 + h)$ ， $\frac{f(2 + h) - f(2)}{h}$ .

4. 已知  $f\left( {1 + \frac{1}{x}}\right)  = \frac{{2x} + 1 - {x}^{2}}{{x}^{2}}$  ,求  $f\left( x\right)$  .

5. 判断下列函数的有界性：

(1)  $y = 1 - \sin x + 7\cos 3x;$

(2)  $y = x\sin x$

(3)  $y = \frac{\arctan x}{1 + x^2}$ ;

(4)  $y = \left\{ \begin{array}{ll} \mathrm{e}^x, & x \leqslant 0, \\ \mathrm{e}^{-x}, & x > 0. \end{array} \right.$

6. 指出下列函数的单调性：

(1)  $y = x^4$  ，  $x\in (-\infty , + \infty)$

(2)  $y = \mathrm{sh}x$  ，  $x\in (-\infty , + \infty)$

(3)  $y = x + \sin x, x \in (-\infty, +\infty)$ .

7. 指出下列函数的奇偶性：

(1)  $y = \frac{x\sin x}{2 + \cos x};$

(2)  $y = \arctan (\sin x)$

(3)  $y = x^{2}\mathrm{e}^{-x^{2}}$

(4)  $y = x(x - 1)(x + 1)$ .

8. 求下列函数的周期：

(1)  $y = \cos \frac{\pi}{4} x;$

(2)  $y = \sin 2x + 4\cos 3x$

(3)  $y = \sin^2 x$

(4)  $y = x\cos x$

9. 设有两个函数  $f(x), g(x)$ ，请根据  $f(x), g(x)$  的奇偶性，讨论  $f(x) \pm g(x)$  和  $f(x)g(x)$  的奇偶性.

10. 设  $f(x)$  在区间  $(-l, l)$  上有定义，则  $f(x)$  可以表示成一个奇函数与一个偶函数的和。

11. 求下列函数的反函数：

(1)  $y = -\sqrt{1 - x^2}, \quad x \in [-1, 0]$ ;

(2)  $y = \frac{1 - x}{1 + x},\quad x\neq -1;$

(3)  $y = 1 + \ln (x + 3),\quad x > - 3;$

(4)  $y = \frac{\mathrm{e}^x - \mathrm{e}^{-x}}{\mathrm{e}^x + \mathrm{e}^{-x}}.$

12. 设  $f(x) = \mathrm{e}^{x}, g(x) = \left\{ \begin{array}{ll} -1, & |x| > 1, \\ 0, & |x| = 1, \\ 1, & |x| < 1, \end{array} \right.$  求  $f(g(x)), g(f(x))$ .

13. 指出下列复合函数是由哪些简单函数复合而成的：

(1)  $y = \sqrt[3]{\arcsin \mathrm{e}^x}$ ;

(2)  $y = \mathrm{e}^{\cos (x^{2} + 1)}$

(3)  $y = \arcsin \sqrt{\ln(x^2 - 1)}$

14. 证明: (1)  $\mathrm{sh}2x = 2\mathrm{sh}x\mathrm{ch}x$ ,  $\mathrm{ch}2x = \mathrm{ch}^2 x + \mathrm{sh}^2 x$ ;

(2)  $\mathrm{sh}(x\pm y) = \mathrm{sh}x\mathrm{ch}y\pm \mathrm{ch}x\mathrm{sh}y,$

$$
\operatorname {c h} (x \pm y) = \operatorname {c h} x \operatorname {c h} y \pm \operatorname {s h} x \operatorname {s h} y;
$$

(3) 对照三角函数的和差化积公式, 推出双曲函数的和差化积公式, 并证明之.

15. 一个圆柱形有盖饮料罐, 其容积是一个定值  $V$ , 底面半径是  $r$ , 高是  $H$ , 求此罐的表面积  $A$  与底面半径  $r$  的函数关系.

# 第2章 极限与连续

微积分是以连续变量函数作为其研究对象，因此极限是微积分学的理论基础。本章将介绍极限的概念和性质，并用极限的概念建立函数的连续性理论，熟练掌握这些内容是学好微积分的基础。

# 2.1 数列的极限

# 2.1.1 数列

一些实数 (无穷多个) 根据某个规则按照自然数顺序能排成一列

$$
x _ {1}, x _ {2}, \dots , x _ {n}, \dots , \tag {2.1.1}
$$

就称这一列数为数列. 数列 (2.1.1) 可以简记为  $\{x_{n}\}$ . 数列的精确定义如下.

定义2.1.1 设函数  $f: \mathbb{N}^{+} \to \mathbb{R}$  的定义域是全体正整数集  $\mathbb{N}^{+}$ , 函数  $f$  的值域  $\{x_{n} = f(n) \mid n \in \mathbb{N}^{+}\}$  按自然数顺序排成的一列数

$$
x _ {1}, x _ {2}, \dots , x _ {n}, \dots
$$

称为数列, 其中第  $n$  项  $x_{n}$  称为该数列的一般项

下面举几个简单的例子：

(1) 数列  $1, \frac{1}{2}, \frac{1}{3}, \dots, \frac{1}{n}, \dots$  记为  $\left\{\frac{1}{n}\right\}$ ，一般项为  $x_{n} = \frac{1}{n}$

(2)  $1, -1, 1, \dots, (-1)^{n-1}, \dots$  记为  $\left\{(-1)^{n-1}\right\}$ ，一般项为  $x_{n} = (-1)^{n-1}$

(3)  $\frac{1}{2}, \frac{1}{2^2}, \frac{1}{2^3}, \dots, \frac{1}{2^n}, \dots$  记为  $\left\{\frac{1}{2^n}\right\}$ , 一般项为  $x_n = \frac{1}{2^n}$ ;

(4)  $1, \frac{1}{2!}, \frac{1}{3!}, \dots, \frac{1}{n!}, \dots$  记为  $\left\{\frac{1}{n!}\right\}$ , 一般项为  $x_{n} = \frac{1}{n!}$ ;

(5)  $2, \frac{1}{2}, \frac{4}{3}, \frac{3}{4}, \cdots$  记为  $\left\{1 + \frac{(-1)^{n-1}}{n}\right\}$ , 一般项为  $x_{n} = 1 + \frac{(-1)^{n-1}}{n}$ .

根据实数与数轴的对应关系，数列  $\{x_{n}\}$  在数轴上对应着一个点列.注意，数是可以重复的，点重复是没有意义的，因此无穷数列可能只对应有限多个点，如数列 $\left\{(-1)^{n - 1}\right\}$  只能对应两个点  $\{-1,1\}$

通常用数轴上的点列作为数列的几何解释, 而不是用函数  $f$  的图形作为数列的几何解释, 如数列  $\left\{\frac{1}{n}\right\}$ , 在数轴上的表示如图 2.1 所示.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/2c4e6043012bf1ecc31952beb688b385e4413e20e3230304399eb56a4a4c73da.jpg)



图2.1


在引入数列概念后, 随之产生两个问题: 一是随着  $n$  的增大, 数列的变化趋势是什么? 即是否会越来越接近某个常数? 二是数列的求和是否还能进行. 第二个问题需要在级数部分解决. 下面讨论第一个问题.

数列是一种函数, 所以首先来讨论数列的有界性和单调性.

数列的有界性 给定数列  $\{x_{n}\}$  ，若存在常数  $M > 0$  ，使得对一切  $n\in \mathbb{N}^+$  ，有

$$
\left| x _ {n} \right| \leqslant M,
$$

则称数列  $\{x_{n}\}$  是有界数列.  $M$  为数列  $\{x_{n}\}$  的一个界.

数列  $\{x_{n}\}$  有界等价于存在常数  $k, K (k < K)$ , 使得对一切  $n \in \mathbb{N}^{+}$ , 有  $k \leqslant x_{n} \leqslant K$ , 这里  $k, K$  分别称为数列的下界和上界, 即数列  $\{x_{n}\}$  有界等价于  $\{x_{n}\}$  既有上界, 又有下界.

如果数列  $\{x_{n}\}$  不是有界的, 则称数列  $\{x_{n}\}$  是无界的.  $\{x_{n}\}$  无界的数学表述如下:

对任何正数  $M(M$  无论有多大), 总存在  $n^{\prime}\in \mathbb{N}^{+}$  ，使得  $\left|x_{n^{\prime}}\right|\geqslant M$

数列  $\{x_{n}\}$  有界的几何解释是数列  $\{x_{n}\}$  中的所有点包含在闭区间  $[-M, M]$  中. 举例如下：

(1) 数列  $\left\{\frac{1}{n}\right\}$  是有界的, 因为对于  $M = 1, \left|\frac{1}{n}\right| \leqslant M, n = 1, 2, \dots;$

(2) 数列  $\left\{(-1)^{n-1}\right\}$  有界, 因为  $\left|(-1)^{n-1}\right| \leqslant 1, n=1,2, \cdots$ ;

(3) 数列  $\{(-2)^n\}$  无界, 因为对于任何  $M > 0$ , 取  $n' = [M] + 1$ , 有  $\left| (-2)^{n'} \right| = 2^{[M] + 1} > M$ , 所以  $\{(-2)^n\}$  无界.

数列的单调性 给定数列  $\{x_{n}\}$ , 如果对于任何  $n \in \mathbb{N}^{+}$ , 都有  $x_{n} \leqslant x_{n + 1}$  (或  $x_{n} \geqslant x_{n + 1}$ ), 则称数列  $\{x_{n}\}$  是单调增加(或单调减少)数列.

如果对于任何  $n \in \mathbb{N}^+$ , 都有  $x_n < x_{n+1}$  (或  $x_n > x_{n+1}$ ), 则称数列  $\{x_n\}$  是严格单调增加 (或严格单调减少) 数列.

# 2.1.2 数列的极限

考察上面几个数列  $\left\{\frac{1}{n}\right\},\left\{(-1)^{n-1}\right\},\left\{2^n\right\}$ , 发现当  $n$  无限增大时 (  $n$  趋向无穷大, 记为  $n \to \infty$ ), 这几个数列的一般项有完全不同的表现:  $\left\{\frac{1}{n}\right\}$  会无限地接近一个常数 0 , 而  $\left\{(-1)^{n-1}\right\}$  始终在 -1 和 1 之间跳动,  $\left\{2^n\right\}$  则是无限增大. 对于一般项随着  $n$  增大而无限接近某个固定常数的数列, 称为收敛数列.

无限接近的真正含义是什么呢？数列  $\{x_{n}\}$  无限接近常数  $a$  ，是指当  $n$  充分大时， $|x_{n} - a|$  可以小于事先给定的任意小的正数，要多小就可以多小．如数列  $\left\{2 + \frac{(-1)^n}{n}\right\}$ ，当  $n$  无限增大时，一般项  $x_{n} = 2 + \frac{(-1)^{n}}{n}$  无限接近于2．这是因为  $|x_{n} - 2| = \left|2 + \frac{(-1)^{n}}{n} - 2\right| = \left|\frac{(-1)^{n}}{n}\right| = \frac{1}{n}$  可以小于任何事先给定的任意小的正数.如要  $|x_{n} - 2| = \frac{1}{n}$  小于事先给定的  $\frac{1}{10^3}$ ，只要  $n > 1000$ ，即从1001项开始就有  $|x_{n} - 2| \leqslant \frac{1}{10^3}$ ；而要使  $|x_{n} - 2| = \frac{1}{n}$  小于  $10^{-k}$ ，只要  $n > 10^k$  就可以了.

任意小的正数在数学中常用  $\varepsilon$  表示. 如何更精确地表示“无限接近”呢？

定义2.1.2 设有数列  $\{x_{n}\}$ ,  $a$  是一个常数, 如果对于任意给定的正数  $\varepsilon$ , 总存在  $N \in \mathbb{N}^{+}$ , 使得当  $n > N$  时, 有

$$
\left| x _ {n} - a \right| <   \varepsilon ,
$$

则称数列  $\{x_{n}\}$  当  $n\to \infty$  时以  $a$  为极限,或称数列  $\{x_{n}\}$  收敛于  $a$  ，记作

$$
\lim  _ {n \to \infty} x _ {n} = a \quad {\text {或}} \quad x _ {n} \to a \quad (n \to \infty).
$$

如果数列  $\{x_{n}\}$  不收敛于任何实数, 称  $\{x_{n}\}$  没有极限, 或  $\{x_{n}\}$  是发散数列.

数列  $\{x_{n}\}$  收敛于  $a$  的几何解释：对于任意给定的  $\varepsilon > 0$ ，总存在正整数  $N$ ，使得从第  $N + 1$  项开始的以后每一项都落在  $a$  的  $\varepsilon$  邻域  $(a - \varepsilon, a + \varepsilon) = U(a, \varepsilon)$  内。前  $N$  项可以不在  $U(a, \varepsilon)$  内，如图2.2所示。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/05fef85ad666d1ecd8105e054d5a92ce407ca4160a2d2a6b016d7e08e8991138.jpg)



图2.2


由于  $\varepsilon$  可以任意小, 所以数列  $\{x_{n}\}$  以  $a$  为极限就是在  $a$  的附近  $(U(a,\varepsilon)$  内) 聚集着  $\{x_{n}\}$  中无限多个点, 而在  $U(a,\varepsilon)$  外却只有  $\{x_{n}\}$  中有限多个点. 数列  $\left\{(-1)^{n - 1}\right\}$  在两个数-1和1之间跳动, 所以不可能聚集在任何一个常数的附近, 因此  $\left\{(-1)^{n - 1}\right\}$  没有极限.

例2.1.1 证明  $\lim_{n\to \infty}\frac{1}{n^2} = 0$

证 任意给定  $\varepsilon >0$  ，要使

$$
\left| \frac {1}{n ^ {2}} - 0 \right| = \frac {1}{n ^ {2}} <   \varepsilon ,
$$

只要  $n^2 > \frac{1}{\varepsilon}$ , 即  $n > \sqrt{\frac{1}{\varepsilon}}$ , 因此可以取  $N = \left[\sqrt{\frac{1}{\varepsilon}}\right] + 1$ . 当  $n > N$  时, 有

$$
\left| \frac {1}{n ^ {2}} - 0 \right| = \frac {1}{n ^ {2}} <   \varepsilon ,
$$

所以  $\lim_{n\to \infty}\frac{1}{n^2} = 0.$

例2.1.2 证明  $\lim_{n\to \infty}\frac{n}{(n + 1)^2} = 0.$

证 任意给定  $\varepsilon >0$  ，因为

$$
\left| \frac {n}{(n + 1) ^ {2}} - 0 \right| = \frac {n}{(n + 1) ^ {2}} <   \frac {1}{n},
$$

所以只要  $\frac{1}{n} < \varepsilon$ ，就有  $\left|\frac{n}{(n + 1)^2} - 0\right| < \varepsilon,$  因此可以取  $N = \left[\frac{1}{\varepsilon}\right] + 1.$  当  $n > N$  时,有

$$
\left| \frac {n}{(n + 1) ^ {2}} - 0 \right| <   \frac {1}{n} <   \varepsilon ,
$$

即  $\lim_{n\to \infty}\frac{n}{(n + 1)^2} = 0.$

例2.1.3 证明  $\lim_{n\to \infty}\frac{1}{2^n} = 0.$

证 任给  $\varepsilon > 0$ , 要使  $\left|\frac{1}{2^n} - 0\right| = \frac{1}{2^n} < \varepsilon$ , 只要  $n \ln \frac{1}{2} < \ln \varepsilon$ , 或  $n > -\frac{\ln \varepsilon}{\ln 2}$ . 所以可取  $N$  为任一大于  $-\frac{\ln \varepsilon}{\ln 2}$  的自然数. 当  $n > N$  时, 有

$$
\left| \frac {1}{2 ^ {n}} - 0 \right| <   \varepsilon ,
$$

因此  $\lim_{n\to \infty}\frac{1}{2^n} = 0.$

注 从例2.1.2和例2.1.3看出，在用  $\varepsilon - N$  定义证明极限时，只需要指出  $N$  存在即可，并不需要找出最小的  $N$  ，如在例2.1.2中要找出最小的  $N$  很困难。通常可以适当放大  $|x_{n} - a|$ ，使之既能小于任意正数  $\varepsilon$  （分母要有  $n$  的因子），还能够容易解出  $N$  。

例2.1.4 证明  $\lim_{n\to \infty}\frac{n + \cos n}{n} = 1.$

证 任给  $\varepsilon > 0$ ，因为

$$
\left| \frac {n + \cos n}{n} - 1 \right| = \left| \frac {\cos n}{n} \right| \leqslant \frac {1}{n},
$$

所以只要  $\frac{1}{n} < \varepsilon$ ，就有  $\left|\frac{n + \cos n}{n} - 1\right| < \varepsilon$ 。这样只要取  $N = \left[\frac{1}{\varepsilon}\right] + 1$ ，当  $n > N$  时，就有

$$
\left| \frac {n + \cos n}{n} - 1 \right| \leqslant \frac {1}{n} <   \varepsilon ,
$$

即  $\lim_{n\to \infty}\frac{n + \cos n}{n} = 1.$

对于发散数列  $\{x_{n}\}$ , 有两种情况. ① 尽管  $\lim_{n\to \infty}x_n$  不存在, 但还是有变化趋势,  $x_{n}$  会随着  $n$  的无限增大而无限增大; ②  $x_{n}$  没有变化趋势. 对于第一种情况, 以  $\infty$  为极限的数列定义如下.

定义2.1.3 设有数列  $\{x_{n}\}$ , 如果对任意给定的正数  $M$  (不论有多大), 总存在  $N \in \mathbb{N}^{+}$ , 使得当  $n > N$  时, 有

$$
\left| x _ {n} \right| \geqslant M,
$$

则称数列当  $n\to \infty$  时是无穷大, 或称数列  $\{x_{n}\}$  收敛于无穷大, 记为

$$
\lim  _ {n \to \infty} x _ {n} = \infty   {\text {或}}   x _ {n} \to \infty \quad (n \to \infty).
$$

注 数列  $\{x_{n}\}$  收敛于无穷大仍是发散数列

如在定义中将  $|x_{n}|\geqslant M$  换成

$$
x _ {n} \geqslant M (\text {或} x _ {n} \leqslant - M),
$$

则称  $\{x_{n}\}$  是  $n\to \infty$  时的正无穷大(或负无穷大), 或称  $\{x_{n}\}$  收敛于  $+\infty$  (或  $-\infty)$ . 记为

$$
\lim  _ {n \to \infty} x _ {n} = + \infty   (\text {或} \lim  _ {n \to \infty} x _ {n} = - \infty);
$$

或者

$$
x _ {n} \to + \infty \quad (n \to \infty) (\text {或} x _ {n} \to - \infty \quad (n \to \infty)).
$$

如数列  $\{2^n\}$  是  $n \to \infty$  时的正无穷大, 而  $\left\{(-1)^n n^2\right\}$  是  $n \to \infty$  时的无穷大.

无穷大与有限极限一样是一个变化的过程, 是  $x_{n}$  随着  $n$  的增大而无限增大的过程, 请读者一定要体会“变化过程”这个思想, 这在初等数学中是没有的.

# 2.1.3 收敛数列的性质与极限的四则运算

定理2.1.1(唯一性) 若数列  $\{x_{n}\}$  收敛, 则其极限是唯一的.

证 用反证法. 设数列  $\{x_{n}\}$  收敛于两个不同的极限  $a$  和  $b$ , 不妨设  $a > b$ . 取  $\varepsilon = \frac{a - b}{2} > 0$ , 根据  $\lim_{n \to \infty} x_{n} = a$ , 存在  $N_{1} \in \mathbb{N}^{+}$ , 当  $n > N_{1}$  时, 有

$$
\left| x _ {n} - a \right| <   \varepsilon = \frac {a - b}{2},
$$

即

$$
x _ {n} > \frac {a + b}{2}. \tag {2.1.2}
$$

又根据  $\lim_{n\to \infty}x_n = b,$  存在  $N_{2}\in \mathbb{N}^{+}$  ，当  $n > N_{2}$  时，有

$$
\left| x _ {n} - b \right| <   \varepsilon = \frac {a - b}{2},
$$

即

$$
x _ {n} <   \frac {a + b}{2}. \tag {2.1.3}
$$

令  $N = \max \{N_1, N_2\}$ , 当  $n > N$  时, (2.1.2)、(2.1.3)式同时成立, 显然矛盾. 所以收敛数列的极限唯一.

前面曾经指出, 当  $\{x_{n}\}$  收敛于  $a$  时, 在  $a$  的任一邻域  $U(a,\varepsilon)$  中聚集着  $\{x_{n}\}$  无限多个点, 而  $U(a,\varepsilon)$  外只有有限多个点, 极限的唯一性与这个解释是一致的.

定理2.1.2（有界性）收敛数列  $\{x_{n}\}$  是有界数列

证 设  $\lim_{n\to \infty}x_n = a,$  对  $\varepsilon = 1$  (为什么), 存在  $N\in \mathbb{N}^{+}$ , 当  $n > N$  时, 有  $|x_{n} - a| < 1$ , 即从第  $N + 1$  项起, 有  $|x_{n}|\leqslant |a| + 1$

令  $M = \max \{|x_1|, |x_2|, \dots, |x_N|, |a| + 1\}$ , 则对于一切  $n \in \mathbb{N}^+$  都有

$$
\left| x _ {n} \right| \leqslant M,
$$

因此, 数列  $\{x_{n}\}$  有界.

数列有界是收敛的必要条件, 不是充分条件, 一个数列无界, 它肯定发散, 但发散数列未必是无界的, 如  $\{(-1)^n\}$ .

推论 若数列  $\{x_{n}\}$  无界, 则  $\{x_{n}\}$  发散

定理2.1.3 设  $\lim_{n\to \infty}x_n = a,\lim_{n\to \infty}y_n = b,$  且  $a > b,$  则存在  $N\in \mathbb{N}^{+}$  ，当  $n > N$  时，有  $x_{n} > y_{n}$

证 当  $n$  充分大以后, 除有限多项外, 数列  $\{x_{n}\}$  的无穷多项聚集在  $a$  的附近, 而  $\{y_{n}\}$  的无穷多项聚集在  $b$  附近, 为使  $x_{n}$  与  $y_{n}$  能够分开, 取  $\varepsilon_0 = \frac{a - b}{2}$  (图2.3).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/f560863142acddca131276e371e00ae0b88deff781ab8911ec2c6053262c3f34.jpg)



图2.3


因为  $\lim_{n\to \infty}x_n = a,$  所以存在  $N_{1}\in \mathbb{N}^{+}$  ，当  $n > N_{1}$  时，有

$$
\left| x _ {n} - a \right| <   \varepsilon_ {0} = \frac {a - b}{2},
$$

即

$$
x _ {n} > \frac {a + b}{2};
$$

又因为  $\lim_{n\to \infty}y_n = b,$  所以存在  $N_{2}\in \mathbb{N}^{+}$  ，当  $n > N_{2}$  时，有

$$
\left| y _ {n} - b \right| <   \varepsilon_ {0} = \frac {a - b}{2},
$$

即

$$
y _ {n} <   \frac {a + b}{2};
$$

取  $N = \max \{N_1, N_2\}$ , 当  $n > N$  时, 自然有

$$
y _ {n} <   \frac {a + b}{2} <   x _ {n}.
$$

推论1(保号性) 设  $\lim_{n\to \infty}x_n = a,$  设  $a > 0$  ，则存在  $N\in \mathbb{N}^{+}$  ，当  $n > N$  时，有 $x_{n} > 0$

推论2 设  $\lim_{n\to \infty}x_n = a,\lim_{n\to \infty}y_n = b,$  且存在  $N\in \mathbb{N}^{+}$  ，当  $n > N$  时，有 $x_{n}\geqslant y_{n},$  则  $a\geqslant b.$

定理2.1.4(迫敛性）设数列  $\{x_{n}\}$  和  $\{y_{n}\}$  的极限都是  $a$  ，若数列  $\{z_n\}$  满足：存在  $N\in \mathbb{N}^{+}$  ，当  $n > N$  时，有  $x_{n}\leqslant z_{n}\leqslant y_{n}$  ，则

$$
\lim  _ {n \to \infty} z _ {n} = a.
$$

定理的证明留作习题. 定理的结论很容易理解, 由于  $x_{n}, y_{n}$  随着  $n$  的增加而无限接近于  $a$ , 被夹在中间的  $z_{n}$  也无限接近于  $a$ .

例2.1.5 求数列  $\{\sqrt[n]{n}\}$  的极限

解 设  $a_{n} = \sqrt[n]{n} = 1 + h_{n} > 1 (n > 1)$ , 有

$$
n = (1 + h _ {n}) ^ {n} > \frac {n (n - 1)}{2} h _ {n} ^ {2},
$$

从而有

$$
0 <   h _ {n} <   \sqrt {\frac {2}{n - 1}}, \quad \text {或} \quad 1 <   1 + h _ {n} <   1 + \sqrt {\frac {2}{n - 1}}.
$$

显然

$$
\lim  _ {n \rightarrow \infty} \left(1 + \sqrt {\frac {2}{n - 1}}\right) = 1,
$$

所以根据迫敛性(定理2.1.4)得

$$
\lim  _ {n \rightarrow \infty} \sqrt [ n ]{n} = 1.
$$

定理2.1.5 设  $\lim_{n\to \infty}x_n = a,\lim_{n\to \infty}y_n = b,$  则有：

(1)  $\lim_{n\to \infty}(x_n\pm y_n) = a\pm b = \lim_{n\to \infty}x_n\pm \lim_{n\to \infty}y_n;$

(2)  $\lim_{n\to \infty}(x_ny_n) = ab = \lim_{n\to \infty}x_n\cdot \lim_{n\to \infty}y_n;$

(3)  $\lim_{n\to \infty}\frac{x_n}{y_n} = \frac{a}{b} = \frac{\lim_{n\to\infty}x_n}{\lim_{n\to\infty}y_n}$ $(b\neq 0)$

证 (1) 因为  $|x_{n} + y_{n} - (a + b)| \leqslant |x_{n} - a| + |y_{n} - b|$ , 只要说明每一项都可以任意小即可. 故对于任意  $\varepsilon > 0$ , 由  $\lim_{n \to \infty} x_{n} = a$ , 存在  $N_{1} \in \mathbb{N}^{+}$ , 当  $n > N_{1}$  时, 有

$$
\left| x _ {n} - a \right| <   \frac {\varepsilon}{2};
$$

又根据  $\lim_{n\to \infty}y_n = b,$  存在  $N_{2}\in \mathbb{N}^{+}$  ，当  $n > N_{2}$  时，有

$$
\left| y _ {n} - b \right| <   \frac {\varepsilon}{2};
$$

令  $N = \max \{N_1, N_2\}$ , 当  $n > N$  时, 有

$$
\left| x _ {n} + y _ {n} - (a + b) \right| \leqslant \left| x _ {n} - a \right| + \left| y _ {n} - b \right| <   \frac {\varepsilon}{2} + \frac {\varepsilon}{2} = \varepsilon ,
$$

因此  $\lim_{n\to \infty}\left(x_n + y_n\right) = a + b = \lim_{n\to \infty}x_n + \lim_{n\to \infty}y_n.$

这也说明极限运算对加、减法有分配律

(2) 因为

$$
\left| x _ {n} y _ {n} - a b \right| = \left| x _ {n} y _ {n} - x _ {n} b + x _ {n} b - a b \right| \leqslant \left| x _ {n} \right| \left| y _ {n} - b \right| + \left| b \right| \left| x _ {n} - a \right|,
$$

所以只要想办法使上面不等式右边的两项都能任意小

因为  $\lim_{n\to \infty}x_n = a,$  根据定理2.1.2,存在  $M > 0$  ，使得  $|x_{n}|\leqslant M$

对任意  $\varepsilon > 0$ ，由  $\lim_{n\to \infty}x_n = a$ ，知存在  $N_1\in \mathbb{N}^+$ ，当  $n > N_1$  时，有

$$
\left| x _ {n} - a \right| <   \frac {\varepsilon}{2 (| b | + 1)}. \tag {2.1.4}
$$

(取  $|b| + 1$  是为了避免  $b = 0$  带来的麻烦.)

又由  $\lim_{n\to \infty}y_n = b,$  知存在  $N_{2}\in \mathbb{N}^{+}$  ，当  $n > N_{2}$  时，有

$$
\left| y _ {n} - b \right| <   \frac {\varepsilon}{2 M}. \tag {2.1.5}
$$

令  $N = \max \{N_1, N_2\}$ , 当  $n > N$  时, (2.1.4)、(2.1.5) 同时成立, 所以有

$$
\left| x _ {n} y _ {n} - a b \right| \leqslant \left| x _ {n} \right| \left| y _ {n} - b \right| + \left| b \right| \left| x _ {n} - a \right| <   M \cdot \frac {\varepsilon}{2 M} + \left| b \right| \cdot \frac {\varepsilon}{2 (| b | + 1)} <   \varepsilon ,
$$

因此  $\lim_{n\to \infty}\left(x_ny_n\right) = ab.$

(3) 首先证明  $\lim_{n\to \infty}\frac{1}{y_n} = \frac{1}{b}$ . 因为  $\lim_{n\to \infty}y_n = b, b \neq 0$ , 类似定理2.1.3的证明, 知存在正整数  $N$ , 当  $n > N$  时, 有  $|y_n| > \frac{|b|}{2} > 0$ , 或  $0 < \frac{1}{|y_n|} < \frac{2}{|b|}$ , 于是

$$
\left| \frac {1}{y _ {n}} - \frac {1}{b} \right| = \left| \frac {y _ {n} - b}{y _ {n} b} \right| <   2 \frac {| y _ {n} - b |}{b ^ {2}}.
$$

要使  $\left|\frac{1}{y_n} -\frac{1}{b}\right| < 2\frac{|y_n - b|}{b^2} < \varepsilon$  ，只要  $|y_{n} - b| < \frac{b^{2}\varepsilon}{2}$  根据  $\lim_{n\to \infty}y_n = b,b\neq 0$  得到，存在正整数  $N_{1}(>N)$  ，当  $n > N_{1}$  时,有

$$
\left| \frac {1}{y _ {n}} - \frac {1}{b} \right| <   \varepsilon ,
$$

即

$$
\lim  _ {n \to \infty} \frac {1}{y _ {n}} = \frac {1}{b}.
$$

于是

$$
\lim  _ {n \rightarrow \infty} \frac {x _ {n}}{y _ {n}} = \lim  _ {n \rightarrow \infty} x _ {n} \lim  _ {n \rightarrow \infty} \frac {1}{y _ {n}} = \frac {a}{b}.
$$

极限对乘法也有分配律. 如果将常数也看作一个数列, 则有如下推论

推论1 如果  $\lim_{n\to \infty}x_n = a,$  则  $\lim_{n\to \infty}c\cdot x_n = c\cdot \lim_{n\to \infty}x_n = c\cdot a.$

推论2 如果  $\lim_{n\to \infty}x_n = a, k\in \mathbb{N}^+$ , 则  $\lim_{n\to \infty}(x_n)^k = \left(\lim_{n\to \infty}x_n\right)^k = a^k.$

有了极限运算法则, 利用已经掌握的有极限的数列就可以容易求得更多的极限.

例2.1.6 计算  $\lim_{n\to \infty}\left(\frac{1}{n^2} +\frac{2}{n}\right)$

解  $\lim_{n\to \infty}\left(\frac{1}{n^2} +\frac{2}{n}\right) = \lim_{n\to \infty}\frac{1}{n^2} +\lim_{n\to \infty}\frac{2}{n} = 0 + 0 = 0.$

例2.1.7 计算  $\lim_{n\to \infty}\frac{3^n + 2^n}{3^n}$

解  $\lim_{n\to \infty}\frac{3^n + 2^n}{3^n} = \lim_{n\to \infty}\left(1 + \left(\frac{2}{3}\right)^n\right) = 1 + \lim_{n\to \infty}\left(\frac{2}{3}\right)^n = 1.$

例2.1.8 计算  $\lim_{n\to \infty}\frac{2n^2 + 9n - 6}{3n^2 + 4}.$

解 分子、分母都是无穷大, 因此不能直接应用定理 2.1.5. 故先用  $n^2$  同除分子、分母, 再应用定理 2.1.5, 得

$$
\lim  _ {n \rightarrow \infty} \frac {2 n ^ {2} + 9 n - 6}{3 n ^ {2} + 4} = \lim  _ {n \rightarrow \infty} \frac {2 + \frac {9}{n} - \frac {6}{n ^ {2}}}{3 + \frac {4}{n ^ {2}}} = \frac {\lim  _ {n \rightarrow \infty} \left(2 + \frac {9}{n} - \frac {6}{n ^ {2}}\right)}{\lim  _ {n \rightarrow \infty} \left(3 + \frac {4}{n ^ {2}}\right)} = \frac {2}{3}.
$$

对于有理函数的极限可以用函数中出现  $n$  的最高幂次项除分子、分母后再进行计算.

例2.1.9 计算  $\lim_{n\to \infty}\frac{2^n + 3^n}{2^{n + 1} + 3^{n + 1}}.$

解  $\lim_{n\to \infty}\frac{2^n + 3^n}{2^{n + 1} + 3^{n + 1}} = \lim_{n\to \infty}\frac{\left(\frac{2}{3}\right)^n + 1}{\left(\frac{2}{3}\right)^n\cdot 2 + 3} = \frac{\lim_{n\to\infty}\left[\left(\frac{2}{3}\right)^n + 1\right]}{\lim_{n\to\infty}\left[\left(\frac{2}{3}\right)^n\cdot 2 + 3\right]} = \frac{1}{3}.$

例2.1.10 计算  $\lim_{n\to \infty}\left(\sqrt{n^2 + n} -n\right)$

解 先将  $\sqrt{n^2 + n} - n$  有理化, 再进行计算:

$$
\lim  _ {n \rightarrow \infty} \left(\sqrt {n ^ {2} + n} - n\right) = \lim  _ {n \rightarrow \infty} \frac {n ^ {2} + n - n ^ {2}}{\sqrt {n ^ {2} + n} + n} = \lim  _ {n \rightarrow \infty} \frac {1}{\sqrt {1 + \frac {1}{n}} + 1} = \frac {1}{2}.
$$

# 2.1.4 数列极限存在的条件

有了前面的准备, 我们已经能够证明数列  $\{x_{n}\}$  以  $a$  为极限和进行极限的计算. 但是问题接着而来: 证明极限需要事先知道极限值  $a$ , 而用四则运算计算极限需要众多已知其极限值的数列作为基础. 如果不能一眼看出一个数列是否有极限, 那么所有这些方法就不起作用了, 所以要建立一些能够根据数列本身的性态来判别该数列是否收敛的法则.

定理2.1.6 单调有界数列必有极限

单调增加数列一定有下界, 如果又有上界, 就是有界数列.

* 证 不妨设  $\{x_{n}\}$  单调增加且有上界：

$$
x _ {1} \leqslant x _ {2} \leqslant \dots \leqslant x _ {n} \leqslant \dots \leqslant M.
$$

根据第1章的确界原理，  $\{x_{n}\}$  有上确界  $a$  .根据上确界定义，对一切  $n$  有

$$
x _ {n} \leqslant a,
$$

对任意  $\varepsilon > 0, a - \varepsilon$  就不再是  $\{x_{n}\}$  的上界，所以存在  $N \in \mathbb{N}^{+}$ ，使得  $x_{N} > a - \varepsilon$ 。由于  $\{x_{n}\}$  是单调增加的，当  $n > N$  时，有  $x_{n} > x_{N} > a - \varepsilon$ 。因此当  $n > N$  时，有

$$
a - \varepsilon <   x _ {n} \leqslant a <   a + \varepsilon ,
$$

即

$$
\left| x _ {n} - a \right| <   \varepsilon .
$$

这就证明了  $\lim_{n\to \infty}x_n = a$

定理2.1.6的证明还说明单调增加有界数列  $\{x_{n}\}$  的极限就是  $\{x_{n}\}$  的上确界 $a$  .定理的几何解释是(图2.4):  $\{x_{n}\}$  单调增加但又不能超过上界  $M$  ，因此  $x_{n}$  随  $n$  的增加其增加的幅度会越来越小，直至在  $a$  处停下，  $a$  就是  $\{x_{n}\}$  的极限.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/3f3594da2dfd28476a4e0ea0ba27c7dd3bfbde3a0a34b6b49e1a0ad4a9dd59bf.jpg)



图2.4


注 单调有界是数列收敛的充分条件, 但不是必要条件. 其中有界是必要条件, 而单调性不是.

根据定理2.1.6, 可以证明

$$
\lim _ {n \to \infty} \left(1 + \frac {1}{n}\right) ^ {n}
$$

是存在的，并将其极限值记为  $\mathrm{e.e} = 2.71828182\dots$  是一个无理数

这是一个非常重要的极限。其重要性不仅仅在于证明中运用了单调有界定理，还在于它在微积分中的作用。这个极限同时还让我们看到了自然对数  $\ln x$  的底  $e$  是如何得到的。

* 证 设  $a_{n} = \left(1 + \frac{1}{n}\right)^{n}$ , 利用二项展开公式, 有

$$
\begin{array}{l} a _ {n} = 1 + n \cdot \frac {1}{n} + \frac {n (n - 1)}{2 !} \cdot \frac {1}{n ^ {2}} + \frac {n (n - 1) (n - 2)}{3 !} \cdot \frac {1}{n ^ {3}} + \dots \\ + \frac {n (n - 1) (n - 2) \cdots 3 \cdot 2 \cdot 1}{n !} \cdot \frac {1}{n ^ {n}} \\ = 1 + 1 + \frac {1}{2 !} \left(1 - \frac {1}{n}\right) + \frac {1}{3 !} \left(1 - \frac {1}{n}\right) \left(1 - \frac {2}{n}\right) + \dots \\ \end{array}
$$

$$
+ \frac {1}{n !} \left(1 - \frac {1}{n}\right) \left(1 - \frac {2}{n}\right) \dots \left(1 - \frac {n - 1}{n ^ {\prime}}\right),
$$

$$
\begin{array}{l} a _ {n + 1} = 1 + 1 + \frac {1}{2 !} \left(1 - \frac {1}{n + 1}\right) + \frac {1}{3 !} \left(1 - \frac {1}{n + 1}\right) \left(1 - \frac {2}{n + 1}\right) + \dots \\ + \frac {1}{n !} \left(1 - \frac {1}{n + 1}\right) \left(1 - \frac {2}{n + 1}\right) \dots \left(1 - \frac {n - 1}{n + 1}\right) \\ + \frac {1}{(n + 1) !} \left(1 - \frac {1}{n + 1}\right) \left(1 - \frac {2}{n + 1}\right) \dots \left(1 - \frac {n}{n + 1}\right). \\ \end{array}
$$

从第三项起  $a_{n}$  的每项都小于  $a_{n + 1}$  的对应项, 并且  $a_{n + 1}$  还多了最后一个正项, 因此  $a_{n} < a_{n + 1}$ , 即  $\{a_{n}\}$  是严格单调增加数列.

又因为

$$
a _ {n} <   1 + 1 + \frac {1}{2 !} + \frac {1}{3 !} + \dots + \frac {1}{n !} <   1 + 1 + \frac {1}{2} + \frac {1}{2 ^ {2}} + \dots + \frac {1}{2 ^ {n - 1}} <   3,
$$

所以数列  $\{a_{n}\}$  是有界的. 根据单调有界准则, 数列  $\left\{\left(1 + \frac{1}{n}\right)^{n}\right\}$  的极限存在, 将此极限记为  $\mathbf{e}$ , 即

$$
\lim  _ {n \rightarrow \infty} \left(1 + \frac {1}{n}\right) ^ {n} = \mathrm {e}.
$$

例2.1.11 求  $\lim_{n\to \infty}\left(\frac{n + 2}{n + 1}\right)^n.$

解  $\lim_{n\to \infty}\left(\frac{n + 2}{n + 1}\right)^{n} = \lim_{n\to \infty}\left(1 + \frac{1}{n + 1}\right)^{n + 1}\cdot \left(1 + \frac{1}{n + 1}\right)^{-1}$

$$
\begin{array}{l} = \lim  _ {n \rightarrow \infty} \left(1 + \frac {1}{n + 1}\right) ^ {n + 1} \cdot \lim  _ {n \rightarrow \infty} \left(1 + \frac {1}{n + 1}\right) ^ {- 1} \\ = e. \\ \end{array}
$$

例2.1.12 证明数列  $\sqrt{2},\sqrt{2 + \sqrt{2}},\dots ,\underbrace{\sqrt{2 + \sqrt{2 + \cdots + \sqrt{2}}}}_{n\text{个根号}},\dots$  收敛,并求其

极限.

证 记  $x_{n} = \sqrt{2 + \sqrt{2 + \cdots + \sqrt{2}}}$  则

$$
x _ {n + 1} = \underbrace {\sqrt {2 + \sqrt {2 + \cdots + \sqrt {2 + \sqrt {2}}}}} _ {n + 1 \text {个 根 号}} > \underbrace {\sqrt {2 + \sqrt {2 + \cdots + \sqrt {2}}}} _ {n \text {个 根 号}} = x _ {n},
$$

故数列  $\{x_{n}\}$  是单调增加的. 由于  $x_{1} = \sqrt{2} < 2, x_{2} = \sqrt{2 + x_{1}} < \sqrt{2 + 2} = 2$ , 设  $x_{n} < 2$ , 则  $x_{n + 1} = \sqrt{2 + x_{n}} < \sqrt{2 + 2} = 2$ . 依数学归纳法, 对于一切  $n \in \mathbb{N}^{+}$ , 有

$x_{n} < 2$ , 即数列  $\{x_{n}\}$  是有界的. 根据定理 2.1.6, 数列  $\{x_{n}\}$  收敛, 设其极限为  $a$ , 从  $x_{n+1} = \sqrt{2 + x_{n}}$  得

$$
x _ {n + 1} ^ {2} = 2 + x _ {n}.
$$

对上式两边取极限, 得到

$$
a ^ {2} = 2 + a,
$$

解得  $a = 2$  或者  $a = -1$ . 由于  $x_{n} > 0$ , 故其极限  $a > 0$ , 所以  $\lim_{n \to \infty} x_{n} = 2$ .

定理2.1.7(柯西准则）数列  $\{x_{n}\}$  收敛的充分必要条件是：对于任意给定的 $\varepsilon >0$  ，存在  $N\in \mathbb{N}^{+}$  ，当  $n > N$  时，对于一切  $p\in \mathbb{N}^{+}$  ，有

$$
\left| x _ {n + p} - x _ {n} \right| <   \varepsilon .
$$

柯西准则的意义是：数列  $\{x_{n}\}$  是否有极限可以根据  $\{x_{n}\}$  本身的特性得出，而不必借助于极限值  $a$

# 习题 2.1

1. 观察下列数列的变化趋势，讨论有界性和单调性。如果有极限请写出极限值：

(1)  $x_{n} = \left(-\frac{1}{3}\right)^{n};$

(2)  $x_{n} = \frac{n}{n + 1}$

(3)  $x_{n} = 1 - (0.1)^{n}$ ;

(4)  $x_{n} = n\cos \frac{n\pi}{2}$

(5)  $x_{n} = 1 - n$

2. 用极限定义证明：

(1)  $\lim_{n\to \infty}\frac{(-1)^n}{n} = 0;$

(2)  $\lim_{n\to \infty}\left(\sqrt{n + 1} -\sqrt{n}\right) = 0;$

(3)  $\lim_{n\to \infty}\frac{3n + 1}{2n - 1} = \frac{3}{2};$

(4)  $\lim_{n\to \infty}\sqrt[n]{a} = 1 (a > 0$  是常数).

3. 对下面情况进行讨论：

(1) 若数列  $\{x_{n}\}$  和  $\{y_{n}\}$  都发散, 则  $\{x_{n} \pm y_{n}\}$  和  $\{x_{n}y_{n}\}$  的收敛性如何?

(2) 若数列  $\{x_{n}\}, \{y_{n}\}$  中有一个收敛, 另一个发散, 则  $\{x_{n} \pm y_{n}\}, \{x_{n} y_{n}\}$  的收敛性如何?

(3) 假设  $\lim_{n\to \infty}x_n = 0$  ，而  $\{y_{n}\}$  是任意数列，问  $\lim_{n\to \infty}x_ny_n$  是否存在？

4. 计算下列极限：

(1)  $\lim_{n\to \infty}\frac{1 + 2 + 3 + \cdots + n}{n^2};$

(2)  $\lim_{n\to \infty}\frac{n^2 - 2}{n^3 + 1};$

(3)  $\lim_{n\to \infty}\frac{2n^3 + n^2 - 6n + 7}{3n^3 + 4n^2 - 1};$

(4)  $\lim_{n\to \infty}\left(1 + \frac{1}{n} +\sqrt[n]{\frac{1}{n}}\right);$

(5)  $\lim_{n\to \infty}\sqrt{n} (\sqrt{n + 1} -\sqrt{n - 1})$

(6)  $\lim_{n\to \infty}\frac{1 + \frac{1}{2} + \frac{1}{2^2} + \cdots + \frac{1}{2^n}}{1 + \frac{1}{3} + \frac{1}{3^2} + \cdots + \frac{1}{3^n}};$

(7)  $\lim_{n\to \infty}\left(\frac{1}{1\cdot 2} +\frac{1}{2\cdot 3} +\dots +\frac{1}{n(n - 1)}\right);$

(8)  $\lim_{n\to \infty}\left(\frac{1}{\sqrt{n^2 + 1}} +\frac{1}{\sqrt{n^2 + 2}} +\dots +\frac{1}{\sqrt{n^2 + n}}\right).$

5. 求下列极限：

(1)  $\lim_{n\to \infty}\left(1 + \frac{1}{n}\right)^{2n};$

(2)  $\lim_{n\to \infty}\left(\frac{n + 2}{n + 1}\right)^n.$

6. 设  $x_{1} = 2, x_{n + 1} = \frac{1}{2}\left(x_{n} + \frac{1}{x_{n}}\right)(n = 1,2,\dots)$ , 证明数列  $\{x_{n}\}$  收敛, 并求其极限

7. 证明定理2.1.4. 设数列  $\{x_{n}\}$  和  $\{y_{n}\}$  的极限都是  $a$ , 若数列  $\{z_{n}\}$  满足, 存在  $N \in \mathbb{N}^{+}$ , 当  $n > N$  时, 有  $x_{n} \leqslant z_{n} \leqslant y_{n}$ , 则  $\lim_{n \to \infty} z_{n} = a$ .

# 2.2 函数的极限

在微积分中函数的极限是讨论问题的基础, 数列极限是为函数极限打基础的.

# 2.2.1 自变量趋于无穷大时函数的极限

对于定义在实数集上的函数  $f(x)$  来说，自变量  $\pmb{x}$  趋于无穷大有三种形式：

$x \to +\infty$ ，表示沿  $x$  轴正向趋于无穷大，即  $x$  无限增大；

$x \rightarrow -\infty$ ，表示沿  $x$  轴负向趋于无穷大，即  $-x$  无限增大；

$x \to \infty$ , 表示沿  $x$  轴两个方向趋于无穷大, 即  $|x|$  无限增大.

定义2.2.1 设  $f(x)$  在  $\{x \mid |x| > a > 0\}$  上有定义,  $A$  是一个常数. 如果对于任意给定的  $\varepsilon > 0$ , 存在  $X(X \geqslant a)$ , 使得当  $|x| > X$  时, 有

$$
\left| f (x) - A \right| <   \varepsilon ,
$$

则称函数  $f(x)$  当  $x \to \infty$  时存在极限  $A$ , 或称  $A$  是  $f(x)$  当  $x \to \infty$  时的极限, 记为

$$
\lim  _ {x \to \infty} f (x) = A \quad {\text {或}} \quad f (x) \to A   (x \to \infty).
$$

定义2.2.1的几何解释是：对一个任意的正数  $\varepsilon$  ，总存在  $X > 0$  ，当  $|x| > X$  时， $y = f(x)$  的图形位于两条直线  $y = A - \varepsilon$  和  $y = A + \varepsilon$  之间(图2.5).

自变量  $x \to +\infty$  与  $x \to -\infty$  的定义由读者自己完成

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/446de2103d98386d8d169ec0149b4239ebdae9a09ffe0abe77ec4b7f93f6f043.jpg)



图2.5


例2.2.1 证明  $\lim_{x\to \infty}\frac{x}{1 + x} = 1.$

证 由于  $\left|\frac{x}{1 + x} - 1\right| = \left|\frac{1}{1 + x}\right| \leqslant \frac{1}{|x| - 1}$ , 对于任意的  $\varepsilon > 0$ , 要使  $\left|\frac{x}{1 + x} - 1\right| < \varepsilon$ , 只要  $\frac{1}{|x| - 1} < \varepsilon$ , 即  $|x| > \frac{1}{\varepsilon} + 1$ . 取  $X = \frac{1}{\varepsilon} + 1$ , 当  $|x| > X$  时, 就有

$$
\left| \frac {x}{1 + x} - 1 \right| \leqslant \frac {1}{| x | - 1} <   \frac {1}{X - 1} = \varepsilon ,
$$

所以  $\lim_{x\to \infty}\frac{x}{1 + x} = 1.$

例2.2.2 证明  $\lim_{x\to +\infty}\arctan x = \frac{\pi}{2}.$

证 对于任意的  $\varepsilon > 0$ , 要使  $\left|\arctan x - \frac{\pi}{2}\right| = \frac{\pi}{2} - \arctan x < \varepsilon$ , 必须使  $x > \tan \left(\frac{\pi}{2} - \varepsilon\right)$ . 故取  $X = \tan \left(\frac{\pi}{2} - \varepsilon\right)$ , 当  $x > X$  时, 有

$$
\left| \arctan x - \frac {\pi}{2} \right| = \frac {\pi}{2} - \arctan x <   \frac {\pi}{2} - \arctan X = \frac {\pi}{2} - \frac {\pi}{2} + \varepsilon = \varepsilon ,
$$

所以  $\lim_{x\to +\infty}\arctan x = \frac{\pi}{2}.$

定理2.2.1 设函数  $f(x)$  在  $\{x\mid |x| > a > 0\}$  上有定义, 则  $\lim_{x\to \infty}f(x) = A$  的充分必要条件是  $\lim_{x\to +\infty}f(x)$  与  $\lim_{x\to -\infty}f(x)$  都存在且相等.

# 2.2.2 自变量趋于有限值时函数的极限

考虑函数  $f(x)$  当自变量  $\pmb{x}$  趋于有限值  $x_0$  时的极限，也有下列三种形式：

$x \to x_0$ , 表示  $x$  无限接近  $x_0$ , 但  $x \neq x_0$ ;

$x \to x_0^+$ , 表示  $x$  从大于  $x_0$  的方向无限接近  $x_0$ ;

$x \to x_0^-$ , 表示  $x$  从小于  $x_0$  的方向无限接近  $x_0$ .

定义2.2.2 设函数  $f(x)$  在  $x_0$  的某个空心邻域  $U^{\circ}(x_0, h)$  中有定义,  $A$  是一个常数. 如果对于任意给定的  $\varepsilon > 0$ , 存在  $\delta > 0$ , 使当  $0 < |x - x_0| < \delta$  时, 有

$$
\left| f (x) - A \right| <   \varepsilon ,
$$

则称函数  $f(x)$  当  $x \to x_0$  时存在极限  $A$ , 或  $A$  是函数  $f(x)$  在点  $x_0$  处的极限, 记为

$$
\lim  _ {x \to x _ {0}} f (x) = A \quad {\text {或}} \quad f (x) \to A     (x \to x _ {0}).
$$

注 在研究极限时, 只考虑函数值在  $x_0$  附近的变化趋势, 与函数  $f(x)$  在  $x_0$  处的值, 甚至有无定义没有关系, 因此只要求  $f(x)$  在  $U^\circ (x_0,h)$  有定义, 不需要考虑  $f(x)$  在  $x_0$  处是否有定义.

另外, 在给出函数极限时, 一定要指出  $x$  的变化过程, 因为函数极限的形式比数列要多, 同样的函数不同的  $x$  变化过程会有不同的极限, 如  $\lim_{x \to \infty} \frac{1}{x} = 0$ , 而  $\lim_{x \to 1} \frac{1}{x} = 1$ .

极限  $\lim_{x\to x_0}f(x)$  的几何解释：对于任意  $\varepsilon >0$  ，存在  $\delta >0$  ，当  $x$  落在空心区域 $U^{\circ}(x_0,\delta)$  中时，函数值  $y = f(x)$  的图形落在两条平行直线  $y = A - \varepsilon$  与  $y = A + \varepsilon$  之间(图2.6).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/ad5af722536d41fe4c2e6c0734d436ef004938e7dd07114f6f4c38dccf8ea0c4.jpg)



图2.6


例2.2.3 证明  $\lim_{x\to 1 / 2}\frac{4x^2 - 1}{2x - 1} = 2.$

证 由于  $\left|\frac{4x^2 - 1}{2x - 1} - 2\right| = \left|\frac{4x^2 - 4x + 1}{2x - 1}\right| = \left|\frac{(2x - 1)^2}{2x - 1}\right| = |2x - 1|$ , 要使  $\left|\frac{4x^2 - 1}{2x - 1} - 2\right| < \varepsilon$ , 只要  $|2x - 1| < \varepsilon$ , 即  $\left|x - \frac{1}{2}\right| < \frac{\varepsilon}{2}$ . 故取  $\delta = \frac{\varepsilon}{2}$ , 当  $0 < \left|x - \frac{1}{2}\right| < \delta$  时, 有

$$
\left| \frac {4 x ^ {2} - 1}{2 x - 1} - 2 \right| <   \varepsilon ,
$$

所以  $\lim_{x\to 1 / 2}\frac{4x^2 - 1}{2x - 1} = 2.$

例2.2.4 证明  $\lim_{x\to 1}\frac{x^3 - 1}{x - 1} = 3.$

证 由于  $\left|\frac{x^3 - 1}{x - 1} - 3\right| = \left|\frac{x^3 - 3x + 2}{x - 1}\right| = \left|\frac{(x - 1)^2(x + 2)}{x - 1}\right| = |x + 2||x - 1|$ , 因为  $x \to 1$ , 不妨假设  $\delta < 1$ , 这样就有  $0 < x < 2$ . 因此, 要使  $\left|\frac{x^3 - 1}{x - 1} - 3\right| < \varepsilon$ , 只要  $|x + 2||x - 1| < 4|x - 1| < \varepsilon$ , 即  $|x - 1| < \frac{\varepsilon}{4}$ . 因此取  $\delta = \min \left\{\frac{\varepsilon}{4}, 1\right\}$ , 当  $0 < |x - 1| < \delta$  时, 有

$$
\left| \frac {x ^ {3} - 1}{x - 1} - 3 \right| <   4 | x - 1 | <   4 \delta \leqslant \varepsilon ,
$$

所以  $\lim_{x\to 1}\frac{x^3 - 1}{x - 1} = 3.$

应该注意, 定义中的  $\delta$  只要求存在, 不需要找出最大的  $\delta$ , 因此在寻找  $\delta$  时, 可以适当放大  $|f(x) - A|$  至  $|x - x_0|$  的常数倍, 再确定  $\delta$  值 (与  $\varepsilon$  有关).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/0af9c00ff6a76f4f6cd588c3005129ddd6ace8f66882bab1597e488cc8372473.jpg)



图2.7


并非所有函数当  $x \to x_0$  时都有极限，如当  $x \to 0$  时，函数  $y = \sin \frac{1}{x}$  的函数值在 -1 与 1 之间振动，因而没有极限（图 2.7）而  $y = \frac{1}{x}$ ，当  $x \to 0$  时，其函数值趋于  $\infty$ ，也没有极限（图 1.8）。

定义2.2.3 设函数  $f(x)$  在  $x_0$  的左侧邻域  $(x_0 - h, x_0)$  有定义， $A$  是一个常数

如果对任意给定的  $\varepsilon > 0$ , 存在  $\delta > 0$  ( $\delta < h$ ), 使当  $0 < x_0 - x < \delta$  时, 有

$$
\left| f (x) - A \right| <   \varepsilon ,
$$

则称  $f(x)$  当  $x \to x_0^-$  时存在左极限  $A$ ，或称  $A$  是  $f(x)$  在点  $x_0$  处的左极限，记为

$$
\lim  _ {x \to x _ {0} ^ {-}} f (x) = A \quad {\text {或}} \quad f (x _ {0} - 0) = A.
$$

请读者自行给出右极限的定义

例2.2.5 证明  $\lim_{x\to x_0}\sqrt{x} = \sqrt{x_0} (x_0 > 0)$

证 因为  $\sqrt{x} \geqslant 0, \sqrt{x_0} > 0$ , 于是对  $\varepsilon > 0$ , 要使

$$
\left| \sqrt {x} - \sqrt {x _ {0}} \right| = \frac {\left| x - x _ {0} \right|}{\sqrt {x} + \sqrt {x _ {0}}} <   \frac {\left| x - x _ {0} \right|}{\sqrt {x _ {0}}} <   \varepsilon ,
$$

只要  $|x - x_0| < \sqrt{x_0}\varepsilon$ . 因此可取  $\delta = \min \left\{\sqrt{x_0}\varepsilon, x_0\right\}$ , 当  $|x - x_0| < \delta$  时, 就有

$$
\left| \sqrt {x} - \sqrt {x _ {0}} \right| <   \varepsilon ,
$$

所以  $\lim_{x\to x_0}\sqrt{x} = \sqrt{x_0}.$

例2.2.6 设函数  $f(x) = \left\{ \begin{array}{ll} x, & x < 1, \\ x^2, & x \geqslant 1, \end{array} \right.$  证明  $\lim_{x \to 1^-} f(x) = \lim_{x \to 1^+} f(x) = 1$ ，且  $\lim_{x \to 1} f(x) = 1$ .

证 当  $0 < x < 1$  时,  $f(x) = x$ , 从而

$$
\left| f (x) - 1 \right| = \left| x - 1 \right| = 1 - x.
$$

因此对于任意的  $\varepsilon > 0$ ，可取  $\delta_1 = \varepsilon$ ，当  $0 < 1 - x < \delta_1$  时，有

$$
\left| f (x) - 1 \right| <   \varepsilon ,
$$

所以  $\lim_{x\to 1^{-}}f(x) = 1;$

当  $x > 1$  时(这里不妨假设  $1 < x < 2)$  ，  $f(x) = x^{2}$  ，从而

$$
\left| f (x) - 1 \right| = \left| x ^ {2} - 1 \right| = (x - 1) (x + 1) \leqslant 3 (x - 1).
$$

因此对于任意的  $\varepsilon > 0$ ，可取  $\delta_{2} = \frac{\varepsilon}{3}$ ，当  $0 < x - 1 < \delta_{2}$  时，有

$$
| f (x) - 1 | \leqslant 3 (x - 1) <   3 \cdot \frac {\varepsilon}{3} = \varepsilon ,
$$

所以  $\lim_{x\to 1^{+}}f(x) = 1.$

这就证明了  $\lim_{x\to 1^{-}}f(x) = \lim_{x\to 1^{+}}f(x) = 1.$

特别取  $\delta = \min \{\delta_1,\delta_2\}$  ，当  $|x - 1| <   \delta$  时，有  $|f(x) - 1| <   \varepsilon ,$  所以

$$
\lim  _ {x \rightarrow 1} f (x) = 1.
$$

例2.2.6给出了一个左、右极限与极限之间的关系，总结后即得如下定理

定理2.2.2  $\lim_{x\to x_0}f(x) = A$  的充分必要条件是  $\lim_{x\to x_0^-}f(x) = \lim_{x\to x_0^+}f(x) = A.$

例2.2.7 试讨论函数  $f(x) = \left\{ \begin{array}{ll} x, & x < 0, \\ \mathrm{e}^x, & x \geqslant 0 \end{array} \right.$  在  $x = 0$  处的极限是否存在

解 因为  $\lim_{x\to 0^{-}}f(x) = \lim_{x\to 0^{-}}x = 0,\lim_{x\to 0^{+}}f(x) = \lim_{x\to 0^{+}}\mathrm{e}^{x} = 1,$  所以  $\lim_{x\to 0}f(x)$  不存在.

# 2.2.3 函数极限的性质以及运算法则

# 1. 函数极限的性质

定理2.2.3（唯一性）若极限  $\lim_{x\to x_0}f(x)$  存在,则极限唯一.

定理2.2.4（函数极限的局部有界性）若  $\lim_{x\to x_0}f(x)$  存在,则存在  $\delta >0$  ，使得 $f(x)$  在邻域  $U^{\circ}(x_0;\delta)$  内有界.

定理2.2.5 若  $\lim_{x\to x_0}f(x) = A,\lim_{x\to x_0}g(x) = B,$  且  $A > B,$  则存在  $\delta >0$  ，使当 $x\in U^{\circ}(x_0;\delta)$  时，有  $f(x) > g(x)$

推论1(局部保号性) 若  $\lim_{x\to x_0}f(x) = A > 0$  (或  $A < 0$ ), 则存在  $\delta > 0$ , 使当  $x\in U^{\circ}(x_0;\delta)$  时, 有

$$
f (x) > 0 (\text {或} f (x) <   0).
$$

推论2(极限不等式）若  $\lim_{x\to x_0}f(x) = A,\lim_{x\to x_0}g(x) = B,$  且存在  $\delta >0$  ，使当 $x\in U^{\circ}(x_0;\delta)$  时,有  $f(x)\leqslant g(x)$  ，则

$$
A \leqslant B.
$$

以上定理与数列中相应的定理类似, 这里仅对定理 2.2.4 进行证明, 其余请读者自行证明.

证明定理2.2.4 设  $\lim_{x\to x_0}f(x) = A$  ，则对  $\varepsilon = 1$  ，存在  $\delta >0$  ，当  $0 < |x - x_0| < \delta$  时，有  $|f(x) - A| < 1$  根据不等式  $\left\| f(x)\right\| -\left|A\right\| \leqslant \left|f(x) - A\right| < 1,$  可得

$$
\left| f (x) \right| <   | A | + 1,
$$

即  $f(x)$  在  $U^{\circ}(x_0;\delta)$  内有界

定理2.2.6(迫敛性）如果存在  $\delta^{\prime} > 0$  ，使当  $x\in U^{\circ}(x_0;\delta ')$  时，有  $f(x)\leqslant h(x)\leqslant g(x)$  ，且  $\lim_{x\to x_0}f(x) = \lim_{x\to x_0}g(x) = A,$  则

$$
\lim  _ {x \to x _ {0}} h (x) = A.
$$

证 由于  $\lim_{x \to x_0} f(x) = \lim_{x \to x_0} g(x) = A,$  对于任意  $\varepsilon > 0$  ，存在正数  $\delta_1, \delta_2$  ，使当  $x \in U^\circ (x_0; \delta_1)$  时，有  $|f(x) - A| < \varepsilon$  ，即

$$
A - \varepsilon <   f (x) <   A + \varepsilon ; \tag {2.2.1}
$$

当  $x \in U^{\circ}(x_0; \delta_2)$  时, 有  $|g(x) - A| < \varepsilon$ , 即

$$
A - \varepsilon <   g (x) <   A + \varepsilon . \tag {2.2.2}
$$

令  $\delta = \min \{\delta', \delta_1, \delta_2\}$ , 于是当  $x \in U^\circ(x_0; \delta)$  时, (2.2.1)、(2.2.2) 两式同时成立, 从而有

$$
A - \varepsilon <   f (x) \leqslant h (x) \leqslant g (x) <   A + \varepsilon ,
$$

即

$$
\left| h (x) - A \right| <   \varepsilon ,
$$

因此  $\lim_{x\to x_0}h(x) = A.$

以上定理都可以推广到左、右极限  $x \to x_0^+$ ,  $x \to x_0^-$  和自变量趋于  $\infty, +\infty, -\infty$  的情形, 请读者自行讨论.

数列极限与函数极限并不是毫无关系，下面定理就揭示了这一关系.

定理2.2.7(归结原理）设  $f(x)$  在  $U^{\circ}(x_0;h)$  中有定义，则  $\lim_{x\to x_0}f(x) = A$  的充分必要条件是：对于任何在  $U^{\circ}(x_0;h)$  中收敛于  $x_0$  的数列  $\{x_n\}$  都有  $\lim_{n\to \infty}f(x_n) = A.$

推论  $\lim_{x\to \infty}f(x) = A$  的充分必要条件是：对于任何  $x_{n}\rightarrow \infty (n\rightarrow \infty)$  的数列 $\{x_n\}$  ，有  $\lim_{n\to \infty}f(x_n) = A.$

例2.2.8 证明  $\lim_{x\to 0}\sin {\frac{1}{x}}$  不存在

证 设  $f(x) = \sin \frac{1}{x}$ , 取  $x_{n}^{\prime} = \frac{1}{2n\pi}$ ,  $x_{n}^{\prime \prime} = \frac{1}{2n\pi + \frac{\pi}{2}}$ ,  $n = 1, 2, \dots$ . 显然  $\{x_{n}^{\prime}\}, \{x_{n}^{\prime \prime}\}$  都收敛于 0. 而

$$
\lim  _ {n \rightarrow \infty} f \left(x _ {n} ^ {\prime}\right) = \lim  _ {n \rightarrow \infty} \sin \frac {1}{\frac {1}{2 n \pi}} = \lim  _ {n \rightarrow \infty} \sin 2 n \pi = 0,
$$

$$
\lim  _ {n \rightarrow \infty} f \left(x _ {n} ^ {\prime \prime}\right) = \lim  _ {n \rightarrow \infty} \sin \left(2 n \pi + \frac {\pi}{2}\right) = 1,
$$

所以

$$
\lim  _ {n \to \infty^ {\prime}} f \left(x _ {n} ^ {\prime}\right) \neq \lim  _ {n \to \infty} f \left(x _ {n} ^ {\prime \prime}\right).
$$

由定理2.2.7,  $\lim_{x\to 0}\sin {\frac{1}{x}}$  不存在

注 定理2.2.7对证明函数极限不存在很有用，如例2.2.8

# 2. 函数极限的运算

与数列极限四则运算类似, 可以建立函数的四则运算

下面定理中，用记号“lim”表示6种极限形式  $(x\to \infty ,x\to +\infty ,x\to -\infty ,x\to x_0,x\to x_0^+,x\to x_0^-)$  中的某一种,等式两边出现的所有极限的变化过程相同.通常称这个记号为“变量的极限”，以后出现这个记号就表示对所有6种形式的极限都成立，并且所论述的极限是在同一自变量的变化过程中.

定理2.2.8 设  $\lim f(x) = A, \lim g(x) = B,$  则有：

(1)  $\lim (f(x)\pm g(x)) = A\pm B = \lim f(x)\pm \lim g(x);$

(2)  $\lim (f(x)g(x)) = AB = \lim f(x)\cdot \lim g(x);$

(3)  $\lim_{x\to 0}\frac{f(x)}{g(x)} = \frac{A}{B} = \frac{\lim_{x\to0}f(x)}{\lim_{x\to0}g(x)} (B\neq 0).$

推论 对于任何常数  $c$ , 任何正整数  $k$ , 有

$$
\begin{array}{l} \lim  (c \cdot f (x)) = c \cdot \lim  f (x), \\ \lim  [ f (x) ] ^ {k} = \left[ \lim  f (x) \right] ^ {k}. \\ \end{array}
$$

上述定理及推论请读者仿照数列中相应的定理自行证明

例2.2.9 计算  $\lim_{x\to \infty}\frac{x^2 - x + 1}{2x^2 + x}.$

解 先用  $x^{2}$  同除分子、分母，有

$$
\lim  _ {x \rightarrow \infty} \frac {x ^ {2} - x + 1}{2 x ^ {2} + x} = \lim  _ {x \rightarrow \infty} \frac {1 - \frac {1}{x} + \frac {1}{x ^ {2}}}{2 + \frac {1}{x}} = \frac {\lim  _ {x \rightarrow \infty} \left(1 - \frac {1}{x} + \frac {1}{x ^ {2}}\right)}{\lim  _ {x \rightarrow \infty} \left(2 + \frac {1}{x}\right)} = \frac {1}{2}.
$$

例2.2.10 计算  $\lim_{x\to -1}\left(\frac{1}{x + 1} -\frac{3}{x^3 + 1}\right)$

解 由于  $\lim_{x\to -1}\frac{1}{x + 1}$  与  $\lim_{x\to -1}\frac{3}{x^3 + 1}$  均不存在, 因此不能直接用运算法则, 可以先对函数作一些代数变化. 当  $x\neq -1$  时:

$$
\frac {1}{x + 1} - \frac {3}{x ^ {3} + 1} = \frac {x ^ {2} - x + 1 - 3}{x ^ {3} + 1} = \frac {(x + 1) (x - 2)}{x ^ {3} + 1} = \frac {x - 2}{x ^ {2} - x + 1},
$$

于是  $\lim_{x\to -1}\left(\frac{1}{x + 1} -\frac{3}{x^3 + 1}\right) = \lim_{x\to -1}\frac{x - 2}{x^2 - x + 1} = \frac{\lim_{x\to - 1}(x - 2)}{\lim_{x\to - 1}(x^2 - x + 1)} = -1.$

例2.2.11 计算  $\lim_{x\to +\infty}\left(\sqrt{x^2 + 1} -x\right)$

解  $\lim_{x\to +\infty}\left(\sqrt{x^2 + 1} -x\right) = \lim_{x\to +\infty}\frac{1}{\sqrt{x^2 + 1} + x} = 0.$

定理2.2.9(复合函数的极限运算法则）设函数  $u = g(x)$  当  $x\to x_0$  时满足 $\lim_{x\to x_0}g(x) = u_0,g(x)\neq u_0.$  又  $\lim_{u\to u_0}f(u) = A,$  则复合函数  $y = f(g(x))$  当  $x\rightarrow x_0$

时的极限也存在, 且

$$
\lim  _ {x \rightarrow x _ {0}} f (g (x)) = \lim  _ {u \rightarrow u _ {0}} f (u) = A.
$$

# 2.2.4 两个重要的极限

下面用迫敛性来证明两个重要的极限：

$$
\lim  _ {x \rightarrow 0} \frac {\sin x}{x} = 1; \quad \lim  _ {x \rightarrow \infty} \left(1 + \frac {1}{x}\right) ^ {x} = \mathrm {e}.
$$

1.  $\lim_{x\to 0}\frac{\sin x}{x}$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/d77d0469ede170691d3c4c4ffd1750be61d6abdcd344832ec6591436a412b384.jpg)



图2.8


首先建立一个不等式： $\sin x < x < \tan x$ 。如图2.8所示，在单位圆内作  $\angle AOB = x$ ，过  $A$  点作切线  $AC$  与  $OB$  的延长线交于点  $C$ ，再作  $BD \perp OA$ ，则  $BD = \sin x, AC = \tan x$ 。由图可知：

$\Delta OAB$  的面积  $<$  扇形  $OAB$  的面积  $< \Delta OAC$  的面积，

即

$$
\frac {1}{2} \sin x <   \frac {1}{2} x <   \frac {1}{2} \tan x \quad \text {或} \quad \sin x <   x <   \tan x.
$$

当  $0 < x < \frac{\pi}{2}$  时,  $\sin x > 0$ , 用  $\sin x$  同除上式各项, 得

$$
1 <   \frac {x}{\sin x} <   \frac {1}{\cos x},
$$

或

$$
\cos x <   \frac {\sin x}{x} <   1. \tag {2.2.3}
$$

注意到  $\cos x, \frac{\sin x}{x}$  都是偶函数，所以当  $-\frac{\pi}{2} < x < 0$  时，(2.2.3)式也成立

因为  $\lim_{x\to 0}\cos x = 1$  ，由迫敛性，得

$$
\lim  _ {x \rightarrow 0} \frac {\sin x}{x} = 1.
$$

2.  $\lim_{x\to \infty}\left(1 + \frac{1}{x}\right)^x$

首先证明  $\lim_{x\to +\infty}\left(1 + \frac{1}{x}\right)^x = \mathrm{e}.$  对任何实数  $x > 1$  ，记  $n = [x]$  ，有  $n\leqslant x <   n + 1$

于是

$$
\left(1 + \frac {1}{n + 1}\right) ^ {n} \leqslant \left(1 + \frac {1}{x}\right) ^ {x} \leqslant \left(1 + \frac {1}{n}\right) ^ {n + 1}.
$$

因为

$$
\begin{array}{l} \lim  _ {n \rightarrow + \infty} \left(1 + \frac {1}{n + 1}\right) ^ {n} = \lim  _ {n \rightarrow + \infty} \left(1 + \frac {1}{n + 1}\right) ^ {n + 1} \left(1 + \frac {1}{n + 1}\right) ^ {- 1} = e, \\ \lim  _ {n \rightarrow + \infty} \left(1 + \frac {1}{n}\right) ^ {n + 1} = \lim  _ {n \rightarrow + \infty} \left(1 + \frac {1}{n}\right) ^ {n} \left(1 + \frac {1}{n}\right) = e, \\ \end{array}
$$

根据迫敛性，有

$$
\lim  _ {x \rightarrow + \infty} \left(1 + \frac {1}{x}\right) ^ {x} = e.
$$

对  $x \to -\infty$  情形，令  $t = -x$ ，则  $x \to -\infty$  时， $t \to +\infty$ ，于是

$$
\begin{array}{l} \lim  _ {x \rightarrow - \infty} \left(1 + \frac {1}{x}\right) ^ {x} = \lim  _ {t \rightarrow + \infty} \left(1 - \frac {1}{t}\right) ^ {- t} = \lim  _ {t \rightarrow + \infty} \left(\frac {t - 1}{t}\right) ^ {- t} = \lim  _ {t \rightarrow + \infty} \left(\frac {t}{t - 1}\right) ^ {t} \\ = \lim  _ {t \rightarrow + \infty} \left(1 + \frac {1}{t - 1}\right) ^ {t - 1} \cdot \left(1 + \frac {1}{t - 1}\right) = e. \\ \end{array}
$$

综上所述，有

$$
\lim  _ {x \rightarrow \infty} \left(1 + \frac {1}{x}\right) ^ {x} = \mathrm {e}.
$$

如果用  $\frac{1}{x}$  代替  $x$ ，得这个重要极限的另一形式： $\lim_{x \to 0} (1 + x)^{\frac{1}{x}} = e$

例2.2.12 计算：

(1)  $\lim_{x\to 0}\frac{\tan x}{x};$

(2)  $\lim_{x\to 0}\frac{1 - \cos x}{x^2};$

(3)  $\lim_{x\to 0}\frac{\sin 5x}{\sin 2x};$

(4)  $\lim_{x\to a}\frac{\sin x - \sin a}{x - a}.$

解 (1)  $\lim_{x\to 0}\frac{\tan x}{x} = \lim_{x\to 0}\frac{\sin x}{x}\cdot \frac{1}{\cos x} = \lim_{x\to 0}\frac{\sin x}{x}\cdot \lim_{x\to 0}\frac{1}{\cos x} = 1;$

(2)  $\lim_{x\to 0}\frac{1 - \cos x}{x^2} = \lim_{x\to 0}\frac{2\sin^2{\frac{x}{2}}}{x^2} = \frac{1}{2}\lim_{x\to 0}\frac{\left(\sin{\frac{x}{2}}\right)^2}{\left(\frac{x}{2}\right)^2} = \frac{1}{2}\lim_{x\to 0}\left(\frac{\sin{\frac{x}{2}}}{\frac{x}{2}}\right)^2 = \frac{1}{2};$

(3)  $\lim_{x\to 0}\frac{\sin 5x}{\sin 2x} = \frac{5}{2}\lim_{x\to 0}\frac{\frac{\sin 5x}{5x}}{\frac{\sin 2x}{2x}} = \frac{5}{2}\frac{\lim_{x\to 0}\frac{\sin 5x}{5x}}{\lim_{x\to 0}\frac{\sin 2x}{2x}} = \frac{5}{2};$

(4)  $\lim_{x\to a}\frac{\sin x - \sin a}{x - a} = \lim_{x\to a}\frac{2\sin\frac{x - a}{2}\cos\frac{x + a}{2}}{x - a}$

$$
= \lim  _ {x \rightarrow a} \frac {\sin \frac {x - a}{2}}{\frac {x - a}{2}} \lim  _ {x \rightarrow a} \cos \frac {x + a}{2} = \cos a.
$$

例2.2.13 计算：

(1)  $\lim_{x\to \infty}\left(1 - \frac{1}{x}\right)^x;$

(2)  $\lim_{x\to 0}\left(1 + 2x^{2}\right)^{\frac{1}{x^2}};$

(3)  $\lim_{x\to \infty}\left(\frac{x + 1}{x - 1}\right)^x.$

解 (1)  $\lim_{x\to \infty}\left(1 - \frac{1}{x}\right)^x = \lim_{x\to \infty}\left[\left(1 + \frac{1}{(-x)}\right)^{-x}\right]^{-1} = \frac{1}{\lim_{x\to\infty}\left(1 + \frac{1}{(-x)}\right)^{-x}} = \frac{1}{\mathrm{e}};$

(2)  $\lim_{x\to 0}\left(1 + 2x^{2}\right)^{\frac{1}{x^{2}}} = \lim_{x\to 0}\left[\left(1 + 2x^{2}\right)^{\frac{1}{2x^{2}}}\right]^{2}$ . 因为  $\lim_{x\to 0}\left(1 + 2x^{2}\right)^{\frac{1}{2x^{2}}} = \mathrm{e}$ , 所以  $\lim_{x\to 0}\left[\left(1 + 2x^{2}\right)^{\frac{1}{2x^{2}}}\right]^{2} = \mathrm{e}^{2}$ ;

$$
\begin{array}{l} (3) \lim  _ {x \rightarrow \infty} \left(\frac {x + 1}{x - 1}\right) ^ {x} = \lim  _ {x \rightarrow \infty} \left(1 + \frac {2}{x - 1}\right) ^ {x} = \lim  _ {x \rightarrow \infty} \left[\left(1 + \frac {2}{x - 1}\right) ^ {\frac {x - 1}{2}} \right] ^ {2} \left(1 + \frac {2}{x - 1}\right) \\ = \lim  _ {x \rightarrow \infty} \left[\left(1 + \frac {2}{x - 1}\right) ^ {\frac {x - 1}{2}} \right] ^ {2} \cdot \lim  _ {x \rightarrow \infty} \left(1 + \frac {2}{x - 1}\right) = \mathrm {e} ^ {2}, \\ \end{array}
$$

或

$$
\lim  _ {x \to \infty} \left(\frac {x + 1}{x - 1}\right) ^ {x} = \lim  _ {x \to \infty} \left(\frac {1 + \frac {1}{x}}{1 - \frac {1}{x}}\right) ^ {x} = \frac {\lim  _ {x \to \infty} \left(1 + \frac {1}{x}\right) ^ {x}}{\lim  _ {x \to \infty} \left(1 - \frac {1}{x}\right) ^ {x}} = \frac {\mathrm {e}}{\mathrm {e} ^ {- 1}} = \mathrm {e} ^ {2}.
$$

注 重要极限  $\lim_{x\to 0}\frac{\sin x}{x}$  (或  $\lim_{x\to \infty}\left(1 + \frac{1}{x}\right)^x$  ) 在应用时可以用某个  $x$  的函数  $\varphi (x)$  代替  $x$ , 只要  $\varphi (x)\rightarrow 0$  (或  $\varphi (x)\rightarrow \infty$  ) 即可 (见例2.2.12和例2.2.13).

# 习题 2.2

1. 利用函数极限定义证明：

(1)  $\lim_{x\to 0}|x| = 0;$

(2)  $\lim_{x\to \infty}\frac{1 + x^3}{2x^3} = \frac{1}{2};$

(3)  $\lim_{x\to -1}\frac{x^2 - 1}{x + 1} = -2;$

(4)  $\lim_{x\to 2}\left(x^3 +1\right) = 9;$

(5)  $\lim_{x\to \infty}\frac{\arctan{x}}{x} = 0.$

2. 求下列函数在指定点的左、右极限，并讨论在这些点处是否存在极限：

(1)  $f(x) = \left\{ \begin{array}{ll} \frac{1}{1 - x}, & x < 0, \\ 2, & x = 0, \\ x, & 0 < x < 1, \\ 1, & 1 \leqslant x \leqslant 2 \end{array} \right.$  在  $x = 0,1$  处；

(2)  $f(x) = \left\{ \begin{array}{ll} \frac{3}{2x}, & 0 < x \leqslant 1, \\ x^2, & 1 < x < 2, \\ 2x, & 2 \leqslant x < 3 \end{array} \right.$  在  $x = 1, 2$  处.

3. 讨论下列极限的存在性：

(1)  $\lim_{x\to 0}\mathrm{e}^{\frac{1}{x}}$

(2)  $\lim_{x\to 0}\frac{|x|}{x};$

(3)  $\lim_{x\to 0}x\operatorname {sgn}x.$

4. 求下列极限：

(1)  $\lim_{x\to 0}\frac{x^2 - 5x + 6}{x^2 + 4x - 15};$

(2)  $\lim_{x\to 1}\frac{x^n - 1}{x^m - 1}\quad (n,m\in \mathbb{N}^+)$ ;

(3)  $\lim_{x\to 0}\frac{\sqrt{1 + x} - \sqrt{1 - x}}{x};$

(4)  $\lim_{x\to +\infty}\frac{1 + \sqrt{x}}{1 - \sqrt{x}};$

(5)  $\lim_{x\to 1}\left(\frac{1}{1 - x} -\frac{3}{1 - x^3}\right)$ ;

(6)  $\lim_{x\to 0}\frac{\sqrt{a^2 + x} - a}{x} (a > 0)$ ;

(7)  $\lim_{x\to +\infty}x\left(\sqrt{x^2 + 1} -x\right);$

(8)  $\lim_{x\to +\infty}\arcsin \left(\sqrt{x^2 + x} -x\right)$

(9)  $\lim_{x\to 0}x\left[\frac{1}{x}\right]$

(10)  $\lim_{x\to 0}\frac{x^2 - \sin x}{x + \sin x};$

(11)  $\lim_{x\to +\infty}\left(a^{x} + b^{x} + c^{x}\right)^{\frac{1}{x}}$ $(0 < a < b < c)$ .

5. 求下列极限：

(1)  $\lim_{x\to 0}\frac{\sin 3x}{\tan 5x};$

(2)  $\lim_{x\to 0}\frac{\sin x^3}{\sin^2x}$

(3)  $\lim_{x\to \frac{\pi}{2}}\frac{\cos x}{x - \frac{\pi}{2}};$

(4)  $\lim_{x\to 1}\frac{\sin(x^2 - 1)}{x - 1};$

(5)  $\lim_{x\to a}\frac{\sin^2x - \sin^2a}{x - a};$

(6)  $\lim_{x\to \infty}\left(1 + \frac{4}{x}\right)^x;$

(7)  $\lim_{x\to 0}\left(\frac{1 + x}{1 - x}\right)^{\frac{1}{x}};$

(8)  $\lim_{x\to \infty}\left(\frac{3x + 2}{3x - 1}\right)^{2x - 1};$

(9)  $\lim_{x\to 0}(1 + \tan x)^{\cot x}$ ;

(10)  $\lim_{x\to \infty}\left(\frac{x^2}{x^2 - 1}\right)^x.$

6. 证明：如果  $\lim_{x\to \infty}f(x)$  存在，则存在  $M > 0$  及  $X > 0$  ，使得当  $|x| > X$  时，  $|f(x)|\leqslant M$

7. 设  $f(x) = \left\{ \begin{array}{ll} \frac{\sin \alpha x}{x}, & x < 0, \\ 2(1 + x)^2, & x \geqslant 0, \end{array} \right.$  已知  $\lim_{x \to 0} f(x)$  存在，求  $f\left(-\frac{\pi}{4}\right)$ .

8. 已知  $\lim_{x\to \infty}\left(\frac{x - l}{x}\right)^x = 3,$  求  $l$

9. 已知  $\lim_{x\to \infty}\left(\frac{x^2 + 1}{x + 1} - ax - b\right) = 0,$  求常数  $a, b$

# 2.3 无穷小与无穷大

# 2.3.1 无穷小

极限为0的变量称为无穷小，  $x\to x_0$  时无穷小的定义如下

定义2.3.1 设函数  $f(x)$  在  $U^{\circ}(x_0;h)$  上有定义. 如果对任意给定的  $\varepsilon > 0$ , 存在  $\delta > 0$ , 当  $0 < |x - x_0| < \delta$  时, 有

$$
\left| f (x) \right| <   \varepsilon ,
$$

则称函数  $f(x)$  是  $x \to x_0$  时的无穷小

读者可类似定义  $x \to x_0^-$ ,  $x \to x_0^+$ ,  $x \to \infty$ ,  $x \to +\infty$ ,  $x \to -\infty$  时的无穷小, 对于数列  $\{x_n\}$  也可以定义  $n \to \infty$  时的无穷小.

注 无穷小是一个变量的变化过程, 不要与很小的常数混为一谈. 根据无穷小定义, 常数中只有零才是无穷小. 当提及无穷小时, 一定要指出自变量的变化过程, 这与函数极限一定要指出变化过程是一样的, 如  $y = \frac{1}{\sqrt{x}}$ , 当  $x \to +\infty$  时是无穷小; 而当  $x \to 1$  时, 就不是无穷小了. 无穷小有如下的运算性质.

定理2.3.1 (1)有限个无穷小的代数和仍是无穷小；

(2) 有限个无穷小的乘积仍是无穷小；

(3) 无穷小与有界变量的乘积仍是无穷小；

(4) 无穷小与极限不为零的变量的商仍是无穷小

证 只证明 (4), 其余留作习题

设  $\lim_{x\to x_0}f(x) = 0,\lim_{x\to x_0}g(x) = b\neq 0,b > 0,$  证明  $\lim_{x\to x_0}\frac{f(x)}{g(x)} = 0.$  根据局部保号性,存在  $\delta >0$  ，当  $x\in U^{\circ}(x_0;\delta)$  时，有  $g(x) > \frac{b}{2} >0$  ，即  $0 <   \frac{1}{g(x)} <  \frac{2}{b}$  有界．所以 $\frac{f(x)}{g(x)} = f(x)\cdot \frac{1}{g(x)}$  是无穷小与有界变量的乘积，根据(3)，  $\frac{f(x)}{g(x)}$  仍是无穷小.

定理2.3.2  $\lim_{x\to x_0}f(x) = A$  的充分必要条件是存在  $x\rightarrow x_0$  时的无穷小  $\alpha (x)$  使得

$$
f (x) = A + \alpha (x).
$$

证 必要性. 设  $\lim_{x \to x_0} f(x) = A$ , 令  $\alpha(x) = f(x) - A$ , 于是

$$
\lim  _ {x \rightarrow x _ {0}} \alpha (x) = \lim  _ {x \rightarrow x _ {0}} (f (x) - A) = \lim  _ {x \rightarrow x _ {0}} f (x) - A = 0,
$$

所以  $\alpha (x)$  是  $x\to x_0$  时的无穷小，且

$$
f (x) = A + \alpha (x).
$$

充分性. 如果  $f(x) = A + \alpha(x)$ , 而  $\lim_{x \to x_0} \alpha(x) = 0$ , 则

$$
\lim  _ {x \rightarrow x _ {0}} f (x) = A + \lim  _ {x \rightarrow x _ {0}} \alpha (x) = A.
$$

以上定理对自变量的其他变化过程都成立

注 利用定理2.3.2很容易证明极限运算法则，如乘法运算法则

设  $\lim f(x) = A, \lim g(x) = B,$  则

$$
\lim  f (x) g (x) = \lim  f (x) \lim  g (x) = A B.
$$

证 根据定理2.3.2, 有  $f(x) = A + \alpha(x)$ ,  $g(x) = B + \beta(x)$ , 其中  $\alpha(x), \beta(x)$  是同一极限过程中的无穷小. 于是  $f(x)g(x) = AB + A\beta(x) + B\alpha(x) + \alpha(x)\beta(x)$ , 所以

$$
\begin{array}{l} \lim  f (x) g (x) = A B + A \lim  \beta (x) + B \lim  \alpha (x) + \lim  \alpha (x) \beta (x) \\ = A B. \\ \end{array}
$$

例2.3.1 计算：

(1)  $\lim_{x\to +\infty}\left(\frac{1}{x^3} +\mathrm{e}^{-x}\right);$

(2)  $\lim_{x\to 0}\left(x^{2}\sin {\frac{1}{x}}\right)$

解 (1) 因为  $\lim_{x\to +\infty}\frac{1}{x^3} = 0, \lim_{x\to +\infty}\mathrm{e}^{-x} = 0,$  所以  $\lim_{x\to +\infty}\left(\frac{1}{x^3} +\mathrm{e}^{-x}\right) = 0.$

(2) 因为  $\lim_{x \to 0} x^2 = 0$ , 而  $\sin \frac{1}{x}$  在  $U^\circ(0;1)$  中有界, 所以

$$
\lim  _ {x \rightarrow 0} \left(x ^ {2} \sin \frac {1}{x}\right) = 0.
$$

同理，  $\lim_{x\to 0^{+}}\left(x^{k}\sin \frac{1}{x}\right) = 0,\lim_{x\to 0^{+}}\left(x^{k}\cos \frac{1}{x}\right) = 0(k > 0).$

# 2.3.2 无穷大

在2.1节数列的极限中已经给出过数列趋于无穷大的定义

定义2.3.2 设函数  $f(x)$  在  $U^{\circ}(x_0;h)$  中有定义。如果对于任意正数  $M$ ，存在  $\delta > 0$ ，使当  $0 < |x - x_0| < \delta$  时，有

$$
\left| f (x) \right| > M,
$$

则称函数  $f(x)$  是  $x \to x_0$  时的无穷大, 或称当  $x \to x_0$  时  $f(x)$  的极限是无穷大. 记为

$$
\lim  _ {x \rightarrow x _ {0}} f (x) = \infty .
$$

记号  $\lim_{x\to x_0}f(x) = \infty$  只是为了表达方便, 并不是说  $x\rightarrow x_0$  时  $f(x)$  的极限存在.

类似地可以给出  $x \to x_0$  时,  $f(x)$  趋于正无穷大和负无穷大的定义, 还可以给出  $x \to \infty$  时各类无穷大的定义. 这些定义请读者自己完成.

定理2.3.3(无穷大与无穷小的关系）在自变量的同一变化过程中，如果  $f(x)$  是无穷大，则  $\frac{1}{f(x)}$  是无穷小；反之，如果  $f(x)$  是无穷小，且  $f(x)\neq 0$  ，则  $\frac{1}{f(x)}$  是无穷大.

定理2.3.3的证明略. 定理2.3.3表达的思想十分明确, 无限增大的量倒过来放在分母上自然无限接近于0.

例2.3.2 证明  $\lim_{x\to -1}\frac{1}{1 + x} = \infty$

证 任给  $M > 0$ , 要使  $\left|\frac{1}{1 + x}\right| > M$ , 只要  $|1 + x| < \frac{1}{M}$ . 于是取  $\delta = \frac{1}{M}$ , 当  $0 < |x - (-1)| = |x + 1| < \delta$  时, 有

$$
\left| \frac {1}{1 + x} \right| > \frac {1}{\delta} = M,
$$

所以  $\lim_{x\to -1}\frac{1}{1 + x} = \infty .$

例2.3.3 求  $\lim_{x\to \infty}\frac{a_0x^n + a_1x^{n - 1} + \cdots + a_n}{b_0x^m + b_1x^{m - 1} + \cdots + b_m}$  其中  $a_0\neq 0,b_0\neq 0,n,m\in \mathbb{N}^+$

解 若  $n = m$  ，用  $x^n$  同除分子、分母，则

$$
\lim  _ {x \rightarrow \infty} \frac {a _ {0} x ^ {n} + a _ {1} x ^ {n - 1} + \cdots + a _ {n}}{b _ {0} x ^ {n} + b _ {1} x ^ {n - 1} + \cdots + b _ {m}} = \lim  _ {x \rightarrow \infty} \frac {a _ {0} + a _ {1} \frac {1}{x} + \cdots + a _ {n} \frac {1}{x ^ {n}}}{b _ {0} + b _ {1} \frac {1}{x} + \cdots + b _ {m} \frac {1}{x ^ {m}}} = \frac {a _ {0}}{b _ {0}};
$$

若  $n < m$  ，用  $x^{m}$  同除分子、分母，则

$$
\begin{array}{l} \lim  _ {x \rightarrow \infty} \frac {a _ {0} x ^ {n} + a _ {1} x ^ {n - 1} + \cdots + a _ {n}}{b _ {0} x ^ {m} + b _ {1} x ^ {m - 1} + \cdots + b _ {m}} = \lim  _ {x \rightarrow \infty} \frac {a _ {0} \frac {1}{x ^ {m - n}} + a _ {1} \frac {1}{x ^ {m - n + 1}} + \cdots + a _ {n} \frac {1}{x ^ {m}}}{b _ {0} + b _ {1} \frac {1}{x} + \cdots + b _ {m} \frac {1}{x ^ {m}}} \\ = \frac {a _ {0} \lim  _ {x \rightarrow \infty} \frac {1}{x ^ {m - n}} + a _ {1} \lim  _ {x \rightarrow \infty} \frac {1}{x ^ {m - n + 1}} + \cdots + a _ {n} \lim  _ {x \rightarrow \infty} \frac {1}{x ^ {m}}}{b _ {0} + b _ {1} \lim  _ {x \rightarrow \infty} \frac {1}{x} + \cdots + b _ {m} \lim  _ {x \rightarrow \infty} \frac {1}{x ^ {m}}} = \frac {0}{b _ {0}} = 0; \\ \end{array}
$$

若  $n > m$  ，由于  $\lim_{x\to \infty}\frac{b_0x^m + b_1x^{m - 1} + \cdots + b_m}{a_0x^n + a_1x^{n - 1} + \cdots + a_n} = 0,$  根据定理2.3.3,得

$$
\lim  _ {x \rightarrow \infty} \frac {a _ {0} x ^ {n} + a _ {1} x ^ {n - 1} + \cdots + a _ {n}}{b _ {0} x ^ {m} + b _ {1} x ^ {m - 1} + \cdots + b _ {m}} = \infty .
$$

注意无穷大与无界的区别, 无穷大一定是无界函数, 而无界函数不一定是无穷大 (见习题2.3的第8题).

# 2.3.3 无穷小的比较

先看一个例子, 当  $x \to 0$  时,  $x, \sin 2x, \sqrt[3]{x}, x^2$  都是无穷小, 但却有

$$
\lim  _ {x \rightarrow 0} \frac {\sin 2 x}{x} = 2, \quad \lim  _ {x \rightarrow 0} \frac {x ^ {2}}{x} = 0, \quad \lim  _ {x \rightarrow 0} \frac {\sqrt [ 3 ]{x}}{x} = \infty .
$$

可以看出, 虽然都是无穷小, 但是趋于0的速度有快有慢, 甚至相差很大, 所以对无穷小的量级要建立一个评判法则.

定义2.3.3 设  $\alpha(x), \beta(x)$  是同一自变量变化过程中的无穷小, 并且  $\lim_{\beta(x)} \frac{\alpha(x)}{\beta(x)}$  也是这个过程中的极限.

(1) 如果  $\lim_{\beta(x)} \frac{\alpha(x)}{\beta(x)} = 0$ ，则称  $\alpha(x)$  是比  $\beta(x)$  高阶的无穷小，记作  $\alpha(x) = o(\beta(x))$ ；

(2) 如果  $\lim_{\beta(x)} \frac{\alpha(x)}{\beta(x)} = l \neq 0$ ，称  $\alpha(x)$  是与  $\beta(x)$  同阶的无穷小；特别当  $l = 1$  时，称  $\alpha(x)$  是与  $\beta(x)$  等价的无穷小，记作  $\alpha(x) \sim \beta(x)$ ；

(3) 如果  $\lim_{\beta^{k}(x)} \frac{\alpha(x)}{\beta^{k}(x)} = l \neq 0 (k > 0)$ , 则称  $\alpha(x)$  是关于  $\beta(x)$  的  $k$  阶无穷小;

(4) 如果  $\lim_{x \to +\infty} \frac{\alpha(x)}{\beta(x)} = \infty$ ，则称  $\alpha(x)$  是比  $\beta(x)$  低阶的无穷小；

(5)  $\alpha(x)$  是比  $\beta(x)$  高阶的无穷小等价于  $\beta(x)$  是比  $\alpha(x)$  低阶的无穷小.

注 对具体的无穷小进行比较时, 需要指出自变量的变化过程

于是, 当  $x \to 0$  时,  $x^2$  是比  $x$  高阶的无穷小, 而  $x$  是比  $\sqrt[3]{x}$  高阶的无穷小. 由于  $\lim_{x \to 0} \frac{x^2}{\left(\sqrt[3]{x}\right)^6} = 1$ , 所以  $x^2$  是关于  $\sqrt[3]{x}$  的 6 阶无穷小.

根据前面已知的极限，可以得到下面等价无穷小：

$$
x \sim \sin x (x \to 0), \quad x \sim \tan x (x \to 0), \quad 1 - \cos x \sim \frac {1}{2} x ^ {2} (x \to 0).
$$

例2.3.4 证明当  $x \to 0$  时,  $(1)x \sim \arcsin x$ ;  $(2)x \sim \ln(1 + x)$ ;  $(3)x \sim \mathrm{e}^x - 1$ .

证 (1) 令  $y = \arcsin x$ , 则  $x = \sin y$ , 且  $x \to 0$  时,  $y \to 0$ . 于是

$$
\lim  _ {x \rightarrow 0} \frac {\arcsin x}{x} = \lim  _ {y \rightarrow 0} \frac {y}{\sin y} = 1,
$$

所以  $x \sim \arcsin x$ .

(2) 根据复合函数的极限运算法则, 有

$$
\lim  _ {x \rightarrow 0} \frac {\ln (1 + x)}{x} = \lim  _ {x \rightarrow 0} \left(\ln (1 + x) ^ {\frac {1}{x}}\right) = \ln e = 1,
$$

所以  $x \sim \ln (1 + x)$

(3) 令  $\mathrm{e}^x - 1 = y, x = \ln(y + 1)$ , 当  $x \to 0$  时,  $y \to 0$ . 于是

$$
\lim  _ {x \to 0} \frac {\mathrm {e} ^ {x} - 1}{x} = \lim  _ {y \to 0} \frac {y}{\ln (1 + y)} = \lim  _ {y \to 0} \frac {1}{\ln (1 + y) ^ {\frac {1}{y}}} = 1,
$$

所以  $x\sim \mathrm{e}^x -1$

前面这些基本的等价无穷小非常有用, 请务必记住

另外, 上述等价无穷小中的  $x$  也可以换成某个  $x$  的函数  $\varphi(x)$ , 只要在变化过程中  $\varphi(x) \to 0$  即可, 于是有

$$
\sqrt {x} \sim \sin \sqrt {x} (x \rightarrow 0), \quad x ^ {2} \sim \mathrm {e} ^ {x ^ {2}} - 1 (x \rightarrow 0), \dots
$$

定理2.3.4 设  $\alpha, \alpha_{1}, \beta, \beta_{1}$  都是同一自变量变化过程中的无穷小，且  $\alpha \sim \alpha_{1}, \beta \sim \beta_{1}, \lim_{\beta \to 0} \frac{\alpha_{1}}{\beta_{1}}$  存在，则

$$
\lim  \frac {\alpha}{\beta} = \lim  \frac {\alpha_ {1}}{\beta_ {1}}.
$$

证 因为  $\frac{\alpha}{\beta} = \frac{\alpha}{\alpha_1}\frac{\alpha_1}{\beta_1}\frac{\beta_1}{\beta}$ , 右边三式极限都存在, 所以

$$
\lim  \frac {\alpha}{\beta} = \lim  \frac {\alpha}{\alpha_ {1}} \cdot \lim  \frac {\alpha_ {1}}{\beta_ {1}} \cdot \lim  \frac {\beta_ {1}}{\beta} = \lim  \frac {\alpha_ {1}}{\beta_ {1}}.
$$

这个定理的好处是在求商的极限时，分子、分母中的无穷小因子都可以用相对简单的等价无穷小进行替换，以简化求极限的过程.请看下面例子.

例2.3.5 计算：

(1)  $\lim_{x\to 0^{+}}\frac{\left(x^{3} + x^{\frac{5}{2}}\right)\sqrt{\sin 2x}}{\tan^{3}x}$

(2)  $\lim_{x\to 0}\frac{\sin x(\mathrm{e}^{-x^2} - 1)}{x^2\ln(1 - 2x)};$

(3)  $\lim_{x\to 0}\frac{\tan{x} - \sin{x}}{x^3}$

解 (1) 因为  $\sin 2x \sim 2x, \tan^3 x \sim x^3$ , 所以

$$
\begin{array}{l} \lim  _ {x \rightarrow 0 ^ {+}} \frac {\left(x ^ {3} + x ^ {\frac {5}{2}}\right) \sqrt {\sin 2 x}}{\tan^ {3} x} = \lim  _ {x \rightarrow 0 ^ {+}} \frac {\left(x ^ {3} + x ^ {\frac {5}{2}}\right) \sqrt {2 x}}{x ^ {3}} \\ = \lim  _ {x \rightarrow 0 ^ {+}} \frac {x ^ {3} \sqrt {2 x}}{x ^ {3}} + \lim  _ {x \rightarrow 0 ^ {+}} \sqrt {2} \frac {x ^ {3}}{x ^ {3}} \\ = \sqrt {2}; \\ \end{array}
$$

(2) 因为  $\sin x(\mathrm{e}^{-x^2} - 1) \sim \sin x(-x^2) \sim -x^3$ ,  $x^2 \ln (1 - 2x) \sim -2x^3$ , 所以

$$
\lim  _ {x \rightarrow 0} \frac {\sin x \left(\mathrm {e} ^ {- x ^ {2}} - 1\right)}{x ^ {2} \ln (1 - 2 x)} = \lim  _ {x \rightarrow 0} \frac {- x ^ {3}}{- 2 x ^ {3}} = \frac {1}{2};
$$

(3) 这里我们不能直接用  $x$  代替分子上的  $\sin x$  和  $\tan x$ , 不然就会产生以下错误的结论:  $\tan x = \sin x, x = x$ .

$$
\lim  _ {x \rightarrow 0} \frac {\tan x - \sin x}{x ^ {3}} = \lim  _ {x \rightarrow 0} \frac {x - x}{x ^ {3}} = 0.
$$

这是由于当  $x \to 0$  时,  $\tan x - \sin x$  与  $x - x = 0$  不是等价的无穷小. 正确求法如下:

$$
\lim  _ {x \rightarrow 0} \frac {\tan x - \sin x}{x ^ {3}} = \lim  _ {x \rightarrow 0} \frac {\sin x (1 - \cos x)}{x ^ {3} \cos x} = \lim  _ {x \rightarrow 0} \frac {x \cdot \frac {1}{2} x ^ {2}}{x ^ {3} \cos x} = \frac {1}{2}.
$$

(用  $x$  代替分子中的等价无穷小因子  $\sin x$ , 用  $\frac{1}{2} x^2$  代替等价无穷小因子  $1 - \cos x$ .) 最后请注意, 无穷小的比较并不是任何时候都可以进行的, 如  $x \to 0$  时,  $x \sin \frac{1}{x}$ $x$  都是无穷小, 而进行比较则不行, 因为  $\frac{x \sin \frac{1}{x}}{x} = \sin \frac{1}{x}$ , 当  $x \to 0$  时极限不存在!

# 习题 2.3

1. 以下论证是否正确，为什么？

(1) 两个无穷大的和仍是无穷大；

(2) 两个无穷小的商仍是无穷小；

(3) 无穷大与无穷小的乘积仍是无穷大；

(4) 有界量与无穷大的乘积仍是无穷大

2. 给出下列定义：

(1)  $x \to x_0^-$  时,  $f(x)$  为无穷小;

(2)  $x \to \infty$  时,  $f(x)$  为正无穷大;

(3)  $x \to -\infty$  时,  $f(x)$  为无穷小.

3. 证明：如果  $\lim_{x\to \infty}f(x) = \infty$  ，则  $\lim_{x\to \infty}\frac{1}{f(x)} = 0.$

4. 试比较  $\alpha(x)$  和  $\beta(x)$  的阶：

(1)  $\alpha(x) = x^3 + 10x$ ,  $\beta(x) = x^4 (x \to 0)$ ;

(2)  $\alpha(x) = \frac{1 - x}{1 + x}, \quad \beta(x) = 1 - \sqrt{x} (x \to 1)$ ;

(3)  $\alpha(x) = (1 - \cos x)^2$ ,  $\beta(x) = \sin^2 x (x \to 0)$ ;

(4)  $\alpha(x) = \frac{1}{1 - \sqrt{x}}$ ,  $\beta(x) = \frac{1 + \sqrt{x}}{1 - x} (x \to 1)$ .

5. 当  $x \to 0$  时, 求下列无穷小关于  $x$  的阶:

(1)  $x^{3} + x^{5}$

(2)  $\sqrt{1 + x} -\sqrt{1 - x};$

(3)  $\tan x - \sin x$

(4)  $x^{2}\ln^{\frac{2}{3}}(1 + x)$

6. 求下列极限：

(1)  $\lim_{x\to 0}\frac{x^2\cos{\frac{1}{x}}}{\sin{2x}};$

(2)  $\lim_{x\to 0}\frac{\sin 5x + x^2}{\tan 7x};$

(3)  $\lim_{x\to 0^{+}}\frac{\sqrt{15x + x^2} - 1}{\sin 3x};$

(4)  $\lim_{x\to 0}\frac{x^2\sin^3x}{(\arctan x)^2(1 - \cos x)};$

(5)  $\lim_{x\to 0}\frac{\left(\sqrt{1 + \tan x} - 1\right)\left(\sqrt{1 + x} - 1\right)}{2x\sin{x}}.$

7. 设  $\alpha, \beta$  都是  $x \to x_0$  时的无穷小, 证明当  $x \to x_0$  时,  $\alpha \sim \beta$  的充分必要条件是  $\beta - \alpha = o(\alpha)$ .

8. 证明：函数  $f(x) = x \cos x$  在  $(- \infty, + \infty)$  内无界，但当  $x \to +\infty$  时， $f(x)$  不是无穷大。

# 2.4 连续函数

# 2.4.1 函数的连续性

函数是微积分学的基础, 因此必须对函数的各种性质进行讨论, 函数的最重要的一个性质就是连续性.

从直观上看, 自然界中的现象如气温的变化、植物的生长、动物的运动都是连续变化的, 连续反映在函数的图形上就是一条连续不断的曲线, 反映在变量上就是当自变量变化很小时, 函数值的变化也很小. 为了更好地反映出函数的连续性, 用两种方法给出函数连续的定义.

定义2.4.1 设函数  $f(x)$  在  $U(x_0;h)$  上有定义，如果

$$
\lim  _ {x \rightarrow x _ {0}} f (x) = f (x _ {0}),
$$

则称函数  $f(x)$  在点  $x_0$  连续，并称点  $x_0$  为  $f(x)$  的连续点

这个定义很直观：连续就是当自变量  $x$  趋于  $x_0$  时，函数  $f(x)$  的极限就是函数在  $x_0$  处的函数值  $f(x_0)$

在讨论  $f(x)$  在  $\pmb{x}$  处的连续性时，  $f(x)$  在  $x_0$  处一定要有定义，这与函数的极限有很大的区别.

连续性还可以从变量上理解. 首先给出变量增量的概念. 设有变量  $u$ , 当  $u$  由初值  $u_{1}$  变到终值  $u_{2}$  时, 称两者之间的差  $u_{2} - u_{1}$  为变量  $u$  的增量, 记为  $\Delta u$ , 即

$$
\Delta u = u _ {2} - u _ {1}.
$$

用  $\Delta x$  记自变量在  $x_0$  处的增量, 即

$$
\Delta x = x - x _ {0},
$$

用  $\Delta y$  记函数值在  $x_0$  处相应的增量, 即

$$
\Delta y = f (x) - f \left(x _ {0}\right) = f \left(x _ {0} + \Delta x\right) - f \left(x _ {0}\right).
$$

于是函数在  $x_0$  处连续又可以有如下定义

定义2.4.1' 设函数  $f(x)$  在  $U(x_0;h)$  上有定义,  $\Delta y = f(x_0 + \Delta x) - f(x_0)$ . 如果

$$
\lim  _ {\Delta x \rightarrow 0} \Delta y = 0,
$$

则称函数  $f(x)$  在点  $\pmb{x_0}$  连续

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/6e56c337097e564ba91c30a8b9f6519f61c96147d4383d6ed8639ccfbff4dbb8.jpg)



图2.9


显然  $\Delta x\to 0$  等价于  $x\rightarrow x_0$  ，而  $\Delta y\to 0$  等价于  $f(x)\to f(x_0)$  ，但这里用增量来描述连续性更能说明“连续”这一概念的本质：连续就是自变量变化很小时，函数值的变化也很小(图2.9).

连续也可以用  $\varepsilon -\delta$  来定义

定义2.4.2 设函数  $f(x)$  在  $U(x_0;h)$  上有定义，如果对于任意给定的  $\varepsilon > 0$  ，存在  $\delta >$

$0(\delta \leqslant h)$  ，使当  $|x - x_0| <   \delta$  时，有

$$
\left| f (x) - f \left(x _ {0}\right) \right| <   \varepsilon ,
$$

则称函数  $f(x)$  在点  $\pmb{x_0}$  连续

定义2.4.3 设函数在区间  $[x_0, x_0 + h)$  (或  $(x_0 - h, x_0]$ ) 上有定义，如果

$$
\lim  _ {x \to x _ {0} ^ {+}} f (x) = f (x _ {0})   (\text {或} \lim  _ {x \to x _ {0} ^ {-}} f (x) = f (x _ {0})),
$$

则称函数  $f(x)$  在点  $x_0$  右连续 (或左连续).

根据极限与左、右极限的关系，有如下定理

定理2.4.1 函数  $f(x)$  在  $x_0$  处连续的充分必要条件是：函数  $f(x)$  在  $x_0$  处既左连续又右连续。

例2.4.1 证明多项式  $p(x) = a_0x^n +a_1x^{n - 1} + \dots +a_n$  在任意实数  $x_0$  处连续证因为

$$
\begin{array}{l} \lim  _ {x \rightarrow x _ {0}} p (x) = \lim  _ {x \rightarrow x _ {0}} \left(a _ {0} x ^ {n} + a _ {1} x ^ {n - 1} + \dots + a _ {n}\right) \\ = a _ {0} \lim  _ {x \rightarrow x _ {0}} x ^ {n} + a _ {1} \lim  _ {x \rightarrow x _ {0}} x ^ {n - 1} + \dots + a _ {n} \\ = a _ {0} x _ {0} ^ {n} + a _ {1} x _ {0} ^ {n - 1} + \dots + a _ {n} \\ = p (x _ {0}), \\ \end{array}
$$

所以多项式  $p(x) = a_0x^n +a_1x^{n - 1} + \dots +a_n$  在任意实数  $x_0$  处连续

根据2.2节的例2.2.5,知  $y = \sqrt{x}$  对任意实数  $x_0\geqslant 0$  都连续

例2.4.2 有理函数  $R(x) = \frac{P(x)}{Q(x)} (P(x), Q(x)$  是多项式)，在任何使  $Q(x_0) \neq 0$  的实数  $x_0$  处，有  $\lim_{x \to x_0} R(x) = R(x_0)$ .

例2.4.3 根据  $|\sin x| \leqslant |x|$ , 有

$$
\left| \sin x - \sin x _ {0} \right| = \left| 2 \sin \frac {x - x _ {0}}{2} \cos \frac {x + x _ {0}}{2} \right| \leqslant | x - x _ {0} |,
$$

所以  $\lim_{x\to x_0}\sin x = \sin x_0.$

同理  $\lim_{x\to x_0}\cos x = \cos x_0.$

所以  $\sin x, \cos x$  在任何实数  $x_0$  处连续

当我们仔细研究定义2.4.1之后，可以说函数在  $x_0$  处连续的本质就是：极限运算  $\lim_{x\to x_0}$  与函数运算  $f$  可交换，即

$$
\lim  _ {x \rightarrow x _ {0}} f (x) = f (\lim  _ {x \rightarrow x _ {0}} x) = f (x _ {0}).
$$

例2.4.4 讨论函数在指定点的连续性

(1)  $f(x) = |x|$ ，在  $x = 0$  处； (2)  $f(x) = \frac{x^2 - 1}{x - 1}$ ，在  $x = 1$  处.

解 (1) 因为  $||x|| \leqslant |x|$ , 所以  $\lim_{x \to 0} |x| = 0 = f(0)$ , 即  $y = |x|$  在  $x = 0$  处连续.

(2) 虽然  $\lim_{x \to 1} \frac{x^2 - 1}{x - 1} = \lim_{x \to 1} (x + 1) = 2$ , 但是  $f(x)$  在  $x = 1$  处无定义, 所以  $f(x)$  在  $x = 1$  处不连续.

如果函数  $f(x)$  在某区间的每一点都连续, 就称  $f(x)$  在该区间上连续, 或称  $f(x)$  是该区间上的连续函数. 如果该区间包含了端点, 则函数连续在左端点是指右连续, 在右端点是指左连续.

当函数  $f(x)$  的定义域由一些区间组成, 且在这些区间上都连续, 就称  $f(x)$  在其定义域上连续, 或称  $f(x)$  是连续函数. 由前面例子可知  $P(x), R(x), \sin x, \cos x$  都是连续函数.

# 2.4.2 间断点及其分类

函数不连续就是函数的图形曲线有间断, 仔细分析  $f(x)$  在  $x_0$  处不连续的原因有3种: 第一,  $f(x)$  在  $x_0$  处没有定义; 第二, 极限  $\lim_{x \to x_0} f(x)$  不存在; 第三, 极限  $\lim_{x \to x_0} f(x)$  虽然存在, 但不等于  $f(x_0)$ . 上面三条中只要满足其中一条, 就称  $f(x)$  在  $x_0$  处间断, 或称  $x_0$  是  $f(x)$  的间断点.

根据间断的原因，函数  $f(x)$  的间断点可以分成以下几种类型：

(1) 如果  $f(x_0 + 0), f(x_0 - 0)$  都存在, 则称点  $x_0$  是函数  $f(x)$  的第一类间断点;

(2) 如果  $f(x_0 + 0), f(x_0 - 0)$  中至少有一个不存在, 则称点  $x_0$  是函数  $f(x)$  的第二类间断点.

第一类间断点根据不同的情况, 又可以分为可去间断点  $(\lim_{x \to x_0} f(x))$  存在, 但不等于  $f(x_0)$ , 或  $f(x)$  在  $x_0$  处没有定义) 和跳跃间断点  $(f(x_0 + 0) \neq f(x_0 - 0))$ . 可去间断点, 顾名思义就是通过重新定义  $f(x)$  在点  $x_0$  的值, 即  $f(x_0) = \lim_{x \to x_0} f(x)$ , 就可使  $f(x)$  在  $x_0$  处连续的间断点.

例2.4.5 讨论下列函数的间断点

(1)  $f(x) = \operatorname{sgn}x$ ;

(2)  $f(x) = x\sin \frac{1}{x}$

(3)  $f(x) = \frac{1}{x}$ ;

(4)  $f(x) = \left\{ \begin{array}{ll}\sin \frac{1}{x}, & x\neq 0,\\ 0, & x = 0. \end{array} \right.$

解 (1)  $f(x) = \operatorname{sgn}x = \left\{ \begin{array}{ll} -1, & x < 0, \\ 0, & x = 0, \\ 1, & x > 0, \end{array} \right.$  由于  $f(0 + 0) = 1, f(0 - 0) = -1,$  所以  $x = 0$  是  $\operatorname{sgn}x$  的第一类间断点（跳跃间断点）.

(2)  $f(x) = x \sin \frac{1}{x}$  在  $x = 0$  处无定义, 但  $\lim_{x \to 0} x \sin \frac{1}{x} = 0$ , 故  $x = 0$  是  $f(x) = x \sin \frac{1}{x}$  的可去间断点. 只要定义  $f(x) = 0$ , 即

$$
f (x) = {\left\{ \begin{array}{l l} x \sin {\frac {1}{x}}, & x \neq 0, \\ 0, & x = 0, \end{array} \right.}
$$

就可以使  $f(x)$  在  $x = 0$  连续了.

(3)  $f(x) = \frac{1}{x}$  在  $x = 0$  处无定义, 且  $\lim_{x \to 0} \frac{1}{x} = \infty$ , 所以是第二类间断点, 称之为无穷间断点 (图 2.10).

(4) 由于  $\lim_{x \to 0} \sin \frac{1}{x}$  不存在,  $x = 0$  是  $f(x) = \sin \frac{1}{x}$  的第二类间断点. 由于当  $x \to 0$  时,  $f(x) = \sin \frac{1}{x}$  的值始终在 1 和 -1 之间振动, 故称之为振荡间断点(图2.7).

跳跃间断点经常在分段函数中出现, 而可去间断点大多出现在分式函数或分母中有自变量的函数中.

# 2.4.3 连续函数的运算和初等函数的连续性

根据函数极限的运算法则，可以相应地得到连续函数的运算法则

定理2.4.2 设函数  $f(x), g(x)$  都在点  $x_0$  连续, 则  $f(x) \pm g(x), f(x)g(x)$  和  $\frac{f(x)}{g(x)} (g(x) \neq 0)$  在点  $x_0$  也连续.

由于  $\sin x, \cos x$  在  $(- \infty, + \infty)$  上连续，所以  $\tan x = \frac{\sin x}{\cos x}, \cot x = \frac{\cos x}{\sin x}, \sec x = \frac{1}{\cos x}, \csc x = \frac{1}{\sin x}$  在它们相应的定义域上连续.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/2d33178b969da8ef50ce1886d02a3ef5676ec79073c11c6120bf5b8eb46179ff.jpg)



图2.10


定理2.4.3 设函数  $y = f(x)$  是区间  $I$  上严格单调增加(或减少)的连续函数, 则其反函数

$y = f^{-1}(x)$  是区间  $J = f(I)$  上严格单调增加 (或减少) 的连续函数.

可以证明, 指数函数  $a^x (a > 0, a \neq 1)$  对于每个实数  $x$  都有定义, 在  $(- \infty, +\infty)$  上连续且单调, 值域为  $(0, +\infty)$ . 所以指数函数的反函数——对数函数  $\log_a x (a > 0, a \neq 1)$  在  $(0, +\infty)$  上单调且连续. 由此可知

$$
\lim  _ {x \to x _ {0}} \ln x = \ln (\lim  _ {x \to x _ {0}} x) = \ln (x _ {0}), \quad x _ {0} > 0,
$$

$$
\lim  _ {x \rightarrow x _ {0}} e ^ {x} = e ^ {\lim  _ {x \rightarrow x _ {0}} x} = e ^ {x _ {0}}, \quad x _ {0} \in \mathbb {R}.
$$

在证明  $\ln (1 + x)\sim x(x\to 0)$  时，曾经用了以上性质，即

$$
\lim  _ {x \rightarrow 0} \frac {\ln (1 + x)}{x} = \lim  _ {x \rightarrow 0} \ln (1 + x) ^ {\frac {1}{x}} = \ln \left[ \lim  _ {x \rightarrow 0} (1 + x) ^ {\frac {1}{x}} \right] = \ln e = 1.
$$

例2.4.6 银行要对存、贷款计算利息, 计息方法有多种, 复利计息方法最为常见. 所谓复利计息法, 就是每个计息期满后, 随后的计息期将前一计息期得到的计息加上原有本金一起作为本次计息期的本金. 如每年计息一次, 年利率为  $r$ , 本金  $A$  连续  $n$  年存款的到期本金和利息之和为

$$
S = A (1 + r) ^ {n}. \tag {2.4.1}
$$

如果每年不是计息一次, 而是计息  $t$  次, 则每次计息期的利率是  $\frac{r}{t}$ , 这样公式 (2.4.1) 就变成

$$
S = A \left[ \left(1 + \frac {r}{t}\right) ^ {t} \right] ^ {n}.
$$

当  $t$  趋于无穷大时，就得到连续复利公式为

$$
\begin{array}{l} S = A \lim  _ {t \rightarrow \infty} \left[\left(1 + \frac {r}{t}\right) ^ {t} \right] ^ {n} = A \lim  _ {t \rightarrow \infty} \left[\left(1 + \frac {r}{t}\right) ^ {\frac {t}{r}} \right] ^ {r n} = A \left[ \lim  _ {t \rightarrow \infty} \left(1 + \frac {r}{t}\right) ^ {\frac {t}{r}} \right] ^ {r n} \\ = A \mathrm {e} ^ {r n}. \tag {2.4.2} \\ \end{array}
$$

例2.4.7 细菌繁殖问题。由实验知，某种细菌繁殖的速度在培养基充足等条件满足时与当时已有的数量  $A_0$  成正比，即  $V = kA_0 (k > 0$  为比例常数)。下面来计算经过时间  $t$  后细菌的数量  $S$ 。

如果细菌繁殖速度  $V$  是常数, 那么细菌数量  $S$  就是时间  $t$  的一次函数:  $S = V t = k A_{0} t$ . 但是现在  $V$  不是常数, 与细菌数量有关. 为了计算出  $t$  时的数量, 首先将时间间隔  $[0, t]$  进行  $n$  等分. 由于细菌的繁殖是连续的, 在很短的时间内数量变化很小, 繁殖速度可近似看作不变, 所以在第一段时间  $\left[0, \frac{t}{n}\right]$  内细菌繁殖的数量为  $k A_{0} \frac{t}{n}$ . 因此第一段时间末细菌的数量为  $S_{1} = A_{0} + A_{0} k \frac{t}{n} = A_{0} \left(1 + k \frac{t}{n}\right)$ ; 同样, 第二段时间末细菌的数量为  $S_{2} = A_{0} \left(1 + k \frac{t}{n}\right)^{2}; \cdots$ . 依次类推, 到最后一段时间末细菌的数量为  $S_{n} = A_{0} \left(1 + k \frac{t}{n}\right)^{n}$ .

这是一个近似值, 因为假设在每一小段时间  $\left[\frac{i - 1}{n} t, \frac{i}{n} t\right] (i = 1,2,\dots,n)$  内细菌繁殖的速度不变 (同时还假设了各小段时间内只繁殖一次). 当小区间分得越来越细 (即  $n \to \infty$ ) 时, 就得到经过时间  $t$  后细菌总数的精确值:

$$
\lim  _ {n \rightarrow \infty} A _ {0} \left(1 + k \frac {t}{n}\right) ^ {n} = A _ {0} \lim  _ {n \rightarrow \infty} \left[\left(1 + \frac {k t}{n}\right) ^ {\frac {n}{k t}} \right] ^ {k t} = A _ {0} e ^ {k t}.
$$

这个结论与例2.4.6中的连续复利公式是一样的. 这绝不是偶然的, 现实世界中不少事物的生长规律都服从这个模型, 所以也称  $y = Ae^{kt}$  为生长函数

上面两例说明, 称以  $\mathbf{e}$  为底的对数为“自然对数”是自然的.

例2.4.8  $y = \sin x$  在  $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$  上严格单调增加且连续, 于是  $y = \arcsin x$  在  $[-1,1]$  上是严格单调增加的连续函数. 同理  $\arccos x, \arctan x, \operatorname{arc cot} x$  在各自的定义域上也连续.

定理2.4.4 设函数  $u = g(x)$  在  $x \to x_0$  时有极限  $u_0$ , 即  $\lim_{x \to x_0} g(x) = u_0$ , 函数  $y = f(u)$  在  $u = u_0$  处连续, 则复合函数  $y = f(g(x))$  在  $x \to x_0$  时的极限为  $f(u_0)$ , 即

$$
\lim  _ {x \rightarrow x _ {0}} f (g (x)) = f (u _ {0}) = f \left(\lim  _ {x \rightarrow x _ {0}} g (x)\right).
$$

特别当  $u = g(x)$  在  $x_0$  处连续,  $y = f(u)$  在点  $u_0 = g(x_0)$  处连续时, 复合函数  $y = f(g(x))$  在点  $x_0$  处连续.

证 仔细体会函数连续的概念, 就会发现函数连续的本质是极限运算与函数运算可以交换, 所以有

$$
\lim  _ {x \rightarrow x _ {0}} f (g (x)) = f (\lim  _ {x \rightarrow x _ {0}} g (x)) = f (u _ {0}).
$$

下面进行证明

设  $u = g(x)$  在点  $x_0$  处连续,  $y = f(u)$  在点  $u_0 = g(x_0)$  处连续, 要证  $y = f(g(x))$  在点  $x_0$  处连续.

对于任意  $\varepsilon > 0$ ，由  $y = f(u)$  在  $u_0$  连续，存在  $\eta > 0$ ，当  $|u - u_0| < \eta$  时，有

$$
\left| f (u) - f \left(u _ {0}\right) \right| <   \varepsilon . \tag {2.4.3}
$$

对上述  $\eta > 0$ , 由  $u = g(x)$  在  $x_0$  连续, 存在  $\delta > 0$ , 当  $|x - x_0| < \delta$  时, 有

$$
\left| g (x) - g \left(x _ {0}\right) \right| = \left| u - u _ {0} \right| <   \eta . \tag {2.4.4}
$$

综上所述, 对任意  $\varepsilon > 0$ , 存在  $\delta > 0$ , 当  $|x - x_0| < \delta$  时, 有 (2.4.4) 式成立, 从而 (2.4.3) 式成立, 即

$$
\left| f (g (x)) - f (g \left(x _ {0}\right)) \right| = \left| f (u) - f \left(u _ {0}\right) \right| <   \varepsilon ,
$$

即

$$
\lim  _ {x \rightarrow x _ {0}} f (g (x)) = f (u _ {0}) = f \left(\lim  _ {x \rightarrow x _ {0}} g (x)\right).
$$

定理2.4.4说明如果复合函数中的每一层函数都是连续函数，求极限运算可以与函数运算层层交换

例2.4.9 计算下列极限：

(1)  $\lim_{x\to 0}\cos (1 + x)^{\frac{1}{x}};$

(2)  $\lim_{x\to 0}\frac{(1 + x)^{b} - 1}{x}$ .

解 (1)  $\lim_{x\to 0}\cos (1 + x)^{\frac{1}{x}} = \cos \lim_{x\to 0}(1 + x)^{\frac{1}{x}} = \cos e;$

(2) 令  $t = (1 + x)^{b} - 1$ , 则  $b \ln (1 + x) = \ln (1 + t)$ , 且当  $x \to 0$  时,  $t \to 0$ , 所以

$$
\lim  _ {x \rightarrow 0} \frac {(1 + x) ^ {b} - 1}{x} = \lim  _ {x \rightarrow 0} \frac {b \ln (1 + x)}{x} \cdot \lim  _ {t \rightarrow 0} \frac {t}{\ln (1 + t)} = b,
$$

即  $x\to 0$  时，  $(1 + x)^{b} - 1\sim bx$

例2.4.10  $y = x^{\alpha}, y = \alpha^{x}$  是连续函数

解 因为  $y = x^{\alpha} = \mathrm{e}^{\alpha \ln x}$ , 由  $y = \mathrm{e}^{u}, u = \alpha \ln x$  复合而成, 而  $y = \mathrm{e}^{u}, u = \alpha \ln x$  都连续, 所以  $y = x^{\alpha}$  在它的定义域  $(0, +\infty)$  上连续.

类似地,  $y = \alpha^{x}$  在其定义域  $(- \infty, +\infty)$  上连续.

由此可知, 基本初等函数在各自定义域中连续, 根据定理  $2.4.2 \sim 2.4.4$  就可以得到初等函数在其定义域内的区间上连续, 即初等函数是其定义区间上的连续函数. 因此求初等函数在定义区间内的点的极限就变为求该点的函数值.

例2.4.11 计算：

(1)  $\lim_{x\to e}\frac{\arctan\sqrt{\ln x}}{\sin\frac{\pi x}{2e}};$

(2)  $\lim_{x\to \frac{\pi}{2}}\frac{\mathrm{e}^{\frac{x}{2}} - \mathrm{In}(2 - \sin x)}{\sin x};$

(3)  $\lim_{x\to 0}\frac{\log_a(1 + x)}{x} (a > 0,a\neq 1).$

解 (1) 因为  $f(x) = \frac{\arctan\sqrt{\ln x}}{\sin\frac{\pi x}{2\mathrm{e}}}$  是初等函数, 故

$$
\lim  _ {x \rightarrow \mathrm {e}} \frac {\arctan \sqrt {\ln x}}{\sin \frac {\pi x}{2 \mathrm {e}}} = f (\mathrm {e}) = \frac {\arctan \sqrt {\ln \mathrm {e}}}{\sin \frac {\pi \mathrm {e}}{2 \mathrm {e}}} = \frac {\frac {\pi}{4}}{1} = \frac {\pi}{4};
$$

(2)  $\lim_{x\to \frac{\pi}{2}}\frac{\mathrm{e}^{\frac{x}{2}} - \ln(2 - \sin x)}{\sin x} = \frac{\mathrm{e}^{\frac{\pi}{4}} - \ln\left(2 - \sin\frac{\pi}{2}\right)}{\sin\frac{\pi}{2}} = \frac{\mathrm{e}^{\frac{\pi}{4}} - \ln 1}{\sin\frac{\pi}{2}} = \mathrm{e}^{\frac{\pi}{4}};$

(3)  $\lim_{x\to 0}\frac{\log_a(1 + x)}{x} = \lim_{x\to 0}\log_a(1 + x)^{\frac{1}{x}} = \log_a\left(\lim_{x\to 0}(1 + x)^{\frac{1}{x}}\right) = \log_a e.$

# 2.4.4 闲区间上连续函数的性质

定理2.4.5（最大、最小值定理）如果  $f(x)$  在闭区间  $[a,b]$  上连续，则在闭区

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/74e98c60f2c98d4dfa37127432a72d13affa3c60795c7422083232839b4e786e.jpg)



图2.11


间  $[a,b]$  上至少存在两个点  $\xi ,\eta$  ，使当  $x\in [a,b]$  时，有

$$
f (\xi) \leqslant f (x) \leqslant f (\eta),
$$

这里  $f(\xi)$  和  $f(\eta)$  分别称为  $f(x)$  在  $[a,b]$  上的最小值和最大值(图2.11).

函数  $f(x)$  在  $[a,b]$  上连续是  $f(x)$  在 $[a,b]$  上有最大、最小值的充分条件.如果函数  $f(x)$  在  $[a,b]$  上有间断点就不一定有最大、最小值，如(图2.12)：

$$
f (x) = \left\{ \begin{array}{l l} x, & \frac {1}{2} \leqslant x <   1, \\ \frac {1}{2}, & x = 1, \\ x - 1, & 1 <   x \leqslant \frac {3}{2}. \end{array} \right.
$$

定理2.4.5在开区间  $(a,b)$  上也不一定成立.如 $f(x) = \frac{1}{x}$  在(0,1)上连续，但在(0,1）上既没有最大值，也没有最小值

推论(有界性定理) 如果  $f(x)$  在闭区间  $[a,b]$  上连续, 则  $f(x)$  在闭区间  $[a,b]$  上有界.

定理2.4.6（介值定理）如果函数  $f(x)$  在闭区间  $[a,b]$  上连续，且  $f(a)\neq f(b)$  ，则对介于  $f(a)$  与 $f(b)$  之间的任何实数  $c,$  在开区间  $(a,b)$  内至少存在一点  $\xi ,$  使得

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/031f40eb421dae224f368e0c02f9c63dd35138632d19b72e08b9c7eab48f4753.jpg)



图2.12


$$
f (\xi) = c.
$$

推论1 如果函数  $f(x)$  在闭区间  $[a,b]$  上连续,  $M,m$  分别是  $f(x)$  在  $[a,b]$  上的最大值和最小值  $(M > m)$ , 则对于任何实数  $c$ $(m < c < M)$ , 在  $(a,b)$  内至少存在一点  $\xi$ , 使得

$$
f (\xi) = c.
$$

介值定理的几何解释如图2.13和图2.14所示

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/8de3b6a8e73d382c94758e2fffdc57391503ea3640c7f6f0a6a369340400aba9.jpg)



图2.13


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/dc85e457ed359e17ebf041bf85be65bb7089b4af86502064b1a86896186ea1cf.jpg)



图2.14


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/76f0168d3eedcb11e7d3e77d659deab7d7fc26c4aeec0f1ce30477eebae66451.jpg)



图2.15


推论2(根的存在定理）如果  $f(x)$  在闭区间  $[a,b]$  上连续，且  $f(a)\cdot f(b) < 0$  ，则在开区间  $(a,b)$  内至少存在一点  $\xi$  ，使得

$$
f (\xi) = 0.
$$

事实上, 当  $f(\xi) = 0$  时, 0 是介于  $f(a)$  与  $f(b)$  之间的实数, 由定理2.4.6, 即得推论2的结论(图2.15).

当  $f(x)$  在  $[a,b]$  上有间断点时，定理2.4.6及推论中的结论不一定成立.例如：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/2f6599dc77cdfe7e8e9b6a85c7863ffeafd03d8d9e151835943fc531764222c4.jpg)



图2.16


$$
f (x) = \left\{ \begin{array}{l l} x, & 0 \leqslant x <   1, \\ x + 1, & 1 \leqslant x \leqslant 2, \end{array} \right.
$$

当  $1 < c < 2$  时，就没有函数值等于  $c$  (图2.16).

例2.4.12 证明方程  $x^{3} + x^{2} + x - 1 = 0$  在区间  $(0,1)$  内至少有一个实根.

证 设函数  $f(x) = x^{3} + x^{2} + x - 1$ ，则  $f(x)$  在  $[0,1]$  上连续，且有  $f(0) = -1 < 0$ ， $f(1) = 2 > 0$ 。所以根据根的

存在定理可知, 在  $(0,1)$  内至少存在一点  $\xi$ , 使得

$$
f (\xi) = 0,
$$

即  $\xi$  是方程  $x^{3} + x^{2} + x - 1 = 0$  在  $(0,1)$  内的根

# *2.4.5 函数的一致连续性

经过前面的讨论, 我们对连续的概念有了比较全面的了解, 但是一旦继续深入思考一些问题, 就会产生一些疑问: 函数在  $x_0$  处连续是指

$$
\Delta y = f (x _ {0} + \Delta x) - f (x _ {0}) \rightarrow 0 \quad (\text {当} \Delta x \rightarrow 0 \text {时}).
$$

由于函数在不同的点形状不一样, 有的平坦有的陡, 当  $\Delta x$  趋于 0 时,  $\Delta y$  趋于 0 的速度就会不一样, 这种不一样是否会像无穷小那样有不同的阶呢? 如果这样, 函数在不同点的增量就有本质的差异; 如果不是, 就没有本质上的差异. 这种函数增量趋于 0 的快慢的思考, 就引出了“一致连续”的概念.

定义2.4.4 设函数  $f(x)$  在区间  $I$  上有定义, 如果任给  $\varepsilon > 0$ , 存在  $\delta > 0$ , 对  $I$  上任意两点  $x_{1}, x_{2} \in I$ , 只要  $|x_{1} - x_{2}| < \delta$ , 就有

$$
\left| f \left(x _ {1}\right) - f \left(x _ {2}\right) \right| <   \varepsilon ,
$$

则称函数  $f(x)$  在区间  $I$  上是一致连续的

“一致连续”的实质就是在  $I$  上任何一点  $x_0$  的函数增量  $\Delta y$  随  $\Delta x$  趋于 0 的速度没有本质的差别, 是“同阶”的. 由此, 不一致连续就是  $\Delta y$  当  $\Delta x$  趋于 0 时趋于 0 的速度, 在各点之间有本质差别, 不是“同阶”的.

对初学微积分的学生来说, 会感到一致连续概念比较难理解, 如果是这样, 请读者先跳过这一节.

定理2.4.7 闭区间  $[a,b]$  上的任一连续函数都是  $[a,b]$  上的一致连续函数

下面用几个例子来说明定理2.4.7

例2.4.13 证明  $f(x) = x^{2}$  在[0,1]上一致连续

证 对于任意的  $x_{1}, x_{2} \in [0,1]$ , 有

$$
\left| f \left(x _ {1}\right) - f \left(x _ {2}\right) \right| = \left| x _ {1} ^ {2} - x _ {2} ^ {2} \right| = \left| x _ {1} + x _ {2} \right| \left| x _ {1} - x _ {2} \right| \leqslant 2 \left| x _ {1} - x _ {2} \right|,
$$

对任意的  $\varepsilon > 0$ ，可取  $\delta = \frac{\varepsilon}{2}$ ，当  $|x_1 - x_2| < \delta$  时，有

$$
\left| f \left(x _ {1}\right) - f \left(x _ {2}\right) \right| \leqslant 2 \left| x _ {1} - x _ {2} \right| <   \varepsilon .
$$

所以  $f(x) = x^{2}$  在  $[0,1]$  上一致连续

例2.4.14  $f(x) = \frac{1}{x}$  在闭区间  $[a, 1](0 < a < 1)$  上一致连续

证 对  $x_{1}, x_{2} \in [a, 1]$ , 有

$$
\left| f \left(x _ {1}\right) - f \left(x _ {2}\right) \right| = \left| \frac {1}{x _ {1}} - \frac {1}{x _ {2}} \right| = \frac {\left| x _ {2} - x _ {1} \right|}{x _ {1} x _ {2}} \leqslant \frac {1}{a ^ {2}} \left| x _ {1} - x _ {2} \right|.
$$

对任意  $\varepsilon > 0$ ，取  $\delta = a^2\varepsilon$ ，当  $|x_1 - x_2| < \delta$  时，有

$$
| f (x _ {1}) - f (x _ {2}) | = \left| \frac {1}{x _ {1}} - \frac {1}{x _ {2}} \right| \leqslant \frac {1}{a ^ {2}} | x _ {1} - x _ {2} | <   \frac {1}{a ^ {2}} a ^ {2} \varepsilon = \varepsilon .
$$

所以  $f(x) = \frac{1}{x}$  在闭区间  $[a, 1]$ $(0 < a < 1)$  上一致连续

但是  $f(x) = \frac{1}{x}$  在开区间  $(0, 1]$  上不一致连续, 这是由于当  $x$  越来越靠近 0 时, 函数的图形越来越陡, 函数增量趋于 0 的速度有本质的差别, 因此失去了“一致”性. 用严格的方法证明如下:

要否定一致性, 就是要证明对某个  $\varepsilon > 0$ , 无论取多小的正数  $\delta$ , 总存在两个  $x_{1}, x_{2} \in [0,1]$ , 虽然有  $|x_{1} - x_{2}| < \delta$ , 但是  $|f(x_{1}) - f(x_{2})| > \varepsilon$ .

对于某个  $\varepsilon$  ，如  $\varepsilon = \frac{1}{2}$  ，不论  $\delta$  是一个多么小的正数，令  $n > \frac{1}{\sqrt{\delta}} (n\in \mathbb{N}^{+})$  ，取 $x_{1} = \frac{1}{n},x_{2} = \frac{1}{n + 1}$  ，于是有

$$
\left| x _ {1} - x _ {2} \right| = \left| \frac {1}{n} - \frac {1}{n + 1} \right| = \left| \frac {1}{n (n + 1)} \right| <   \frac {1}{n ^ {2}} <   \delta .
$$

但是

$$
| f (x _ {1}) - f (x _ {2}) | = \left| \frac {1}{\frac {1}{n}} - \frac {1}{\frac {1}{n + 1}} \right| = | n - n - 1 | = 1 > \frac {1}{2} = \varepsilon ,
$$

所以  $f(x) = \frac{1}{x}$  在  $(0,1]$  上不一致连续

闭区间上的连续函数有这么多好的性质, 有着很多原因, 其中之一是实数的完备性. 讨论这个原因已经超出了本书的范围.

上面的例子说明开区间上的连续函数不一定一致连续

# 习题 2.4

1. 下列说法是否正确？为什么？

(1) 若函数  $f(x)$  在点  $x_0$  处有定义, 在这点的左、右极限都存在且相等, 则函数  $f(x)$  在点  $x_0$  处连续;

(2) 若函数  $|f(x)|$  是区间  $I$  上的连续函数, 则  $f(x)$  也是  $I$  上的连续函数;

(3) 若  $f(x)$  是区间  $I$  上的连续函数, 则  $|f(x)|$  也是  $I$  上的连续函数;

(4) 若  $f(x)$  在  $(a, b)$  内无界，则  $f(x)$  在  $(a, b)$  内必有不连续点；

(5) 设  $f(x)$  在  $[a, b]$  上连续，且  $f(a) \cdot f(b) > 0$ ，则方程  $f(x) = 0$  在  $(a, b)$  内无根；

(6) 设  $f(x)$  在  $(a, b)$  内连续, 且  $f(a) \cdot f(b) < 0$ , 则方程  $f(x) = 0$  在  $(a, b)$  内有根.

2. 设函数  $f(x) = \arctan{\frac{1}{x}}$ ，能否补充定义  $f(0)$  的值，使该函数在点  $x = 0$  处连续？

3. 指出下列函数的间断点并说明其类型. 若是可去间断点, 请补充定义函数在该点的值使函数在该点连续:

(1)  $f(x) = \frac{1}{(x^2 + 2)^2}$ ;

(2)  $f(x) = \frac{\sin 2x}{x}$ ;

(3)  $f(x) = \sin x\cdot \sin \frac{1}{x};$

(4)  $f(x) = \frac{1 - \cos x}{x^2}$ ;

(5)  $f(x) = \cos^2{\frac{1}{2x}};$

(6)  $f(x) = \mathrm{e}^{-\frac{1}{x}}$

(7)  $f(x) = \frac{x^2 - 1}{x^2 - 3x + 2};$

(8)  $f(x) = \frac{\cos\frac{\pi}{2}x}{x^2(x - 1)};$

(9)  $f(x) = \frac{1}{1 + \mathrm{e}^{\frac{1}{1 - x}}}$

(10)  $f(x) = \left\{ \begin{array}{ll} 3 + x^2, & x < 0, \\ \frac{\sin 3x}{x}, & x > 0; \end{array} \right.$

(11)  $f(x) = \left\{ \begin{array}{ll} \frac{\sin x}{|x|}, & x \neq 0, \\ 1, & x = 0; \end{array} \right.$

(12)  $f(x) = \left\{ \begin{array}{ll}\cos \frac{\pi}{2} x, & |x|\leqslant 1,\\ |x - 1|, & |x| > 1. \end{array} \right.$

4. 设下列函数是定义域上的连续函数, 求其中  $a$  的值:

(1)  $f(x) = \left\{ \begin{array}{ll} \frac{x^3 - 8}{x - 2}, & x \neq 2, \\ a + 3, & x = 2; \end{array} \right.$

(2)  $f(x) = \left\{ \begin{array}{ll}(1 + x)^{\frac{1}{x}}, & x\neq 0,\\ a, & x = 0; \end{array} \right.$

(3)  $f(x) = \begin{cases} \mathrm{e}^x, & x < 0, \\ a + x, & x \geqslant 0; \end{cases}$

(4)  $f(x) = \left\{ \begin{array}{ll}\frac{\sin ax}{x}, & x\neq 0,\\ 4, & x = 0. \end{array} \right.$

5. 证明下列函数在  $(- \infty, + \infty)$  上连续：

(1)  $f(x) = \left\{ \begin{array}{ll}0, & x <   0,\\ x, & 0\leqslant x <   1,\\ -x^{2} + 4x - 2, & 1\leqslant x <   3,\\ 4 - x, & x\geqslant 3; \end{array} \right.$

(2)  $f(x) = \left\{ \begin{array}{ll}\frac{\sin x}{x}, & x < 0,\\ 1, & x = 0,\\ \frac{2(\sqrt{1 + x} - 1)}{x}, & x > 0. \end{array} \right.$

6. 计算下列极限：

(1)  $\lim_{x\to 0}\frac{a^x - 1}{x}$  （令  $a^x -1 = t)$

(2)  $\lim_{x\to \mathrm{e}}\frac{\ln x - 1}{x - \mathrm{e}}$  (令  $x - \mathrm{e} = t)$ ;

(3)  $\lim_{x\to +\infty}\arccos \left(\sqrt{x^2 - x} -x\right).$

7. 证明下列方程在指定区间内存在实根：

(1)  $x^{2}\cos x - \sin x = 0$  ，在  $\left(\pi ,\frac{3}{2}\pi\right)$  内；

(2)  $x = \cos x$ , 在  $\left(0, \frac{\pi}{2}\right)$  内;

(3)  $x^{5} - 2x^{2} + x + 1 = 0$  ，在  $(-1,1)$  内

8. 设  $f(x)$  和  $g(x)$  在  $[a, b]$  上连续, 且  $f(a) < g(a), f(b) > g(b)$ . 证明: 在  $(a, b)$  内至少存在一点  $\xi$ , 使得  $f(\xi) = g(\xi)$ .

9. 证明：方程  $x = a \sin x + b (a > 0, b > 0)$  至少有一个不超过  $a + b$  的正根

10. 证明连续函数的局部有界性: 若函数  $f(x)$  在点  $x_0$  处连续, 则函数在点  $x_0$  的某邻域内有界.

# 第2章总练习题

1. 证明：如果  $\lim_{n\to \infty}x_n = a$ ，则  $\lim_{n\to \infty}|x_n| = |a|$ 。反之不一定成立，请举例说明。

2. 设数列  $\{x_{n}\}$  的两个分别由偶数项和奇数项组成的子数列  $\{x_{2k}\}, \{x_{2k-1}\}$  都收敛于  $a$ , 即  $\lim_{k \to \infty} x_{2k} = \lim_{k \to \infty} x_{2k-1} = a$ , 证明  $\lim_{n \to \infty} x_{n} = a$ .

3. 求下列数列的极限：

(1)  $\lim_{n\to \infty}\sqrt[n]{a^n + b^n} (a > 0,b > 0);$

(2)  $\lim_{n\to \infty}\left(\frac{1}{n^2 + n + 1} +\frac{2}{n^2 + n + 2} +\dots +\frac{n}{n^2 + n + n}\right);$

(3)  $\lim_{n\to \infty}\left(\frac{1}{1 + 2} +\frac{1}{1 + 2 + 3} +\dots +\frac{1}{1 + 2 + \cdots + n}\right).$

4. 设  $x_{1} = 1$  ，  $x_{n + 1} = 1 + \frac{x_n}{x_n + 1}$ $(n = 1,2,\dots)$  ，证明  $\lim_{n\to \infty}x_n$  存在，并求极限

5. 求下列函数的极限：

(1)  $\lim_{x\to 0}\frac{\sqrt[3]{1 + x} - 1}{x};$

(2)  $\lim_{x\to 0}\frac{\sqrt{1 + x} - \sqrt{1 - x}}{\sqrt[3]{1 + x} - \sqrt[3]{1 - x}};$

(3)  $\lim_{x\to 0}(\cos x)^{\frac{1}{x^2}}$

(4)  $\lim_{n\to \infty}\left[(1 + x)(1 + x^2)\dots (1 + x^{2^n})\right](|x| < 1)$ ;

(5)  $\lim_{x\to 0}\left(\frac{a^x + b^x + c^x + d^x}{4}\right)^{\frac{1}{x}}$ $(a,b,c,d$  是不等于1的正数).

6. 设函数  $f(x) = \lim_{n\to \infty}\frac{x^{2n - 1} + ax^2 + bx}{x^{2n} + 1}$  在  $(- \infty, + \infty)$  上连续，试求  $a, b$  的值

7. 证明连续函数的局部保号性：若函数  $f(x)$  在点  $x_0$  处连续，且  $f(x_0) > 0$  (或  $f(x_0) < 0$ )，则存在  $\delta > 0$ ，使得当  $x \in U(x_0, \delta)$  时，有

$$
f (x) > 0 (\text {或} f (x) <   0).
$$

8. 设函数  $f(x)$  在闭区间  $[a, b]$  上连续， $x_1, x_2, \dots, x_n$  是  $[a, b]$  中  $n$  个点，则至少在  $(a, b)$  内存在一点  $\xi$ ，使得

$$
f (\xi) = \frac {f (x _ {1}) + f (x _ {2}) + \cdots + f (x _ {n})}{n}.
$$

9. 设函数  $f(x)$  在  $(- \infty, + \infty)$  内连续, 而且  $\lim_{x \to \infty} f(x) = a$  存在, 则  $f(x)$  在  $(- \infty, + \infty)$  内有界.

# 第3章 导数与微分

导数是微积分学中最基本的内容, 是微分学的核心概念, 是人们研究函数增量与自变量增量关系的产物, 又是深刻研究函数性态的有力工具. 无论何种学科, 只要涉及“变化率”, 就离不开导数. 因此导数在物理学、力学和经济学中都有广泛的应用.

# 3.1 导数概念

# 3.1.1 导数的定义

一般认为, 求变速运动的瞬时速度, 求已知曲线上一点处的切线, 求函数的最大、最小值, 以及求曲线的弧长是微分学产生的 4 个动因. 牛顿和莱布尼茨分别在研究瞬时速度和曲线的切线时发现了导数. 这些问题的实质就是研究自变量  $x$  的增量  $\Delta x$  与相应的函数  $y = f(x)$  的增量  $\Delta y$  之间的关系, 即研究当  $\Delta x \to 0$  时,  $\frac{\Delta y}{\Delta x}$  的极限是什么. 下面是两个关于导数的经典例子.

# 1. 变速直线运动的瞬时速度

设质点沿直线运动, 其位移  $s$  是时间  $t$  的函数, 即  $s = s(t)$ . 当  $t$  在  $t_0$  处有一个增量  $\Delta t \neq 0$  时, 相应地, 位移  $s$  也有一个增量, 即

$$
\Delta s = s (t _ {0} + \Delta t) - s (t _ {0}),
$$

因而质点从时刻  $t_0$  到时刻  $t_0 + \Delta t$  这段时间内的平均速度为

$$
\bar {v} = \frac {\Delta s}{\Delta t} = \frac {s (t _ {0} + \Delta t) - s (t _ {0})}{\Delta t}.
$$

当  $\Delta t\to 0$  时, 若平均速度  $\bar{v}$  的极限存在, 则其极限

$$
v = \lim  _ {\Delta t \rightarrow 0} \bar {v} = \lim  _ {\Delta t \rightarrow 0} \frac {\Delta s}{\Delta t} = \lim  _ {\Delta t \rightarrow 0} \frac {s (t _ {0} + \Delta t) - s (t _ {0})}{\Delta t}
$$

称为质点在时刻  $t_0$  的瞬时速度

# 2. 曲线在一点处切线的斜率

设曲线  $C$  是某函数  $y = f(x)$  的图形.如图3.1所示，  $A(x_0,f(x_0))$  是曲线  $C$  上的一个定点，  $B(x_{0} + \Delta x,f(x_{0} + \Delta x))$  是曲线  $C$  上邻近于  $A$  的点  $(\Delta x\neq 0)$  ，则割线 $AB$  的斜率为

$$
\bar {k} = \frac {\Delta y}{\Delta x} = \frac {f (x _ {0} + \Delta x) - f (x _ {0})}{\Delta x}.
$$

当点  $B$  沿曲线  $C$  移动并趋于点  $A$  时, 若割线  $AB$  有极限位置  $AT$ , 则称直线  $AT$  为曲线  $C$  在点  $A$  处的切线. 若当  $\Delta x \to 0$  时, 割线  $AB$  的斜率  $\bar{k}$  的极限存在, 则其极限

$$
k = \lim  _ {\Delta x \rightarrow 0} \bar {k} = \lim  _ {\Delta x \rightarrow 0} \frac {\Delta y}{\Delta x} = \lim  _ {\Delta x \rightarrow 0} \frac {f (x _ {0} + \Delta x) - f (x _ {0})}{\Delta x}
$$

就是曲线  $y = f(x)$  在点  $A$  处切线的斜率

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/3dcfa133530e62767885a68f61630d79b2324840406f711d62c25688ba1aaf86.jpg)



图3.1


上面两个问题虽然出发点相异，但都可归结为同一类型的数学问题：求函数  $f$  在点  $x_0$  处的增量  $\Delta y = f(x) - f(x_0)$  与自变量增量  $\Delta x = x - x_0$  之比的极限。这个增量比称为函数  $f$  关于自变量的平均变化率，增量比的极限（如果存在）称为  $f$  在点  $x_0$  处关于  $x$  的瞬时变化率。因此研究函数的增量  $\Delta y$  与自变量的增量  $\Delta x$  的比值  $\frac{\Delta y}{\Delta x}$  当  $\Delta x \to 0$  时的极限具有重要的实际意义。在数学中，极限  $\lim_{\Delta x \to 0} \frac{\Delta y}{\Delta x}$  还称为函

数  $y = f(x)$  的导数(或微商).

定义3.1.1 设函数  $y = f(x)$  在点  $x_0$  的某一邻域内有意义, 若极限

$$
\lim  _ {\Delta x \rightarrow 0} \frac {\Delta y}{\Delta x} = \lim  _ {\Delta x \rightarrow 0} \frac {f \left(x _ {0} + \Delta x\right) - f \left(x _ {0}\right)}{\Delta x} \tag {3.1.1}
$$

存在, 则称函数  $f(x)$  在点  $x_0$  处可导, 并称该极限为函数  $f(x)$  在点  $x_0$  处的导数, 记作  $f'(x_0)$ , 也可以记作  $y'(x_0)$ ,  $y'|_{x = x_0}$ ,  $\frac{\mathrm{d}y}{\mathrm{d}x}|_{x = x_0}$  或  $\frac{\mathrm{d}f(x)}{\mathrm{d}x}|_{x = x_0}$ .

若(3.1.1)式的极限不存在, 则称  $f(x)$  在  $x_0$  处不可导. 若(3.1.1)式的极限为无穷大, 且  $f(x)$  在  $x_0$  处连续, 则可称  $f(x)$  在  $x_0$  处的导数为无穷大.

若令  $x = x_0 + \Delta x$ ，则  $\Delta x = x - x_0$ 。当  $\Delta x \to 0$  时， $x \to x_0$ 。于是可得  $f(x)$  在  $x_0$  处导数的等价定义为

$$
f ^ {\prime} \left(x _ {0}\right) = \lim  _ {x \rightarrow x _ {0}} \frac {f (x) - f \left(x _ {0}\right)}{x - x _ {0}}.
$$

定义3.1.2 若  $\lim_{\substack{\Delta x \to 0^{+} \\ (\text{或} \Delta x \to 0^{-})}} \frac{\Delta y}{\Delta x} = \lim_{\substack{\Delta x \to 0^{+} \\ (\text{或} \Delta x \to 0^{-})}} \frac{f(x_{0} + \Delta x) - f(x_{0})}{\Delta x}$  存在, 则称此极限为  $f(x)$  在  $x_{0}$  处的右 (左) 导数, 记作  $f_{+}'(x_{0})$  或  $f_{-}'(x_{0})$

右导数与左导数统称为单侧导数

根据导数定义及极限存在定理可知:  $f^{\prime}(x_0)$  存在的充要条件是  $f_{+}^{\prime}(x_0)$  与  $f_{-}^{\prime}(x_0)$  都存在且相等.

若函数  $f(x)$  在区间  $I$  上的每一处都可导 (对于端点, 只要存在相应的单侧导数), 则称  $f(x)$  在  $I$  上可导, 其导数值是一个随  $x$  而变化的函数, 称为导函数, 记为  $f'(x)$ , 或  $y'$ ,  $\frac{\mathrm{d}y}{\mathrm{d}x}$ ,  $\frac{\mathrm{d}f}{\mathrm{d}x}$ .

由导数的定义, 函数  $f(x)$  在点  $x_0$  的导数是导函数  $f'(x)$  在  $x_0$  处的函数值. 导函数的定义域由  $f(x)$  的可导点全体组成, 它一般是  $f(x)$  定义域的一个子集.

另外, 根据导数的定义, 函数  $y = f(x)$  在某一点  $x$  可导, 说明函数在该点的自变量增量  $\Delta x$  与函数的增量  $\Delta y$  是当  $\Delta x \to 0$  时的同阶或高阶无穷小, 即有

$$
\lim  _ {\Delta x \rightarrow 0} \Delta y = \lim  _ {\Delta x \rightarrow 0} \frac {\Delta y}{\Delta x} \Delta x = f ^ {\prime} (x) \lim  _ {\Delta x \rightarrow 0} \Delta x = 0.
$$

这表明函数  $f(x)$  在  $x$  处可导必定连续, 简称可导必连续. 而函数  $f(x)$  在  $x$  处连续一般不能得出  $f(x)$  在  $x$  处可导. 请读者务必记住这个性质. 这个性质还说明, 连续是可导的必要条件: 如果函数在某点不连续, 则在该点一定不可导.

由函数  $y = f(x)$  在某点  $x$  处可导, 还可以得到  $\frac{\Delta y}{\Delta x} - f'(x) = \alpha,$  其中  $\alpha$  为  $\Delta x \to 0$  时的无穷小量, 因此有

$$
\Delta y = f ^ {\prime} (x) \Delta x + \alpha \cdot \Delta x, \tag {3.1.2}
$$

公式 (3.1.2) 称为函数  $f(x)$  在点  $x$  处的有限增量公式

# 3.1.2 求导的例

例3.1.1 求常量函数  $y = C$  的导数

解  $y^\prime = C^\prime = \lim_{\Delta x\to 0}\frac{f(x_0 + \Delta x) - f(x_0)}{\Delta x} = \lim_{\Delta x\to 0}\frac{C - C}{\Delta x} = 0.$

例3.1.2 求幂函数  $y = x^{\alpha} (\alpha \neq 0)$ ,  $x \in (0, +\infty)$  的导数

解  $y^\prime = (x^\alpha)' = \lim_{\Delta x\to 0}\frac{(x + \Delta x)^\alpha - x^\alpha}{\Delta x} = \lim_{\Delta x\to 0}\frac{x^\alpha\left[\left(1 + \frac{\Delta x}{x}\right)^\alpha - 1\right]}{\Delta x},$  利用  $\Delta x\to 0$  时，  $\left(1 + \frac{\Delta x}{x}\right)^{\alpha} - 1\sim \alpha \frac{\Delta x}{x}$  ，可得

$$
y ^ {\prime} = \lim  _ {\Delta x \rightarrow 0} \frac {x ^ {\alpha} \alpha \frac {\Delta x}{x}}{\Delta x} = \alpha x ^ {\alpha - 1}.
$$

例3.1.3 求指数函数  $y = a^{x}$  （  $a > 0, a \neq 1$  ）的导数

解  $y^\prime = (a^x)^\prime = \lim_{\Delta x\to 0}\frac{a^{x + \Delta x} - a^x}{\Delta x} = \lim_{\Delta x\to 0}\frac{a^x(a^{\Delta x} - 1)}{\Delta x}$

$$
= \lim  _ {\Delta x \rightarrow 0} \frac {a ^ {x} \left(\mathrm {e} ^ {\Delta x \ln a} - 1\right)}{\Delta x} = \lim  _ {\Delta x \rightarrow 0} \frac {a ^ {x} \Delta x \ln a}{\Delta x} = a ^ {x} \ln a.
$$

特别地, 有  $(\mathrm{e}^x)' = \mathrm{e}^x$

例3.1.4 求对数函数  $y = \log_a x$  ( $a > 0, a \neq 1$ ) 的导数

解  $y^\prime = (\log_ax)' = \lim_{\Delta x\to 0}\frac{\log_a(x + \Delta x) - \log_ax}{\Delta x} = \lim_{\Delta x\to 0}\frac{\log_a\left(1 + \frac{\Delta x}{x}\right)}{\Delta x}$

$$
= \lim  _ {\Delta x \rightarrow 0} \frac {1}{x} \log_ {a} \left(1 + \frac {\Delta x}{x}\right) ^ {\frac {x}{\Delta x}} = \frac {1}{x} \log_ {a} e = \frac {1}{x \ln a}.
$$

特别地,  $(\ln x)' = \frac{1}{x}$ .

例3.1.5 求三角函数  $y = \sin x$  的导数

解  $y^\prime = (\sin x)^\prime = \lim_{\Delta x\to 0}\frac{\sin(x + \Delta x) - \sin x}{\Delta x} = \lim_{\Delta x\to 0}\frac{2\sin\frac{\Delta x}{2}\cos\frac{2x + \Delta x}{2}}{\Delta x}$

$$
= \lim  _ {\Delta x \rightarrow 0} \frac {\sin \frac {\Delta x}{2}}{\frac {\Delta x}{2}} \lim  _ {\Delta x \rightarrow 0} \cos \frac {2 x + \Delta x}{2} = \cos x.
$$

类似可得  $(\cos x)' = -\sin x$

例3.1.6 已知  $f^{\prime}(1) = 2$  ，求极限  $\lim_{h\to 0}\frac{f(1) - f(1 - 2h)}{h}.$

解  $\lim_{h\to 0}\frac{f(1) - f(1 - 2h)}{h} = \lim_{h\to 0}\frac{f(1 - 2h) - f(1)}{-2h}\cdot 2 = f'(1)\cdot 2 = 2\cdot 2 = 4.$

对于函数  $f(x)$  在点  $x_0$  处导数的定义，可进一步理解其结构式为

$$
f ^ {\prime} (x _ {0}) = \lim  _ {*} \frac {f (x _ {0} + *) - f (x _ {0})}{*},
$$

其中  $*$  为此极限过程 (无论哪个极限过程) 中的无穷小. 只要符合此结构式, 其极限就是  $f'(x_0)$ .

例3.1.7 说明函数  $y = |x|$  在  $x = 0$  处的左、右导数存在，但不可导。

解 由于  $\frac{f(0 + \Delta x) - f(0)}{\Delta x} = \frac{|\Delta x|}{\Delta x} = \left\{ \begin{array}{ll} -1, & \Delta x < 0, \\ 1, & \Delta x > 0, \end{array} \right.$  所以

$$
f _ {-} ^ {\prime} (0) = \lim  _ {\Delta x \rightarrow 0 ^ {-}} \frac {| \Delta x |}{\Delta x} = - 1, \quad f _ {+} ^ {\prime} (0) = \lim  _ {\Delta x \rightarrow 0 ^ {+}} \frac {| \Delta x |}{\Delta x} = 1.
$$

由  $f_{-}^{\prime}(0)\neq f_{+}^{\prime}(0)$  ，得  $f(x)$  在  $x = 0$  处不可导

例3.1.8 证明函数  $f(x) = \left\{ \begin{array}{ll} x \sin \frac{1}{x}, & x \neq 0, \\ 0, & x = 0 \end{array} \right.$  在  $x = 0$  处不可导

证 因为  $\frac{f(x) - f(0)}{x - 0} = \sin \frac{1}{x}$  当  $x \to 0$  时极限不存在, 所以  $f(x)$  在  $x = 0$  处不可导.

例3.1.7、例3.1.8还说明，连续不是可导的充分条件(只是必要条件).

# 3.1.3 导数的意义、平面曲线的切线和法线

从引入导数概念的几何问题可知，函数  $f(x)$  在点  $x_0$  的导数  $f'(x_0)$  是曲线  $y = f(x)$  在点  $P(x_0, f(x_0))$  处切线的斜率。如果用  $\alpha$  表示这条切线关于  $x$  轴的倾角，则有  $f'(x_0) = \tan \alpha$ 。这时，曲线  $y = f(x)$  在点  $P$  处的切线方程为  $y - f(x_0) = f'(x_0)(x - x_0)$ ，法线方程为  $x - x_0 = -f'(x_0)(y - f(x_0))$ 。

若  $f(x)$  在点  $x_0$  的导数为无穷大, 且在点  $x_0$  处连续, 则曲线在点  $P$  处的切线垂直于  $x$  轴. 这时, 曲线  $y = f(x)$  在点  $P$  处的切线方程为  $x - x_0 = 0$ , 法线方程为  $y - f(x_0) = 0$ .

例3.1.9 求曲线  $y = \ln x$  在其上任一点  $P(x_0, \ln x_0)$  处的切线与法线的方程

解 根据例3.1.4，  $y^{\prime}|_{x = x_0} = (\ln x)^{\prime}|_{x = x_0} = \frac{1}{x_0}$  ，因此曲线  $y = \ln x$  在点 $(x_0,\ln x_0)$  处的切线方程为  $y - \ln x_0 = \frac{1}{x_0} (x - x_0)$  ，法线方程为  $y - \ln x_0 = -x_0(x - x_0)$

例3.1.10 求曲线  $y = \sqrt[3]{x}$  在点  $P(0,0)$  处的切线与法线的方程

解 因为  $y'|_{x=0} = \lim_{\Delta x \to 0} \frac{\sqrt[3]{0 + \Delta x} - \sqrt[3]{0}}{\Delta x} = \lim_{\Delta x \to 0} \frac{1}{\sqrt[3]{(\Delta x)^2}} = \infty$ ，所以曲线  $y = \sqrt[3]{x}$  在点  $P(0,0)$  处的切线垂直于  $x$  轴，方程为  $x = 0$ ；法线方程为  $y = 0$ 。

导数的物理意义除瞬时速度问题外, 还有其他很多与瞬时变化率有关的问题.

例如, 设  $q(t)$  是从 0 到  $t$  这段时间内通过导线截面的电量, 则在时刻  $t$  与  $t + \Delta t$  这段时间间隔内的平均电流强度为  $\frac{q(t + \Delta t) - q(t)}{\Delta t}$ . 所以, 在时刻  $t$  通过该导线截面的瞬时电流强度  $i(t)$  为  $\lim_{\Delta t \to 0} \frac{q(t + \Delta t) - q(t)}{\Delta t} = q'(t)$ .

又如, 设有一质量分布不均匀的金属丝, 从0到  $x$  这段金属丝的质量为  $m(x)$ , 则该金属丝在点  $x$  处的线密度  $\rho(x)$  为  $\lim_{\Delta x \to 0} \frac{m(x + \Delta x) - m(x)}{\Delta x} = m'(x)$ .

再有化学反应速度. 设某一化学反应, 其反应物的浓度  $C$  是时间  $t$  的函数, 即  $C = C(t)$ . 当时间变量在时刻  $t_0$  有一增量  $\Delta t$  时, 反应物的浓度也有一相应的增量  $\Delta C = C(t_0 + \Delta t) - C(t_0)$ , 因而反应物的浓度从时刻  $t_0$  到时刻  $t_0 + \Delta t$  这段时间间隔内的平均变化率  $\bar{v}$  为  $\frac{\Delta C}{\Delta t} = \frac{C(t_0 + \Delta t) - C(t_0)}{\Delta t}$ . 当  $\Delta t \to 0$  时, 若平均变化率  $\bar{v}$  的极限存在, 则其极限  $v(t_0) = \lim_{\Delta t \to 0} \frac{\Delta C}{\Delta t} = C'(t_0)$  就是反应物浓度在时刻  $t_0$  的瞬时变化率, 也称为在时刻  $t_0$  的化学反应速度.

除以上所述的几何、物理和化学问题外, 导数概念在其他领域 (生物学、经济和金融学等) 中也有极其重要的应用.

# 习题 3.1

1. 设质点做直线运动, 其位移  $s$  与时间  $t$  的关系是  $s = 3t^2 + 1$ , 其中  $t$  的单位是  $\mathbf{s}, s$  的

单位是  $\mathrm{cm}$  ，试求：

(1)  $t = 4$  到  $t = 5$  之间的平均速度；

(2)  $t = 4$  到  $t = 4.1$  之间的平均速度；

(3)  $t = 4$  的瞬时速度.

2. 用导数的定义求函数  $f(x) = ax + b$  的导数  $f'(x)$ .

3. 设  $f^{\prime}(x_0)$  存在, 证明  $\lim_{\Delta x \to 0} \frac{f(x_0) - f(x_0 - \Delta x)}{\Delta x} = f^{\prime}(x_0)$ .

4. 设  $f^{\prime}(0)$  存在, 且  $f(0) = 0$ , 求  $\lim_{x \to 0} \frac{f(x)}{x}$ .

5. 设函数  $\phi(x)$  在  $x = a$  处连续,  $f(x) = (x - a)\phi(x)$ , 求  $f'(a)$ .

6. 讨论函数  $f(x) = \left\{ \begin{array}{ll} x^2 \sin \frac{1}{x}, & x \neq 0, \\ 0, & x = 0 \end{array} \right.$  在  $x = 0$  的可导性

7. 设函数  $f(x) = \left\{ \begin{array}{ll} x^2, & x \leqslant 1, \\ ax + b, & x > 1 \end{array} \right.$  在  $x = 1$  可导，求  $a, b$  的值

8. 设  $f^{\prime}(x_0)$  存在, 求极限  $\lim_{x \to x_0} \frac{xf(x_0) - x_0f(x)}{x - x_0}$ .

9. 等速旋转运动的角速度  $\omega$  等于旋转角  $\theta$  与时间  $t$  之比, 试给出变速旋转运动  $\theta = \theta(t)$  的瞬时角速度的定义.

10. 若一轴的热膨胀是均匀的, 则当温度升高  $1^{\circ} \mathrm{C}$  时其单位长的增量称为该轴的线膨胀系数. 但在一般情况下, 轴的热膨胀是不均匀的. 若已知轴长  $l$  是温度  $t$  的函数, 即  $l = f(t)$ , 试给出该轴在温度  $t_{0}$  处的线膨胀系数的定义.

11. 若物体所吸收的热量随温度均匀变化, 则比热容就是单位质量的物体当温度升高  $1^{\circ} \mathrm{C}$  时所吸收的热量. 已知单位质量的物体的温度从  $0^{\circ} \mathrm{C}$  到  $T$  所吸收的热量为  $Q = Q(T)$ , 求此物体的比热容.

12. 设细菌的总数  $N = N(t)$  每时每刻都在增长, 求在时刻  $t_0$  时的细菌增长速度.

13. 求下列曲线在指定点处的切线与法线的方程：

(1)  $y = x^{2},P(2,4)$

(2)  $y = \cos x, P(0,1)$ ;

(3)  $y = \sin x, P\left(\frac{\pi}{6}, \frac{1}{2}\right)$ .

14. 求抛物线  $y = x^2$  上的点, 使得过该点的切线:

(1) 平行于  $x$  轴；

(2) 与  $x$  轴的交角为  $45^{\circ}$

(3) 与抛物线上横坐标分别为1和3的两点的连线平行.

# 3.2 求导法则

# 3.2.1 导数的四则运算

有了导数的定义, 就可以进行求导运算了, 但是大家看到, 即便是基本初等函

数, 求导也不是一件容易的事, 所以必须建立一些求导法则, 使求导变得更为简便. 下面就是有关函数加减乘除的求导运算法则.

定理3.2.1 设函数  $u(x)$  和  $v(x)$  都可导，则

(1)  $u(x)\pm v(x)$  可导，且  $[u(x)\pm v(x)]' = u'(x)\pm v'(x).$

(2)  $u(x)v(x)$  可导, 且  $[u(x)v(x)]' = u'(x)v(x) + u(x)v'(x)$ ; 特别, 对于常数  $k$ , 有  $[ku(x)]' = ku'(x)$ .

(3)  $\frac{u(x)}{v(x)} (v(x)\neq 0)$  可导，且  $\left[\frac{u(x)}{v(x)}\right]' = \frac{u'(x)v(x) - u(x)v'(x)}{v^2(x)}.$

证 (1)  $[u(x) \pm v(x)]' = \lim_{\Delta x \to 0} \frac{[u(x + \Delta x) \pm v(x + \Delta x)] - [u(x) \pm v(x)]}{\Delta x}$ .

$$
\begin{array}{l} = \lim  _ {\Delta x \rightarrow 0} \frac {u (x + \Delta x) - u (x)}{\Delta x} \pm \lim  _ {\Delta x \rightarrow 0} \frac {v (x + \Delta x) - v (x)}{\Delta x} \\ = u ^ {\prime} (x) \pm v ^ {\prime} (x). \\ \end{array}
$$

由(1)还可以推出：有限个可导函数代数和的导数等于它们导数的代数和，即

$$
[ u (x) \pm v (x) \pm \dots \pm w (x) ] ^ {\prime} = u ^ {\prime} (x) \pm v ^ {\prime} (x) \pm \dots \pm w ^ {\prime} (x).
$$

(2)  $[u(x)v(x)]' = \lim_{\Delta x \to 0} \frac{u(x + \Delta x)v(x + \Delta x) - u(x)v(x)}{\Delta x}$

$$
\begin{array}{l} = \lim  _ {\Delta x \rightarrow 0} \left[ \frac {u (x + \Delta x) v (x + \Delta x) - u (x) v (x + \Delta x)}{\Delta x} + \frac {u (x) v (x + \Delta x) - u (x) v (x)}{\Delta x} \right] \\ = \lim  _ {\Delta x \rightarrow 0} \frac {u (x + \Delta x) - u (x)}{\Delta x} \lim  _ {\Delta x \rightarrow 0} v (x + \Delta x) + \lim  _ {\Delta x \rightarrow 0} \frac {v (x + \Delta x) - v (x)}{\Delta x} \lim  _ {\Delta x \rightarrow 0} u (x) \\ = u ^ {\prime} (x) v (x) + u (x) v ^ {\prime} (x). \\ \end{array}
$$

当  $v(x)$  为常数  $k$  时, 马上可得  $[ku(x)]' = ku'(x)$ . 这就是说, 求一个常数与一个可导函数的乘积的导数时, 常数因子可以提到求导符号外面去.

从 (2) 还可以推出, 有限个可导函数的乘积的导数等于每一个函数的导数与其余各个函数的乘积之和, 即

$$
[ u v \dots w ] ^ {\prime} = u ^ {\prime} v \dots w + u v ^ {\prime} \dots w + \dots + u v \dots w ^ {\prime}.
$$

(3)  $\left[\frac{u(x)}{v(x)}\right]' = \lim_{\Delta x \to 0} \frac{\frac{u(x + \Delta x)}{v(x + \Delta x)} - \frac{u(x)}{v(x)}}{\Delta x}$

$$
\begin{array}{l} = \lim  _ {\Delta x \rightarrow 0} \frac {u (x + \Delta x) v (x) - u (x) v (x) + u (x) v (x) - u (x) v (x + \Delta x)}{\Delta x v (x + \Delta x) v (x)} \\ = \left[ v (x) \lim  _ {\Delta x \rightarrow 0} \frac {u (x + \Delta x) - u (x)}{\Delta x} - u (x) \lim  _ {\Delta x \rightarrow 0} \frac {v (x + \Delta x) - v (x)}{\Delta x} \right] \\ \cdot \lim  _ {\Delta x \rightarrow 0} \frac {1}{v (x) v (x + \Delta x)} \\ = \frac {u ^ {\prime} (x) v (x) - u (x) v ^ {\prime} (x)}{v ^ {2} (x)}. \\ \end{array}
$$

例3.2.1 设  $y = 3x^{2} + 4 \cdot 3^{x} + 5 \sin x - 6 \log_{a} x + \cos \frac{\pi}{3}$ , 求  $y$  的导数

解  $y^\prime = (3x^2)^\prime +(4\cdot 3^x)^\prime +(5\sin x)^\prime -(6\log_ax)^\prime +\left(\cos \frac{\pi}{3}\right)^\prime$

$$
= 6 x + 4 \cdot 3 ^ {x} \cdot \ln 3 + 5 \cos x - \frac {6}{x} \log_ {a} e.
$$

例3.2.2 设  $y = x^{2}\cos x\ln x$  ，求  $\pmb{y}$  的导数

解  $y^\prime = (x^2)'\cos x\ln x + x^2 (\cos x)'\ln x + x^2\cos x(\ln x)'$

$$
= 2 x \cos x \ln x - x ^ {2} \sin x \ln x + x \cos x.
$$

例3.2.3 求正切函数  $y = \tan x$  的导数

解  $y^\prime = (\tan x)' = \left(\frac{\sin x}{\cos x}\right)' = \frac{(\sin x)'\cos x - \sin x(\cos x)'}{\cos^2x}$

$$
= \frac {\cos x \cos x + \sin x \sin x}{\cos^ {2} x} = \frac {1}{\cos^ {2} x} = \sec^ {2} x.
$$

类似可得  $(\cot x)' = -\csc^2 x$

例3.2.4 求正割函数  $y = \sec x$  的导数

解  $y^\prime = (\sec x)' = \frac{0 - (\cos x)'}{\cos^2x} = \frac{\sin x}{\cos^2x} = \tan x\sec x.$

类似可得  $(\csc x)' = -\cot x \csc x$

例3.2.5 求曲线  $y = \sin x$  在  $x = \frac{\pi}{3}$  处的切线方程

解 函数  $y = f(x)$  在  $x = x_0$  的切线方程为  $y = f'(x_0)(x - x_0) + f(x_0)$ . 因为  $y'|_{x=\frac{\pi}{3}} = \cos x|_{x=\frac{\pi}{3}} = \cos \frac{\pi}{3} = \frac{1}{2}$ , 所以曲线  $y = \sin x$  在  $x = \frac{\pi}{3}$  处的切线为

$$
y = \frac {1}{2} \left(x - \frac {\pi}{3}\right) + \frac {\sqrt {3}}{2}.
$$

# 3.2.2 反函数的导数

设严格单调的连续函数  $x = g(y)$  在点  $y$  处可导, 且  $g'(y) \neq 0$ . 在此情况下, 它的反函数  $y = f(x)$  存在, 且也是严格单调的连续函数. 由于  $\Delta x \neq 0$  与  $\Delta y \neq 0$  等价, 而当  $\Delta x \to 0$  时  $\Delta y \to 0$ , 反之也对. 由此可得反函数  $y = f(x)$  的导数与直接函数  $x = g(y)$  的导数的关系:

$$
[ f (x) ] ^ {\prime} = \lim  _ {\Delta x \rightarrow 0} \frac {\Delta y}{\Delta x} = \frac {1}{\lim  _ {\Delta y \rightarrow 0} \frac {\Delta x}{\Delta y}} = \frac {1}{g ^ {\prime} (y)}.
$$

定理3.2.2 设函数  $x = g(y)$  严格单调可导，且  $g'(y) \neq 0$  ，则反函数  $y = f(x)$  可导，且

$$
[ f (x) ] ^ {\prime} = \frac {1}{g ^ {\prime} (y)}.
$$

例3.2.6 求反正弦函数  $y = \arcsin x$  的导数

解  $y = \arcsin x (-1 < x < 1)$  是  $x = \sin y\left(-\frac{\pi}{2} < y < \frac{\pi}{2}\right)$  的反函数, 故

$$
\left(\arcsin x\right) ^ {\prime} = \frac {1}{(\sin y) ^ {\prime}} = \frac {1}{\cos y}.
$$

因为  $-\frac{\pi}{2} < y < \frac{\pi}{2}$ , 所以  $\cos y > 0$ , 从而  $\cos y = \sqrt{1 - \sin^2 y} = \sqrt{1 - x^2}$ , 于是

$$
(\arcsin x) ^ {\prime} = \frac {1}{\sqrt {1 - x ^ {2}}} (- 1 <   x <   1).
$$

类似可得  $(\arccos x)' = -\frac{1}{\sqrt{1 - x^2}} (-1 < x < 1)$

例3.2.7 求反正切函数  $y = \arctan x$  的导数

解  $(\arctan x)' = \frac{1}{(\tan y)'} = \frac{1}{\sec^2 y} = \frac{1}{1 + \tan^2 y} = \frac{1}{1 + x^2}\quad (-\infty <  x <   + \infty).$

类似可得  $(\operatorname{arc cot} x)' = -\frac{1}{1 + x^2} (-\infty < x < +\infty)$ .

例3.2.8 求对数函数  $y = \log_a x$  的导数

解  $(\log_a x)' = \frac{1}{(a^y)'} = \frac{1}{a^y \cdot \ln a} = \frac{1}{x \ln a} (a > 0, a \neq 1, x > 0)$ .

# 3.2.3 复合函数的导数

设函数  $u = g(x)$  在点  $\pmb{x}$  处可导，函数  $y = f(u)$  在对应点  $\pmb{u}$ $(u = g(x))$  处可导，则有复合函数的求导法则.

定理3.2.3 设函数  $y = f(u)$  与  $u = g(x)$  均可导, 且  $f(g(x))$  有意义, 则复合函数  $y = f(g(x))$  在其定义区间内可导, 其导数为

$$
\frac {\mathrm {d} y}{\mathrm {d} x} = \frac {\mathrm {d} y}{\mathrm {d} u} \frac {\mathrm {d} u}{\mathrm {d} x}, \tag {3.2.1}
$$

或

$$
[ f (g (x)) ] ^ {\prime} = f ^ {\prime} (u) g ^ {\prime} (x).
$$

证 给  $x$  以增量  $\Delta x$ , 相应地  $u = g(x)$  有增量  $\Delta u = g(x + \Delta x) - g(x)$ , 从而得到增量  $\Delta y$ . 由于  $y = f(u)$  可导, 知

$$
\lim  _ {\Delta u \to 0} \frac {\Delta y}{\Delta u} = f ^ {\prime} (u).
$$

于是存在当  $\Delta u\to 0$  时的无穷小  $\alpha = \alpha (u)$  ，使得

$$
\frac {\Delta y}{\Delta u} = f ^ {\prime} (u) + \alpha (u),
$$

或

$$
\Delta y = f ^ {\prime} (u) \Delta u + \alpha (u) \Delta u,
$$

两边同除  $\Delta x$  ，得到

$$
\frac {\Delta y}{\Delta x} = f ^ {\prime} (u) \frac {\Delta u}{\Delta x} + \alpha (u) \frac {\Delta u}{\Delta x}.
$$

注意到  $u = g(x)$  连续, 所以当  $\Delta x \to 0$  时, 有  $\Delta u \to 0$ . 因此

$$
[ f (g (x)) ] ^ {\prime} = \lim  _ {\Delta x \rightarrow 0} \frac {\Delta y}{\Delta x} = f ^ {\prime} (u) \lim  _ {\Delta x \rightarrow 0} \frac {\Delta u}{\Delta x} + \lim  _ {\Delta x \rightarrow 0} \alpha (u) \frac {\Delta u}{\Delta x} = f ^ {\prime} (u) g ^ {\prime} (x),
$$

即

$$
\left[ f (g (x)) \right] ^ {\prime} = f ^ {\prime} (u) g ^ {\prime} (x),
$$

或

$$
\frac {\mathrm {d} y}{\mathrm {d} x} = \frac {\mathrm {d} y}{\mathrm {d} u} \frac {\mathrm {d} u}{\mathrm {d} x}.
$$

复合函数求导法则又称为链法则

反复应用此公式可把上述复合函数的求导法则推广到由三个或更多个函数复合而成的函数. 例如, 若  $z = f(y), y = g(x), x = h(t)$  都可导, 则

$$
\left[ f \left(g (h (t))\right) \right] ^ {\prime} = f ^ {\prime} (y) g ^ {\prime} (x) h ^ {\prime} (t),
$$

或

$$
\frac {\mathrm {d} z}{\mathrm {d} t} = \frac {\mathrm {d} z}{\mathrm {d} y} \frac {\mathrm {d} y}{\mathrm {d} x} \frac {\mathrm {d} x}{\mathrm {d} t}.
$$

应用复合函数求导法则, 实际上是先在被求导的函数中找一个中间变量, 以这个中间变量作为自变量的函数可以利用求导公式, 再应用复合函数求导法则就可以求得所给函数的导数. 例如, 求  $y = \mathrm{e}^{\sin x}$  的导数, 令  $\sin x = u, y = \mathrm{e}^{u}$ , 而  $y$  对  $u$  求导可利用求导公式,  $u$  对  $x$  求导也可利用求导公式, 于是利用复合函数求导法则得  $\frac{\mathrm{d}y}{\mathrm{d}x} = \frac{\mathrm{d}y}{\mathrm{d}u} \frac{\mathrm{d}u}{\mathrm{d}x} = \mathrm{e}^{u} \cdot \cos x = \mathrm{e}^{\sin x} \cos x$ .

例3.2.9 设  $y = (5x + 3)^{10}$ , 求  $y$  的导数

解  $(5x + 3)^{10}$  是由  $y = u^{10}$  和  $u = 5x + 3$  复合而成的，由链法则，得

$$
\frac {\mathrm {d} y}{\mathrm {d} x} = \frac {\mathrm {d} u ^ {1 0}}{\mathrm {d} u} \cdot \frac {\mathrm {d} (5 x + 3)}{\mathrm {d} x} = 1 0 u ^ {9} \cdot 5 = 5 0 (5 x + 3) ^ {9}.
$$

例3.2.10 设  $y = \cos \sqrt{x^2 + 1}$ , 求  $y$  的导数

解  $y = \cos \sqrt{x^2 + 1}$  是由  $y = \cos u, u = \sqrt{v}, v = x^2 + 1$  复合而成的函数，由链法则，得

$$
\frac {\mathrm {d} y}{\mathrm {d} x} = \frac {\mathrm {d} y}{\mathrm {d} u} \frac {\mathrm {d} u}{\mathrm {d} v} \frac {\mathrm {d} v}{\mathrm {d} x} = - \sin u \frac {1}{2 \sqrt {v}} 2 x = - \frac {x \sin \sqrt {x ^ {2} + 1}}{\sqrt {x ^ {2} + 1}}.
$$

注 要进行复合函数的求导, 首先将其分解成若干个简单函数, 然后再用链法则求导, 因此分解特别重要. 当熟练掌握链法则后, 就不必一一写出中间变量, 只要分析清楚函数的复合关系, 就可直接求出复合函数对自变量的导数.

例3.2.11 设  $y = \mathrm{e}^{\sin \frac{1}{x}}$  ，求  $y$  的导数

解  $y^\prime = \left(\mathrm{e}^{\sin \frac{1}{x}}\right)^\prime = \mathrm{e}^{\sin \frac{1}{x}}\cos \frac{1}{x}\left(\frac{1}{x}\right)^\prime = -\frac{1}{x^2}\mathrm{e}^{\sin \frac{1}{x}}\cos \frac{1}{x}.$

有些函数比较特别, 无法分解成能用基本求导公式的函数, 如  $y = x^x$ , 这种函数称为幂指函数. 这类函数可以用对数求导法求导.

函数  $|f(x)|$  的对数  $\ln |f(x)|$  可以看成由  $w = \ln |y|$ ,  $y = f(x)$  复合而成, 所以

$$
\left[ \ln | f (x) | \right] ^ {\prime} = \frac {1}{f (x)} f ^ {\prime} (x),
$$

因此有

$$
f ^ {\prime} (x) = f (x) \left[ \ln | f (x) | \right] ^ {\prime}. \tag {3.2.2}
$$

公式 (3.2.2) 称为对数求导法公式, 它将求一个函数的导数的问题转化为求这个函数的绝对值的对数导数的问题. 幂指函数  $x^x$  通过取对数就变成了  $x \ln x$ , 求导十分容易. 对数求导法不仅能对幂指函数求导, 还能对一些复杂的问题求导.

例3.2.12 求 (1)  $y = x^x$ ; (2)  $y = x^{\sin x}$  的导数

解 (1) 根据公式 (3.2.2), 得

$$
y ^ {\prime} = x ^ {x} (x \ln x) ^ {\prime} = x ^ {x} \left(x \cdot \frac {1}{x} + \ln x\right) = x ^ {x} (1 + \ln x).
$$

(2)  $y^\prime = y(\ln y)' = x^{\sin x}(\sin x\ln x)' = x^{\sin x}\left(\cos x\ln x + \frac{\sin x}{x}\right).$

对数求导法还适用于由若干因式连乘、连除所得的复合函数的求导.

例3.2.13 设  $y = \frac{(x^2 + 1)^3\sqrt[4]{x - 2}}{\sqrt[5]{(5x - 9)^2}}$  求  $y$  的导数

解 对  $y = \frac{(x^2 + 1)^3\sqrt[4]{x - 2}}{\sqrt[5]{(5x - 9)^2}}$  两边取对数, 得

$$
\ln y = 3 \ln (x ^ {2} + 1) + \frac {1}{4} \ln (x - 2) - \frac {2}{5} \ln (5 x - 9),
$$

两边求导，注意把  $\ln y$  看成复合函数，于是

$$
y ^ {\prime} \frac {1}{y} = \left[ 3 \ln (x ^ {2} + 1) + \frac {1}{4} \ln (x - 2) - \frac {2}{5} \ln (5 x - 9) \right] ^ {\prime},
$$

因此

$$
\begin{array}{l} y ^ {\prime} = y \cdot \left[ 3 \ln (x ^ {2} + 1) + \frac {1}{4} \ln (x - 2) - \frac {2}{5} \ln (5 x - 9) \right] ^ {\prime} \\ = \frac {\left(x ^ {2} + 1\right) ^ {3} \sqrt [ 4 ]{x - 2}}{\sqrt [ 5 ]{(5 x - 9) ^ {2}}} \left[ \frac {6 x}{x ^ {2} + 1} + \frac {1}{4 (x - 2)} - \frac {2}{5 x - 9} \right]. \\ \end{array}
$$

本题也可以直接利用公式 (3.2.2).

取对数可以简化函数, 变乘幂为乘积, 化积、商为加、减, 大家可以根据这一特点决定是否用对数求导法.

# 3.2.4 基本初等函数的导数公式与求导法则

由于初等函数是由基本初等函数经过有限次四则运算和复合运算生成的，因此知道了基本初等函数的导数公式及四则运算、复合函数求导法则，初等函数的求导问题就解决了。

# 基本初等函数的导数公式

(1)  $(C)' = 0$  ( $C$  是常数);

(2)  $(x^{\alpha})' = \alpha x^{\alpha - 1}$  ( $\alpha$  为任何实数);

(3)  $(\sin x)' = \cos x$

$$
\left(\cos x\right) ^ {\prime} = - \sin x,
$$

$$
(\tan x) ^ {\prime} = \sec^ {2} x,
$$

$$
(\cot x) ^ {\prime} = - \csc^ {2} x,
$$

$$
\left(\sec x\right) ^ {\prime} = \sec x \tan x,
$$

$$
(\csc x) ^ {\prime} = - \csc x \cot x;
$$

(4)  $(\arcsin x)' = -(\arccos x)' = \frac{1}{\sqrt{1 - x^2}}$

$$
(| x | <   1),
$$

$$
\left(\arctan x\right) ^ {\prime} = - \left(\operatorname {a r c} \cot x\right) ^ {\prime} = \frac {1}{1 + x ^ {2}};
$$

(5)  $(a^x)' = a^x\ln a (a > 0, a \neq 1)$ ,

$$
\left(\mathrm {e} ^ {x}\right) ^ {\prime} = \mathrm {e} ^ {x};
$$

(6)  $(\log_a x)' = \frac{1}{x\ln a} (a > 0,a\neq 1),$

$$
(\ln x) ^ {\prime} = \frac {1}{x}.
$$

# 求导法则

(1)  $[u(x)\pm v(x)]' = u'(x)\pm v'(x);$

(2)  $[u(x)v(x)]' = u'(x)v(x) + u(x)v'(x),$

$$
[ k u (x) ] ^ {\prime} = k u ^ {\prime} (x);
$$

(3)  $\left[\frac{u(x)}{v(x)}\right]' = \frac{u'(x)v(x) - u(x)v'(x)}{v^2(x)}$  ( $v(x) \neq 0$ );

(4) 反函数求导法则  $\frac{\mathrm{d}y}{\mathrm{d}x} = \frac{1}{\frac{\mathrm{d}x}{\mathrm{d}y}};$

(5) 复合函数求导法则  $\frac{\mathrm{dy}}{\mathrm{dx}} = \frac{\mathrm{dy}}{\mathrm{du}}\frac{\mathrm{du}}{\mathrm{dx}}.$

# 习题 3.2

1. 求下列函数的导数：

(1)  $y = x^{2} - 3\cos x + 2^{x} + \ln 2;$

(2)  $y = 3\tan x + \csc x + 2$

(3)  $y = \ln x + 2\log_3x + 4\lg x;$

(4)  $y = \sqrt{x\sqrt{x\sqrt{x}}}$

(5)  $y = \frac{2 + 3x + 4x^2}{x}$ ;

(6)  $y = (3x + 1)(4x + 3)$ ;

(7)  $y = 3\sin x\cdot \mathrm{e}^x$

(8)  $y = x\ln x + \frac{\ln x}{x}$

(9)  $y = \frac{1}{x + \cos x}$ ;

(10)  $y = \frac{1 - \ln x}{1 + \ln x}$ ;

(11)  $y = \frac{1}{1 - x + x^2}$ ;

(12)  $y = \frac{1 + x - x^2}{1 - x + x^2}$ ;

(13)  $y = x^{2}\ln x\cos x$

(14)  $y = (1 + x^{2})$  arctan  $\pmb{x}$  arc cot  $\pmb{x}$

2. 求下列函数的导数：

(1)  $y = (2 - 5x)^{30}$ ;

(2)  $y = 5\sin (1 - 2x)$

(3)  $y = \mathrm{e}^{-\sin^2 x}$

(4)  $y = \arccos \frac{1}{x}$ ;

(5)  $y = \ln \left(x + \sqrt{x^2 + a^2}\right)$ ;

(6)  $y = \arctan{\frac{x + 1}{x - 1}}$ ;

(7)  $y = \ln (\sec x + \tan x)$ ;

(8)  $y = \ln [\ln (\ln x)]$

(9)  $y = \frac{\sqrt{1 + x} - \sqrt{1 - x}}{\sqrt{1 + x} + \sqrt{1 - x}};$

(10)  $y = \arcsin{\sqrt{\frac{1 - x}{1 + x}}}$ ;

(11)  $y = \sin^n x \cos nx$ ;

(12)  $y = \ln \cos x \arctan \frac{1}{x}$ .

3. 求下列函数的导数：

(1)  $y = x\sqrt{\frac{1 - x}{1 + x}}$ ;

(2)  $y = \frac{x^2}{1 - x} \sqrt[3]{\frac{3 - x}{(3 + x)^2}}$ ;

(3)  $y = \sqrt[3]{x}$

(4)  $y = x^{x^a} + x^{a^x} + a^{x^x}$ .

4. 设  $f(x), g(x)$  都可导, 求下列函数  $y$  的导数:

(1)  $y = f(\sin^2 x) + f(\cos^2 x)$

(2)  $y = \arctan \frac{f(x)}{g(x)} \quad (g(x) \neq 0)$ ;

(3)  $y = [f(x)]^{g(x)} (f(x) > 0, g(x) \neq 0)$ .

5. 设  $\frac{\mathrm{d}}{\mathrm{d}x} f(x) = u(x), h(x) = x^2\sin x,$  求  $\frac{\mathrm{d}}{\mathrm{d}x} f(h(x))$

6. 证明下列命题：

(1) 可导的偶函数的导数是奇函数；

(2) 可导的奇函数的导数是偶函数；

(3) 可导的周期函数的导数是具有相同周期的周期函数

# 3.3 高阶导数

在运动学中, 不但需要了解物体的速度, 而且需要了解运动速度的变化率, 即加速度问题. 因为变速直线运动的速度  $v(t)$  是位置函数  $s(t)$  对时间  $t$  的导数, 而加速度  $a(t)$  是速度  $v(t)$  对时间  $t$  的导数, 所以加速度  $a(t)$  是位置函数对时间  $t$  的导数的导数. 在工程学中, 常常需要了解曲线的斜率的变化程度以求得曲率的弯曲程度, 即需要讨论斜率函数的导数问题. 在进一步讨论函数的性质时, 也会遇到类似的情况, 也就是说, 对一个可导函数求导之后, 还需要研究其导函数的导数问题.

我们称函数  $y = f(x)$  本身为它的零阶导数,  $\frac{\mathrm{dy}}{\mathrm{dx}} = f'(x)$  是  $f(x)$  的一阶导数.  $y' = f'(x)$  的导数称为  $y = f(x)$  的二阶导数, 记为  $y''$  或  $f''(x)$  或  $\frac{\mathrm{d}^2y}{\mathrm{d}x^2}$ . 二阶导数的导数称为三阶导数, 记为  $y'''$  或  $f'''(x)$  或  $\frac{\mathrm{d}^3y}{\mathrm{d}x^3}$ . 一般地,  $(n - 1)$  阶导数的导数称为  $n$  阶导数. 当  $n > 3$  时, 记为  $y^{(n)}$  或  $f^{(n)}(x)$  或  $\frac{\mathrm{d}^ny}{\mathrm{d}x^n}$ .

二阶及二阶以上的导数都称为高阶导数. 函数  $f(x)$  的各阶导数在点  $x = x_0$  处的数值记为  $f'(x_0), f''(x_0), \ldots, f^{(n)}(x_0)$ , 或  $y'|_{x = x_0}, y''|_{x = x_0}, \ldots, y^{(n)}|_{x = x_0}$ .

求高阶导数就是多次接连地求导数, 所以, 仍可用前面学过的求导方法来计算高阶导数.

例3.3.1 设  $y = x^4$  ，求  $y''$

解  $y^\prime = 4x^3$  ，  $y'' = 12x^{2}$

例3.3.2 设  $y = a^{x}$  ，求  $y^{(n)} (a > 0, a \neq 1)$

解  $y^\prime = a^x\ln a,y'' = a^x\ln^2 a.$

一般地,  $y^{(n)} = a^x \ln^n a$  ( $n = 1,2,\dots$ ).

例3.3.3 设  $y = \sin x$  ，求  $y^{(n)}$

解  $y^\prime = \cos x = \sin \left(x + \frac{\pi}{2}\right)$

$$
y ^ {\prime \prime} = \cos \left(x + \frac {\pi}{2}\right) = \sin \left(x + \frac {\pi}{2} + \frac {\pi}{2}\right) = \sin \left(x + 2 \cdot \frac {\pi}{2}\right);
$$

$$
y ^ {\prime \prime \prime} = \cos \left(x + 2 \cdot \frac {\pi}{2}\right) = \sin \left(x + 3 \cdot \frac {\pi}{2}\right);
$$

···

一般地,  $y^{(n)} = \sin \left(x + \frac{n\pi}{2}\right)$

类似可得  $(\cos x)^{(n)} = \cos \left(x + \frac{n\pi}{2}\right)$

例3.3.4 设  $y = \sin (ax + b)$  ，求  $y^{(n)}$

解 令  $ax + b = t$  ，利用复合函数求导法则可得

$$
y ^ {\prime} = a \sin \left(a x + b + \frac {\pi}{2}\right);
$$

$$
y ^ {\prime \prime} = a ^ {2} \sin \left(a x + b + 2 \cdot \frac {\pi}{2}\right);
$$

···

一般地,  $y^{(n)} = a^n\sin \left(ax + b + \frac{n\pi}{2}\right)$

类似可得  $[ \cos (a x + b) ] ^ { n } = a ^ { n } \cos \left( a x + b + \frac { n \pi } { 2 } \right) .$

例3.3.5 设  $y = \cos^4 x$  ，求  $y^{(n)}$

解 因为

$$
\begin{array}{l} \cos^ {4} x = \left(\frac {1 + \cos 2 x}{2}\right) ^ {2} = \frac {1}{4} \left(1 + 2 \cos 2 x + \frac {1 + \cos 4 x}{2}\right) \\ = \frac {1}{8} (3 + 4 \cos 2 x + \cos 4 x), \\ \end{array}
$$

所以

$$
\begin{array}{l} y ^ {(n)} = \frac {1}{8} \left(0 + 4 \cos \left(2 x + \frac {n \pi}{2}\right) \cdot 2 ^ {n} + \cos \left(4 x + \frac {n \pi}{2}\right) \cdot 4 ^ {n}\right) \\ = 2 ^ {n - 1} \cos \left(2 x + \frac {n \pi}{2}\right) + 2 ^ {2 n - 3} \cos \left(4 x + \frac {n \pi}{2}\right). \\ \end{array}
$$

例3.3.6 设  $y = \frac{1}{ax + b}$  求  $y^{(n)}$

解  $y^\prime = \left(\frac{1}{ax + b}\right)^\prime = \frac{-a}{(ax + b)^2};$

$$
y ^ {\prime \prime} = \left[ \frac {- a}{(a x + b) ^ {2}} \right] ^ {\prime} = \frac {2 a ^ {2}}{(a x + b) ^ {3}};
$$

$$
y ^ {\prime \prime \prime} = \left[ \frac {2 a ^ {2}}{(a x + b) ^ {3}} \right] ^ {\prime} = \frac {- 6 a ^ {3}}{(a x + b) ^ {4}};
$$

···

一般地，  $y^{(n)} = \frac{(-1)^n n! a^n}{(ax + b)^{n+1}}.$

例3.3.7 设  $y = \frac{ax + b}{cx + d} (ad - bc\neq 0,c\neq 0)$  ，求  $y^{(n)}$

解  $y = \frac{a}{c} +\frac{bc - ad}{c^2}\cdot \frac{1}{x + \frac{d}{-}}$  利用例3.3.6结果可得

$$
y ^ {(n)} = \frac {b c - a d}{c ^ {2}} \cdot \frac {(- 1) ^ {n} n !}{\left(x + \frac {d}{c}\right) ^ {n + 1}}.
$$

例3.3.8 设  $y = \ln (1 + x)$  ，求  $y^{(n)}$

解  $y^\prime = \frac{1}{x + 1}$  利用例3.3.6结果可得

$$
y ^ {(n)} = \frac {(- 1) ^ {n - 1} (n - 1) !}{(x + 1) ^ {n}}.
$$

如果函数  $u = u(x)$  及  $v = v(x)$  都在  $x$  处具有  $n$  阶导数, 那么有:

(1)  $[u(x)\pm v(x)]^{(n)} = u^{(n)}(x)\pm v^{(n)}(x);$

(2)  $[cu(x)]^{(n)} = cu^{(n)}(x)$ ;

(3)  $[u(x)v(x)]^{(n)} = \sum_{i=0}^{n} \mathrm{C}_n^i u^{(i)}(x)v^{(n-i)}(x)$ .

公式 (3) 称为莱布尼茨公式,  $\mathbf{C}_n^i$  是组合数. 有兴趣的读者可以运用数学归纳法证明这个公式.

例3.3.9 设  $y = x^{2}\sin x$  ，求  $y^{(100)}$

解 设  $u = x^2, v = \sin x$ ，则

$$
u ^ {\prime} = 2 x, \quad u ^ {\prime \prime} = 2, \quad u ^ {\prime \prime \prime} = 0, \dots , u ^ {(1 0 0)} = 0;
$$

$$
v ^ {(n)} = \sin \left(x + \frac {n \pi}{2}\right) \quad (n = 0, 1, 2, \dots , 1 0 0).
$$

代入莱布尼茨公式得

$$
\begin{array}{l} y ^ {(1 0 0)} = \left(x ^ {2} \sin x\right) ^ {(1 0 0)} \\ = C _ {1 0 0} ^ {0} x ^ {2} \sin \left(x + \frac {1 0 0 \pi}{2}\right) + C _ {1 0 0} ^ {1} 2 x \sin \left(x + \frac {9 9 \pi}{2}\right) + C _ {1 0 0} ^ {2} 2 \sin \left(x + \frac {9 8 \pi}{2}\right) \\ = x ^ {2} \sin x - 2 0 0 x \cos x - 9 9 0 0 \sin x. \\ \end{array}
$$

# 习题 3.3

1. 如图3.2所示，  $A, B, C, D, E$  五点中哪一点的  $\frac{\mathrm{d}y}{\mathrm{d}x}$  和  $\frac{\mathrm{d}^2y}{\mathrm{d}x^2}$  都为负？

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/e1a5e78c727d84295c5e2a95e61dac6d7f4355a18965e0eb86ce85e148355b99.jpg)



图3.2


2. 求下列函数的二阶导数：

(1)  $y = x\ln x$

(2)  $y = (1 + x^{2})\arctan x$

(3)  $y = \ln \left(x + \sqrt{1 + x^2}\right)$ ;

(4)  $y = x[\sin (\ln x) + \cos (\ln x)]$ .

3. 求下列函数的  $n$  阶导数：

(1)  $y = \ln x$

(2)  $y = x\ln x$

(3)  $y = x\mathrm{e}^{-x}$

(4)  $y = \frac{1 - x}{1 + x}$

(5)  $y = \sin^2 x$

(6)  $y = \frac{1}{x^2 - a^2}$ ;

(7)  $y = x^{2}\sin 3x$

(8)  $y = (x^{2} + 2x + 2)\mathrm{e}^{x}$

4. 求证:  $y = (\arcsin x)^2$  满足关系式

$$
(1 - x ^ {2}) y ^ {(n + 2)} - (2 n + 1) x y ^ {(n + 1)} - n ^ {2} y ^ {(n)} = 0 \quad (n \geqslant 1).
$$

# 3.4 隐函数和由参数方程确定的函数的导数

# 3.4.1 隐函数的导数

通常用  $y = f(x)$  表示函数关系, 能用这种方式表示的函数称为显函数. 但有些函数用方程  $F(x, y) = 0$  给出, 也就是变量  $x$  与  $y$  混在一起难以分开. 如果在方程  $F(x, y) = 0$  中, 对于在某非空数集  $D$  内的每一个  $x$  值, 相应地总有满足这个方程唯一的  $y$  值与之对应, 则称方程  $F(x, y) = 0$  在非空数集  $D$  内确定了一个隐函数  $y(x)$ . 隐函数中的因变量  $y$  不一定能用自变量直接表示出来, 即不一定能写成  $y = f(x)$  这种显函数的形式.

若在  $F(x,y) = 0$  中确定  $\pmb{y}$  是  $\pmb{x}$  的函数, 要求  $y^\prime$ , 可先将  $F(x,y) = 0$  两端对  $\pmb{x}$  求导, 在求导过程中视  $\pmb{y}$  为  $\pmb{x}$  的函数 (即  $\pmb{y}$  是一个中间变量). 求导之后得到一个关于  $\pmb{y}^{\prime}$  的方程, 解此方程便可得  $\pmb{y}^{\prime}$  的表达式, 在此表达式中允许含有  $\pmb{y}$ , 不必 (有时也不可能) 将  $\pmb{y}^{\prime}(\pmb{x})$  表示为  $\pmb{x}$  的显函数.

例3.4.1 求由方程  $\mathrm{e}^y + xy - \mathrm{e} = 0$  所确定的隐函数  $y(x)$  在  $x = 0$  处的导数

解 在恒等式  $\mathbf{e}^y + xy - \mathbf{e} = 0$  两边都对  $x$  求导, 得

$$
e ^ {y} y ^ {\prime} + x y ^ {\prime} + y = 0,
$$

所以  $y' = -\frac{y}{\mathrm{e}^y + x} (\mathrm{e}^y + x \neq 0)$ . 当  $x = 0$  时, 从所给的方程求得  $y = 1$ , 因此  $y'|_{x=0} = -\frac{1}{\mathrm{e}}$ .

例3.4.2 求椭圆  $\frac{x^2}{16} +\frac{y^2}{9} = 1$  在点  $\left(2,\frac{3}{2}\sqrt{3}\right)$  处的切线方程

解 由导数的几何意义知道，所求切线的斜率为

$$
k = y ^ {\prime} | _ {x = 2}.
$$

将椭圆方程的两边对  $x$  求导，有

$$
\frac {x}{8} + \frac {2}{9} y y ^ {\prime} = 0,
$$

所以

$$
y ^ {\prime} = - \frac {9 x}{1 6 y}.
$$

将  $x = 2$  ，  $y = \frac{3}{2}\sqrt{3}$  代入上式，得  $y^\prime |_{x = 2} = -\frac{\sqrt{3}}{4}.$

于是所求切线方程为  $y - \frac{3}{2}\sqrt{3} = -\frac{\sqrt{3}}{4}(x - 2)$ , 或  $\sqrt{3}x + 4y - 8\sqrt{3} = 0$ .

例3.4.3 设隐函数为  $y = \sin (x + y)$ ，求  $y''$

解 将  $y = \sin (x + y)$  两端对  $x$  求导, 得

$$
y ^ {\prime} = \cos (x + y) (x + y) ^ {\prime} = \cos (x + y) (1 + y ^ {\prime}), \tag {3.4.1}
$$

即

$$
y ^ {\prime} = \frac {\cos (x + y)}{1 - \cos (x + y)}. \tag {3.4.2}
$$

再将(3.4.1)式两端对  $\pmb{x}$  求导，得

$$
y ^ {\prime \prime} = - \sin (x + y) (1 + y ^ {\prime}) ^ {2} + y ^ {\prime \prime} \cos (x + y),
$$

解得

$$
y ^ {\prime \prime} = \frac {\sin (x + y)}{\cos (x + y) - 1} (1 + y ^ {\prime}) ^ {2}. \tag {3.4.3}
$$

将(3.4.2)代入(3.4.3)得

$$
y ^ {\prime \prime} = \frac {\sin (x + y)}{\cos (x + y) - 1} \left(1 + \frac {\cos (x + y)}{1 - \cos (x + y)}\right) ^ {2} = \frac {\sin (x + y)}{[ \cos (x + y) - 1 ] ^ {3}}.
$$

注 在求隐函数的二阶导数的过程中, 若整理出二阶导数  $y''$  可用  $y', y, x$  来表示, 如 (3.4.3) 式, 此时应注意将  $y'$  用已求得的  $y'$  的关于  $x, y$  的表达式替换, 即  $y''$  的表达式允许含有  $x, y$ , 但不应出现  $y'$ .

例3.4.4 设  $x^{y} = y^{x}$ $(x > 0, y > 0)$ , 求  $\frac{\mathrm{dy}}{\mathrm{dx}}$ .

解 两边都是幂指函数, 故对  $x^{y} = y^{x}$  两边取对数, 得

$$
y \ln x = x \ln y.
$$

两边对  $x$  求导，得

$$
y ^ {\prime} \ln x + \frac {y}{x} = \ln y + \frac {x}{y} y ^ {\prime},
$$

即

$$
\frac {\mathrm {d} y}{\mathrm {d} x} = y ^ {\prime} = \frac {y (x \ln y - y)}{x (y \ln x - x)}.
$$

# 3.4.2 由参数方程确定的函数的导数

在实际问题中, 函数  $y$  与自变量  $x$  可能不直接由  $y = f(x)$  表示, 而是通过一参变量  $t$  来确定函数关系, 即给定参数方程

$$
\left\{ \begin{array}{l} x = \varphi (t), \\ y = \psi (t). \end{array} \right. \tag {3.4.4}
$$

如果(3.4.4)式可以确定变量  $y$  是  $\pmb{x}$  的函数, 称此函数为由参数方程所确定的函数

设  $x = \varphi(t)$  有连续的反函数  $t = \varphi^{-1}(x), \varphi(t), \psi(t)$  都可导, 且  $\varphi'(t) \neq 0$ , 则由复合函数和反函数的求导法则可得

$$
\frac {\mathrm {d} y}{\mathrm {d} x} = \frac {\mathrm {d} y}{\mathrm {d} t} \frac {\mathrm {d} t}{\mathrm {d} x} = \frac {\mathrm {d} y}{\mathrm {d} t} \frac {1}{\frac {\mathrm {d} x}{\mathrm {d} t}} = \frac {\psi^ {\prime} (t)}{\varphi^ {\prime} (t)}.
$$

这就是由参数方程确定的函数 (3.4.4) 的求导公式

若  $x = \varphi (t),y = \psi (t)$  二阶可导，在求完一阶导数  $\frac{\mathrm{dy}}{\mathrm{dx}}$  后，可设想由参数方程表示函数

$$
\left\{ \begin{array}{l} x = \varphi (t), \\ \frac {\mathrm {d} y}{\mathrm {d} x} = \frac {\psi^ {\prime} (t)}{\varphi^ {\prime} (t)}, \end{array} \right.
$$

再次应用参数方程求导公式, 得

$$
\frac {\mathrm {d} ^ {2} y}{\mathrm {d} x ^ {2}} = \frac {\mathrm {d}}{\mathrm {d} x} \left(\frac {\mathrm {d} y}{\mathrm {d} x}\right) = \frac {\frac {\mathrm {d}}{\mathrm {d} t} \left(\frac {\mathrm {d} y}{\mathrm {d} x}\right)}{\frac {\mathrm {d} x}{\mathrm {d} t}} = \frac {\frac {\mathrm {d}}{\mathrm {d} t} \left(\frac {\psi^ {\prime} (t)}{\varphi^ {\prime} (t)}\right)}{\varphi^ {\prime} (t)} = \frac {\psi^ {\prime \prime} (t) \varphi^ {\prime} (t) - \varphi^ {\prime \prime} (t) \psi^ {\prime} (t)}{[ \varphi^ {\prime} (t) ] ^ {3}}.
$$

例3.4.5 求由摆线的参数方程  $\left\{ \begin{array}{ll}x = a(t - \sin t),\\ y = a(1 - \cos t) \end{array} \right.$  所确定的函数  $y = y(x)$  的一阶导数  $\frac{\mathrm{dy}}{\mathrm{dx}}$  和二阶导数  $\frac{\mathrm{d}^2y}{\mathrm{dx}^2}$

解  $\frac{\mathrm{d}y}{\mathrm{d}x} = \frac{\frac{\mathrm{d}y}{\mathrm{d}t}}{\frac{\mathrm{d}x}{\mathrm{d}t}} = \frac{a\sin t}{a(1 - \cos t)} = \frac{\sin t}{1 - \cos t}$  （ $t \neq 2n\pi, n$  为整数），

$$
\begin{array}{l} \frac {\mathrm {d} ^ {2} y}{\mathrm {d} x ^ {2}} = \frac {\mathrm {d}}{\mathrm {d} t} \left(\frac {\sin t}{1 - \cos t}\right) \frac {1}{\frac {\mathrm {d} x}{\mathrm {d} t}} = \frac {\cos t (1 - \cos t) - \sin^ {2} t}{(1 - \cos t) ^ {2}} \frac {1}{a (1 - \cos t)} \\ = - \frac {1}{a (1 - \cos t) ^ {2}} \quad (t \neq 2 n \pi , n \text {为 整 数}). \\ \end{array}
$$

# 3.4.3 相关变化率

先看一个例子.

例3.4.6 将水注入锥形容器中, 其速率为  $4\mathrm{m}^3/\mathrm{min}$ . 设锥形容器的高为  $8\mathrm{m}$ , 顶面直径为  $6\mathrm{m}$ , 求当水深为  $5\mathrm{m}$  时, 水面上升的速率.

解 在注水过程中, 水深  $h$  和水的体积  $V$  都是时间的函数, 即  $h = h(t), V = V(t)$ . 水面上升的速率就是水深  $h(t)$  关于时间  $t$  的变化率. 要直接写出  $h(t)$  的表达式很困难, 但可以先求出  $h(t)$  与  $V(t)$  之间的关系. 由于  $V(t) = \frac{1}{3} \pi r^2(t) h(t)$ , 其中  $r(t)$  是水面半径; 再由  $r(t) = \frac{3}{8} h(t)$  得  $h(t)$  与  $V(t)$  之间的关系为

$$
V (t) = \frac {3 \pi}{6 4} h ^ {3} (t). \tag {3.4.5}
$$

上式两边对  $t$  求导，得

$$
\frac {\mathrm {d} V}{\mathrm {d} t} = \frac {9 \pi}{6 4} h ^ {2} (t) \frac {\mathrm {d} h}{\mathrm {d} t}. \tag {3.4.6}
$$

由题设, 已知注水速率为  $4\mathrm{m}^3/\mathrm{min}$ , 即  $\frac{\mathrm{d}V}{\mathrm{d}t} = 4$ , 将此式与  $h(t) = 5$  代入 (3.4.6) 式, 即得当  $h = 5$  时水面上升的速率为  $\left.\frac{\mathrm{d}h}{\mathrm{d}t}\right|_{h=5} = \frac{4 \cdot 64}{9\pi \cdot 5^2} = \frac{256}{225\pi}\mathrm{m/min}$ .

在本例中, 两个变量  $V$  与  $h$  都是  $t$  的函数, 并且可以建立  $h$  与  $V$  的关系式(3.4.5). 为了求  $h$  对自变量  $t$  的变化率, 先将 (3.4.5) 对变量  $t$  求导, 得到用  $\frac{\mathrm{d}V}{\mathrm{d}t}$  表示的  $\frac{\mathrm{d}h}{\mathrm{d}t}$ , 最后利用  $\frac{\mathrm{d}V}{\mathrm{d}t}$  计算出  $\frac{\mathrm{d}h}{\mathrm{d}t}$ . 这里的变量  $V$  称为变量  $h$  的相关变量, 关系式(3.4.5) 称为相关方程. 这种利用相关变量的变化率去求未知函数的变化率问题, 称为相关变化率问题. 知道了这两个变化率之间的关系, 就可以从其中一个变化率求出另一个变化率.

例3.4.7 落在平静水面的石头, 产生同心波纹, 若最外一圈波半径的增大率为  $6\mathrm{m} / \mathrm{s}$ , 问在2s末扰动水面面积的增大率为多少?

解 设波半径为  $x$ , 时间为  $t$ , 则  $x = 6t$ , 波动面积  $S = \pi x^2$ . 于是  $x$  与  $S$  是相关变量, 并且都是  $t$  的函数. 故两边对  $t$  求导, 从而有

$$
\frac {\mathrm {d} S}{\mathrm {d} t} = 2 \pi x \frac {\mathrm {d} x}{\mathrm {d} t} = 1 2 \pi t \frac {\mathrm {d} x}{\mathrm {d} t}.
$$

当  $\frac{\mathrm{d}x}{\mathrm{d}t} = 6, t = 2$  时,  $\frac{\mathrm{d}S}{\mathrm{d}t} = 12 \cdot \pi \cdot 2 \cdot 6 = 144\pi \approx 452.4(\mathrm{m}^2/\mathrm{s})$ .

所以在2s末扰动水面面积的增长率约为  $452.4\mathrm{m}^2 /\mathrm{s}$

# 习题 3.4

1. 求下列方程所确定的隐函数  $y$  的导数  $\frac{\mathrm{d}y}{\mathrm{d}x}$

(1)  $\sqrt{x} +\sqrt{y} = \sqrt{a};$

(2)  $\mathrm{e}^y = \sin (x + y)$

(3)  $x\mathrm{e}^{y} + y\mathrm{e}^{x} = 1$ ;

(4)  $x^{3} + y^{3} - 3xy = 0;$

(5)  $y = \log_y x$

(6)  $\arctan \frac{y}{x} = \ln \sqrt{x^2 + y^2}$ .

2. 求曲线  $x^{\frac{2}{3}} + y^{\frac{2}{3}} = a^{\frac{2}{3}}$  在点  $\left(\frac{\sqrt{2}}{4}a, \frac{\sqrt{2}}{4}a\right)$  处的切线方程和法线方程

3. 求下列方程所确定的隐函数的二阶导数  $\frac{\mathrm{d}^2y}{\mathrm{d}x^2}$

(1)  $xy = \mathrm{e}^{x + y}$

(2)  $y = 1 + x\mathrm{e}^{y}$

4. 求下列参数方程所确定的函数的一阶导数  $\frac{\mathrm{d}y}{\mathrm{d}x}$  和二阶导数  $\frac{\mathrm{d}^2y}{\mathrm{d}x^2}$ :

(1)  $\left\{ \begin{array}{ll}x = a\cos t,\\ y = b\sin t; \end{array} \right.$

(2)  $\left\{ \begin{array}{ll}x = t - \sin t,\\ y = 1 - \cos t; \end{array} \right.$

(3)  $\left\{ \begin{array}{ll}x = t^2 +2t,\\ y = \ln (1 + t); \end{array} \right.$

(4)  $\left\{ \begin{array}{ll}x = \ln (1 + t^2),\\ y = t + \arctan t. \end{array} \right.$

5. 设  $f''(t)$  存在且不为零,  $\left\{ \begin{array}{ll} x = f'(t), \\ y = tf'(t) - f(t), \end{array} \right.$  求  $\frac{\mathrm{d}^2y}{\mathrm{d}x^2}$ .

6. 一气球从离开观察员  $500 \mathrm{~m}$  处离地面铅直上升, 其速率为  $140 \mathrm{~m} / \mathrm{min}$ . 当气球高度为  $500 \mathrm{~m}$  时, 观察员视线的仰角增加率是多少?

7. 溶液自深  $18\mathrm{cm}$  、顶直径  $12\mathrm{cm}$  的正圆锥形漏斗中漏入一直经为  $10\mathrm{cm}$  的圆柱形筒中, 开始时漏斗中盛满了溶液. 已知当溶液在漏斗中深为  $12\mathrm{cm}$  时, 其表面下降的速率为  $1\mathrm{cm} / \mathrm{min}$ . 问此时圆柱形筒中溶液表面上升的速率是多少?

8. 有一长  $5\mathrm{m}$  的梯子, 靠在垂直的墙上. 设下端沿地面以  $3\mathrm{m} / \mathrm{s}$  的速度离开墙脚滑动, 求当下端离开墙脚  $1.4\mathrm{m}$  时, 梯子上端的下滑速度.

9. 在储存器内的理想气体, 当体积为  $1000\mathrm{cm}^3$  时, 压强为  $5 \times 10^{5}\mathrm{Pa}$ . 如果温度不变, 压强以每小时  $5 \times 10^{3}\mathrm{Pa}$  的速率减小, 求气体体积的增加率.

# 3.5 微分

# 3.5.1 微分的概念

微分从本质上说是函数增量中关于自变量增量的线性部分. 设函数  $y = f(x)$  在  $x$  处可导, 则有有限增量公式

$$
\Delta y = f ^ {\prime} (x) \Delta x + \alpha \Delta x,
$$

这里  $\alpha$  为当  $\Delta x \to 0$  时的无穷小. 这表明函数的增量  $\Delta y$  可以表示为关于  $\Delta x$  的线性函数 (称为  $\Delta y$  的线性主部) 与较  $\Delta x$  高阶的无穷小的和. 因此, 当  $|\Delta x|$  较小时,  $\alpha \Delta x$  可以忽略, 即

$$
\Delta y \approx f ^ {\prime} (x) \Delta x.
$$

定义3.5.1 若函数  $y = f(x)$  在点  $x_0$  处的增量

$$
\Delta y = f \left(x _ {0} + \Delta x\right) - f \left(x _ {0}\right)
$$

可以表示为  $\Delta x$  的线性函数  $A\Delta x$  (  $A$  是与  $\Delta x$  无关的常数)与较  $\Delta x$  高阶的无穷小之和，即

$$
\Delta y = A \Delta x + o (\Delta x),
$$

则称函数  $y = f(x)$  在点  $x_0$  处可微, 并称  $A\Delta x$  为函数  $y = f(x)$  在点  $x_0$  处的微分, 记作

$$
\mathrm {d} y | _ {x = x _ {0}} \quad {\text {或}} \quad \mathrm {d} f (x _ {0}).
$$

通俗地讲,  $\mathrm{dy}$  就是  $\Delta y$  的线性近似

函数  $y = f(x)$  在任意点  $x$  的微分, 称为函数的微分, 记作  $\mathrm{d}y$  或  $\mathrm{d}f(x)$ , 即

$$
\mathrm {d} y = f ^ {\prime} (x) \Delta x.
$$

通常将自变量  $x$  的增量  $\Delta x$  记为  $\mathrm{d}x$ , 这相当于  $y = x$  的情形, 此时显然有  $\mathrm{d}y = \mathrm{d}x = \Delta x$ . 于是微分又可记作

$$
\mathrm {d} y = f ^ {\prime} (x) \mathrm {d} x.
$$

若函数  $y = f(x)$  在点  $\pmb{x}$  处可微, 则  $\Delta y = A\Delta x + o(\Delta x)$ , 两边除以  $\Delta x$ , 得

$$
\frac {\Delta y}{\Delta x} = A + \frac {o (\Delta x)}{\Delta x}.
$$

于是, 当  $\Delta x \to 0$  时, 可得

$$
A = \lim  _ {\Delta x \rightarrow 0} \frac {\Delta y}{\Delta x} = f ^ {\prime} (x).
$$

因此, 如果函数  $y = f(x)$  在点  $x$  处可微, 则  $y = f(x)$  在点  $x$  处也一定可导, 且  $A = f'(x)$ .

定理3.5.1 函数  $y = f(x)$  在点  $\pmb{x}$  处可微的充要条件是  $y = f(x)$  在点  $\pmb{x}$  处可导.

函数的微分是函数增量的一部分，且它与函数增量只差一个关于自变量增量 $\Delta x$  的高阶无穷小，因此函数的微分也称为函数增量的线性主部(主要部分).说是“主部”，是因为它与增量之差只是关于  $\Delta x$  的一个高阶无穷小;说是“线性”，

是因为它是  $\Delta x$  的线性(一次)表达式，即  $f^{\prime}(x)\Delta x$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/ef6f521cee6e6c70c8cb0dcfc56eee38631adaef562ce6ed734e0c5f5eba839a.jpg)



图3.3


微分的几何解释 如图3.3所示, 设函数  $y = f(x)$  在点  $x_0$  处可微, 因而  $y = f(x)$  在点  $x_0$  处可导. 又设曲线  $y = f(x)$  在点  $A(x_0, f(x_0))$  处的切线为  $AC$ , 其倾角为  $\alpha$ , 则函数  $y = f(x)$  在点  $x_0$  处可微, 即

$$
\mathrm {d} y = f ^ {\prime} \left(x _ {0}\right) \Delta x = A D \cdot \tan \alpha = C D.
$$

由此可知, 曲线  $y = f(x)$  在点  $A$  处的切线的纵坐标增量  $CD$  就是函数  $y = f(x)$  在点  $x_0$  处的微分  $\mathrm{d}y$ , 而  $y = f(x)$  在点  $x_0$  处函数的增量为

$$
\Delta y = f \left(x _ {0} + \Delta x\right) - f \left(x _ {0}\right) = B D.
$$

由函数微分的定义可知  $\Delta y$  与  $\mathrm{dy}$  之差  $BC$  是  $\Delta x$  的高阶无穷小, 因而在点  $A$  附近的曲线段可用切线段来近似代替.

图3.4是函数  $y = x^{2}$  在点  $x = 1$  处的情形. 可以看出微分  $\mathrm{d}y$  与  $\Delta y$  在  $x = 1$  附近差距非常小, 当  $0.9 < x < 1.1$  时, 如图3.4(c)所示,  $\mathrm{d}y$  与  $\Delta y$  几乎看不出差别.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/a12fc9c6fcb8abfe754f637a46a8933ff3413257e7194c4cee749569235b3de5.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/b25bf65aa79a520f452ad1b0ad2d5e56108a5cb9666dc68f7fb76a1493d806aa.jpg)



(b)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/755f6f5477301ac03471cd552f42f54305eb4aedf090a5b985648cdd33e2d610.jpg)



(c)



图3.4


# 3.5.2 微分基本公式与运算法则

从函数的微分表达式

$$
\mathrm {d} y = f ^ {\prime} (x) \mathrm {d} x
$$

可以看出, 要计算函数的微分, 只要计算函数的导数, 再乘以自变量的微分即可. 由此可得如下微分公式和微分运算法则.

# 微分公式

(1)  $\mathrm{d}(C) = 0$  ( $C$  是常数);

(2)  $\mathrm{d}(x^{\alpha}) = \alpha x^{\alpha -1}\mathrm{d}x$  ( $\alpha$  为任何实数);

(3)  $\mathrm{d}(\sin x) = \cos x\mathrm{d}x,$

$$
\mathrm {d} (\tan x) = \sec^ {2} x \mathrm {d} x,
$$

$$
\mathrm {d} (\cos x) = - \sin x \mathrm {d} x,
$$

$$
\mathbf {d} (\sec x) = \sec x \tan x \mathrm {d} x,
$$

$$
\mathrm {d} (\csc x) = - \csc x \cot x \mathrm {d} x;
$$

(4)  $\mathrm{d}(\arcsin x) = -\mathrm{d}(\arccos x) = \frac{1}{\sqrt{1 - x^2}}\mathrm{d}x$ $(|x| < 1)$ ,

$$
\mathrm {d} (\arctan x) = - \mathrm {d} (\operatorname {a r c} \cot x) = \frac {\mathrm {d} x}{1 + x ^ {2}};
$$

(5)  $\mathrm{d}(a^x) = a^x\ln a\mathrm{d}x(a > 0,a\neq 1),$

$$
\mathrm {d} \left(\mathrm {e} ^ {x}\right) = \mathrm {e} ^ {x} \mathrm {d} x;
$$

(6)  $\mathrm{d}(\log_a x) = \frac{\mathrm{d}x}{x\ln a} (a > 0,\quad a\neq 1),$

$$
\mathrm {d} (\ln x) = \frac {\mathrm {d} x}{x}.
$$

# 微分运算法则

(1)  $\mathrm{d}[u(x)\pm v(x)] = \mathrm{d}u(x)\pm \mathrm{d}v(x);$

(2)  $\mathrm{d}[u(x)v(x)] = v(x)\mathrm{d}u(x) + u(x)\mathrm{d}v(x),\qquad \mathrm{d}[ku(x)] = k\mathrm{d}u(x);$

(3)  $\mathrm{d}\left[\frac{u(x)}{v(x)}\right] = \frac{v(x)\mathrm{d}u(x) - u(x)\mathrm{d}v(x)}{v^2(x)}$ $(v(x)\neq 0)$

(4)  $\mathrm{d}f(g(x)) = f'(u)g'(x)\mathrm{d}x,$  其中  $u = g(x)$

微分运算法则的第 (4) 式为复合法则, 由于  $\mathrm{d}u = g'(x)\mathrm{d}x$ , 因此该式也可写成

$$
\mathrm {d} y = f ^ {\prime} (u) \mathrm {d} u.
$$

由此可见, 对函数  $y = f(x)$  来说, 不论  $u$  是自变量还是自变量的可导函数 (中间变量), 它的微分形式同样都是  $\mathrm{d}y = f'(u)\mathrm{d}u$ , 这个性质称为一阶微分形式的不变性.

导数不具备微分的这一特征, 因为当  $u$  是自变量时,  $y' = f'(u)$ ; 当  $u$  是中间变量  $u = \varphi(x)$  时,  $f'(u)$  仅是  $y$  对中间变量  $u$  的导数,  $f'(u) \cdot \varphi'(x)$  才是  $y$  对  $x$  的导数. 因此, 求函数的导数时, 一定要看清是求哪个自变量的导数, 如  $y = \mathrm{e}^{x^2}$  对  $x$  的导数是  $y = 2x\mathrm{e}^{x^2}$ , 而对  $x^2$  的导数为  $\frac{\mathrm{d}y}{\mathrm{d}(x^2)} = \mathrm{e}^{x^2}$ , 这里  $x^2$  为中间变量. 但求微分时则不必指明是对哪个变量的微分. 仍以  $y = \mathrm{e}^{x^2}$  为例, 若将  $u = x^2$  作为中间变量, 则

$$
\mathrm {d} y = y _ {u} ^ {\prime} \mathrm {d} u = \mathrm {e} ^ {x ^ {2}} \mathrm {d} (x ^ {2}),
$$

它与

$$
\mathrm {d} y = y _ {x} ^ {\prime} \mathrm {d} x = \mathrm {e} ^ {x ^ {2}} 2 x \mathrm {d} x
$$

完全相同. 因为由  $\mathrm{dy} = \mathrm{e}^{x^2}\mathrm{d}(x^2)$  与  $\mathrm{d}(x^2) = 2x\mathrm{d}x$  仍可得到  $\mathrm{dy} = 2x\mathrm{e}^{x^2}\mathrm{d}x.$

例3.5.1 求下列函数的微分  $\mathrm{dy}$

(1)  $y = \mathrm{e}^{\sin x}$

(2)  $y = \ln (1 + \mathrm{e}^{x^2})$ ;

(3)  $y = \mathrm{e}^{1 + 2x}\cos x$ .

解 (1) 根据微分形式的不变性, 将  $u = \sin x$  看成中间变量, 有

$$
\mathrm {d} y = \mathrm {d e} ^ {\sin x} = \mathrm {e} ^ {\sin x} \mathrm {d} \sin x = \mathrm {e} ^ {\sin x} \cos x \mathrm {d} x;
$$

(2)  $\mathrm{d}y = \mathrm{d}\ln (1 + \mathrm{e}^{x^2}) = \frac{1}{1 + \mathrm{e}^{x^2}}\mathrm{d}(1 + \mathrm{e}^{x^2}) = \frac{\mathrm{e}^{x^2}}{1 + \mathrm{e}^{x^2}}\mathrm{d}x^2 = \frac{2x\mathrm{e}^{x^2}}{1 + \mathrm{e}^{x^2}}\mathrm{d}x;$

(3)  $\mathrm{d}y = \mathrm{d}(\mathrm{e}^{1 + 2x}\cos x) = \cos x\mathrm{d}(\mathrm{e}^{1 + 2x}) + \mathrm{e}^{1 + 2x}\mathrm{d}\cos x$

$$
\begin{array}{l} = 2 \mathrm {e} ^ {1 + 2 x} \cos x \mathrm {d} x - \mathrm {e} ^ {1 + 2 x} \sin x \mathrm {d} x \\ = \mathrm {e} ^ {1 + 2 x} (2 \cos x - \sin x) \mathrm {d} x. \\ \end{array}
$$

利用一阶微分形式的不变性, 还可以求复合函数的导数

例3.5.2 求  $y = \sin^2\left(\sqrt{1 - x^2}\right)$  的导数

解 因为

$$
\begin{array}{l} \mathrm {d} y = 2 \sin (\sqrt {1 - x ^ {2}}) \mathrm {d} \sin (\sqrt {1 - x ^ {2}}) \\ = 2 \sin (\sqrt {1 - x ^ {2}}) \cos (\sqrt {1 - x ^ {2}}) d \sqrt {1 - x ^ {2}} \\ = 2 \sin (\sqrt {1 - x ^ {2}}) \cos (\sqrt {1 - x ^ {2}}) \frac {1}{2 \sqrt {1 - x ^ {2}}} d (1 - x ^ {2}) \\ = - \frac {2 x \sin (\sqrt {1 - x ^ {2}}) \cos (\sqrt {1 - x ^ {2}})}{\sqrt {1 - x ^ {2}}} d x, \\ \end{array}
$$

所以

$$
\frac {\mathrm {d} y}{\mathrm {d} x} = - \frac {2 x \sin (\sqrt {1 - x ^ {2}}) \cos (\sqrt {1 - x ^ {2}})}{\sqrt {1 - x ^ {2}}}.
$$

例3.5.3 求  $y = \sin x$  对  $\mathrm{e}^x$  的导数

解 将  $\frac{\mathrm{dy}}{\mathrm{de}^x}$  看作  $y, \mathrm{e}^x$  的微分之商，可得

$$
\frac {\mathrm {d} y}{\mathrm {d e} ^ {x}} = \frac {\mathrm {d} \sin x}{\mathrm {d e} ^ {x}} = \frac {\cos x \mathrm {d} x}{\mathrm {e} ^ {x} \mathrm {d} x} = \frac {\cos x}{\mathrm {e} ^ {x}}.
$$

例3.5.4 设  $\left\{ \begin{array}{ll}x = a\cos t,\\ y = b\sin t, \end{array} \right.$  求  $\frac{\mathrm{dy}}{\mathrm{dx}}$

解  $\frac{\mathrm{d}y}{\mathrm{d}x} = \frac{\mathrm{d}(b\sin t)}{\mathrm{d}(a\cos t)} = \frac{b\cos t\mathrm{d}t}{-a\sin t\mathrm{d}t} = -\frac{b}{a}\cot t.$

例3.5.5 求  $xy = \mathrm{e}^{x + y}$  所确定的函数  $y$  对  $x$  的导数

解 等式两边取微分，得

$$
x \mathrm {d} y + y \mathrm {d} x = \mathrm {e} ^ {x + y} \mathrm {d} (x + y) = \mathrm {e} ^ {x + y} (\mathrm {d} x + \mathrm {d} y),
$$

整理可得  $(\mathrm{e}^{x + y} - x)\mathrm{d}y = (y - \mathrm{e}^{x + y})\mathrm{d}x$  ，故

$$
\frac {\mathrm {d} y}{\mathrm {d} x} = \frac {y - \mathrm {e} ^ {x + y}}{\mathrm {e} ^ {x + y} - x}.
$$

# 3.5.3 利用微分进行近似计算

由上面讨论知, 微分是函数的线性近似, 也就是一个函数在某一点的微小的增量可以用函数在该点的微分来近似. 换句话说, 函数在其可微点附近可以用一个线性函数来近似. 这是一个非常好的性质, 因为线性函数是最简单的函数, 大家对它已经很了解. 这种近似方法无论在工程上还是在数学上都十分有用.

由微分的定义, 当  $\Delta x$  充分小时, 在  $x_0$  附近, 有

$$
\Delta y = f ^ {\prime} \left(x _ {0}\right) \Delta x + o (\Delta x) \approx f ^ {\prime} \left(x _ {0}\right) \Delta x,
$$

即

$$
f \left(x _ {0} + \Delta x\right) - f \left(x _ {0}\right) \approx f ^ {\prime} \left(x _ {0}\right) \Delta x, \tag {3.5.1}
$$

移项, 得

$$
f (x _ {0} + \Delta x) \approx f (x _ {0}) + f ^ {\prime} (x _ {0}) \Delta x.
$$

令  $x_0 + \Delta x = x$  ，上式变为函数  $f(x)$  在  $x_0$  附近的近似计算公式

$$
f (x) \approx f \left(x _ {0}\right) + f ^ {\prime} \left(x _ {0}\right) \left(x - x _ {0}\right). \tag {3.5.2}
$$

公式(3.5.1)、(3.5.2)的作用在于：当自变量增量较小时，如果已知函数在某点的导数值和自变量的增量，那么可以用它求得函数增量的近似值；如果还知道该点的函数值，则可根据(3.5.2)算出函数在该点附近的近似值。

当  $x_0 = 0$  时，(3.5.2) 就变为

$$
f (x) \approx f (0) + f ^ {\prime} (0) x. \tag {3.5.3}
$$

根据这个近似公式及常用微分公式, 当  $|x|$  很小时, 有

$$
\sin x \approx x, \quad \tan x \approx x, \quad \ln (1 + x) \approx x, \quad \mathrm {e} ^ {x} \approx 1 + x, \quad \sqrt [ n ]{1 + x} \approx 1 + \frac {1}{n} x.
$$

例3.5.6 求  $\sin 29^{\circ}$  的近似值

解 令  $f(x) = \sin x, x_0 = 30^\circ = \frac{\pi}{6}$ , 而  $x = 29^\circ = \frac{\pi}{6} - \frac{\pi}{180}$ . 取  $\Delta x = -\frac{\pi}{180} \approx -0.01745$ , 很小, 根据公式 (3.5.2), 得

$$
\begin{array}{l} \sin 2 9 ^ {\circ} = \sin \left(\frac {\pi}{6} - \frac {\pi}{1 8 0}\right) \approx \sin \frac {\pi}{6} + \cos \frac {\pi}{6} (- 0. 0 1 7 4 5) \\ \approx \frac {1}{2} - \frac {\sqrt {3}}{2} \times 0. 0 1 7 4 5 \approx 0. 4 8 4 9. \\ \end{array}
$$

例3.5.7 求  $\sqrt{26}$  的近似值

解 已知  $\sqrt{26} = \sqrt{25 + 1} = 5\sqrt{1 + \frac{1}{25}}$ ，令  $f(x) = \sqrt{x}$ ，取  $x_0 = 1, \Delta x = \frac{1}{25} = 0.04$  很小；而  $f(1) = 1, f'(1) = \left.\frac{1}{2\sqrt{x}}\right|_{x=1} = \frac{1}{2}$ . 所以根据公式 (3.5.2)，有

$$
\sqrt {2 6} = 5 \sqrt {1 + \frac {1}{2 5}} \approx 5 \left(1 + \frac {1}{2} \times 0. 0 4\right) = 5. 1 0.
$$

例3.5.8 有一机械挂钟, 钟摆的周期为1s. 在冬季, 摆长缩短了  $0.01 \mathrm{~cm}$ , 这只钟每天大约快多少?

解 根据物理学知识, 单摆的摆长  $l$  与单摆的周期  $T$  之间的关系为  $T = 2\pi \sqrt{\frac{l}{g}}$  (其中  $l$  的单位为  $\mathrm{cm}$ ,  $g$  是重力加速度  $980\mathrm{cm/s^2}$ ). 当  $|\Delta l| \ll l$  时, 有  $\Delta T \approx \mathrm{d}T = \frac{\pi}{\sqrt{gl}} \Delta l$ . 根据题设, 摆的周期是 1s, 即  $1 = 2\pi \sqrt{\frac{l}{g}}$ , 由此可知摆的原长是  $\frac{g}{(2\pi)^2} \mathrm{cm}$ . 现摆长的改变量  $\Delta l = -0.01 \mathrm{cm}$ , 于是摆的周期的相应改变量

$$
\begin{array}{l} \Delta T \approx \mathrm {d} T = \frac {\pi}{\sqrt {g \cdot \frac {g}{(2 \pi) ^ {2}}} \times (- 0 . 0 1)} \\ = \frac {2 \pi^ {2}}{g} \times (- 0. 0 1) \approx - 0. 0 0 0 2 (\mathrm {s}). \\ \end{array}
$$

由于摆长缩短了  $0.01 \mathrm{~cm}$ , 钟摆的周期便相应缩短了约  $0.0002 \mathrm{~s}$ , 即每秒约快  $0.0002 \mathrm{~s}$ , 从而每天约快  $0.0002 \times 24 \times 60 \times 60 = 17.28 \mathrm{~s}$ .

下面对近似计算的误差作一个简单的讨论

设某个量的精确值是  $A$ , 近似值是  $a$ , 则称  $|A - a|$  为  $a$  的绝对误差, 而称  $\frac{|A - a|}{|a|}$  为  $a$  的相对误差. 但在实际问题中, 我们无法知道精确值  $A$ , 所以绝对误差和相对误差也就无法求得. 但是如果知道了测量近似值的仪器精度, 就能够确定误差在某个范围内, 即  $|A - a| \leqslant \delta_A$ , 称  $\delta_A$  为量  $A$  的绝对误差限,  $\frac{\delta_A}{|a|}$  为量  $A$  的相对误差限.

如果量  $x$  能直接测量, 则设测量出的近似值是  $x_0$ , 绝对误差限是  $\delta_0$ , 即  $|\Delta x| \leqslant \delta_0$ . 而量  $y$  可以通过可微函数  $y = f(x)$  求出, 由于  $\delta_0$  很小, 所以  $y$  的绝对误差  $\Delta y$  近似为

$$
\left| \Delta y \right| \approx \left| f ^ {\prime} \left(x _ {0}\right) \Delta x \right| \leqslant \left| f ^ {\prime} \left(x _ {0}\right) \right| \delta_ {0}.
$$

所以  $y$  的绝对误差限为

$$
| f ^ {\prime} (x _ {0}) | \delta_ {0};
$$

相对误差限为

$$
\frac {| f ^ {\prime} (x _ {0}) | \delta_ {0}}{| f (x _ {0}) |}.
$$

例3.5.9 设测得一圆形钢板的直径  $d_0 = 50.5 \mathrm{~mm}$ , 根据测量工具的精度知道  $d_0$  的测量绝对误差限为  $0.04 \mathrm{~mm}$ , 试估计圆的面积的误差.

解 圆的面积公式是  $S = \frac{\pi d^2}{4}$ , 圆的面积的绝对误差限是

$$
S ^ {\prime} \delta = S ^ {\prime} (5 0. 5) \times 0. 0 4 = \frac {\pi}{2} \times 5 0. 5 \times 0. 0 4 = 1. 0 1 \pi \approx 3. 1 7 3 (\mathrm {m m} ^ {2});
$$

相对误差限是

$$
\frac{S^{\prime}\delta}{S} = \frac{\frac{\pi}{2}\times 50.5\times 0.04}{\frac{\pi\times 50.5^{2}}{4}} = \frac{0.04\times 2}{50.5}\approx 0.158\%.
$$

# 习题 3.5

1. 已知  $y = x^3$ ，计算在  $x = 1$  处当  $\Delta x$  分别为 1, 0.1, 0.01 时的  $\Delta y$  和  $\mathrm{d}y$ .

2. 求下列函数的微分：

(1)  $y = x\ln x - x$

(2)  $y = \mathrm{e}^{x}\sin^{2}x$

(3)  $y = \frac{\cos x}{1 - x^2}$ ;

(4)  $y = \tan^2 (1 + 2x^2)$

(5)  $y = \arctan (\ln x)$

(6)  $y = \arctan{\frac{1 - x^2}{1 + x^2}}$ .

3. 将适当的函数填入下列括号内, 使等式成立:

(1)  $2\mathrm{d}x = \mathrm{d}(\quad)$

(2)  $(2x + 1)\mathrm{d}x = \mathrm{d}(\quad)$

(3)  $\sin 3x\mathrm{d}x = \mathrm{d}(\quad)$

(4)  $\frac{1}{1 + x}\mathrm{d}x = \mathrm{d}( \qquad)$ ;

(5)  $\frac{1}{\sqrt{x}}\mathrm{d}x = \mathrm{d}( \quad)$ ;

(6)  $\frac{1}{\sqrt{1 - x^2}}\mathrm{d}x = \mathrm{d}(\quad)$ ;

(7)  $\mathrm{e}^{3x}\mathrm{d}x = \mathrm{d}(\quad)$

(8)  $\frac{1}{\cos^2 3x} \mathrm{d}x = \mathrm{d}(\quad)$ .

4. 求下列方程确定的隐函数  $y(x)$  的微分  $\mathrm{d}y$

(1)  $\mathrm{e}^x -\mathrm{e}^y -\sin (xy) = 0;$

(2)  $\frac{x}{y} = \ln \frac{y}{x}$ .

5. 利用微分计算下列各式的近似值：

(1)  $\sqrt[4]{80}$ ;

(2) ln 1.1;

(3)arctan1.05;

(4)  $\cos 151^{\circ}$ .

6. 证明当  $x$  很小时, 有  $\sqrt[3]{1 + x} = 1 + \frac{1}{n} x$ .

7. 已知在测量一球体的直径  $d$  时有  $0.5\%$  的相对误差, 在用公式  $V = \frac{\pi}{6} d^3$  计算球体体积时会产生多少相对误差?

8. 在电器中往往要在导电部件表面镀上一层银，以降低电阻和抗氧化。现在某个电器中有一个直径为  $2\mathrm{cm}$  的铜球部件，需要在其表面镀上一层厚度为  $0.005\mathrm{cm}$  的银，请计算约需要多少克银（银的密度是  $10.49\mathrm{g/cm^3}$ ）。

# 第3章总练习题

1. 设  $f(t) = \lim_{x \to \infty} t\left(1 + \frac{1}{x}\right)^{2tx}$ ，求  $f'(t)$ .

2. 设  $f^{\prime}(0)$  存在且  $f(0) = 0$ , 求  $\lim_{x \to 0} \frac{f(1 - \cos x)}{\tan(x^2)}$ .

3. 设  $f^{\prime}(5) = 2$ , 求  $\lim_{x\to 5}\frac{f(x) - f(5)}{\sqrt{x} - \sqrt{5}}.$

4. 设  $F(x) = \max \{f_1(x), f_2(x)\}$  的定义域为  $(-1, 1)$ ，其中  $f_1(x) = -2x + 1$ ， $f_2(x) = (x + 1)^2$ ，在定义域内求  $\frac{\mathrm{d}F}{\mathrm{d}x}$ .

5. 设  $f(x) = g(x)\sin^{\alpha}(x - x_0)$  ( $\alpha \geqslant 1$ ), 其中  $g(x)$  在  $x_0$  处连续, 证明  $f(x)$  在  $x_0$  处可导.

6. 求  $p, q$  之关系，使  $y = px - q$  成为  $y = x^3$  的切线

7. 设  $f(x)$  具有一阶连续导数, 证明  $F(x) = f(x)(1 + |\sin x|)$  在  $x = 0$  处可导的充要条件是  $f(0) = 0$ .

8. 设  $f(x) = g(x)\varphi(x)$ ，其中  $\varphi(x)$  在点  $x_0$  处连续，且  $g'(x_0) = a$ ， $g(x_0) = 0$ ，试证  $f(x)$  在点  $x_0$  可导，并求  $f'(x_0)$ .

9. 设  $f(x) = \left\{ \begin{array}{ll} \frac{(x - 1)(x + 1)^2}{4}, & |x| \leqslant 1, \\ |x| - 1, & |x| > 1, \end{array} \right.$  试讨论  $f(x)$  在  $|x| = 1$  处的可导性

10. 求下列函数的导数：

(1)  $y = \arctan{\frac{x\sin\theta}{1 - x\cos\theta}}$ $(0 < \theta < 2\pi)$ ;

(2)  $y = \log_{f(x)} g(x)$  (  $f(x) > 0$ ，  $f(x) \neq 1$ ，  $g(x) > 0$ ，  $f(x)$  可导，  $g(x)$  可导);

(3)  $y = \ln \left(\mathrm{e}^{x} + \sqrt{1 + \mathrm{e}^{2x}}\right)$ ;

(4)  $y = \arcsin (\sin x)$

11. 求下列隐函数的导数：

(1) 设  $y = y(x)$  由  $(\cos y)^x = (\sin x)^y$  确定, 求  $y'$ ;

(2) 设  $y = y(x)$  由  $y^{x} = xy$  ( $x > 0, y > 0$ ) 确定, 求  $y'$ ;

(3) 设  $y = y(x)$  由  $x + \arctan y = y$  确定, 求  $y''$ .

12. 求下列由参数方程确定的函数  $f(x)$  的二阶导数：

(1)  $\left\{ \begin{array}{ll}x = a(\cos t + t\sin t),\\ y = a(\sin t - t\cos t); \end{array} \right.$

(2)  $\left\{ \begin{array}{ll}x = t - \ln (1 + t),\\ y = t^3 +t^2. \end{array} \right.$

13. 求曲线  $\left\{ \begin{array}{l} x = 2\mathrm{e}^t, \\ y = \mathrm{e}^{-t} \end{array} \right.$  在  $t = 0$  处的切线方程和法线方程

14. 设  $y = \mathrm{e}^x\sin x$  ，求  $y^{(n)}$

15. 设  $y = \frac{x^2 + x - 1}{x^2 + x - 2}$ , 求  $y^{(100)}$ .

16. 设  $y = \frac{x - a}{1 - ax}$ ，证明  $\frac{\mathrm{d}y}{1 + ay} = \frac{\mathrm{d}x}{1 - ax}$

17. 若  $f(x) = \sin x$ ，求  $f'(x), f'(2x), f'[f(x)], [f(2x)]', \{f[f(x)]\}'$ .

18. 已知函数  $f(x)$  具有任意阶导数, 且  $f'(x) = [f(x)]^2$ , 求

$$
f ^ {(n)} (x) \quad (n = 2, 3, 4, \dots).
$$

# 第4章 微分中值定理与导数的应用

有了导数之后, 就可以用导数来研究函数了. 在微分中我们已经看到, 在可微点附近函数可以用线性函数来近似, 这对研究函数的局部性质和进行近似计算很有用. 在这一章我们要建立函数与其导数的等式关系, 这便是中值定理. 中值定理是联系函数与其导函数的有力工具, 可以利用导数在区间上的性质来得到函数在该区间上的整体性质, 在数学理论和数学应用上有非常重要的作用.

# 4.1 微分中值定理

# 4.1.1 费马(Fermat)定理

定义4.1.1 设函数  $f(x)$  在点  $x_0$  的某邻域  $U(x_0)$  内有定义, 若对任意  $x \in U(x_0)$  有

$$
f (x) \leqslant f (x _ {0}) \quad (\text {或} f (x) \geqslant f (x _ {0})),
$$

则称  $f(x_0)$  为函数  $f(x)$  的一个极大值(或极小值), 并称点  $x_0$  为  $f(x)$  的极大值点(或极小值点).

函数的极大值、极小值统称为极值，极大值点、极小值点统称为极值点。

定理4.1.1(费马定理）若函数  $f(x)$  在点  $x_0$  处可微，且  $x_0$  是  $f(x)$  的极值点，则  $f^{\prime}(x_0) = 0$

证 不失一般性, 设在  $x_0$  的某邻域  $U(x_0)$  内有  $f(x) \leqslant f(x_0)$ , 于是

$$
\frac {f (x) - f (x _ {0})}{x - x _ {0}} \left\{ \begin{array}{l l} \geqslant 0, & x <   x _ {0}, \\ \leqslant 0, & x > x _ {0}. \end{array} \right.
$$

根据导数定义，有

$$
0 \geqslant \lim  _ {x \rightarrow x _ {0} ^ {+}} \frac {f (x) - f \left(x _ {0}\right)}{x - x _ {0}} = f ^ {\prime} \left(x _ {0}\right) = \lim  _ {x \rightarrow x _ {0} ^ {-}} \frac {f (x) - f \left(x _ {0}\right)}{x - x _ {0}} \geqslant 0,
$$

从而  $f^{\prime}(x_0) = 0$

导数为零的点也称为驻点. 费马定理告诉我们, 极值点如果可导, 则一定是驻点. 驻点只是可导函数极值点的必要条件, 即驻点不一定是极值点. 例如, 函数  $y = x^3$ ,  $y' = 3x^2$ , 在  $x = 0$  处,  $y' = 0$ . 但显然  $x = 0$  不是  $y = x^3$  的极值点.

费马定理的几何解释是：若曲线  $y = f(x)$  在极值点有切线，则必为一条水平切线 (图4.1).

# 4.1.2 罗尔(Rolle)定理

定理4.1.2(罗尔定理) 若函数  $f(x)$  在闭区间  $[a,b]$  上连续, 在开区间  $(a,b)$  内可导, 且  $f(a) = f(b)$ , 则在  $(a,b)$  内至少存在一点  $\xi$ , 使得  $f'(\xi) = 0$

证 因  $f(x)$  在  $[a,b]$  上连续, 故  $f(x)$  在  $[a,b]$  上取得最大值  $M$  及最小值  $m$ .

若  $M = m$  ，则  $f(x)$  在  $[a,b]$  上为常数,此时可取  $(a,b)$  内的任意点作为  $\xi$  ，有 $f^{\prime}(\xi) = 0.$

若  $M > m$ , 由于  $f(a) = f(b)$ , 故  $M$  与  $m$  之中至少有一个不等于  $f(a) = f(b)$ , 不妨设  $m < f(a) = f(b)$ . 于是存在  $\xi \in (a, b), f(\xi) = m$ . 因为  $f(x)$  在  $\xi$  可导, 且  $f(x) \geqslant f(\xi), x \in (a, b)$ , 所以由费马定理可得  $f'(\xi) = 0$ .

罗尔定理的几何解释是：在平行于  $x$  轴的直线所割的光滑曲线段上，至少有一条水平切线 (图4.2).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/f77c3a521333a6cfed7613019d35a86770da72ca93e644769fed5733946565d9.jpg)



图4.1


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/13a9a74efb6e76a33181847a3abec703ff14da6154e80bc3c4b1e7a649a31b2d.jpg)



图4.2


注 罗尔定理中的三个条件缺一不可, 如果有一个不满足, 定理的结论就可能不成立, 如图 4.3 所示 (请读者找出具体函数来说明).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/8ecc32e9873cc4b50de8ed2d4a62b3991ee1adddd7699dd81eaf77b480fdbe43.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/921628d69a0407db0138225a9d0f10f1cf1925813a2a4ddf0c6ba9623963573c.jpg)



(b)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/fd7c4069ddb46e2949db96432e87df5fd93ed8c58e5d0ec902f8ae299d4c032f.jpg)



(c)



图4.3


# 4.1.3 拉格朗日 (Lagrange) 中值定理

定理4.1.3(拉格朗日中值定理) 若函数  $f(x)$  在闭区间  $[a,b]$  上连续, 在开区

间  $(a,b)$  内可导, 则在  $(a,b)$  内至少存在一点  $\xi$ , 使得

$$
f ^ {\prime} (\xi) = \frac {f (b) - f (a)}{b - a}.
$$

上式称为拉格朗日中值公式, 此公式也可写为

$$
f (b) - f (a) = f ^ {\prime} (\xi) (b - a), \quad a <   \xi <   b.
$$

将拉格朗日中值公式与罗尔中值定理相比，发现前者只是去掉了后者的条件  $f(a) = f(b)$ ，将曲线作了一个小变换：将  $f(b)$  往上（或往下）移动  $|f(b) - f(a)|$  的距离。于是就找到了拉格朗日中值公式的证明方法。

证 作辅助函数

$$
\varphi (x) = f (x) - \frac {f (b) - f (a)}{b - a} (x - a),
$$

易见  $\varphi (x)$  在  $[a,b]$  上连续,在  $(a,b)$  内可导，且  $\varphi (a) = \varphi (b)$  .根据罗尔定理，存在 $\xi \in (a,b)$  ，使得  $\varphi^{\prime}(\xi) = 0$  ，即

$$
\varphi^ {\prime} (\xi) = f ^ {\prime} (\xi) - \frac {f (b) - f (a)}{b - a} = 0,
$$

即  $f^{\prime}(\xi) = \frac{f(b) - f(a)}{b - a}.$

拉格朗日中值定理的几何解释是: 在直线所割的光滑曲线段上, 至少有一点的切线平行于割线 (图 4.4).

从拉格朗日中值定理可以导出一些有用的推论.

推论1 若在开区间  $(a,b)$  内, 恒有  $f^{\prime}(x) = 0$ , 则  $f(x)$  在  $(a,b)$  内恒等于常数.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/efd3f38de2d8301745a5fdad3f3d42546ecfb906435ca528724582d23790d405.jpg)



图4.4


证 设  $x_{1}, x_{2}$  是  $(a, b)$  内的任意两点, 且  $x_{1} < x_{2}$ , 在  $[x_{1}, x_{2}]$  上应用拉格朗日中值定理可得, 存在  $\xi \in (x_{1}, x_{2})$ , 使

$$
f (x _ {2}) - f (x _ {1}) = f ^ {\prime} (\xi) \left(x _ {2} - x _ {1}\right).
$$

因为  $f^{\prime}(\xi) = 0$  ，故有  $f(x_{2}) = f(x_{1})$

由于这个等式对  $(a,b)$  内的任何两点都成立，可见  $f(x)$  在  $(a,b)$  内必恒等于一个常数.

推论2 若开区间  $(a,b)$  内恒有  $f^{\prime}(x) = g^{\prime}(x)$  ，则在  $(a,b)$  内恒有

$$
f (x) = g (x) + C \quad (C {\text {为 常 数}}).
$$

证 令  $\varphi(x) = f(x) - g(x)$ , 则  $\varphi'(x) = f'(x) - g'(x) = 0$ . 由推论1, 知  $\varphi(x)$  为常数, 即  $f(x) = g(x) + C$  ( $C$  为常数).

拉格朗日中值定理传递了这样一个信息：当知道了导函数  $f^{\prime}(x)$  在区间  $(a, b)$  内每一点的性质时，就可能得到了函数  $f(x)$  在  $[a, b]$  上的整体性质。

推论3 如果在闭区间  $[a,b]$  上连续、在  $(a,b)$  内可导的函数  $f(x)$  在  $(a,b)$  内的导数处处不为零, 则  $f(a)\neq f(b)$ .

推论的证明留给读者. 如果没有中值定理, 推论 3 的结论很难想象.

例4.1.1 证明恒等式

$$
\arcsin x + \operatorname {a r c c o s} x = \frac {\pi}{2}, \quad x \in [ - 1, 1 ].
$$

证 设  $f(x) = \arcsin x + \arccos x$ , 则  $f(x)$  在  $[-1, 1]$  上满足拉格朗日中值定理的条件, 而

$$
f ^ {\prime} (x) = \frac {1}{\sqrt {1 - x ^ {2}}} - \frac {1}{\sqrt {1 - x ^ {2}}} = 0, \quad x \in (- 1, 1).
$$

由推论1得到  $f(x)$  在  $(-1,1)$  内是常数，即  $f(x)\equiv C$  而  $f(0) = \frac{\pi}{2},f(\pm 1) = \frac{\pi}{2}$  所以在[-1,1]上，  $f(x)\equiv \frac{\pi}{2}$  ，即

$$
\arcsin x + \arccos  x = \frac {\pi}{2}, \quad x \in [ - 1, 1 ].
$$

例4.1.2 设  $b > a > 0, n > 1$ ，则有不等式

$$
n a ^ {n - 1} (b - a) <   b ^ {n} - a ^ {n} <   n b ^ {n - 1} (b - a).
$$

证 仔细观察不等式, 要用拉格朗日中值定理, 首先要确定用什么函数. 设  $f(x) = x^{n}, x \in [a, b]$ , 易见  $f(x)$  在  $[a, b]$  上满足拉格朗日中值定理的条件, 因此有

$$
b ^ {n} - a ^ {n} = n \xi^ {n - 1} (b - a), \quad a <   \xi <   b.
$$

由于  $n - 1 > 0$  ，所以  $a^{n - 1} < \xi^{n - 1} < b^{n - 1}$  将其代入上式，得

$$
n a ^ {n - 1} (b - a) <   b ^ {n} - a ^ {n} <   n b ^ {n - 1} (b - a).
$$

# 4.1.4 柯西 (Cauchy) 中值定理

定理4.1.4(柯西中值定理）若函数  $f(x)$  和  $g(x)$  在闭区间  $[a,b]$  上都连续，在开区间  $(a,b)$  内都可导，且  $g^{\prime}(x)\neq 0$  ，则在  $(a,b)$  内至少存在一点  $\xi$  ，使得

$$
\frac {f ^ {\prime} (\xi)}{g ^ {\prime} (\xi)} = \frac {f (b) - f (a)}{g (b) - g (a)}.
$$

柯西中值定理可以看成是拉格朗日中值定理的参数方程形式，即  $y = f(x)$  由方程  $\left\{ \begin{array}{ll}x = g(t),\\ y = f(t) \end{array} \right.$ $(a\leqslant t\leqslant b)$  所确定.

证 作辅助函数

$$
\varphi (x) = f (x) - \frac {f (b) - f (a)}{g (b) - g (a)} (g (x) - g (a)).
$$

首先, 由于  $g'(x) \neq 0$ , 保证了  $g(b) - g(a) \neq 0$  (根据罗尔定理). 然后容易验证  $\varphi(x)$  在  $[a, b]$  上连续, 在开区间  $(a, b)$  内可微, 并且  $\varphi(a) = \varphi(b) = f(a)$ . 应用罗尔定理, 有  $\xi \in (a, b)$ , 使  $\varphi'(\xi) = 0$ , 即

$$
\frac {f ^ {\prime} (\xi)}{g ^ {\prime} (\xi)} = \frac {f (b) - f (a)}{g (b) - g (a)}.
$$

罗尔定理、拉格朗日中值定理、柯西中值定理都是存在性定理, 即在定理的条件下, 保证在开区间  $(a,b)$  内至少存在一点  $\xi$  满足定理的结论. 所谓“中值”是指  $(a,b)$  内部的这个点  $\xi$  上的导数而言的, 定理中并没有指出  $\xi$  等于什么, 且满足定理结论的  $\xi$  也不一定唯一, 区间不同,  $\xi$  也可能不同. 若在拉格朗日中值定理中增加条件  $f(a) = f(b)$ , 则拉格朗日中值公式就变成  $f'(\xi) = 0$ . 因此罗尔中值定理是拉格朗日中值定理的特殊情形. 又若在柯西中值定理中令  $g(x) \equiv x$ , 则柯西中值定理的结论就变成拉格朗日中值公式. 因此柯西中值定理是拉格朗日中值定理的推广. 三个中值定理中应用最广的是拉格朗日中值定理, 而柯西中值定理在 4.2 节中有很重要的应用.

# 习题 4.1

1. 函数  $f(x) = \left\{ \begin{array}{ll} 1 - x^2, & -1 \leqslant x < 0, \\ 1 + x^2, & 0 \leqslant x \leqslant 1 \end{array} \right.$  在  $-1 \leqslant x < 1$  上是否满足拉格朗日定理条件；如满足，求出满足定理的  $\xi$

2. 已知  $f(x) = (x - 1)(x - 2)(x - 3)(x - 4)$ ，不求导数，判断方程  $f'(x) = 0$  有几个实根，并指出这些根所在的区间。

3. 若  $\frac{a_n}{n + 1} + \frac{a_{n - 1}}{n} + \dots + \frac{a_1}{2} + a_0 = 0$ , 求证: 方程  $a_n x^n + a_{n - 1} x^{n - 1} + \dots + a_0 = 0$  在 (0,1) 内至少有一实根.

4. 设  $x_{1} < x_{2} < x_{3}$  为三个实数, 函数  $f(x)$  在  $[x_{1}, x_{3}]$  上连续, 在  $(x_{1}, x_{3})$  内二阶可导, 且  $f(x_{1}) = f(x_{2}) = f(x_{3})$ . 证明: 在区间  $(x_{1}, x_{3})$  内至少有一点  $\xi$ , 使得  $f''(\xi) = 0$ .

5. 设  $f(x)$  在  $[a, b]$  连续, 在  $(a, b)$  二阶可导, 且  $f(a) = f(b) = 0$ ,  $\lim_{x \to a^{+}} \frac{f(x) - f(a)}{x - a} > 0$ . 求证: 存在  $\xi \in (a, b)$ , 使得  $f''(\xi) < 0$ .

6. 设  $f(x)$  在  $[a, b]$  上连续, 在  $(a, b)$  内可导. 试证: 存在  $\xi \in (a, b)$ , 使得  $\frac{b f(b) - a f(a)}{b - a} = f(\xi) + \xi f'(\xi)$ .

7. 设函数  $f(x)$  在  $x = 0$  的某邻域内具有  $n$  阶导数, 且

$$
f (0) = f ^ {\prime} (0) = \dots = f ^ {(n - 1)} (0) = 0,
$$

试用柯西中值定理证明：对此邻域内的任一  $x$ ，存在  $\theta \in (0,1), \frac{f(x)}{x^n} = \frac{f^{(n)}(\theta x)}{n!}$

8. 试用拉格朗日中值定理证明：

(1) 若  $0 < b \leqslant a$ , 则  $\frac{a - b}{a} \leqslant \ln \frac{a}{b} \leqslant \frac{a - b}{b}$ ;

(2) 若  $x > 0$ , 则  $\frac{x}{1 + x} < \ln (1 + x) < x$ .

# 4.2 洛必达 (L'Hospital) 法则

# 4.2.1  $\frac{0}{0}$  型和  $\frac{\infty}{\infty}$  型不定式极限

在  $x$  的某个变化过程中, 如果两个函数  $f(x)$  与  $g(x)$  都趋于零或者都趋于无穷大, 那么极限  $\lim_{x \to 0} \frac{f(x)}{g(x)}$  可能存在, 也可能不存在. 在第2章中曾经遇到过这样的极限, 如重要极限  $\lim_{x \to 0} \frac{\sin x}{x}$ . 我们把这两种极限称为不定式极限, 或直接称为  $\frac{0}{0}$  型极限和  $\frac{\infty}{\infty}$  型极限. 求这类极限不太容易, 下面用柯西中值定理推出求这类极限的一种简单且重要的方法——洛必达法则.

定理4.2.1(洛必达法则）设

(1)  $\lim_{g\to 0}\frac{f(x)}{g(x)}$  为  $\frac{0}{0}$  型或  $\frac{\infty}{\infty}$  型极限；

(2) 在  $x$  变化过程中的某时刻以后,  $f^{\prime}(x)$  及  $g^{\prime}(x)$  都存在, 且  $g^{\prime}(x) \neq 0$ ;

(3)  $\lim_{g\to 0}\frac{f'(x)}{g'(x)} = A$  (A 可为实数,  $-\infty, +\infty, \infty$ ), 则  $\lim_{g\to 0}\frac{f(x)}{g(x)} = A$ .

下面证明洛必达法则仅考虑  $x \to a^{+}$ 时的  $\frac{0}{0}$  型极限.

证 因为  $x \to a^{+}$ 时,  $\lim_{x \to a^{+}} f(x)$  与  $f(a), \lim_{x \to a^{+}} g(x)$  与  $g(a)$  无关, 所以可以假定  $f(a) = 0, g(a) = 0$ . 由于  $\lim_{x \to a^{+}} f(x) = 0, \lim_{x \to a^{+}} g(x) = 0$ , 故  $f(x)$  与  $g(x)$  在  $x = 0$  处右连续. 由条件 (2), 在某个右邻域  $(a, a + \delta)$  内,  $f'(x)$  及  $g'(x)$  都存在, 且  $g'(x) \neq 0$ , 于是  $f(x)$  与  $g(x)$  在  $\left[a, a + \frac{\delta}{2}\right]$  内满足柯西中值定理条件, 因此  $x \in \left(a, a + \frac{\delta}{2}\right)$  时,

$$
\frac {f (x)}{g (x)} = \frac {f (x) - f (a)}{g (x) - g (a)} = \frac {f ^ {\prime} (\xi)}{g ^ {\prime} (\xi)} \quad (\xi \text {在} a \text {与} x \text {之 间}).
$$

由于  $x \to a^{+}$  时,  $\xi \to a^{+}$ , 故令上式两边的  $x \to a^{+}$ , 由条件 (3) 即得定理结论.

例4.2.1 求  $\lim_{x\to 1}\frac{x^2 - 1}{x - 1}$

解 这是  $\frac{0}{0}$  型不定式极限, 应用洛必达法则得

$$
\cdot \lim  _ {x \rightarrow 1} \frac {x ^ {2} - 1}{x - 1} = \lim  _ {x \rightarrow 1} \frac {2 x}{1} = 2.
$$

例4.2.2 求  $\lim_{x\to +\infty}\frac{\ln x}{x^{\alpha}} (\alpha >0)$

解 这是  $\frac{\infty}{\infty}$  型不定式极限, 应用洛必达法则得

$$
\lim  _ {x \rightarrow + \infty} \frac {\ln x}{x ^ {\alpha}} = \lim  _ {x \rightarrow + \infty} \frac {\frac {1}{x}}{\alpha x ^ {\alpha - 1}} = \lim  _ {x \rightarrow + \infty} \frac {1}{\alpha x ^ {\alpha}} = 0.
$$

注 若  $\lim_{g\to 0}\frac{f'(x)}{g'(x)}$  仍旧是不定式极限, 则只要此极限仍满足洛必达法则条件, 就可以再一次应用洛必达法则.

例4.2.3 求  $\lim_{x\to 0}\frac{\mathrm{e}^x - \mathrm{e}^{-x} - 2x}{x - \sin x}.$

解 这是  $\frac{0}{0}$  型不定式极限, 三次应用洛必达法则得

$$
\begin{array}{l} \lim  _ {x \rightarrow 0} \frac {\mathrm {e} ^ {x} - \mathrm {e} ^ {- x} - 2 x}{x - \sin x} = \lim  _ {x \rightarrow 0} \frac {\mathrm {e} ^ {x} + \mathrm {e} ^ {- x} - 2}{1 - \cos x} = \lim  _ {x \rightarrow 0} \frac {\mathrm {e} ^ {x} - \mathrm {e} ^ {- x}}{\sin x} \\ = \lim  _ {x \rightarrow 0} \frac {\mathrm {e} ^ {x} + \mathrm {e} ^ {- x}}{\cos x} = 2. \\ \end{array}
$$

例4.2.4 求  $\lim_{x\to +\infty}\frac{x^{\alpha}}{\mathrm{e}^{x}} (\alpha >0).$

解 这是  $\frac{\infty}{\infty}$  型不定式极限，应用洛必达法则得

$$
\lim  _ {x \to + \infty} \frac {x ^ {\alpha}}{\mathrm {e} ^ {x}} = \lim  _ {x \to + \infty} \frac {\alpha x ^ {\alpha - 1}}{\mathrm {e} ^ {x}}.
$$

当  $0 < \alpha \leqslant 1$  时, 此极限值为 0; 当  $\alpha > 1$  时, 右端仍是  $\frac{\infty}{\infty}$  型不定式极限. 继续应用洛必达法则, 直到在分子上第一次出现带有负 (或为零) 指数为止, 而分母则始终是  $\mathrm{e}^x$ . 因此, 只要  $\alpha > 0$ , 恒有

$$
\lim  _ {x \rightarrow + \infty} \frac {x ^ {\alpha}}{\mathrm {e} ^ {x}} = 0.
$$

从例4.2.2和例4.2.4可见，当  $x \to +\infty$  时， $\ln x, x^{\alpha} (\alpha > 0)$  和  $\mathrm{e}^{x}$  都是无穷大。但他们趋于无穷大的速度不同，指数函数  $\mathrm{e}^{x}$  是比幂函数  $x^{\alpha}$  高阶的无穷大，而幂函数  $x^{a}$  是比对数函数  $\ln x$  高阶的无穷大。

# 4.2.2 其他类型的不定式极限

除  $\frac{0}{0}$  型和  $\frac{\infty}{\infty}$  型外, 不定式极限还有

$$
\begin{array}{r} \mathbf {0} \cdot \infty , \quad \infty - \infty , \quad 0 ^ {\mathbf {0}}, \quad \infty^ {\mathbf {0}}, \quad 1 ^ {\infty} \end{array}
$$

等类型. 一般总可将其化为  $\frac{0}{0}$  型或  $\frac{\infty}{\infty}$  型不定式极限, 然后再应用洛必达法则.

例4.2.5 求  $\lim_{x\to 0^{+}}x^{\alpha}\ln x(a > 0)$

解 这是  $0 \cdot \infty$  型不定式极限, 化为  $\frac{\infty}{\infty}$  型不定式极限后可再用洛必达法则计算:

$$
\lim  _ {x \rightarrow 0 ^ {+}} x ^ {\alpha} \ln x = \lim  _ {x \rightarrow 0 ^ {+}} \frac {\ln x}{\frac {1}{x ^ {\alpha}}} = \lim  _ {x \rightarrow 0 ^ {+}} \frac {\frac {1}{x}}{- \frac {\alpha}{x ^ {\alpha + 1}}} = \lim  _ {x \rightarrow 0 ^ {+}} - \frac {x ^ {\alpha}}{\alpha} = 0.
$$

例4.2.6 求  $\lim_{x\to \frac{\pi}{2}}(\sec x - \tan x)$

解 这是  $\infty -\infty$  型不定式极限，通分后即为  $\frac{0}{0}$  型不定式

$$
\begin{array}{l} \lim  _ {x \rightarrow \frac {\pi}{2}} (\sec x - \tan x) = \lim  _ {x \rightarrow \frac {\pi}{2}} \left(\frac {1}{\cos x} - \frac {\sin x}{\cos x}\right) = \lim  _ {x \rightarrow \frac {\pi}{2}} \frac {1 - \sin x}{\cos x} \\ = \lim  _ {x \rightarrow \frac {\pi}{2}} \frac {- \cos x}{- \sin x} = 0. \\ \end{array}
$$

例4.2.7 求  $\lim_{x\to 0^{+}}(1 - \cos x)^{\frac{1}{\ln x}}.$

解 求  $0^0$  型不定式极限, 可以通过指数函数的连续性将幂指函数化为指数函数, 然后在指数上应用洛必达法则:

$$
\begin{array}{l} \lim  _ {x \rightarrow 0 ^ {+}} (1 - \cos x) ^ {\frac {1}{\ln z}} = \lim  _ {x \rightarrow 0 ^ {+}} e ^ {\frac {\ln (1 - \cos x)}{\ln x}} = \lim  _ {x \rightarrow 0 ^ {+}} e ^ {\frac {\frac {\sin x}{1 - \cos x}}{\frac {1}{x}}} = \lim  _ {x \rightarrow 0 ^ {+}} e ^ {\frac {x \sin x}{1 - \cos x}} \\ = \lim  _ {x \rightarrow 0 ^ {+}} \mathrm {e} ^ {\frac {\sin x + x \cos x}{\sin x}} = \lim  _ {x \rightarrow 0 ^ {+}} \mathrm {e} ^ {\frac {\cos x + \cos x - x \sin x}{\cos x}} = \mathrm {e} ^ {2}. \\ \end{array}
$$

例4.2.8 求  $\lim_{x\to +\infty}x^{\frac{1}{x}}$

解  $\infty^0$  型幂指函数的极限也可化为指数函数的极限：

$$
\lim  _ {x \rightarrow + \infty} x ^ {\frac {1}{x}} = \lim  _ {x \rightarrow + \infty} e ^ {\frac {\ln x}{x}} = \lim  _ {x \rightarrow + \infty} e ^ {\frac {1}{x}} = e ^ {0} = 1.
$$

例4.2.9 求  $\lim_{x\to 1}x^{\frac{1}{1 - x}}$

解 将  $1^{\infty}$  型不定式极限化为指数上的  $\frac{0}{0}$  型不定式极限, 再用洛必达法则:

$$
\lim  _ {x \rightarrow 1} x ^ {\frac {1}{1 - x}} = \lim  _ {x \rightarrow 1} \mathrm {e} ^ {\frac {\ln x}{1 - x}} = \lim  _ {x \rightarrow 1} \mathrm {e} ^ {\frac {x}{- 1}} = \mathrm {e} ^ {- 1}.
$$

运用洛必达法则，应注意以下几点：

(1) 每次运用洛必达法则之前均应检查是否满足洛必达法则的条件, 否则就可能出错.

例4.2.10 求  $\lim_{x\to 0}\frac{\mathrm{e}^x - \cos x}{x\sin x}.$

解 这是  $\frac{0}{0}$  型不定式极限, 运用洛必达法则可得

$$
\lim  _ {x \rightarrow 0} \frac {\mathrm {e} ^ {x} - \cos x}{x \sin x} = \lim  _ {x \rightarrow 0} \frac {\mathrm {e} ^ {x} + \sin x}{x \cos x + \sin x} = \infty .
$$

但是, 若不检验条件就再应用洛必达法则, 将得出如下错误的结论:

$$
\lim  _ {x \rightarrow 0} \frac {\mathrm {e} ^ {x} - \cos x}{x \sin x} = \lim  _ {x \rightarrow 0} \frac {\mathrm {e} ^ {x} + \sin x}{x \cos x + \sin x} = \lim  _ {x \rightarrow 0} \frac {\mathrm {e} ^ {x} + \cos x}{- x \sin x + 2 \cos x} = \frac {2}{2} = 1.
$$

(2) 洛必达法则的条件是充分的, 不是必要的. 因此运用洛必达法则不能解决某不定式极限问题时, 并不意味着所求极限不存在, 仅表明洛必达法则对此失效, 请看下例.

例4.2.11 求  $\lim_{x\to \infty}\frac{x + \sin x}{x}.$

解 直接计算可得

$$
\lim  _ {x \rightarrow \infty} \frac {x + \sin x}{x} = \lim  _ {x \rightarrow \infty} \frac {1 + \frac {\sin x}{x}}{1} = \frac {1 + 0}{1} = 1.
$$

但是, 若对此  $\frac{\infty}{\infty}$  型不定式极限运用洛必达法则, 则有

$$
\lim  _ {x \rightarrow \infty} \frac {(x + \sin x) ^ {\prime}}{(x) ^ {\prime}} = \lim  _ {x \rightarrow \infty} \frac {1 + \cos x}{1}
$$

不存在, 所以此题不能应用洛必达法则

(3) 使用洛必达法则时, 极限  $\lim_{g\to 0}\frac{f'(x)}{g'(x)}$  应比极限  $\lim_{g\to 0}\frac{f(x)}{g(x)}$  容易计算, 否则就失去了洛必达法则的意义.

例4.2.12 求  $\lim_{x\to 0}\frac{\mathrm{e}^{-\frac{1}{x^2}}}{x^4}.$

解 令  $\frac{1}{x^2} = y$ ，则当  $x \to 0$  时， $y \to +\infty$ ，于是

$$
\lim  _ {x \rightarrow 0} \frac {\mathrm {e} ^ {- \frac {1}{x ^ {2}}}}{x ^ {4}} = \lim  _ {y \rightarrow + \infty} \frac {y ^ {2}}{\mathrm {e} ^ {y}} = \lim  _ {y \rightarrow + \infty} \frac {2 y}{\mathrm {e} ^ {y}} = \lim  _ {y \rightarrow + \infty} \frac {2}{\mathrm {e} ^ {y}} = 0.
$$

但是, 若将此  $\frac{0}{0}$  型不定式极限直接应用洛必达法则, 则有

$$
\lim  _ {x \rightarrow 0} \frac {\mathrm {e} ^ {- \frac {1}{x ^ {2}}}}{x ^ {4}} = \lim  _ {x \rightarrow 0} \frac {\left(\mathrm {e} ^ {- \frac {1}{x ^ {2}}}\right) ^ {\prime}}{\left(x ^ {4}\right) ^ {\prime}} = \lim  _ {x \rightarrow 0} \frac {\frac {2}{x ^ {3}} \mathrm {e} ^ {- \frac {1}{x ^ {2}}}}{4 x ^ {3}} = \lim  _ {x \rightarrow 0} \frac {\mathrm {e} ^ {- \frac {1}{x ^ {2}}}}{2 x ^ {6}}.
$$

这比原来的极限更复杂, 无助于问题的解决

(4) 在用洛必达法则求不定式极限的过程中, 还可结合使用其他求极限的有效方法, 如等价无穷小代换, 使计算更简化.

例4.2.13 求  $\lim_{x\to 0}\frac{(\mathrm{e}^x + \mathrm{e}^{-x} - 2)\cos x}{\sin x(\mathrm{e}^x - 1)}.$

解 这是  $\frac{0}{0}$  型不定式极限. 若直接用洛必达法则, 会使计算很烦琐. 但若先用等价无穷小量  $x$  将分母中的  $\sin x$ ,  $(\mathrm{e}^x - 1)$  替换掉, 并将  $x \to 0$  时  $\cos x$  的极限单独计算出来, 再利用洛必达法则计算就较为简便了:

$$
\begin{array}{l} \lim  _ {x \rightarrow 0} \frac {\left(\mathrm {e} ^ {x} + \mathrm {e} ^ {- x} - 2\right) \cos x}{\sin x \left(\mathrm {e} ^ {x} - 1\right)} = \left(\lim  _ {x \rightarrow 0} \cos x\right)\left(\lim  _ {x \rightarrow 0} \frac {\mathrm {e} ^ {x} + \mathrm {e} ^ {- x} - 2}{x ^ {2}}\right) \\ = \lim  _ {x \rightarrow 0} \frac {\mathrm {e} ^ {x} - \mathrm {e} ^ {- x}}{2 x} = \lim  _ {x \rightarrow 0} \frac {\mathrm {e} ^ {x} + \mathrm {e} ^ {- x}}{2} = \frac {2}{2} = 1. \\ \end{array}
$$

# 习题 4.2

1. 用洛必达法则求下列极限：

(1)  $\lim_{x\to 0}\frac{a^x - b^x}{x} (a > 0,b > 0);$

(3)  $\lim_{x\to 0}\frac{1 - \cos x^2}{x^2\sin x^2};$

(2)  $\lim_{x\to 0}\frac{\mathrm{e}^x - \mathrm{e}^{-x}}{\sin x};$

(4)  $\lim_{x\to \frac{\pi}{2}}\frac{\ln\sin x}{(\pi - 2x)^3};$

(5)  $\lim_{x\to \frac{\pi}{4}}\frac{\tan x - 1}{\sin 4x};$

(6)  $\lim_{x\to 0}\frac{\tan x - x}{x - \sin x};$

(7)  $\lim_{x\to 0}\frac{\ln(1 + x^2)}{\sec{x} - \cos{x}};$

(8)  $\lim_{x\to +\infty}\frac{\ln\left(1 + \frac{1}{x}\right)}{\operatorname{arc cot}x};$

(9)  $\lim_{x\to \frac{\pi}{2}}\frac{\tan{x}}{\tan{3x}};$

(10)  $\lim_{x\to 1}\frac{x - x^x}{1 - x + \ln x};$

(11)  $\lim_{x\to \pi}(\pi -x)\tan {\frac{x}{2}};$

(12)  $\lim_{x\to \infty}x\left(\mathrm{e}^{\frac{1}{x}} - 1\right);$

(13)  $\lim_{x\to 0}\left(\frac{1}{x} -\frac{1}{e^x - 1}\right)$

(14)  $\lim_{x\to 1}\left(\frac{x}{x - 1} -\frac{1}{\ln x}\right);$

(15)  $\lim_{x\to 0}\left(\cot x - \frac{1}{x}\right)$ ;

(16)  $\lim_{x\to 0}\left(\frac{1}{\sin x} -\frac{1}{x}\right)$ ;

(17)  $\lim_{x\to 0^{+}}x^{x}$

(18)  $\lim_{x\to \frac{\pi}{2}}(\cos x)^{\frac{\pi}{2} -x};$

(19)  $\lim_{x\to +\infty}\left(\frac{2}{\pi}\arctan x\right)^x;$

(20)  $\lim_{x\to 0}(1 + \sin x)^{\frac{1}{x}};$

(21)  $\lim_{x\to 0^{+}}\left(\ln {\frac{1}{x}}\right)^{x};$

(22)  $\lim_{x\to 0^{+}}\left(\frac{1}{x}\right)^{\tan x}.$

2. 验证极限  $\lim_{x\to \infty}\frac{x + \sin x}{x - \sin x}$  存在, 但不能用洛必达法则得出.

# 4.3 泰勒 (Taylor) 公式

# 4.3.1 泰勒公式

对于一些较复杂的函数, 为了便于研究, 往往希望用一些简单的函数来近似它. 由于多项式是除线性函数外最简单的一种函数, 因此用多项式来逼近函数是十分自然的想法.

在学习微分时已经知道, 当函数  $f(x)$  在  $x_0$  可微时, 在  $x_0$  附近可以用一个线性函数  $f(x_0) + f'(x_0)(x - x_0)$  来近似  $f(x)$ , 其误差是关于  $(x - x_0)$  的高阶无穷小, 但这还不够. 现在的问题是: 如果函数  $f(x)$  在含有  $x_0$  的开区间内具有  $(n + 1)$  阶导数, 如何找出一个关于  $(x - x_0)$  的  $n$  次多项式

$$
P _ {n} = a _ {0} + a _ {1} (x - x _ {0}) + a _ {2} (x - x _ {0}) ^ {2} + \dots + a _ {n} (x - x _ {0}) ^ {n},
$$

使得  $f(x)$  与  $P_{n}(x)$  之差是比  $(x - x_0)^n$  高阶的无穷小?或者说如何确定  $a_0,a_1,a_2,\dots ,$ $a_{n}$  的值,使得  $f(x)$  与  $P_{n}(x)$  之差是比  $(x - x_0)^n$  高阶的无穷小.

如果  $f(x)$  与  $P_{n}(x)$  在  $x = x_0$  处具有相同的直到  $n$  阶的导数

$$
f ^ {(k)} (x _ {0}) = P _ {n} ^ {(k)} (x _ {0}), \qquad k = 0, 1, \dots , n,
$$

而  $P_{n}^{(k)}(x_{0}) = a_{k}k!$  ，这样就可得

$$
a _ {k} = \frac {P _ {n} ^ {(k)} (x _ {0})}{k !} = \frac {f ^ {(k)} (x _ {0})}{k !}.
$$

下面的定理表明, 这样确定的多项式就是所要找的多项式

定理4.3.1(泰勒中值定理) 设函数  $f(x)$  在点  $x_0$  的某个邻域  $U(x_0)$  内  $(n + 1)$  阶可导, 则在此邻域内有

$$
\begin{array}{l} f (x) = f \left(x _ {0}\right) + f ^ {\prime} \left(x _ {0}\right) \left(x - x _ {0}\right) + \frac {f ^ {\prime \prime} \left(x _ {0}\right)}{2 !} \left(x - x _ {0}\right) ^ {2} + \dots \tag {4.3.1} \\ + \frac {f ^ {(n)} \left(x _ {0}\right)}{n !} (x - x _ {0}) ^ {n} + \frac {f ^ {(n + 1)} (\xi)}{(n + 1) !} (x - x _ {0}) ^ {n + 1}, \\ \end{array}
$$

其中  $\xi$  是介于  $x_0$  与  $x$  之间的某个值

证设

$$
\begin{array}{l} R _ {n} (x) = f (x) - \left[ f \left(x _ {0}\right) + f ^ {\prime} \left(x _ {0}\right) \left(x - x _ {0}\right) + \frac {f ^ {\prime \prime} \left(x _ {0}\right)}{2 !} \left(x - x _ {0}\right) ^ {2} + \dots \right. \\ + \frac {f ^ {(n)} \left(x _ {0}\right)}{n !} (x - x _ {0}) ^ {n} ], \\ \end{array}
$$

易见  $R_{n}(x_{0}) = R_{n}^{\prime}(x_{0}) = \dots = R_{n}^{(n)}(x_{0}) = 0.$

对两个函数  $R_{n}(x)$  和  $(x - x_0)^{n + 1}$ , 在以  $x_0$  及  $x$  为端点的区间上应用柯西中值定理, 得

$$
\frac {R _ {n} (x)}{(x - x _ {0}) ^ {n + 1}} = \frac {R _ {n} (x) - R _ {n} (x _ {0})}{(x - x _ {0}) ^ {n + 1} - 0} = \frac {R _ {n} ^ {\prime} (\xi_ {1})}{(n + 1) (\xi_ {1} - x _ {0}) ^ {n}} \qquad (\xi_ {1} \text {在} x _ {0} \text {与} x \text {之 间}).
$$

再对两个函数  $R_{n}^{\prime}(x)$  与  $(n + 1)(x - x_0)^n$  在以  $x_0$  及  $\xi_{1}$  为端点的闭区间上应用柯西中值定理，得

$$
\begin{array}{l} \frac {R _ {n} ^ {\prime} \left(\xi_ {1}\right)}{(n + 1) \left(\xi_ {1} - x _ {0}\right) ^ {n}} = \frac {R _ {n} ^ {\prime} \left(\xi_ {1}\right) - R _ {n} ^ {\prime} \left(x _ {0}\right)}{(n + 1) \left(\xi_ {1} - x _ {0}\right) ^ {n} - 0} \\ = \frac {R _ {n} ^ {\prime \prime} (\xi_ {2})}{n (n + 1) \left(\xi_ {2} - x _ {0}\right) ^ {n - 1}} \quad \left(\xi_ {2} \text {在} x _ {0} \text {及} \xi_ {1} \text {之 间}\right). \\ \end{array}
$$

如此做下去, 经  $(n + 1)$  次后, 得

$$
\frac {R _ {n} (x)}{(x - x _ {0}) ^ {n + 1}} = \frac {R _ {n} ^ {(n + 1)} (\xi)}{(n + 1) !} \quad (\xi \text {在} x _ {0} \text {与} \xi_ {n} \text {之 间}, \text {因 而 也 在} x _ {0} \text {与} x \text {之 间}).
$$

由  $R_{n}(x)$  的定义可知  $R_{n}^{(n + 1)}(\xi) = f^{(n + 1)}(\xi)$  ，于是

$$
R _ {n} (x) = \frac {f ^ {(n + 1)} (\xi)}{(n + 1) !} (x - x _ {0}) ^ {n + 1}. \tag {4.3.2}
$$

公式 (4.3.1) 称为  $f(x)$  按  $(x - x_0)$  的幂展开的  $n$  阶泰勒公式。 $R_n(x)$  的表达式 (4.3.2) 称为拉格朗日余项。

当  $f^{(n + 1)}(x)$  有界,  $x\to x_0$  时,  $R_{n}(x)$  是  $(x - x_0)^n$  的高阶无穷小.

当不需要余项的精确表达式时,  $n$  阶泰勒公式也可写成

$$
\begin{array}{l} f (x) = f \left(x _ {0}\right) + f ^ {\prime} \left(x _ {0}\right) \left(x - x _ {0}\right) + \frac {f ^ {\prime \prime} \left(x _ {0}\right)}{2 !} \left(x - x _ {0}\right) ^ {2} + \dots \\ + \frac {f ^ {(n)} \left(x _ {0}\right)}{n !} (x - x _ {0}) ^ {n} + o [ (x - x _ {0}) ^ {n} ]. \\ \end{array}
$$

这里  $R_{n}(x) = o[(x - x_{0})^{n}]$  称为皮亚诺余项. 虽然皮亚诺余项没有拉格朗日余项精确, 但  $n$  阶带有皮亚诺余项的泰勒公式只要求  $f(x)$  具有  $n$  阶导数

下面来证明这个问题

证设

$$
\begin{array}{l} R _ {n} (x) = f (x) - \left[ f \left(x _ {0}\right) + f ^ {\prime} \left(x _ {0}\right) \left(x - x _ {0}\right) + \frac {f ^ {\prime \prime} \left(x _ {0}\right)}{2 !} \left(x - x _ {0}\right) ^ {2} + \dots \right. \\ + \frac {f ^ {(n)} \left(x _ {0}\right)}{n !} (x - x _ {0}) ^ {n} ], \\ \end{array}
$$

易见  $R_{n}(x_{0}) = R_{n}^{\prime}(x_{0}) = \dots = R_{n}^{(n)}(x_{0}) = 0.$

反复应用洛必达法则, 有

$$
\begin{array}{l} \lim  _ {x \rightarrow x _ {0}} \frac {R _ {n} (x)}{(x - x _ {0}) ^ {n}} = \lim  _ {x \rightarrow x _ {0}} \frac {R _ {n} ^ {\prime} (x _ {0})}{n (x - x _ {0}) ^ {n - 1}} = \dots = \lim  _ {x \rightarrow x _ {0}} \frac {R _ {n} ^ {(n - 1)} (x)}{n ! (x - x _ {0})} \\ = \frac {1}{n !} \lim  _ {x \rightarrow x _ {0}} \frac {R _ {n} ^ {(n - 1)} (x) - R _ {n} ^ {(n - 1)} \left(x _ {0}\right)}{x - x _ {0}} = \frac {1}{n !} R _ {n} ^ {(n)} \left(x _ {0}\right) \\ = 0, \\ \end{array}
$$

从而  $R_{n}(x) = o[(x - x_{0})^{n}]$

注意这里最后是用导数的定义得到  $\frac{1}{n!} R_n^{(n)}(x_0)$  的, 请读者思考为什么不再用一次洛必达法则呢?

# 4.3.2 几个初等函数的带皮亚诺余项的麦克劳林 (Maclaurin) 公式

$x = 0$  处的泰勒公式称为麦克劳林公式.下面是几个常见的初等函数的带皮亚诺余项的麦克劳林公式

1.  $f(x) = \mathrm{e}^{x}$

因为  $f^{(k)}(x) = \mathrm{e}^x$  ，故  $f^{(k)}(0) = 1,k = 0,1,2,\dots ,$  从而

$$
\mathrm {e} ^ {x} = 1 + x + \frac {x ^ {2}}{2 !} + \dots + \frac {x ^ {n}}{n !} + o (x ^ {n}).
$$

2.  $f(x) = \sin x$

因为  $f^{(k)}(x) = \sin \left(x + k\frac{\pi}{2}\right)$ , 故  $\left\{ \begin{array}{ll} f^{(2m)}(0) = 0, \\ f^{(2m+1)}(0) = (-1)^m, \end{array} \right.$ $m = 0,1,2,\dots$ , 从而

$$
\sin x = x - \frac {x ^ {3}}{3 !} + \frac {x ^ {5}}{5 !} + \dots + (- 1) ^ {m} \frac {x ^ {2 m + 1}}{(2 m + 1) !} + o (x ^ {2 m + 2}).
$$

3.  $f(x) = \cos x$

由  $f^{(k)}(x) = \cos \left(x + k\frac{\pi}{2}\right)$ , 得  $\left\{ \begin{array}{ll} f^{(2m)}(0) = (-1)^m, \\ f^{(2m + 1)}(0) = 0, \end{array} \right.$ $m = 0,1,2,\dots$  ，从而

$$
\cos x = 1 - \frac {x ^ {2}}{2 !} + \frac {x ^ {4}}{4 !} + \dots + (- 1) ^ {m} \frac {x ^ {2 m}}{(2 m) !} + o (x ^ {2 m + 1}).
$$

4.  $f(x) = \ln (1 + x)$

由  $f^{(k)}(x) = (-1)^{(k - 1)}\frac{(k - 1)!}{(1 + x)^k}$ ，得

$$
f (0) = 0, f ^ {(k)} (0) = (- 1) ^ {k - 1} (k - 1)! \quad k = 1, 2, \dots ,
$$

从而

$$
\ln (1 + x) = x - \frac {x ^ {2}}{2} + \frac {x ^ {3}}{3} + \dots + (- 1) ^ {n - 1} \frac {x ^ {n}}{n} + o (x ^ {n}).
$$

5.  $f(x) = (1 + x)^{\alpha}$

易得  $f(0) = 1$  及  $f^{(k)}(0) = \alpha (\alpha -1)\dots (\alpha -(k - 1)),k = 0,1,2,\dots ,$  从而

$$
(1 + x) ^ {\alpha} = 1 + \alpha x + \frac {\alpha (\alpha - 1) x ^ {2}}{2} + \dots + \frac {\alpha (\alpha - 1) \cdots (\alpha - (n - 1)) x ^ {n}}{n !} + o \left(x ^ {n}\right).
$$

对于上述麦克劳林公式, 读者可以自己写出相应的带拉格朗日余项的麦克劳林公式.

带皮亚诺余项的麦克劳林公式常可用来计算极限。当一个问题中涉及函数的高阶导数时，也常用泰勒公式来解决。

例4.3.1 求  $\lim_{x\to 0}\frac{\cos x - \mathrm{e}^{-\frac{x^2}{2}}}{x^4}$

解 因为

$$
\begin{array}{l} \cos x = 1 - \frac {x ^ {2}}{2 !} + \frac {x ^ {4}}{4 !} + \dots + (- 1) ^ {m} \frac {x ^ {2 m}}{(2 m) !} + o (x ^ {2 m + 1}), \\ \mathrm {e} ^ {- \frac {x ^ {2}}{2}} = 1 - \frac {x ^ {2}}{2} + \frac {\left(\frac {x ^ {2}}{2}\right) ^ {2}}{2 !} + o (x ^ {4}), \\ \end{array}
$$

故

$$
\begin{array}{l} \lim  _ {x \rightarrow 0} \frac {\cos x - \mathrm {e} ^ {- \frac {x ^ {2}}{2}}}{x ^ {4}} = \lim  _ {x \rightarrow 0} \frac {\left(1 - \frac {x ^ {2}}{2} + \frac {x ^ {4}}{2 4}\right) - \left(1 - \frac {x ^ {2}}{2} + \frac {x ^ {4}}{8}\right) + o \left(x ^ {4}\right)}{x ^ {4}} \\ = \lim  _ {x \rightarrow 0} \frac {- \frac {1}{1 2} x ^ {4} + o \left(x ^ {4}\right)}{x ^ {4}} = - \frac {1}{1 2}. \\ \end{array}
$$

例4.3.2 求  $\lim_{x\to +\infty}\left(\sqrt[3]{x^3 + 3x^2} -\sqrt[4]{x^4 - 2x^3}\right)$

解 当  $x \to +\infty$  时, 有

$$
\begin{array}{l} \sqrt [ 3 ]{x ^ {3} + 3 x ^ {2}} = x \left(1 + \frac {3}{x}\right) ^ {\frac {1}{3}} = x \left(1 + \frac {1}{3} \cdot \frac {3}{x} + o \left(\frac {1}{x}\right)\right), \\ \sqrt [ 4 ]{x ^ {4} - 2 x ^ {3}} = x \left(1 - \frac {2}{x}\right) ^ {\frac {1}{4}} = x \left(1 - \frac {1}{4} \cdot \frac {2}{x} + o \left(\frac {1}{x}\right)\right), \\ \end{array}
$$

从而

$$
\lim  _ {x \rightarrow + \infty} (\sqrt [ 3 ]{x ^ {3} + 3 x ^ {2}} - \sqrt [ 4 ]{x ^ {4} - 2 x ^ {3}}) = \lim  _ {x \rightarrow + \infty} \left(1 - \left(- \frac {1}{2}\right) + x \cdot o \left(\frac {1}{x}\right)\right) = \frac {3}{2}.
$$

例4.3.3 设函数  $f(x)$  满足  $\lim_{x \to \infty} f(x) = C$  (  $C$  为常数),  $\lim_{x \to \infty} f'''(x) = 0$ . 证明  $\lim_{x \to \infty} f'(x) = 0, \lim_{x \to \infty} f''(x) = 0$ .

证 由泰勒公式可得

$$
f (x + 1) = f (x) + f ^ {\prime} (x) + \frac {1}{2 !} f ^ {\prime \prime} (x) + \frac {1}{3 !} f ^ {\prime \prime \prime} (\xi_ {1}), \quad x <   \xi_ {1} <   x + 1,
$$

$$
f (x - 1) = f (x) - f ^ {\prime} (x) + \frac {1}{2 !} f ^ {\prime \prime} (x) - \frac {1}{3 !} f ^ {\prime \prime \prime} (\xi_ {2}), \quad x - 1 <   \xi_ {2} <   x.
$$

两式相加，得

$$
f ^ {\prime \prime} (x) = f (x + 1) + f (x - 1) - 2 f (x) + \frac {1}{6} f ^ {\prime \prime \prime} (\xi_ {2}) - \frac {1}{6} f ^ {\prime \prime \prime} (\xi_ {1});
$$

两式相减，得

$$
f ^ {\prime} (x) = \frac {1}{2} (f (x + 1) - f (x - 1)) - \frac {1}{6} f ^ {\prime \prime \prime} (\xi_ {1}) - \frac {1}{6} f ^ {\prime \prime \prime} (\xi_ {2}).
$$

当  $x\to \infty$  时，  $\xi_1\to \infty ,\xi_2\to \infty$  ，故

$$
\begin{array}{l} \lim  _ {x \rightarrow \infty} f ^ {\prime \prime} (x) = C + C - 2 C + 0 - 0 = 0, \\ \lim  _ {x \rightarrow \infty} f ^ {\prime} (x) = \frac {1}{2} (C - C) - 0 - 0 = 0. \\ \end{array}
$$

泰勒公式使得可以用多项式  $P_{n}(x - x_{0})$  来近似代替函数  $f(x)$ , 并且当  $x \to x_{0}$  时, 这种近似产生的误差是  $(x - x_{0})^{n}$  的高阶无穷小. 于是, 能把较复杂的函数  $f(x)$  的研究化为一个关于  $(x - x_{0})$  的  $n$  次多项式的研究. 一般地,  $n$  越大, 用  $P_{n}(x - x_{0})$  代替  $f(x)$  的近似程度越好, 其误差是拉格朗日型余项  $R_{n}(x) = \frac{f^{(n + 1)}(\xi)}{(n + 1)!} (x - x_{0})^{n + 1}$ . 但因不知  $\xi$  的确切位置, 误差该如何计算呢? 实际上, 只要能估计出  $\left|f^{(n + 1)}(\xi)\right| < M$  ( $M$  为常数), 就有

$$
\left| \frac {f ^ {(n + 1)} (\xi)}{(n + 1) !} (x - x _ {0}) ^ {n + 1} \right| <   \frac {M}{(n + 1) !} | x - x _ {0} | ^ {n + 1}.
$$

因而取  $\frac{M}{(n + 1)!} |x - x_0|^{n + 1}$  作为  $P_{n}(x - x_{0})$  代替  $f(x)$  所产生的误差.因此,泰勒公式解决了近似表达式中的误差估计问题

例4.3.4 求  $\sqrt{37}$  的近似值

解  $\sqrt{37} = 6\left(1 + \frac{1}{36}\right)^{\frac{1}{2}} = 6\left(1 + \frac{1}{2} \cdot \frac{1}{36} - \frac{1}{8} \cdot \frac{1}{36^2} + \frac{1}{16}(1 + \xi)^{-\frac{5}{2}} \cdot \frac{1}{36^3}\right),$

其中  $\xi \in \left(0, \frac{1}{36}\right)$ , 所以

$$
6 \cdot \frac {1}{1 6} (1 + \xi) ^ {- \frac {5}{2}} \frac {1}{3 6 ^ {3}} \leqslant \frac {6}{1 6} \cdot \frac {1}{3 6 ^ {3}} <   0. 9 \times 1 0 ^ {- 5},
$$

因此

$$
\sqrt {3 7} \approx 6 \left(1 + \frac {1}{2} \cdot \frac {1}{3 6} - \frac {1}{8} \cdot \frac {1}{3 6 ^ {2}}\right) \approx 6. 0 8 2 7 5.
$$

这里小数点后有五位有效数字

# 习题 4.3

1. 求函数  $f(x) = x \mathrm{e}^{x}$  的带拉格朗日余项的  $n$  阶麦克劳林公式

2. 求函数  $f(x) = \cos 2x$  的带皮亚诺余项的  $n$  阶麦克劳林公式

3. 求函数  $f(x) = \frac{1}{x}$  在  $x = -1$  处的  $n$  阶泰勒公式

4. 利用泰勒公式求极限：

$$
(1) \lim  _ {x \rightarrow 0} \frac {\frac {x ^ {2}}{2} - \sqrt {1 + x ^ {2}} + 1}{(\cos x - e ^ {x ^ {2}}) \sin^ {2} x};
$$

$$
(2) \lim  _ {x \rightarrow \infty} \left[ x - x ^ {2} \ln \left(1 + \frac {1}{x}\right)\right].
$$

5. 设  $f(x)$  在  $x = 0$  的某个邻域内二阶可导, 且  $\lim_{x \to 0} \frac{\sin x + xf(x)}{x^3} = \frac{1}{2}$ . 试求  $f(0), f'(0), f''(0)$  的值.

6. 试确定常数  $a, b$ , 使当  $x \to 0$  时,  $f(x) = \sin x - \frac{x + ax^3}{1 + bx^2}$  为  $x$  的尽可能高阶的无穷小, 并求出此阶数.

7. 设  $f(x)$  当  $x \in [0,2]$  时，有  $|f(x)| \leqslant 1$  和  $|f''(x)| \leqslant 1$ ，证明  $|f'(x)| \leqslant 2$ .

8. 应用泰勒公式求  $\ln 1.1$  的值 (精确到小数点后四位数字).

# 4.4 函数的单调性、极值和最值

运用导数研究函数性质是导数应用的一个重要方面。通常所说的函数性态，主要包括单调性、极值、最值、函数图形的凸性、拐点、渐近线等。本节利用拉格朗日中值定理导出用函数的导数来判定函数的单调性、极值和最值的方法。

# 4.4.1 函数的单调性的判别法

定理4.4.1 设函数  $f(x)$  在  $[a,b]$  上连续, 在  $(a,b)$  内可导. 若在  $(a,b)$  内恒有  $f^{\prime}(x) > 0$  (或  $< 0$ ),

则  $f(x)$  在  $[a,b]$  上严格单调增加(或严格单调减少).

证 对于任意两点  $x_{1}, x_{2} \in [a, b], x_{1} < x_{2}$ , 易见  $f(x)$  在  $[x_{1}, x_{2}]$  上满足拉格朗日定理条件, 故存在  $\xi \in (x_{1}, x_{2})$ , 使

$$
f (x _ {2}) - f (x _ {1}) = f ^ {\prime} (\xi) \left(x _ {2} - x _ {1}\right).
$$

因为  $f'(\xi) > 0$ , 且  $x_2 - x_1 > 0$ , 所以  $f(x_2) - f(x_1) > 0$ , 从而  $f(x)$  在  $[a, b]$  上严格单调增加.

同理可证严格单调减少的情形

定理4.4.1的几何意义是：若函数  $f(x)$  在某区间上图形的切线与  $\pmb{x}$  轴的夹角 $\alpha$  是锐角  $(\tan \alpha >0,f'(x) = \tan \alpha)$  ，则函数在该区间上严格单调增加(图4.5(a));若这个夹角  $\alpha$  是钝角  $(\tan \alpha <  0)$  ，则函数在该区间上严格单调减少(图4.5(b))

值得注意,  $f'(x) > 0$  是  $f(x)$  严格单调增加的充分条件, 并非必要条件.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/a99da277e905e8093a81e7a48bb52e2625d52b3b1bc834b4bfbe026e5a0ef5eb.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/d4912f472c3f6e91fcbc2085d17d6538c56b0045dca4e7a04376ab14a13e2ac6.jpg)



图4.5


例如  $f(x) = x^3$  ，在  $(-\infty, +\infty)$  上单调增加，但  $f'(0) = 0$  。事实上，若  $f(x)$  的导数只在有限多个点处为零，其余各处都大于零 (或小于零)，就可得  $f(x)$  是严格单调增加 (或严格单调减少) 的。

若要确定函数  $f(x)$  的单调区间, 可先在  $f(x)$  的定义域内找出所有  $f(x)$  的不可导点和驻点. 用这些点将  $f(x)$  的定义域分成若干个小区间, 在每个小区间上确定  $f'(x)$  的符号, 然后根据定理4.4.1, 确定  $f(x)$  在每个小区间上的单调性.

例4.4.1 确定函数  $f(x) = \frac{x^3}{3 - x^2}$  的单调区间

解  $f(x)$  的定义域为  $(-\infty, -\sqrt{3}) \cup (-\sqrt{3}, \sqrt{3}) \cup (\sqrt{3}, +\infty)$ ,

$$
f ^ {\prime} (x) = \frac {3 x ^ {2} \left(3 - x ^ {2}\right) - x ^ {3} (- 2 x)}{(3 - x ^ {2}) ^ {2}} = \frac {x ^ {2} (3 + x) (3 - x)}{(3 - x ^ {2}) ^ {2}}.
$$

所以  $f(x)$  有三个驻点:  $x_{1} = -3, x_{2} = 0, x_{3} = 3$ . 用这些驻点和  $-\sqrt{3}, \sqrt{3}$  将定义域分成6个区间, 如表4.1所示.


表4.1


<table><tr><td>区间</td><td>\( \left( {-\infty , - 3}\right) \)</td><td>-3</td><td>\( \left( {-3, - \sqrt{3}}\right) \)</td><td>\( \left( {-\sqrt{3},0}\right) \)</td><td>0</td><td>\( \left( {0,\sqrt{3}}\right) \)</td><td>\( \left( {\sqrt{3},3}\right) \)</td><td>3</td><td>\( \left( {3, + \infty }\right) \)</td></tr><tr><td>\( {f}^{\prime }\left( x\right) \)</td><td>-</td><td>0</td><td>+</td><td>+</td><td>0</td><td>+</td><td>+</td><td>0</td><td>-</td></tr><tr><td>\( f\left( x\right) \)</td><td>减</td><td></td><td>增</td><td>增</td><td></td><td>增</td><td>增</td><td></td><td>减</td></tr></table>

因此，  $f(x)$  在  $(-\infty , - 3],[3, + \infty)$  上严格单调减少，在  $[-3, - \sqrt{3}),( - \sqrt{3},\sqrt{3})$ $(\sqrt{3},3]$  上严格单调增加.

应用函数的单调性还可以证明不等式

例4.4.2 证明：当  $x > 0$  时， $1 + x\ln \left(x + \sqrt{1 + x^2}\right) > \sqrt{1 + x^2}.$

证 令  $f(x) = 1 + x \ln \left( x + \sqrt{1 + x^2} \right) - \sqrt{1 + x^2}$ ，函数  $f(x)$  在  $[0, +\infty)$  上连续且

$$
\begin{array}{l} f ^ {\prime} (x) = \ln (x + \sqrt {1 + x ^ {2}}) + \frac {x}{x + \sqrt {1 + x ^ {2}}} \left(1 + \frac {x}{\sqrt {1 + x ^ {2}}}\right) - \frac {x}{\sqrt {1 + x ^ {2}}} \\ = \ln \left(x + \sqrt {1 + x ^ {2}}\right) ^ {\prime} + \frac {x}{\sqrt {1 + x ^ {2}}} - \frac {x}{\sqrt {1 + x ^ {2}}} \\ = \ln (x + \sqrt {1 + x ^ {2}}) > 0. \\ \end{array}
$$

因此  $f(x)$  在  $[0, +\infty)$  上严格单调增加，从而当  $x > 0$  时有

$$
f (x) = 1 + x \ln \left(x + \sqrt {1 + x ^ {2}}\right) - \sqrt {1 + x ^ {2}} > f (0) = 0,
$$

即

$$
1 + x \ln (x + \sqrt {1 + x ^ {2}}) > \sqrt {1 + x ^ {2}}.
$$

# 4.4.2 函数的极值的判别法

由费马定理, 可导函数的极值点必是驻点. 因此, 驻点和导数不存在的点是极值点的必要条件. 但驻点和不可导点是否是极值点还需进一步判定. 定理4.4.2就是利用函数的单调性来判定函数的极值.

定理4.4.2（极值点的第一充分条件）设函数  $f(x)$  在点  $x_0$  的某邻域  $U(x_0;\delta)$  内连续，在空心邻域  $U^{\circ}(x_0;\delta)$  内可导。若函数  $f(x)$  满足：

(1) 在  $(x_0 - \delta, x_0)$  内  $f'(x) > 0$  (或  $< 0$ );

(2) 在  $(x_0, x_0 + \delta)$  内  $f'(x) < 0$  (或  $>0$ )

则  $f(x)$  在点  $x_0$  处取得极大值 (或极小值).

证 由定理条件, 函数  $f(x)$  在  $(x_0 - \delta, x_0]$  上连续, 且在  $(x_0 - \delta, x_0)$  内有  $f'(x) > 0$ . 因此, 由函数单调性判别法可知函数  $f(x)$  在  $(x_0 - \delta, x_0]$  上严格递增. 同理可知函数  $f(x)$  在  $[x_0, x_0 + \delta)$  上单调递减. 因而当  $x \in U^\circ(x_0; \delta)$  时, 都有  $f(x) < f(x_0)$ , 即  $f(x)$  在点  $x_0$  处取得极大值.

极小值的情形可类似证明

求函数的极值, 一般可先求出函数的驻点和不可导点, 然后考察这些点两侧导数的符号, 再运用定理4.4.2找出极值点, 并计算出极值.

例4.4.3 求  $f(x) = \sqrt[3]{(2x - x^2)^2}$  的极值点和极值

解 函数在  $(- \infty, + \infty)$  上连续，且

$$
f ^ {\prime} (x) = \frac {2}{3} \frac {2 - 2 x}{\sqrt [ 3 ]{2 x - x ^ {2}}} = \frac {4 (1 - x)}{3 \sqrt [ 3 ]{x (2 - x)}}.
$$

可知  $f(x)$  的驻点为  $x = 1$  ，不可导点为  $x = 0, x = 2$  ，如表4.2所示


表4.2


<table><tr><td>x</td><td>(-∞,0)</td><td>0</td><td>(0,1)</td><td>1</td><td>(1,2)</td><td>2</td><td>(2,+∞)</td></tr><tr><td>f&#x27;(x)</td><td>-</td><td>不存在</td><td>+</td><td>0</td><td>-</td><td>不存在</td><td>+</td></tr><tr><td>f(x)</td><td>减</td><td>极小值</td><td>增</td><td>极大值</td><td>减</td><td>极小值</td><td>增</td></tr><tr><td></td><td></td><td>0</td><td></td><td>1</td><td></td><td>0</td><td></td></tr></table>

由表4.2可知  $x = 1$  为  $f(x)$  的极大值点，极大值为  $f(1) = 1, x = 0, x = 2$  为  $f(x)$  的极小值点，极小值为  $f(0) = 0$  和  $f(2) = 0$ .

定理4.4.2的条件是充分的但非必要的，如函数

$$
f (x) = \left\{ \begin{array}{l l} x ^ {2} \left(\sin \frac {1}{x} + 2\right), & x \neq 0, \\ 0, & x = 0, \end{array} \right.
$$

则  $f^{\prime}(0) = \lim_{x\to 0}\frac{x^{2}\left(\sin\frac{1}{x} + 2\right) - 0}{x - 0} = 0.$

$$
x \neq 0   \text {时},   f ^ {\prime} (x) = 2 x \left(\sin \frac {1}{x} + 2\right) + x ^ {2} \cos \frac {1}{x} \left(- \frac {1}{x ^ {2}}\right) = 2 x \left(\sin \frac {1}{x} + 2\right) - \cos \frac {1}{x}.
$$

可见, 不存在  $\delta > 0$ , 使得  $f'(x)$  在  $(- \delta, 0)$  和  $(0, \delta)$  内异号. 但  $x^2 \leqslant x^2 \left(\sin \frac{1}{x} + 2\right) \leqslant 3x^2$ , 所以  $f(0) = 0$  是所给函数的极小值, 如图4.6所示.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/a03de6899b659ceeeca9e8444983c41476d53a2ade255ea70e71b6c4f4990cae.jpg)



图4.6


当函数  $f(x)$  在驻点处的二阶导数存在且不为零时，有如下的极值判定定理

定理4.4.3(极值点的第二充分条件) 设函数  $f(x)$  在点  $x_0$  处二阶可导, 且

$$
f ^ {\prime} \left(x _ {0}\right) = 0, \quad f ^ {\prime \prime} \left(x _ {0}\right) > 0 \quad (<   0),
$$

则  $f(x)$  在点  $x_0$  处取极小值 (或极大值).

证 由二阶导数定义有

$$
f ^ {\prime \prime} (x _ {0}) = \lim  _ {x \rightarrow x _ {0}} \frac {f ^ {\prime} (x) - f ^ {\prime} (x _ {0})}{x - x _ {0}} = \lim  _ {x \rightarrow x _ {0}} \frac {f ^ {\prime} (x)}{x - x _ {0}} > 0.
$$

根据函数极限的局部保号性, 存在  $x_0$  的空心邻域  $U^{\circ}(x_0)$ ,  $x$  在  $U^{\circ}(x_0)$  内恒有

$$
\frac {f ^ {\prime} (x)}{x - x _ {0}} > 0.
$$

因此, 当  $x < x_0$  时,  $f'(x) < 0$ ; 当  $x > x_0$  时,  $f'(x) > 0$ . 由定理4.4.2知  $x_0$  是  $f(x)$  的极小值点.

对于  $f^{\prime \prime}(x_0) < 0$  的情形可类似证明

例4.4.4 求  $f(x) = x^{3} - 9x^{2} + 15x + 3$  的极值

解 因为  $f'(x) = 3x^2 - 18x + 15 = 3(x - 1)(x - 5)$ ，得驻点  $x = 1$  和  $x = 5$ 。又

$$
\begin{array}{l} f ^ {\prime \prime} (x) = 6 x - 1 8 = 6 (x - 3), \\ f ^ {\prime \prime} (1) = - 1 2 <   0, \quad f ^ {\prime \prime} (5) = 1 2 > 0, \\ \end{array}
$$

故  $f(1) = 10$  是极大值,  $f(5) = -22$  是极小值

需要注意的是, 若  $f^{\prime}(x_0) = 0, f^{\prime \prime}(x_0) = 0$ , 则不能判定  $f(x)$  在  $x_0$  处是否取得极值. 例如设  $f_{1}(x) = x^{4}, f_{2}(x) = -x^{4}, f_{3}(x) = x^{3}$ , 则此三函数在  $x = 0$  处的一阶、二阶导数都为零. 但  $f_{1}(0) = 0$  为极小值,  $f_{2}(0)$  为极大值,  $f_{3}(0)$  不是极值.

# 4.4.3 函数的最值

最大 (小) 值通常是指在所讨论的整个区间上函数值的最大值或最小值. 与极值不同, 极值是一个局部性 (某邻域内) 的概念, 而最值是一个整体性 (区间上) 的概念.

如何寻求连续函数在闭区间  $[a, b]$  上的最值呢? 首先, 如果最值在区间内部某点  $x_0$  取得, 容易得到  $x_0$  也是极值点. 因此, 或  $x_0$  是驻点, 或在  $x_0$  点导数不存在. 当然最值也可能在端点取得. 总之, 函数在闭区间  $[a, b]$  上的最值点只能在驻点、不可导点、区间的端点上取得. 因此这三类点的函数值中的最大 (小) 者即为函数在  $[a, b]$  上的最大 (小) 值.

例4.4.5 求函数  $f(x) = (2x - 5)\sqrt[3]{x^2}$  在闭区间  $\left[-1, \frac{5}{2}\right]$  上的最大值和最小值.

解 由于  $f^{\prime}(x) = \frac{10}{3}\cdot \frac{x - 1}{\sqrt[3]{x}}$  ，可知  $x = 0$  是  $f(x)$  的不可导点，  $x = 1$  是  $f(x)$  的驻点.在这些点和区间端点的函数值分别为

$$
f (0) = 0, \quad f (1) = - 3, \quad f (- 1) = - 7, \quad f \left(\frac {5}{2}\right) = 0,
$$

故函数  $f(x)$  在  $\left[-1, \frac{5}{2}\right]$  上的最大值是 0, 最小值是 -7.

一个可微函数如果在定义区间内只有一个驻点, 那么可以用函数该驻点的值与在定义区间端点的值 (或左右极限值) 进行比较来判定该驻点是否为最大值或最小值, 许多实际问题就是这种情况. 当然, 如果可以根据问题的实际意义断定函数在定义区间内确有最大值或最小值, 那么这个唯一的驻点就是最大值点或最小值点.

例4.4.6 把一根直径为  $d$  的圆木锯成横截面为矩形的梁 (图4.7). 已知梁的抗弯强度与矩形截面的高的平方和宽的乘积成正比, 问如何选择宽与高使梁的抗弯强度为最大?

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/50375b0e1b3a78211f05dbb320b5e6313b43e5055ae0b252d4b66d535e10741e.jpg)



图4.7


解 设梁的底宽为  $x$ , 则高为  $h = \sqrt{d^2 - x^2}$ , 梁的抗弯强度为  $F(x) = kx(d^2 - x^2), 0 < x < d$ , 其中  $k$  为比例常数. 由  $F'(x) = k(d^2 - 3x^2) = 0$ , 可得  $F(x)$  在

$(0,d)$  内的唯一驻点  $x = \frac{d}{\sqrt{3}}$  由于  $\lim_{x\to 0^{+}}F(x) = 0,\lim_{x\to d^{-}}F(x) = 0,F\left(\frac{d}{\sqrt{3}}\right) > 0,$  故 $F\left(\frac{d}{\sqrt{3}}\right)$  为函数  $F(x)$  在  $(0,d)$  内的最大值.因此圆木被锯成宽为  $\frac{d}{\sqrt{3}}$  高为  $\sqrt{\frac{2}{3}} d$  的矩形截面,即高：宽  $= \sqrt{\frac{2}{3}} d:\frac{d}{\sqrt{3}} = \sqrt{2}$  时，梁的抗弯强度最大.

# 习题 4.4

1. 确定下列函数的单调区间：

(1)  $y = \frac{2x}{1 + x^2}$ ;

(2)  $y = \frac{\sqrt{x}}{x + 100}$ ;

(3)  $y = x^{2} - \ln x^{2}$

(4)  $y = x - \mathrm{e}^{x}$

(5)  $y = \sqrt{2x - x^2}$

(6)  $y = \sqrt[3]{(2x - 1)(x - 1)^2}$ .

2. 求下列函数的极值：

(1)  $f(x) = 2x^{3} - x^{4}$

(2)  $f(x) = (x - 5)^{2}\sqrt[3]{(x + 1)^{2}};$

(3)  $f(x) = x^{2}\ln x$

(4)  $f(x) = x^{2}\mathrm{e}^{-x^{2}}$

(5)  $f(x) = 2 - (x - 1)^{\frac{2}{3}};$

(6)  $f(x) = 2x - \ln (4x)^{2}$

(7)  $f(x) = \frac{\ln^2x}{x};$

(8)  $f(x) = \arctan x - \frac{1}{2} \ln (1 + x^2)$ .

3. 证明下列不等式：

(1)  $\ln x > \frac{2(x - 1)}{x + 1},\quad x > 1;$

(2)  $x - \frac{x^2}{2} < \ln (1 + x) < x, \quad x > 0;$

(3)  $\sin x + \tan x > 2x, \quad 0 < x < \frac{\pi}{2}$ ;

(4)  $\frac{\mathrm{e}^x + \mathrm{e}^{-x}}{2} > 1 + \frac{x^2}{2}, \quad x \neq 0;$

(5) 当  $a > b > e$  时,  $b^{a} > a^{b}$ .

4. 求下列函数在给定区间上的最大值和最小值：

(1)  $y = 2x^{3} - 3x^{2},\quad x\in [-1,4];$

(2)  $y = x + \sqrt{1 - x},\quad x\in [-5,1]$

(3)  $y = \frac{x - 1}{x + 1},\quad x\in [0,4]$

(4)  $y = \sqrt{x}\ln x$  ，  $x\in (0,\infty)$

5. 已知函数  $f(x)$  在闭区间 [1,2] 上满足  $f''(x) < 0$ , 表 4.3 给出了部分函数值, 请估计  $f'(1.2)$  值的合理范围.


表4.3


<table><tr><td>x</td><td>1.1</td><td>1.2</td><td>1.3</td><td>1.4</td></tr><tr><td>f(x)</td><td>4.18</td><td>4.38</td><td>4.56</td><td>4.73</td></tr></table>

6. 某工厂需生产一批容积为  $V$  的圆柱形有盖铁罐, 问如何选择铁罐高和底的半径, 使所用的材料最省?

7. 从一块半径为  $R$  的圆铁片上减去一个扇形后, 做成一个圆锥形漏斗, 问留下的扇形中心角  $\varphi$  取多大时, 做成的漏斗有最大容积?

8. 露天水沟的横截面为等腰梯形, 沟中流水横截面的面积为  $S$ , 高为  $h$ , 问倾角  $\varphi$  为多少时, 横截面被水浸湿的周长最小?

9. 在抛物线  $y = 4 - x^2$  的第一象限求一点  $P$ , 过  $P$  点作切线, 使该切线与坐标轴围成的三角形面积最小.

10. 求数列  $1, \sqrt{2}, \sqrt[3]{3}, \dots, \sqrt[n]{n}, \dots$  的最大项

11. 求内接于半径为  $R$  的已知球内的正圆锥体的最大体积

# 4.5 函数图形的讨论

# 4.5.1 曲线的凸性与拐点

前面已经讨论了函数图形的单调性, 但是单调性还不能很好地反映函数及其图形的形态, 因此本节要讨论函数图形的凸性. 如果任意作一条曲线的弦, 曲线总是在弦的下方, 则曲线表现为下凸的; 若任意作一条曲线的弦, 曲线总是在弦的上方, 则曲线表现为上凸的. 下面给出的就是上述曲线凸性的一个等价定义.

定义4.5.1 设  $f(x)$  在区间  $I$  上连续, 如果对  $I$  上的任意两点  $x_{1}, x_{2}$  恒有

$$
f \left(\frac {x _ {1} + x _ {2}}{2}\right) <   \frac {f (x _ {1}) + f (x _ {2})}{2},
$$

则称函数  $f(x)$  在  $I$  上是下凸的函数, 或称  $f(x)$  的图形  $y = f(x)$  在  $I$  上是下凸曲线(图4.8(a)).

如果恒有

$$
f \left(\frac {x _ {1} + x _ {2}}{2}\right) > \frac {f (x _ {1}) + f (x _ {2})}{2},
$$

则称函数  $f(x)$  在  $I$  上是上凸的函数, 或称  $f(x)$  的图形  $y = f(x)$  在  $I$  上是上凸曲线(图4.8(b)).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/a67a3aa9d2f4bf545df9db43ef1543dbd440775dcd546ab7c5b757fe40bae15f.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/baaafba8f7b5178a65e884fc5fab624b9a749c742ac9f1f4a13a87d169a0212b.jpg)



(b)



图4.8


定理4.5.1 若函数  $f(x)$  在  $[a,b]$  上连续, 在  $(a,b)$  内有二阶导数, 且  $f''(x) > 0$  (或  $< 0$ ), 则曲线  $y = f(x)$  在  $[a,b]$  上是下凸 (或上凸) 的.

证 任取两点  $x_{1}, x_{2} \in [a, b], x_{1} < x_{2}$ , 利用拉格朗日中值定理可得

$$
\begin{array}{l} f \left(\frac {x _ {1} + x _ {2}}{2}\right) - \frac {f (x _ {1}) + f (x _ {2})}{2} \\ = \frac {1}{2} \left[ f \left(\frac {x _ {1} + x _ {2}}{2}\right) - f (x _ {1}) \right] + \frac {1}{2} \left[ f \left(\frac {x _ {1} + x _ {2}}{2}\right) - f (x _ {2}) \right] \\ = \frac {x _ {2} - x _ {1}}{4} \left[ f ^ {\prime} \left(\xi_ {1}\right) - f ^ {\prime} \left(\xi_ {2}\right) \right] \\ = - \frac {x _ {2} - x _ {1}}{4} \left(\xi_ {2} - \xi_ {1}\right) f ^ {\prime \prime} \left(\xi_ {3}\right), \\ \end{array}
$$

其中  $\xi_1 \in \left(x_1, \frac{x_1 + x_2}{2}\right)$ ,  $\xi_2 \in \left(\frac{x_1 + x_2}{2}, x_2\right)$ ,  $\xi_3 \in (\xi_1, \xi_2) \subset (a, b)$ .

由于在  $(a,b)$  内  $f^{\prime \prime}(x) > 0$  ，可得  $-\frac{x_2 - x_1}{4} (\xi_2 - \xi_1)f''(\xi_3) < 0$  ，从而

$$
f \left(\frac {x _ {1} + x _ {2}}{2}\right) <   \frac {f (x _ {1}) + f (x _ {2})}{2},
$$

即曲线  $y = f(x)$  在  $[a,b]$  上是下凸的

类似可证  $f''(x) < 0$  时, 曲线  $y = f(x)$  在  $[a,b]$  上是上凸的.

例4.5.1 讨论函数  $y = \mathrm{e}^{x + 1}$  的凸性

解 因为  $y'' = \mathrm{e}^{x + 1} > 0$ , 所以函数  $y = \mathrm{e}^{x + 1}$  在其定义域  $(- \infty, + \infty)$  上是下凸函数 (图4.9).

并不是每个函数在其定义域中非上凸即下凸, 由定理4.5.1, 二阶导数的符号决定了函数的凸性.

例4.5.2 讨论函数  $y = (x - 2)^{3}$  的凸性

解 因为  $y'' = 6(x - 2)$ ，当  $x < 2$  时， $y'' < 0$ ； $x > 2$  时， $y'' > 0$ 。因此在区间  $(- \infty, 2]$  上， $y = (x - 2)^3$  是上凸函数；在  $[2, +\infty)$  上， $y = (x - 2)^2$  是下凸函数（图4.10）。

定义4.5.2 连续曲线  $y = f(x)$  的上凸与下凸的分界点称为该曲线的拐点

由于  $f''(x)$  的符号可以判定曲线的凸性, 因此, 若  $f''(x)$  在点  $x = x_0$  的左、右两侧邻近异号, 则  $(x_0, f(x_0))$  就是  $y = f(x)$  的一个拐点. 拐点的横坐标应该在  $f''(x)$  的零点和不存在的点中.

例4.5.3 求曲线  $y = (x - 1)\sqrt[3]{x^5}$  的上凸、下凸区间和拐点

解 首先求出二阶导数为零的点和不存在的点

函数  $y = (x - 1) \sqrt[3]{x^5}$  的一、二阶导数分别为

$$
y ^ {\prime} = \frac {8}{3} x ^ {\frac {5}{3}} - \frac {5}{3} x ^ {\frac {2}{3}}, \quad y ^ {\prime \prime} = \frac {4 0}{9} x ^ {\frac {2}{3}} - \frac {1 0}{9} x ^ {- \frac {1}{3}} = \frac {1 0}{9} \frac {4 x - 1}{\sqrt [ 3 ]{x}}.
$$

在  $x = 0$  处  $y''$  不存在, 在  $x = \frac{1}{4}$  处  $y'' = 0$ . 用点  $x = 0$ ,  $x = \frac{1}{4}$  把定义域  $(- \infty, + \infty)$  分成几个小区间, 如表 4.4 所示.


表4.4


<table><tr><td>x</td><td>(-∞,0)</td><td>0</td><td>(0,1/4)</td><td>1/4</td><td>(1/4,+∞)</td></tr><tr><td>y&#x27;&#x27;</td><td>+</td><td>不存在</td><td>-</td><td>0</td><td>+</td></tr><tr><td>y=f(x)</td><td>下凸</td><td>拐点</td><td>上凸</td><td>拐点</td><td>下凸</td></tr></table>

由此可得, 曲线  $y = (x - 1)\sqrt[3]{x^5}$  的下凸区间为  $(- \infty, 0)$  和  $\left(\frac{1}{4}, +\infty\right)$ , 上凸区间为  $\left(0, \frac{1}{4}\right)$ , 拐点为  $(0, 0)$  和  $\left(\frac{1}{4}, -\frac{3}{32\sqrt[3]{2}}\right)$  (图 4.11).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/2e522f7acea6ee88e08da6eb5f69c0f607cfc40886a230469ff0c07dc1527bdb.jpg)



图4.9


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/4fe89423c2aa0be3b86008acdb1b03914abed757ad70305518077c4d2b20b0e3.jpg)



图4.10


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/24439f3161217e1dee8da96b75dfadc785caa3b3257a059d6ea8983075b4808e.jpg)



图4.11


利用函数曲线的凸性可证明一些不等式

例4.5.4 证明:  $\mathrm{e}^{\frac{x + y}{2}} < \frac{1}{2} (\mathrm{e}^x +\mathrm{e}^y)$ ,  $x,y\in (-\infty , + \infty)$ .

证 观察不等式, 可取函数  $y = \mathrm{e}^{x}$ . 因  $y'' = \mathrm{e}^{x} > 0 (x \in (-\infty, +\infty))$ , 故曲线  $y = \mathrm{e}^{x}$  在  $(- \infty, +\infty)$  上是下凸的, 因此对于任何  $x \neq y$ , 有

$$
f \left(\frac {x + y}{2}\right) <   \frac {f (x) + f (y)}{2},
$$

即

$$
\mathrm {e} ^ {\frac {x + y}{2}} <   \frac {1}{2} (\mathrm {e} ^ {x} + \mathrm {e} ^ {y}) \quad (x \neq y).
$$

# 4.5.2 曲线的渐近线

如果当曲线伸向无穷远处时, 它能渐渐靠近一条直线, 那么就可以对曲线在无穷远部分的趋势有所了解. 这条直线就是曲线的渐近线, 如双曲线就有两条渐近线

定义4.5.3 若曲线  $C$  上的动点  $P$  沿曲线无限地远离原点时, 点  $P$  与某一条直线  $L$  的距离趋于零, 则称直线  $L$  为曲线  $C$  的渐近线.

渐近线有三种：竖直渐近线、水平渐近线和斜渐近线

# 1. 竖直渐近线

若  $\lim_{x\to x_0^+}f(x) = \infty$  (或  $\lim_{x\to x_0^-}f(x) = \infty$ ), 则当  $x\to x_0^+$  (或  $x\to x_0^-$ ) 时, 曲线上的点  $P(x,f(x))$  无限远离原点, 且与直线  $x = x_0$  的距离趋于零. 因此, 直线  $x = x_0$  是曲线  $y = f(x)$  的一条渐近线. 这样的渐近线称为  $y = f(x)$  的竖直渐近线.

例如，对于函数  $y = \frac{1}{x - 1}$ ，有  $\lim_{x \to 1} \frac{1}{x - 1} = \infty$ ，因此，直线  $x = 1$  是曲线  $y = \frac{1}{x - 1}$  的一条竖直渐近线。

# 2. 水平渐近线

若  $\lim_{x\to +\infty}f(x) = b$  (或  $\lim_{x\to -\infty}f(x) = b$ ), 则当  $x\to +\infty$  (或  $x\to -\infty$ ) 时, 曲线上的点  $P(x,f(x))$  无限远离原点, 且与直线  $y = b$  的距离趋于零. 因此, 直线  $y = b$  是曲线  $y = f(x)$  的一条渐近线. 这样的渐近线称为  $y = f(x)$  的水平渐近线.

例如, 对于函数  $y = \arctan x$ , 有

$$
\lim  _ {x \rightarrow + \infty} \arctan x = \frac {\pi}{2}, \quad \lim  _ {x \rightarrow - \infty} \arctan x = - \frac {\pi}{2},
$$

因此, 直线  $y = \frac{\pi}{2}$  和  $y = -\frac{\pi}{2}$  是曲线  $y = \arctan x$  的两条水平渐近线.

# 3. 斜渐近线

若曲线  $y = f(x)$  当  $x \to +\infty$  时有斜渐近线  $y = ax + b (a \neq 0)$ ，则曲线上点  $P(x, f(x))$  到直线  $y = ax + b$  的距离为

$$
\frac {\left| f (x) - a x - b \right|}{\sqrt {1 + a ^ {2}}}. \tag {4.5.1}
$$

按定义, 有

$$
\lim  _ {x \rightarrow + \infty} \frac {\left| f (x) - a x - b \right|}{\sqrt {1 + a ^ {2}}} = 0, \tag {4.5.2}
$$

或

$$
\lim  _ {x \rightarrow + \infty} [ f (x) - a x ] = b. \tag {4.5.3}
$$

又因为  $\lim_{x\to +\infty}\left[\frac{f(x)}{x} -a\right] = \lim_{x\to +\infty}\frac{1}{x} [f(x) - ax] = 0\cdot b = 0,$  得

$$
\lim  _ {x \rightarrow + \infty} \frac {f (x)}{x} = a. \tag {4.5.4}
$$

于是, 斜渐近线  $y = ax + b$  的系数  $a$  和  $b$  可由 (4.5.4)、(4.5.3) 式相继确定.

反之, 若由 (4.5.4)、(4.5.3) 两式求得  $a$  和  $b$ , 则显然 (4.5.2) 式成立. 因此曲线  $y = f(x)$  当  $x \to +\infty$  时有渐近线  $y = ax + b$ .

曲线当  $x \to -\infty$  时的斜渐近线也有类似的结果

例4.5.5 求曲线  $y = x + \arctan x$  的渐近线

解 因为  $\lim_{x\to \infty}\frac{f(x)}{x} = \lim_{x\to \infty}\left(1 + \frac{1}{x}\arctan x\right) = 1 + 0 = 1,$  而

$$
f (x) - a x = x + \arctan x - x = \arctan x, \quad \lim  _ {x \rightarrow + \infty} \arctan x = \frac {\pi}{2},
$$

得

$$
b _ {1} = \frac {\pi}{2}.
$$

由  $\lim_{x\to -\infty}\arctan x = -\frac{\pi}{2}$  得

$$
b _ {2} = - \frac {\pi}{2}.
$$

因此, 曲线  $y = x + \arctan x$  有两条斜渐近线, 它们分别是:

当  $x \to +\infty$  时的斜渐近线为  $y = x + \frac{\pi}{2}$

当  $x \to -\infty$  时的斜渐近线为  $y = x - \frac{\pi}{2}$ .

注 函数曲线的水平渐近线与斜渐近线之和最多为两条, 而竖直渐近线则可以有多条.

# 4.5.3 函数图形的描绘

利用函数的一阶导数, 可以确定函数图形的单调区间. 利用函数的二阶导数, 可以确定函数图形的上、下凸区间和拐点. 利用渐近线, 可使我们对函数图形无限远部分的趋势有所了解, 这样就可较准确地描绘出函数的图形. 描绘函数图形的步骤如下:

(1) 确定函数的定义域；

(2) 考察函数的奇偶性、周期性；

(3) 求出函数的一阶导数及导数为零和不存在的点, 求出函数的二阶导数及二阶导数为零和不存在的点, 求出函数的不连续点;

(4) 用第三步得到的点, 按照从小到大的次序, 将定义域分成若干个小区间, 列表讨论在每个小区间上的一阶和二阶导数的符号, 以确定函数在各个小区间上的单调性、凸性及极值点、拐点;

(5) 求出曲线的渐近线;

(6) 求出曲线某些特殊点的坐标, 如与两坐标轴的交点、不连续点、不可导点等, 如果需要, 还可以再加入几个点;

(7) 根据以上结果描绘出函数的图形.

例4.5.6 作函数  $f(x) = \frac{x}{1 + x^2}$  的图形

解 (1) 函数的定义域为  $(- \infty, + \infty)$ ;

(2) 该函数为奇函数, 因此只需讨论它在  $[0, +\infty)$  上的图形;

(3)  $f^{\prime}(x) = \frac{1 - x^{2}}{(1 + x^{2})^{2}}, f^{\prime \prime}(x) = 2x(x^{2} - 3)(1 + x^{2})^{-3};$

(4) 根据 (3), 如表 4.5 所示;


表4.5


<table><tr><td>x</td><td>0</td><td>(0,1)</td><td>1</td><td>(1,√3)</td><td>√3</td><td>(√3,+∞)</td></tr><tr><td>f&#x27;(x)</td><td>+</td><td>+</td><td>0</td><td>-</td><td>-</td><td>-</td></tr><tr><td>f&#x27;&#x27;(x)</td><td>0</td><td>-</td><td>-</td><td>-</td><td>0</td><td>+</td></tr><tr><td>f(x)</td><td>0</td><td>增</td><td>1/2</td><td>减</td><td>√3/4</td><td>减</td></tr><tr><td>y=f(x)</td><td>拐点</td><td>上凸</td><td>极大值</td><td>上凸</td><td>拐点</td><td></td></tr><tr><td>的图形</td><td>(0,0)</td><td></td><td>1/2</td><td></td><td>(√3,√3/4)</td><td>下凸</td></tr></table>

(5) 由  $\lim_{x \to \infty} f(x) = 0$  知曲线有水平渐近线  $y = 0$ .

根据上面的讨论, 描出函数在  $[0, +\infty)$  上的图形; 再由曲线关于原点的对称性, 得到函数在  $(-\infty, 0)$  上的图形 (图4.12).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/a2636699d5e39e41140789d49c0b35ead01b1898db7624dffd880300d2107c1c.jpg)



图4.12


例4.5.7 作函数  $f(x) = \frac{x^2}{1 + x}$  的图形.

解 (1) 函数的定义域为  $(- \infty, -1) \cup (-1, +\infty)$ .

(2) 该函数无对称性和周期性.

(3)  $f^{\prime}(x) = \frac{x^{2} + 2x}{(1 + x)^{2}}, f^{\prime \prime}(x) = \frac{2}{(1 + x)^{3}}.$

(4) 根据 (3), 如表 4.6 所示


表4.6


<table><tr><td>x</td><td>(-∞,2)</td><td>-2</td><td>(-2,-1)</td><td>-1</td><td>(-1,0)</td><td>0</td><td>(0,+∞)</td></tr><tr><td>f&#x27;(x)</td><td>+</td><td>0</td><td>-</td><td></td><td>-</td><td>0</td><td>+</td></tr><tr><td>f&#x27;&#x27;(x)</td><td>-</td><td>-</td><td>-</td><td></td><td>+</td><td>0</td><td>+</td></tr><tr><td>f(x)</td><td>增</td><td>-4</td><td>减</td><td></td><td>减</td><td>+</td><td>增</td></tr><tr><td>y=f(x)</td><td>上凸</td><td>极大值</td><td>上凸</td><td>间断</td><td>下凸</td><td>极小值</td><td>下凸</td></tr><tr><td>的图形</td><td></td><td>-4</td><td></td><td></td><td></td><td>0</td><td></td></tr></table>

(5) 因为  $\lim_{x \to -1} f(x) = \infty$ , 所以  $x = -1$  为竖直渐近线; 而

$$
\lim  _ {x \rightarrow \infty} \frac {f (x)}{x} = \lim  _ {x \rightarrow \infty} \frac {x}{x + 1} = 1, \quad \lim  _ {x \rightarrow \infty} \left(\frac {x ^ {2}}{x + 1} - x\right) = \lim  _ {x \rightarrow \infty} \frac {- x}{x + 1} = - 1,
$$

因此  $y = x - 1$  为斜渐近线

(6) 另找几个点  $A\left(-\frac{1}{2}, \frac{1}{2}\right)$ ,  $B\left(2, \frac{4}{3}\right)$ ,  $C\left(-\frac{3}{2}, -\frac{9}{2}\right)$ ,  $D\left(-3, -\frac{9}{2}\right)$ .

(7)描绘出函数图形(图4.13).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/33267fbf75944a7099303becd01680cf924b761ed3181c9e41e9f43866f8fdca.jpg)



图4.13


# 习题 4.5

1. 求下列曲线的上、下凸区间和拐点：

(1)  $y = 2x^{3} - 3x^{2} - 36x + 25$ ;

(2)  $y = \ln (1 + x^2)$

(3)  $y = \mathrm{e}^{2\arctan x}$

(4)  $y = x\mathrm{e}^{x}$

(5)  $y = a - \sqrt[3]{x - b}$

(6)  $y = x^4 (12\ln x - 7)$

2. 利用函数图形的凸性, 证明下列不等式:

(1)  $\frac{1}{2} (x^n + y^n) > \left(\frac{x + y}{2}\right)^n$  ( $x > 0, y > 0, x \neq y; n > 1, n \in \mathbb{N}^+$ );

(2)  $x\ln x + y\ln y > (x + y)\ln \left(\frac{x + y}{2}\right)$ .

3. 证明在  $(0, +\infty)$  内  $\ln x$  严格上凸，由此推出几何平均与算术平均的不等式：

(1)  $\sqrt{xy} < \frac{x + y}{2} (x > 0, y > 0, x \neq y)$ ;

(2)  $\sqrt[n]{x_1 x_2 \cdots x_n} < \frac{1}{n} (x_1 + x_2 + \cdots + x_n)$  （任意  $n$  个正数  $x_1, x_2, \cdots, x_n$ ).

4. 求曲线  $y = \frac{x - 1}{x^2 + 1}$  的拐点的个数

5. 设  $y = f(x)$  在  $x = x_0$  的某个邻域内具有三阶连续导数,  $f'(x_0) = f''(x_0) = 0$ ,  $f'''(x_0) \neq 0$ , 问  $y = f(x)$  在  $x = x_0$  处是否为极值点, 是否为拐点.

6. 设函数  $f$  的定义域为 (1,5), 图 4.14 为该函数的二阶导数  $f''$  的图像, 请指出导函数  $f'$  的极大值 (极小值) 及拐点的个数.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/cd39a959d29cc3b993b3c53151b43fdab6435adab7c2128bc7a3d0014dc0e2b6.jpg)



图4.14


7. 求下列曲线的渐近线：

(1)  $y = -5 + \frac{5}{(x - 2)^2}$ ;

(2)  $y = \frac{x^3}{2(x + 1)}$ ;

(3)  $y = x\ln \left(\mathrm{e} + \frac{1}{x}\right)$

(4)  $y = x\mathrm{e}^{\frac{1}{x^2}}$

8. 通过讨论函数的性态, 给出下列函数的图形:

(1)  $y = x^{3} - x^{2} - x + 1$ ;

(2)  $y = x^{2} + \frac{1}{x}$ ;

(3)  $y = \frac{4(x + 1)}{x^2} - 2$ ;

(4)  $y = \frac{(x - 1)^3}{(x + 1)^2}$ ;

(5)  $y = \mathrm{e}^{-(x - 1)^2}$ ;

(6)  $y = \frac{1}{\sqrt{2\pi}}\mathrm{e}^{-\frac{x^2}{2}}.$

# 4.6 曲率

一般来说, 一条曲线在不同部分有不同的弯曲程度. 直观看来, 抛物线  $y = x^{2}$  在其顶点附近弯曲得比远离顶点的部分要大些.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/bb4e4b2edc41d27ab6c668c325d6559ca8525a1049b9ed4dfb433b858e2fef32.jpg)



图4.15


如图4.15,设  $M_1M_2$  为曲线上的弧段，其长度为  $|\Delta s|$  ，点  $M_{1},M_{2}$  处切线的倾角分别为  $\alpha ,\alpha +\Delta \alpha$  ，那么当动点从  $M_{1}$  移动到 $M_2$  时切线转过的角度为  $|\Delta \alpha |$  ，比值  $\frac{|\Delta\alpha|}{|\Delta s|}$  叫弧段  $M_1M_2$  的平均曲率

类似于从平均速度引进瞬时速度的方法, 当  $\Delta s \to 0$  时 (即  $M_2 \to M_1$  时), 上述平均曲率的极限如果存在, 则称此极限为曲线  $C$  在点  $M_1$  处的曲率, 记作  $K$ , 即

$$
K = \lim  _ {\Delta s \rightarrow 0} \frac {| \Delta \alpha |}{| \Delta s |}.
$$

对于直线来说，切线与直线本身重合，当点沿直线移动时，切线倾角  $\alpha$  不变， $\Delta \alpha \equiv 0$ 。故  $K = \lim_{\Delta s \to 0} \frac{|\Delta \alpha|}{|\Delta s|} = 0$ 。这就是说直线上任意点处的曲率都为零。

对于圆来说, 如果它的半径为  $R$ , 则有  $\Delta s = R \Delta \alpha$ . 故

$$
K = \lim  _ {\Delta s \rightarrow 0} \frac {| \Delta \alpha |}{| \Delta s |} = \lim  _ {\Delta s \rightarrow 0} \frac {| \Delta \alpha |}{| R \Delta \alpha |} = \frac {1}{R}.
$$

这就是说圆上任意点处的曲率都是半径的倒数, 因此将曲率的倒数称为曲率半径.

在一般情况下, 设曲线  $y = f(x)$ , 且  $f(x)$  具有二阶导数, 曲线上  $M_{1}$  与  $M_{2}$  对应于  $x$  轴上的坐标分别为  $x$  与  $x + \Delta x$ , 则

$$
\begin{array}{l} \left(\frac {\Delta s}{\Delta x}\right) ^ {2} = \left(\widehat {\frac {M _ {1} M _ {2}}{\Delta x}}\right) ^ {2} = \left(\widehat {\frac {M _ {1} M _ {2}}{| M _ {1} M _ {2} |}}\right) ^ {2} \frac {| M _ {1} M _ {2} | ^ {2}}{(\Delta x) ^ {2}} \\ = \left(\frac {\widehat {M _ {1} M _ {2}}}{\left| M _ {1} M _ {2} \right|}\right) ^ {2} \frac {(\Delta x) ^ {2} + (\Delta y) ^ {2}}{(\Delta x) ^ {2}} \\ = \left(\widehat {\frac {M _ {1} M _ {2}}{| M _ {1} M _ {2} |}}\right) ^ {2} \left(1 + \frac {(\Delta y) ^ {2}}{(\Delta x) ^ {2}}\right). \\ \end{array}
$$

故  $\left|\frac{\Delta s}{\Delta x}\right| = \sqrt{\left(\frac{M_1M_2}{|M_1M_2|}\right)^2\left(1 + \frac{(\Delta y)^2}{(\Delta x)^2}\right)}.$

由于  $\Delta x\to 0$  时，  $M_2\rightarrow M_1$  ，这时弧长与弦长之比的极限为1,即

$$
\operatorname * {l i m} _ {M _ {2} \to M _ {1}} \left| \widehat {\frac {M _ {1} M _ {2}}{M _ {1} M _ {2}}} \right| = 1,
$$

从而

$$
\lim  _ {\Delta x \rightarrow 0} \left| \frac {\Delta s}{\Delta x} \right| = \lim  _ {\Delta x \rightarrow 0} \sqrt {\left(\frac {\widehat {M _ {1} M _ {2}}}{\left| M _ {1} M _ {2} \right|}\right) ^ {2} \left(1 + \frac {(\Delta y) ^ {2}}{(\Delta x) ^ {2}}\right)} = \sqrt {1 + (y ^ {\prime}) ^ {2}}. \tag {4.6.1}
$$

将曲线上的  $(x, f(x))$  点处的切线的倾角  $\alpha$  看成  $x$  的函数  $\alpha(x)$ , 则有  $y' = \tan \alpha$ ,  $y'' = \sec^2 \alpha \frac{\mathrm{d}\alpha}{\mathrm{d}x} = (1 + \tan^2 \alpha) \frac{\mathrm{d}\alpha}{\mathrm{d}x} = (1 + (y')^2) \frac{\mathrm{d}\alpha}{\mathrm{d}x}$ . 于是

$$
\frac {\mathrm {d} \alpha}{\mathrm {d} x} = \frac {y ^ {\prime \prime}}{1 + \left(y ^ {\prime}\right) ^ {2}}. \tag {4.6.2}
$$

因为  $\Delta s\to 0$  时  $\Delta x\rightarrow 0,$  结合(4.6.1)、(4.6.2)，可得在点  $M_{1}(x,f(x))$  处的曲率为

$$
K = \lim  _ {\Delta s \rightarrow 0} \frac {| \Delta \alpha |}{| \Delta s |} = \lim  _ {\Delta x \rightarrow 0} \frac {| \Delta \alpha |}{| \Delta x |} \left| \frac {1}{\underline {{\Delta s}}} \right| = \frac {| y ^ {\prime \prime} |}{(1 + (y ^ {\prime}) ^ {2}) ^ {\frac {3}{2}}}. \tag {4.6.3}
$$

(4.6.3)式就是计算曲率的公式

例4.6.1 抛物线  $y = ax^{2} + bx + c$  上哪一点处曲率最大？

解 由  $y = ax^{2} + bx + c$  可得  $y' = 2ax + b, y'' = 2a$ ，因此

$$
K = \frac {| 2 a |}{[ 1 + (2 a x + b) ^ {2} ] ^ {\frac {3}{2}}}.
$$

显然, 当  $2ax + b = 0$ , 即  $x = -\frac{b}{2a}$  时,  $K$  最大. 而  $x = -\frac{b}{2a}$  处所对应的点为抛物线的顶点. 因此, 抛物线在顶点处的曲率最大.

例4.6.2 求曲线  $y = \ln x$  上曲率最大的点

解 因为  $y' = \frac{1}{x}, y'' = -\frac{1}{x^2}$ , 曲率

$$
K = \frac {\left| y ^ {\prime \prime} \right|}{\left(1 + \left(y ^ {\prime}\right) ^ {2}\right) ^ {\frac {3}{2}}} = \frac {\frac {1}{x ^ {2}}}{\left(1 + \left(\frac {1}{x}\right) ^ {2}\right) ^ {\frac {3}{2}}} = \frac {x}{\left(1 + x ^ {2}\right) ^ {\frac {3}{2}}}, \quad x \in (0, + \infty).
$$

要求曲率最大, 先求曲率函数  $K$  的驻点, 即

$$
K ^ {\prime} = \frac {(1 + x ^ {2}) ^ {\frac {3}{2}} - \frac {6}{2} x ^ {2} (1 + x ^ {2}) ^ {\frac {1}{2}}}{(1 + x ^ {2}) ^ {3}} = \frac {1 - 2 x ^ {2}}{(1 + x ^ {2}) ^ {\frac {5}{2}}}.
$$

令  $K^{\prime} = 0$  ，得  $x_{1} = \frac{\sqrt{2}}{2},x_{2} = -\frac{\sqrt{2}}{2}$  （舍去）

当  $0 < x < \frac{\sqrt{2}}{2}$  时,  $K' > 0$ ; 当  $x > \frac{\sqrt{2}}{2}$  时,  $K' < 0$ , 所以曲线  $y = \ln x$  在点  $(\sqrt{2}/2, -\ln 2/2)$  处的曲率最大.

对于由参数方程给出的函数

$$
\left\{ \begin{array}{l} x = \varphi (t), \\ y = \psi (t), \end{array} \right.
$$

则可利用由参数方程所确定的函数的求导法, 求出  $y_{x}^{\prime}$  及  $y_{x}^{\prime \prime}$ , 代入 (4.6.3) 式便得

$$
K = \frac {\left| \varphi^ {\prime} (t) \psi^ {\prime \prime} (t) - \varphi^ {\prime \prime} (t) \psi^ {\prime} (t) \right|}{\left[ \varphi^ {\prime 2} (t) + \psi^ {\prime 2} (t) \right] ^ {\frac {3}{2}}}. \tag {4.6.4}
$$

(4.6.4)式是计算由参数方程给出的函数的曲率的公式

例4.6.3 求曲线  $\left\{ \begin{array}{ll}x = a(t - \sin t),\\ y = a(1 - \cos t) \end{array} \right.$  （  $a > 0$  )在  $t = \pi$  处的曲率

解 计算时不必硬套公式 (4.6.4), 可以先求出导数, 即

$$
\frac {\mathrm {d} y}{\mathrm {d} x} = \cot \frac {t}{2}, \quad \frac {\mathrm {d} ^ {2} y}{\mathrm {d} x ^ {2}} = - \frac {1}{4 a} \cdot \frac {1}{\left(\sin \frac {t}{2}\right) ^ {4}}.
$$

利用公式 (4.6.3) 得任意点处的曲率  $K = \frac{1}{4a} \cdot \frac{1}{\sin \frac{t}{2}}$ ，再以  $t = \pi$  代入得

$$
K | _ {t = \pi} = \frac {1}{4 a}.
$$

因曲率的倒数为曲率半径, 因此曲率半径的计算公式为

$$
R = \frac {1}{K} = \frac {\left(1 + (y ^ {\prime}) ^ {2}\right) ^ {\frac {3}{2}}}{| y ^ {\prime \prime} |}.
$$

由此可见, 若曲线上某点处曲率半径较大, 则曲线在该点处的曲率较小, 因而曲线在该点的弯曲程度就较小.

在曲线  $L$  上的点  $M$  处沿曲线凹向一侧的法线上截取线段  $MN = R$ , 点  $N$  称为该曲线上点  $M$  处的曲率中心. 以  $N$  为圆心, 曲率半径  $R$  为半径的圆, 叫该曲线在该点  $M$  处的曲率圆. 由曲率圆的定义可知, 在点  $M$  处曲线  $L$  和曲率圆有相同的曲率  $K$ , 即这二者的弯曲程度相同. 因此, 在研究曲线上某点附近的弧段时, 可以用该点处曲率圆上相应的圆弧近似地代替, 从而以圆的知识来分析曲线上这一弧段的情况.

例4.6.4 设工件表面的截线为抛物线  $y = 0.4x^{2}$  (图4.16). 现在要用砂轮磨削其表面, 试问用多大直径的砂轮比较合适?

解为了使工件与砂轮接触处附近的部分不被砂轮磨削太多，显然砂轮的半径应小于或等于该抛物线上各点曲率半径的最小值，由例4.6.1知道，抛物线在其顶点处的曲率最大，从而曲率半

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/95039ffc7b080c72c3c47fabbf9458954c9a8124914c14a56eaf0bddffbe0a47.jpg)



图4.16


径最小, 所以应先求出  $y = 0.4x^{2}$  在顶点 (0,0) 处的曲率半径. 由  $y' = 0.8x, y'' = 0.8$ , 得  $y'|_{x=0} = 0, y''|_{x=0} = 0.8$ . 因此  $K = \frac{0.8}{(1 - 0^2)^{\frac{3}{2}}} = 0.8$ , 从而求得该点的曲率半径  $R = \frac{1}{K} = 1.25$ .

可见, 选用砂轮的半径不得超过1.25单位长, 即其直径不得超过2.50单位长

# 习题 4.6

1. 求  $y = \frac{1}{x}$  在点 (1,1) 处的曲率

2.抛物线  $y = ax^{2} + bx + c$  上哪一点处的曲率最大？最大值是多少？

3. 求曲线  $y = \ln (\sec x)$  在点  $(x, y)$  处的曲率及曲率半径

4. 求曲线  $y = a \cosh \frac{x}{a}$  在点  $(x, y)$  处的曲率及曲率半径

# 第4章总练习题

1. 设  $f(x), g(x), h(x)$  在  $[a, b]$  上连续, 在  $(a, b)$  内可导. 证明: 存在  $\xi \in (a, b)$ , 使得

$$
\left| \begin{array}{c c c} f (a) & g (a) & h (a) \\ f (b) & g (b) & h (b) \\ f ^ {\prime} (\xi) & g ^ {\prime} (\xi) & h ^ {\prime} (\xi) \end{array} \right| = 0,
$$

并由此导出拉格朗日中值定理和柯西中值定理

2. 设  $f(x)$  在  $[a, +\infty)$  上连续，在  $(a, +\infty)$  上可导，且  $\lim_{x \to +\infty} f(x) = f(a)$ . 证明：存在  $\xi \in (a, +\infty)$ ，使得  $f'(\xi) = 0$

3. 设  $f(x)$  在  $[0,1]$  上连续，在  $(0,1)$  内可导，且  $f(a) = 0$ . 证明：如果  $f(x)$  在  $(0,1)$  上不恒为零，则必存在  $\xi \in (0,1)$ ，使得  $f(\xi)f'(\xi) > 0$ .

4. 设  $f(x)$  在  $[a, b]$  上连续，在  $(a, b)$  内可导，且  $f(a) = f(b) = 0$ 。试证： $F(x) = f(x) + f'(x)$  在  $(a, b)$  内至少有一零点。

5. 设函数  $f(x), g(x)$  在  $[a, +\infty)$  有  $n$  阶导数, 且  $f^{(k)}(a) = g^{(k)}(a)$  ( $k = 0,1,2,\dots,n-1$ ), 当  $x > a$  时,  $f^{(n)}(x) > g^{(n)}(x)$ . 证明: 当  $x > a$  时, 恒有  $f(x) > g(x)$ .

6. 已知  $\mathrm{e}^x - \frac{1 + ax}{1 + bx}$  关于  $x$  是 3 阶无穷小, 求  $a, b$  之值.

7. 对于中值定理  $f(a + h) = f(a) + hf'(a + \theta h), 0 < \theta < 1$ . 若  $f''(x)$  在  $a$  连续, 且  $f''(a) \neq 0$ , 试证:  $\lim_{h \to 0} \theta = \frac{1}{2}$ .

8. 设  $f(x), g(x)$  都是可导函数, 且  $|f'(x)| < g'(x)$ . 证明: 当  $x > a$  时,  $|f(r) - f(a)| < g(x) - g(a)$ .

9. 设  $f(x)$  在  $[a, b]$  上可导  $(b > a > 0)$ , 证明: 至少存在一点  $\xi \in (a, b)$ , 使得

$$
\frac {a f (b) - b f (a)}{a - b} = f (\xi) - \xi f ^ {\prime} (\xi).
$$

10. 求下列极限：

(1)  $\lim_{x\to 0}\frac{\mathrm{e}^x - \sin x - 1}{1 - \sqrt{1 - x^2}};$

(2)  $\lim_{x\to \infty}\left(\sin {\frac{2}{x}} + \cos {\frac{1}{x}}\right)^x;$

(3)  $\lim_{x\to 0}\frac{3\sin x + x^2\cos\frac{1}{x}}{(1 + \cos x)\ln(1 + x)};$

(4)  $\lim_{x\to 0^{+}}(\cos \sqrt{x})^{\frac{\pi}{x}};$

(5)  $\lim_{x\to 0^{+}}\frac{1 - \sqrt{\cos x}}{x(1 - \cos\sqrt{x})};$

(6)  $\lim_{x\to 0^{+}}\frac{\sqrt{1 + \tan{x}} - \sqrt{1 + \sin{x}}}{x\ln(1 + x) - x^2};$

(7)  $\lim_{x\to \infty}x\left(\sin \ln \left(1 + \frac{3}{x}\right) - \sin \ln \left(1 + \frac{1}{x}\right)\right).$

11. 设函数  $f(x)$  在  $[0, 1]$  上二次可导，且  $f(0) = 0, f''(x) > 0, f''(0) > 0$ . 试证： $\frac{f(x)}{x}$  在  $(0, 1)$  上单调增.

12. 设  $f(x) = \left\{ \begin{array}{ll} x^{2x}, & x > 0, \\ x + 2, & x \leqslant 0, \end{array} \right.$  求  $f(x)$  的极值

13. 求函数  $y = |x^2 - 5x + 4| + x$  在  $[-5,6]$  上的最值

14. 设  $f(x), g(x)$  在  $(- \infty, + \infty)$  内有定义， $f', f''$  存在且满足  $f''(x) + f'(x)g(x) - f(x) = 0$ . 如果  $f(a) = f(b) = 0 (a < b)$ ，证明： $f(x) = 0 (a \leqslant x \leqslant b)$ .

15. 设函数  $f(x)$  对于  $x \in \mathbb{R}$  满足  $xf''(x) + 3x[f'(x)]^2 = 1 - \mathrm{e}^{-x}$  且  $f''(x)$  在  $x = 0$  连续. 若  $f(x)$  在  $x = 0$  处有极值, 问: 此极值是极大值还是极小值?

16. 利用函数单调性证明不等式：

(1) 设  $x > 0$ , 常数  $a > \mathrm{e}$ , 证明:  $(a + x)^{a} < a^{a + x}$ ;

(2) 当  $x \in (0,1)$  时，有  $(1 + x)\ln^2 (1 + x) < x^2$

(3) 当  $x \in (0,1)$  时,  $\frac{1}{\ln 2} - 1 < \frac{1}{\ln(1 + x)} - \frac{1}{x} < \frac{1}{2}$ .

17. 设  $f(x)$  在  $[0, 1]$  上具有二阶导数，且满足条件  $|f(x)| \leqslant a, |f''(x)| \leqslant b$ ，其中  $a, b$  都是非负常数， $c$  是  $(0, 1)$  内任意一点。证明： $|f'(c)| \leqslant 2a + \frac{b}{2}$ 。

18. 证明：方程  $x + p + q \cos x = 0$  恰好有一实根，其中  $p, q$  为常数，且  $0 < q < 1$ .

19. 过正弦曲线  $y = \sin x$  上的点  $M\left(\frac{\pi}{2}, 1\right)$ , 求作一抛物线  $y = ax^2 + bx + c$ , 使得抛物线与正弦曲线  $y = \sin x$  在  $M$  点相切且具有相同的曲率与凸向.

# 第5章 积分

前面学习了导数和微分，主要讨论函数变量的增量分析和局部线性化问题，本章将学习另一个重要内容——积分。与微分相反，积分是关于变量“积累”问题的研究。积分在自然科学、工程技术中有着广泛的应用。

# 5.1 定积分概念

# 5.1.1 实例

# 1.曲边梯形的面积

大家都会计算各类常见图形的面积, 如多边形、圆等, 这些平面图形的特点是由直线段和圆弧围成. 对于一般曲线围成的平面图形的面积应该如何计算, 是初等数学没有解决的问题. 下面来讨论有一条边是曲线的梯形 (称为曲边梯形) 面积的计算.

设函数  $f(x)$  在闭区间  $[a,b]$  上连续，且  $f(x)\geqslant 0$  ，则由曲线  $y = f(x)$  、直线 $x = a,x = b$  及  $x$  轴所围成的平面图形  $S$  称为在  $[a,b]$  上以曲线  $y = f(x)$  为曲边的曲边梯形(图5.1(a)).

下面就来计算这个曲边梯形的面积  $A$  的值 (图5.1(b)).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/77615b4e0c8f8fc16b946129de6161ada418461030628dd2f93d434ed92e087a.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/3f9191e5454af7ab1f96d29c526bd3d7f6c0b6e90dbfdb1e9f92472679de688a.jpg)



(b)



图5.1


首先, 对闭区间  $[a,b]$  进行分割. 在  $[a,b]$  内任意插入  $n - 1$  个分点:

$$
a = x _ {0} <   x _ {1} <   x _ {2} <   \dots <   x _ {i - 1} <   x _ {i} <   x _ {i + 1} <   \dots <   x _ {n - 1} <   x _ {n} = b,
$$

将区间  $[a,b]$  分割成  $n$  个小区间：

$$
\left[ x _ {0}, x _ {1} \right], \left[ x _ {1}, x _ {2} \right], \dots , \left[ x _ {i - 1}, x _ {i} \right], \dots , \left[ x _ {n - 1}, x _ {n} \right],
$$

每个小区间长度为

$$
\Delta x _ {i} = x _ {i} - x _ {i - 1} \quad (i = 1, 2, \dots , n).
$$

用直线  $x = x_{i}$ $(i = 1,2,\dots ,n - 1)$  将曲边梯形  $S$  分割成  $_n$  个小曲边梯形，即 $s_1,s_2,\dots ,s_i,\dots ,s_n,$  这些小曲边梯形的面积分别记为  $\Delta A_1,\Delta A_2,\dots ,\Delta A_i,\dots ,\Delta A_n,$  则

$$
A = \Delta A _ {1} + \Delta A _ {2} + \dots + \Delta A _ {n}.
$$

第二步, 进行近似. 上述小曲边梯形的面积仍然难以求出, 但曲边已经很短, 可以近似地看成是直边. 在每个小区间  $[x_{i-1}, x_i]$  上任取一点  $\xi_i$  ( $x_{i-1} \leqslant \xi_i \leqslant x_i$ ), 可以用  $f(\xi_i)$  为高, 区间长  $\Delta x_i = x_i - x_{i-1}$  为底的矩形作为  $\Delta A_i$  的近似值, 即  $\Delta A_i \approx f(\xi_i) \Delta x_i (i = 1,2,\dots,n)$ . 将所有小曲边梯形的面积相加, 得到大曲边梯形面积的近似值, 即

$$
\begin{array}{l} A = \Delta A _ {1} + \Delta A _ {2} + \dots + \Delta A _ {n} \\ \approx f \left(\xi_ {1}\right) \Delta x _ {1} + f \left(\xi_ {2}\right) \Delta x _ {2} + \dots + f \left(\xi_ {n}\right) \Delta x _ {n} \\ \approx \sum_ {i = 1} ^ {n} f (\xi_ {i}) \Delta x _ {i}. \\ \end{array}
$$

第三步, 取极限求精确值. 可以想象, 当所有小区间长度中的最大值  $\|\Delta x\| = \max_i \{\Delta x_i\}$  趋于零时 (此时分点数量趋向于  $+\infty$ ), 该近似公式的精确程度就会越来越高, 于是上述和式的极限就是曲边梯形  $S$  的面积, 即

$$
A = \lim  _ {\| \Delta x \| \rightarrow 0} \sum_ {i = 1} ^ {n} f (\xi_ {i}) \Delta x _ {i}.
$$

# 2. 连续变力所做的功

设某质点受力  $F$  的作用由  $a$  沿直线移动到  $b$ , 并设力  $F$  与质点移动的方向一致 (图5.2). 如果力  $F$  是质点位置  $x$  的连续函数  $F(x)$ , 如何计算力  $F$  做的功呢?

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/dbb429940631231e755f2848d2ae518eb878b0a1030a82d000c58763f5bbcc41.jpg)



图5.2


同计算曲边梯形面积类似, 在  $[a,b]$  内任意插入  $n - 1$  个分点:

$$
a = x _ {0} <   x _ {1} <   x _ {2} <   \dots <   x _ {i - 1} <   x _ {i} <   x _ {i + 1} <   \dots <   x _ {n - 1} <   x _ {n} = b,
$$

将区间  $[a, b]$  分成  $n$  个小区间  $[x_{i-1}, x_i] (i = 1, 2, \dots, n)$ . 在每个小区间  $[x_{i-1}, x_i]$  上任取一点  $\xi_i$  ( $x_{i-1} \leqslant \xi_i \leqslant x_i$ ), 当每个小区间  $[x_{i-1}, x_i]$  的长度  $\Delta x_i$  都很小时, 作用在小区间各点上的力  $F$  可近似地看作常量  $F(\xi_i)$ . 于是,  $F(\xi_i) \Delta x_i$  可以作为质点在力  $F(x)$  作用下由点  $x_{i-1}$  移到点  $x_i$  时力  $F$  所做的功  $\Delta w_i$  的近似值, 即

$$
\Delta w _ {i} \approx F (\xi_ {i}) \Delta x _ {i} \quad (i = 1, 2, \dots , n).
$$

从而质点在力  $F(x)$  的作用下从点  $\pmb{a}$  移到点  $\pmb{b}$ , 力  $F$  所做的功为

$$
W = \sum_ {i = 1} ^ {n} \Delta w _ {i} \approx \sum_ {i = 1} ^ {n} F (\xi_ {i}) \Delta x _ {i}.
$$

当所有小区间长度中的最大值  $\| \Delta x\|$  趋于零时，和式  $\sum_{i = 1}^{n}F(\xi_i)\Delta x_i$  的极限就应该是质点在连续变力  $F(x)$  的作用下由点  $a$  移到点  $b$  时所做的功，即

$$
W = \lim  _ {\| \Delta x \| \rightarrow 0} \sum_ {i = 1} ^ {n} F (\xi_ {i}) \Delta x _ {i}.
$$

从上面两个例子可以看出, 问题的背景虽然不同, 但解决问题的方法是相同的, 都归结为求同一类和式的极限. 还有许多实际问题的解决也可归结于这类极限, 当抛开这些问题的实际背景, 抽象出共同性质加以概括研究时, 就引出了定积分的概念.

# 5.1.2 定积分的定义

定义5.1.1 设  $f(x)$  是闭区间  $[a,b]$  上的有界函数, 在  $[a,b]$  内任意插入  $n - 1$  个分点:

$$
a = x _ {0} <   x _ {1} <   x _ {2} <   \dots <   x _ {i - 1} <   x _ {i} <   x _ {i + 1} <   \dots <   x _ {n - 1} <   x _ {n} = b,
$$

将区间  $[a, b]$  分成  $n$  个小区间  $[x_{i-1}, x_i]$ , 其长度为  $\Delta x_i = x_i - x_{i-1} (i = 1, 2, \dots, n)$ . 在每个小区间  $[x_{i-1}, x_i]$  上任取一点  $\xi_i (x_{i-1} \leqslant \xi_i \leqslant x_i)$ , 求和 (通常称为积分和), 即

$$
S = \sum_ {i = 1} ^ {n} f (\xi_ {i}) \Delta x _ {i}. \tag {5.1.1}
$$

如果不论  $[a, b]$  如何分及  $\xi_{i}$  如何取，只要当所有小区间长度中的最大值  $\|\Delta x\| = \max_i \{\Delta x_i\}$  趋于零时，和式  $S = \sum_{i=1}^{n} f(\xi_i) \Delta x_i$  总有确定的极限值  $I$ ，则称  $f(x)$  在  $[a, b]$  上可积，称  $I$  为函数  $f(x)$  在区间  $[a, b]$  上（或从  $a$  到  $b$ ）的定积分，记作

$$
\int_ {a} ^ {b} f (x) \mathrm {d} x = I,
$$

即

$$
\int_ {a} ^ {b} f (x) \mathrm {d} x = \lim  _ {\| \Delta x \| \rightarrow 0} \sum_ {i = 1} ^ {n} f (\xi_ {i}) \Delta x _ {i}. \tag {5.1.2}
$$

函数  $f(x)$  称为被积函数,  $f(x) \mathrm{d}x$  称为被积表达式, 变量  $x$  称为积分变量,  $a$  与  $b$  分别称为定积分的积分下限与上限, 区间  $[a, b]$  称为积分区间.

那么, 对于给定的函数  $f(x)$  在怎样的条件下和式 (5.1.1) 的极限必定存在呢? 下面定理给出了可积的充分条件.

定理5.1.1 若函数  $f(x)$  在闭区间  $[a,b]$  上连续, 或分段连续或单调有界, 则  $f(x)$  在  $[a,b]$  上的定积分存在.

定理的证明从略

为了读者更好地了解定积分的概念，下面给出一些注解

注1积分极限是一种非常特殊的极限，请注意它有两个任意，即“不论  $[a,b]$  如何分”及“不论  $\xi_{i}$  如何取”，只要  $\| \Delta x\| = \max_i\{\Delta x_i\} \to 0$  ，极限

$$
\lim  _ {\| \Delta x \| \rightarrow 0} \sum_ {i = 1} ^ {n} f (\xi_ {i}) \Delta x _ {i}
$$

存在且都等于  $I$  ，这是定积分的关键

注2 为了以后讨论方便, 规定对任何可积函数  $f(x)$ , 恒有

$$
\int_ {a} ^ {a} f (x) \mathrm {d} x = 0,
$$

它的几何意义是线段的面积为零

此外还规定

$$
\int_ {b} ^ {a} f (x) \mathrm {d} x = - \int_ {a} ^ {b} f (x) \mathrm {d} x.
$$

这表明定积分具有“方向”意义：同一函数  $f(x)$  从  $a$  积到  $b$  和从  $b$  积到  $a$ ，其积分值相差一个符号。这一等式可以这样解释：在下限小于上限时，所有的  $\Delta x_{i} > 0$ 。而下限大于上限时，一切  $\Delta x_{i} = x_{i} - x_{i-1}$  都是负的，从而这两种情况下的积分和的极限恰好只相差一个符号。

注3 定积分的几何意义：当  $f(x) \geqslant 0$  时，则  $\int_{a}^{b} f(x) \mathrm{d}x$  就是曲线  $y = f(x)$  在区间  $[a, b]$  上曲边梯形的面积；当  $f(x) \leqslant 0$  时，则  $\int_{a}^{b} f(x) \mathrm{d}x = -\int_{a}^{b} [-f(x)] \mathrm{d}x$  就是曲线  $y = f(x)$  在区间  $[a, b]$  上位于  $x$  轴下方的曲边梯形面积的相反数（负面积）。对于一般非定号的函数  $f(x), \int_{a}^{b} f(x) \mathrm{d}x$  是曲线  $y = f(x)$  在  $x$  轴上方部分所有曲边梯形的正面积与下方部分所有曲边梯形的负面积的代数和（图5.3）。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/dc31a469faf3e40b748bc53360bee811eb712861b199a990ea040996d4292b9f.jpg)



图5.3


注4 定积分的值只与被积函数有关，与积分变量无关，即

$$
\int_ {a} ^ {b} f (x) \mathrm {d} x = \int_ {a} ^ {b} f (t) \mathrm {d} t.
$$

用积分的定义可以很容易地证明这个性质

注5 根据定积分的定义，无界函数是不可积的

回到前面的两个实例, 曲边梯形  $S$  的面积  $A$  是曲边对应的函数  $y = f(x)$  在底边对应区间  $[a, b]$  上的定积分, 即

$$
A = \int_ {a} ^ {b} f (x) \mathrm {d} x;
$$

变力做功是表示变力的函数  $F(x)$  在质点移动区间  $[a,b]$  上的定积分，即

$$
W = \int_ {a} ^ {b} F (x) \mathrm {d} x.
$$

# 习题 5.1

1. 设质点以速度  $V = V(t)$  作变速直线运动, 试用定积分表示质点从时刻  $a$  到  $b$  所经过的路程.

2. 设某细竿长为  $l$ , 其密度为  $\mu(x)$ ,  $x$  为细竿上任意一点到确定端点的距离, 试用定积分表示细竿的质量.

3. 某放射性元素的衰变速度  $V$  是时间  $t$  的函数, 即  $V = V(t)$ , 试用定积分表示放射性元素从时刻  $t_1$  到  $t_2$  所分解的质量.

# 5.2 定积分的基本性质

有了定积分的定义后原则上就可以进行定积分的计算了, 但是要进行大量的计算, 还需要建立一系列的运算规则和法则.

例5.2.1 根据定积分的定义，计算积分  $\int_0^1 x\mathrm{d}x$  的值

解 被积函数  $y = x$  在  $[0,1]$  上连续，所以是可积的。因此积分与区间  $[0,1]$  的分法及介点  $\xi_{i}$  的取法无关（很重要）。为了计算简单，将  $[0,1]$  作  $n$  等分，分点  $x_{i} = \frac{i}{n}$ ，小区间  $[x_{i-1}, x_{i}]$  的长度  $\Delta x_{i} = \frac{1}{n} (i = 1,2,\dots,n)$ ，取  $\xi_{i} = \frac{i}{n}$ （区间的右端点）。求积分和

$$
\sum_ {i = 1} ^ {n} f (\xi_ {i}) \Delta x _ {i} = \sum_ {i = 1} ^ {n} \frac {i}{n} \cdot \frac {1}{n} = \frac {1}{n ^ {2}} \sum_ {i = 1} ^ {n} i = \frac {n (n + 1)}{2 n ^ {2}},
$$

当  $n\to \infty$  时(此时  $\| \Delta x\| \to 0,$  ，为什么),

$$
\int_ {0} ^ {1} x \mathrm {d} x = \lim  _ {n \rightarrow \infty} \frac {n (n + 1)}{2 n ^ {2}} = \frac {1}{2}.
$$

这个例子说明两点：首先，即便是  $f(x) = x$  这样简单的函数，按照定义中提供的方法来求积分也不容易；其次，积分是以往面积计算的发展。

下面研究定积分的基本性质, 这些性质对于积分的计算、积分值的估计十分有用.

设下面性质中出现的定积分都存在

性质5.2.1  $\int_{a}^{b}(f(x)\pm g(x))\mathrm{d}x = \int_{a}^{b}f(x)\mathrm{d}x\pm \int_{a}^{b}g(x)\mathrm{d}x.$

证 将等式两边的三个积分区间  $[a, b]$  划分成相同的  $n$  个小区间，并在每个小区间内选用同样的  $\xi_i (i = 1, \dots, n)$ ，这时

$$
\sum_ {i = 1} ^ {n} \left[ f \left(\xi_ {i}\right) \pm g \left(\xi_ {i}\right) \right] \Delta x _ {i} = \sum_ {i = 1} ^ {n} f \left(\xi_ {i}\right) \Delta x _ {i} + \sum_ {i = 1} ^ {n} g \left(\xi_ {i}\right) \Delta x _ {i}.
$$

因  $f(x), g(x)$  均在  $[a, b]$  可积，故

$$
\begin{array}{l} \lim  _ {\| \Delta x \| \rightarrow 0} \sum_ {i = 1} ^ {n} [ f (\xi_ {i}) \pm g (\xi_ {i}) ] \Delta x _ {i} = \lim  _ {\| \Delta x \| \rightarrow 0} \left[ \sum_ {i = 1} ^ {n} f (\xi_ {i}) \Delta x _ {i} \pm \sum_ {i = 1} ^ {n} g (\xi_ {i}) \Delta x _ {i} \right] \\ = \lim  _ {\| \Delta x \| \rightarrow 0} \sum_ {i = 1} ^ {n} f (\xi_ {i}) \Delta x _ {i} \pm \lim  _ {\| \Delta x \| \rightarrow 0} \sum_ {i = 1} ^ {n} g (\xi_ {i}) \Delta x _ {i}. \\ \end{array}
$$

因此, 由定积分定义即可得到  $\int_{a}^{b}[f(x)\pm g(x)]\mathrm{d}x = \int_{a}^{b}f(x)\mathrm{d}x\pm \int_{a}^{b}g(x)\mathrm{d}x.$

性质5.2.2  $\int_{a}^{b}kf(x)\mathrm{d}x = k\int_{a}^{b}f(x)\mathrm{d}x,$  其中  $k$  为常数

性质5.2.1和性质5.2.2说明定积分的运算具有线性性质

性质5.2.3 对任何三点  $a_1, a_2, a_3 \in [a, b]$ , 有

$$
\int_ {a _ {1}} ^ {a _ {3}} f (x) \mathrm {d} x = \int_ {a _ {1}} ^ {a _ {2}} f (x) \mathrm {d} x + \int_ {a _ {2}} ^ {a _ {3}} f (x) \mathrm {d} x.
$$

证 若  $a_1 < a_2 < a_3$ , 因  $f(x)$  在  $[a_1, a_3]$  上可积, 所以不论对  $[a_1, a_3]$  怎样分, 积分和的极限总是不变的. 因此在分区间时, 将  $a_2$  永远作为一个分点, 则  $[a_1, a_3]$  上的积分和等于  $[a_1, a_2]$  上的积分和加上  $[a_2, a_3]$  上的积分和, 记为

$$
\sum_ {[ a _ {1}, a _ {3} ]} f (\xi_ {i}) \Delta x _ {i} = \sum_ {[ a _ {1}, a _ {2} ]} f (\xi_ {i}) \Delta x _ {i} + \sum_ {[ a _ {2}, a _ {3} ]} f (\xi_ {i}) \Delta x _ {i}.
$$

令  $\| \Delta x\| \to 0$  ，上式两边同时取极限，即得

$$
\int_ {a _ {1}} ^ {a _ {3}} f (x) \mathrm {d} x = \int_ {a _ {1}} ^ {a _ {2}} f (x) \mathrm {d} x + \int_ {a _ {2}} ^ {a _ {3}} f (x) \mathrm {d} x.
$$

这个性质称为区间可加性, 即一个区间上的积分与拆成两个小区间上的积分的和相等. 这个性质与面积的可加性是一致的.

根据定积分的补充规定 (定积分定义的注2) 可推得, 不论  $a_1, a_2, a_3$  大小顺序如何, 只要上述等式中每个积分式都有意义, 则这个等式总成立.

性质5.2.4 若在  $[a,b]$  上  $f(x)\leqslant g(x)$  ，则

$$
\int_ {a} ^ {b} f (x) \mathrm {d} x \leqslant \int_ {a} ^ {b} g (x) \mathrm {d} x.
$$

特别地, 当  $f(x) \geqslant 0$  时, 有  $\int_{a}^{b} f(x) \mathrm{d}x \geqslant 0$ .

证 因为在区间  $[a, b]$  上, 有  $g(x) - f(x) \geqslant 0$ . 又因为  $\Delta x_{i} \geqslant 0 (i = 1, \dots, n)$ , 故积分和式  $\sum_{i=1}^{n} [g(\xi_{i}) - f(\xi_{i})] \Delta x_{i} \geqslant 0$ . 因此

$$
\lim  _ {\| \Delta x \| \rightarrow 0} \sum_ {i = 1} ^ {n} [ g (\xi_ {i}) - f (\xi_ {i}) ] \Delta x _ {i} \geqslant 0,
$$

即  $\int_{a}^{b}[g(x) - f(x)]\mathrm{d}x\geqslant 0.$  由性质5.2.1和性质5.2.3得  $\int_{a}^{b}g(x)\mathrm{d}x - \int_{a}^{b}f(x)\mathrm{d}x\geqslant 0,$  或

$$
\int_ {a} ^ {b} f (x) \mathrm {d} x \leqslant \int_ {a} ^ {b} g (x) \mathrm {d} x.
$$

性质5.2.5 若  $M$  和  $\tilde{m}$  分别是  $f(x)$  在  $[a,b]$  上的最大值和最小值，则

$$
m (b - a) \leqslant \int_ {a} ^ {b} f (x) \mathrm {d} x \leqslant M (b - a).
$$

由于  $m \leqslant f(x) \leqslant M$ , 再根据性质 5.2.4 和性质 5.2.2  $\left(\int_{a}^{b} m \mathrm{d}x = m \int_{a}^{b} \mathrm{d}x = m(b - a)\right)$ , 上式不难证明.

性质5.2.6  $\left|\int_{a}^{b}f(x)\mathrm{d}x\right|\leqslant \int_{a}^{b}|f(x)|\mathrm{d}x.$

因为  $-|f(x)|\leqslant f(x)\leqslant |f(x)|$  ，由性质5.2.5即得

性质5.2.7 若  $f(x)$  在闭区间  $[a,b]$  上连续, 则在  $[a,b]$  上至少存在一点  $\xi$ , 使得

$$
\int_ {a} ^ {b} f (x) \mathrm {d} x = f (\xi) (b - a).
$$

证 由性质5.2.5可得  $m \leqslant \frac{1}{b - a} \int_{a}^{b} f(x) \mathrm{d}x \leqslant M$ . 因  $f(x)$  在  $[a, b]$  上连续, 由闭区间上连续函数的介值定理可知, 存在  $\xi \in [a, b]$ , 使得

$$
f (\xi) = \frac {1}{b - a} \int_ {a} ^ {b} f (x) \mathrm {d} x,
$$

即

$$
\int_ {a} ^ {b} f (x) \mathrm {d} x = f (\xi) (b - a).
$$

性质5.2.7称为积分中值定理, 其几何意义如图5.4所示. 在  $[a,b]$  上以曲线  $y = f(x)$  为曲边的曲边梯形面积(正负面积的代数和), 等于同一底边上的高为  $f(\xi)$  ( $a \leqslant \xi \leqslant b$ ) 的矩形面积.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/a10651ae46c8dbb0e6f7ca836e1ceb55f6a3e5181e91e226fac6b40f98665444.jpg)



图5.4


例5.2.2 试比较积分  $\int_0^1\mathrm{e}^x\mathrm{d}x$  与  $\int_0^1 (1 + x)\mathrm{d}x$  的大小

解 首先要确定两个被积函数在区间  $[0,1]$  上的大小. 令  $f(x) = \mathrm{e}^x - (1 + x)$ , 于是  $f'(x) = \mathrm{e}^x - 1 \geqslant 0 (0 \leqslant x \leqslant 1)$ , 即  $f(x)$  在  $[0,1]$  上单调增加. 而  $f(0) = 0$ , 所以  $f(x) \geqslant 0 (0 \leqslant x \leqslant 1)$ , 即  $\mathrm{e}^x \geqslant 1 + x$ . 根据性质5.2.4, 有

$$
\int_ {0} ^ {1} \mathrm {e} ^ {x} \mathrm {d} x \geqslant \int_ {0} ^ {1} (1 + x) \mathrm {d} x.
$$

# 习题5.2

1. 比较下列各对定积分的大小：

(1)  $\int_0^1 x\mathrm{d}x$  与  $\int_0^1 x^2\mathrm{d}x;$

(2)  $\int_{1}^{2} x \mathrm{~d} x$  与  $\int_{1}^{2} x^{2} \mathrm{~d} x$ ;

(3)  $\int_0^{\frac{\pi}{2}}x\mathrm{d}x$  与  $\int_0^{\frac{\pi}{2}}\sin x\mathrm{d}x;$

(4)  $\int_{1}^{2}\ln x\mathrm{d}x$  与  $\int_1^2 (\ln x)^2\mathrm{d}x.$

2. 设  $f(x)$  及  $g(x)$  在  $[a, b]$  上连续， $f(x) \leqslant g(x)$ ，且  $\int_{a}^{b} f(x) \mathrm{d}x = \int_{a}^{b} g(x) \mathrm{d}x$ 。试证在  $[a, b]$  上  $f(x) = g(x)$ 。

3. 试证存在  $\xi \in [0,2]$ , 使得  $\int_0^2 \frac{1}{2} \sin x \mathrm{d}x = \sin \xi$ .

# 5.3 原函数和微积分学基本定理

# 5.3.1 原函数

积分的概念本身是独立于导数的，然而正是通过积分与导数之间的联系，微积分才能成为有机的统一体。为了揭示微分与积分的内在关系，我们引进原函数概念。

定义5.3.1 设函数  $F(x)$  与  $f(x)$  在区间  $I$  上都有定义. 若在  $I$  上有

$$
F ^ {\prime} (x) = f (x) \quad {\text {或}} \quad \mathrm {d} F (x) = f (x) \mathrm {d} x,
$$

则称  $F(x)$  为  $f(x)$  在区间  $I$  上的一个原函数

例如,  $\sin x$  是  $\cos x$  在  $(- \infty, + \infty)$  上的一个原函数, 因为  $(\sin x)' = \cos x$ . 原函数之间有以下关系.

定理5.3.1 设  $F(x)$  是  $f(x)$  在区间  $I$  上的一个原函数, 则

(1)  $F(x) + C$  也是  $f(x)$  在区间  $I$  上的一个原函数, 其中  $C$  为任意常数;

(2)  $f(x)$  的任意两个原函数之间只相差一个常数

证 (1) 对于任意常数  $C$ , 有

$$
[ F (x) + C ] ^ {\prime} = F ^ {\prime} (x) = f (x).
$$

因此, 由原函数的定义知,  $F(x) + C$  也是  $f(x)$  在  $I$  上的一个原函数.

(2) 设  $F(x)$  和  $G(x)$  是  $f(x)$  在区间  $I$  上的任意两个原函数, 则

$$
[ F (x) - G (x) ] ^ {\prime} = F ^ {\prime} (x) - G ^ {\prime} (x) = f (x) - f (x) = 0.
$$

根据拉格朗日中值定理的推论，可得

$$
F (x) - G (x) = C.
$$

# 5.3.2 积分上限的函数及其导数

设  $f(x)$  在区间  $[a,b]$  上连续, 考察  $f(x)$  在部分区间  $[a,x]$  上的定积分

$$
\int_ {a} ^ {x} f (t) \mathrm {d} t, \quad x \in [ a, b ].
$$

当  $x$  在  $[a,b]$  上任意变动时, 对于每一个取定的  $x$  值,  $\int_{a}^{x}f(t)\mathrm{d}t$  都有唯一的确定值与之对应. 因而  $\int_{a}^{x}f(t)\mathrm{d}t$  是积分上限  $x$  的函数, 记作

$$
\Phi (x) = \int_ {a} ^ {x} f (t) \mathrm {d} t, \quad x \in [ a, b ].
$$

有时也称  $\int_{a}^{x}f(t)\mathrm{d}t$  为变动上限积分.类似地，可以定义积分下限的函数

关于函数  $\Phi (x)$  的导数，有下面的定理

定理5.3.2 若函数  $f(x)$  在  $[a,b]$  上连续, 则积分上限  $x$  的函数

$$
\Phi (x) = \int_ {a} ^ {x} f (t) \mathrm {d} t, \quad x \in [ a, b ]
$$

在  $[a,b]$  上可导，且它的导数为

$$
\Phi^ {\prime} (x) = \frac {\mathrm {d}}{\mathrm {d} x} \int_ {a} ^ {x} f (t) \mathrm {d} t = f (x), \quad x \in [ a, b ].
$$

证 设  $x$  是  $[a, b]$  上的任一点,  $\Delta x \neq 0$ , 于是

$$
\begin{array}{l} \Phi (x + \Delta x) - \Phi (x) = \int_ {a} ^ {x + \Delta x} f (t) \mathrm {d} t - \int_ {a} ^ {x} f (t) \mathrm {d} t \\ = \int_ {a} ^ {x} f (t) \mathrm {d} t + \int_ {x} ^ {x + \Delta x} f (t) \mathrm {d} t - \int_ {a} ^ {x} f (t) \mathrm {d} t \\ = \int_ {x} ^ {x + \Delta x} f (t) \mathrm {d} t. \\ \end{array}
$$

根据积分中值定理, 在  $x$  与  $x + \Delta x$  之间存在  $\xi$ , 使

$$
\begin{array}{l} \frac {\Phi (x + \Delta x) - \Phi (x)}{\Delta x} = \frac {1}{\Delta x} \int_ {x} ^ {x + \Delta x} f (t) \mathrm {d} t \\ = \frac {1}{\Delta x} f (\xi) [ (x + \Delta x) - x ] \\ = f (\xi). \\ \end{array}
$$

当  $\Delta x\to 0$  时,  $\xi \rightarrow x$  .由  $f(x)$  在点  $\pmb{x}$  处连续，可知  $\lim_{\Delta x\to 0}f(\xi) = f(x),$  于是

$$
\Phi^ {\prime} (x) = \lim  _ {\Delta x \rightarrow 0} \frac {\Phi (x + \Delta x) - \Phi (x)}{\Delta x} = f (x).
$$

如果  $x$  为区间端点, 则上式中的极限应理解为单侧极限.

上述定理的深刻之处在于告诉我们连续函数是有原函数的, 而且该连续函数的变动上限积分就是它的一个原函数. 另外, 变动上限 (变动下限) 积分是定义函数的一种新的方法, 在一些应用学科, 如物理、化学中经常见到, 以后还会经常用到这种形式.

例5.3.1 求下列积分上限和积分下限函数的导数：

(1)  $\int_{x}^{b}t^{2}\ln t\mathrm{d}t;$

(2)  $\int_{a}^{x^2 +\mathrm{e}^x}f(t)\mathrm{d}t.$

解 (1) 因为  $\int_{x}^{b} t^{2} \ln t \mathrm{d}t = -\int_{b}^{x} t^{2} \ln t \mathrm{d}t,$  所以

$$
\frac {\mathrm {d}}{\mathrm {d} x} \int_ {x} ^ {b} t ^ {2} \ln t \mathrm {d} t = \frac {\mathrm {d}}{\mathrm {d} x} \left(- \int_ {b} ^ {x} t ^ {2} \ln t \mathrm {d} t\right) = - x ^ {2} \ln x;
$$

(2)  $\int_{a}^{x^2 + \mathrm{e}^x} f(t) \, \mathrm{d}t$  由  $y = \int_{a}^{u} f(t) \, \mathrm{d}t$  与  $u = x^2 + \mathrm{e}^x$  复合而成, 所以

$$
\begin{array}{l} \frac {\mathrm {d}}{\mathrm {d} x} \int_ {a} ^ {x ^ {2} + \mathrm {e} ^ {x}} f (t) \mathrm {d} t = \frac {\mathrm {d}}{\mathrm {d} u} \left(\int_ {a} ^ {u} f (t) \mathrm {d} t\right) \cdot \frac {\mathrm {d}}{\mathrm {d} x} \left(x ^ {2} + \mathrm {e} ^ {x}\right) = f (u) \left(2 x + \mathrm {e} ^ {x}\right) \\ = f \left(x ^ {2} + e ^ {x}\right) \left(2 x + e ^ {x}\right). \\ \end{array}
$$

例5.3.2 求极限  $\lim_{x\to 0}\frac{\int_{\sin x}^{0}\ln(1 + t)\mathrm{d}t}{x^2}$

解 这是  $\frac{0}{0}$  型未定式, 利用洛必达法则可得

$$
\begin{array}{l} \lim  _ {x \rightarrow 0} \frac {\int_ {\sin x} ^ {0} \ln (1 + t) \mathrm {d} t}{x ^ {2}} = \lim  _ {x \rightarrow 0} \frac {- \cos x \ln (1 + \sin x)}{2 x} \\ = \lim  _ {x \rightarrow 0} (- \cos x) \lim  _ {x \rightarrow 0} \frac {\sin x}{2 x} = (- 1) \cdot \frac {1}{2} = - \frac {1}{2}. \\ \end{array}
$$

# 5.3.3 牛顿-莱布尼茨公式

定理5.3.2揭示了原函数与定积分的内在联系，由它可以导出微积分学的基本定理，这个定理给出了计算定积分的重要公式。

定理5.3.3(微积分学基本定理) 若函数  $F(x)$  是连续函数  $f(x)$  在区间  $[a,b]$  上的一个原函数, 则

$$
\int_ {a} ^ {b} f (x) \mathrm {d} x = F (b) - F (a). \tag {5.3.1}
$$

证 因为  $F(x)$  是  $f(x)$  的一个原函数, 由定理5.3.2知  $\Phi (x) = \int_{a}^{x}f(t)\mathrm{d}t$  也是 $f(x)$  的一个原函数.因此，根据定理5.3.1有

$$
F (x) = \int_ {a} ^ {x} f (t) \mathrm {d} t + C,
$$

因而

$$
\begin{array}{l} F (b) - F (a) = \left(\int_ {a} ^ {b} f (t) \mathrm {d} t + C\right) - \left(\int_ {a} ^ {a} f (t) \mathrm {d} t + C\right) \\ = \int_ {a} ^ {b} f (t) \mathrm {d} t. \\ \end{array}
$$

公式(5.3.1)称为牛顿-莱布尼茨公式，函数  $F(x)$  在  $[a,b]$  上的增量  $F(b) - F(a)$  通常可记作  $F(x)\big|_a^b$  ，于是(5.3.1)式常常写成

$$
\int_ {a} ^ {b} f (x) \mathrm {d} x = F (x) \mid_ {a} ^ {b}.
$$

注 当  $b < a$  时公式(5.3.1)也是成立的

牛顿-莱布尼茨公式表明, 要求已知函数  $f(x)$  在区间  $[a,b]$  上的定积分, 只要求出  $f(x)$  在区间  $[a,b]$  上的一个原函数  $F(x)$ , 并计算它由端点  $a$  到端点  $b$  的改变量  $F(b) - F(a)$  即可. 这样, 就使定积分的计算简化了, 从而使积分学在各种领域内得到广泛的应用.

定理5.3.3在微积分学中有着极其重要的作用，它把求定积分这样一个非常“另类”的极限问题转化为求被积函数的原函数问题，使求解过程大大简化（下一节给出求原函数的方法)，因此人们又将定理5.3.3称为微积分学基本定理

# 习题 5.3

1. 计算下列极限：

(1)  $\lim_{x\to 0}\frac{\left(\int_0^x\tan^2t\mathrm{d}t\right)}{x^3};$

(2)  $\lim_{x\to 0}\frac{\left(\int_0^x\mathrm{e}^{t^2}\mathrm{d}t\right)}{\int_0^x\mathrm{e}^{2t^2}\mathrm{d}t}.$

2. 计算：

(1)  $\frac{\mathrm{d}}{\mathrm{d}x}\int_{x}^{0}\mathrm{e}^{t^2}\mathrm{d}t;$

(2)  $\frac{\mathrm{d}}{\mathrm{d}x}\int_{x^2}^{x^3}\frac{\mathrm{d}t}{\sqrt{1 + t^4}}.$

3. 计算由参数表示式  $x = \int_{0}^{t}\sin u\mathrm{d}u,y = \int_{0}^{t}\cos u\mathrm{d}u$  所给定的函数  $y$  对  $x$  的导数

4. 求由  $\int_0^y\mathrm{e}^{t^2}\mathrm{d}t + \int_0^x\cos t^2\mathrm{d}t = 0$  所决定的隐函数  $y(x)$  的导数  $\frac{\mathrm{dy}}{\mathrm{dx}}$

5. 当  $x$  为何值时,  $I(x) = \int_{0}^{x} t \mathrm{e}^{-t^2} \mathrm{d}t$  有极值?

6. 设  $f(x)$  具有连续的导函数, 试计算  $\frac{\mathrm{d}}{\mathrm{d}x}\int_{a}^{x}(x - t)f'(t)\mathrm{d}t$ .

7. 设函数  $g(x) = \int_{0}^{x} f(t) \, \mathrm{d}t$ ，这里函数  $f$  定义在  $[-3, 3]$  上，其图像由 4 个半圆形构成（图 5.5），求  $g(x)$  的非负区间。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/5e24886b1dd3353113e6f85ad70dc617a553bde7a73d9438679e5408a45855db.jpg)



图5.5


8. 设  $f(x)$  在  $[a, b]$  上连续，在  $(a, b)$  内可导，且  $f'(x) \leqslant 0$ ，

$$
F (x) = \frac {1}{x - a} \int_ {a} ^ {x} f (t) \mathrm {d} t.
$$

证明：在  $(a,b)$  内有  $F^{\prime}(x)\leqslant 0$

9. 设  $f(x)$  在  $[a, b]$  上连续且  $f(x) > 0$ ,  $F(x) = \int_{a}^{x} f(t) \mathrm{d}t + \int_{b}^{x} \frac{\mathrm{d}t}{f(t)}$ . 证明:  $(1) F'(x) \geqslant 2$ ; (2) 方程  $F(x) = 0$  在  $(a, b)$  内有且仅有一根.

# 5.4 不定积分

# 5.4.1 不定积分概念

根据5.3节的讨论知道, 求已知函数  $f(x)$  在区间  $[a,b]$  上的定积分, 只需求出  $f(x)$  在区间  $[a,b]$  上的一个原函数  $F(x)$ , 然后计算原函数  $F(x)$  在  $[a,b]$  上的增量  $F(b) - F(a)$  即可.

因此, 求原函数成为求定积分的关键, 下面来研究原函数的求法.

定理5.1.1揭示了全体原函数的结构：若  $F(x)$  是  $f(x)$  的一个原函数，则  $f(x)$  的全体原函数就是  $F(x) + C$  ，其中  $C$  为任意常数

根据原函数的这种性质，引入下面的定义

定义5.4.1  $f(x)$  在区间  $I$  上的全体原函数称为  $f(x)$  在  $I$  上的不定积分，记作

$$
\int f (x) \mathrm {d} x,
$$

其中  $\int$  称为积分号,  $f(x)$  称为被积函数,  $f(x)\mathrm{d}x$  称为被积表达式,  $x$  称为积分变量.

不定积分与定积分在概念上并没有直接的联系，由微积分学基本定理，则将原函数族称为了不定积分.

若  $F(x)$  是  $f(x)$  在区间  $I$  上的一个原函数, 则  $f(x)$  在  $I$  上的不定积分就是  $\int f(x) \mathrm{d}x = F(x) + C$  ( $C$  为任意常数).

例如, 因为  $(\sin x)' = \cos x$ , 所以  $\sin x$  是  $\cos x$  的一个原函数, 故

$$
\int \cos x \mathrm {d} x = \sin x + C.
$$

根据原函数与不定积分的概念，可以直接得到：

(1)  $\left[\int f(x)\mathrm{d}x\right]' = f(x)$  或  $\mathrm{d}\left[\int f(x)\mathrm{d}x\right] = f(x)\mathrm{d}x;$

(2)  $\int f'(x)\mathrm{d}x = f(x) + C$  或  $\int \mathrm{d}f(x) = f(x) + C.$

这两个关系表明求不定积分和求导数互为逆运算 (这是明显的事实, 因为不定积分是原函数的全体, 求原函数与求导函数互为逆运算).

# 5.4.2 直接积分法

直接或者对被积函数进行简单恒等变换后，利用不定积分的公式和性质求得结果，这样的方法叫做直接积分法。

根据基本初等函数的导数公式和不定积分的定义，得出下列基本积分公式：

(1)  $\int 0\mathrm{d}x = C;$

(2)  $\int 1\mathrm{d}x = x + C;$

(3)  $\int x^{a}\mathrm{d}x = \frac{1}{a + 1} x^{a + 1} + C\quad (a\neq -1,x > 0);$

(4)  $\int \frac{1}{x}\mathrm{d}x = \ln |x| + C\quad (x\neq 0);$

(5)  $\int \mathrm{e}^x\mathrm{d}x = \mathrm{e}^x +C;$

(6)  $\int a^x\mathrm{d}x = \frac{a^x}{\ln a} +C\quad (a > 0,a\neq 1);$

(7)  $\int \cos x\mathrm{d}x = \sin x + C;$

(8)  $\int \sin x\mathrm{d}x = -\cos x + C;$

(9)  $\int \sec^2 x\mathrm{d}x = \tan x + C;$

(10)  $\int \csc^2 x\mathrm{d}x = -\cot x + C;$

(11)  $\int \sec x\tan x\mathrm{d}x = \sec x + C;$

(12)  $\int \csc x\cot x\mathrm{d}x = -\csc x + C;$

(13)  $\int \frac{1}{\sqrt{1 - x^2}}\mathrm{d}x = \arcsin x + C = -\arccos x + C'$ ;

(14)  $\int \frac{1}{1 + x^2} \mathrm{d}x = \arctan x + C = -\operatorname{arc cot} x + C'$ .

同样地, 相应于导数的线性运算性质, 可得不定积分的线性运算性质.

性质5.4.1 若函数  $f(x)$  和  $g(x)$  在区间  $I$  上存在原函数, 则  $f(x) \pm g(x)$  在区间  $I$  上也存在原函数, 且

$$
\int [ f (x) \pm g (x) ] \mathrm {d} x = \int f (x) \mathrm {d} x \pm \int g (x) \mathrm {d} x.
$$

证 将等式右端求导得

$$
\begin{array}{l} \left[ \int f (x) \mathrm {d} x \pm \int g (x) \mathrm {d} x \right] ^ {\prime} = \left[ \int f (x) \mathrm {d} x \right] ^ {\prime} \pm \left[ \int g (x) \mathrm {d} x \right] ^ {\prime} \\ = f (x) \pm g (x). \\ \end{array}
$$

这表示等式右端是  $f(x) \pm g(x)$  的原函数. 又等式右端有两个不定积分, 因此等式右端隐含着一个任意常数, 所以等式右端是  $f(x) \pm g(x)$  的不定积分.

类似地, 可以证明性质 5.4.2.

性质5.4.2 若函数  $f(x)$  在区间  $I$  上存在原函数,  $K$  为非零常数, 则函数  $Kf(x)$  在区间  $I$  上也存在原函数, 且

$$
\int K f (x) \mathrm {d} x = K \int f (x) \mathrm {d} x.
$$

例5.4.1 计算  $\int \sqrt{x} (x^2 - 5)\mathrm{d}x.$

解  $\int \sqrt{x} (x^{2} - 5)\mathrm{d}x = \int \left(x^{\frac{5}{2}} - 5x^{\frac{1}{2}}\right)\mathrm{d}x = \int x^{\frac{5}{2}}\mathrm{d}x - 5\int x^{\frac{1}{2}}\mathrm{d}x$

$$
= \frac {2}{7} x ^ {\frac {7}{2}} - \frac {1 0}{3} x ^ {\frac {3}{2}} + C.
$$

例5.4.2 计算  $\int \frac{x^4}{1 + x^2}\mathrm{d}x$

解  $\int \frac{x^4}{1 + x^2}\mathrm{d}x = \int \left(x^2 -1 + \frac{1}{1 + x^2}\right)\mathrm{d}x = \int x^2\mathrm{d}x - \int \mathrm{d}x + \int \frac{\mathrm{d}x}{1 + x^2}$

$$
= \frac {1}{3} x ^ {3} - x + \arctan x + C.
$$

例5.4.3 计算  $\int \tan^2 x\mathrm{d}x$

解  $\int \tan^2 x\mathrm{d}x = \int (\sec^2 x - 1)\mathrm{d}x = \int \sec^2 x\mathrm{d}x - \int \mathrm{d}x = \tan x - x + C.$

例5.4.4 计算  $\int \sin^2{\frac{x}{2}}\mathrm{d}x.$

解  $\int \sin^2{\frac{x}{2}}\mathrm{d}x = \int {\frac{1 - \cos x}{2}}\mathrm{d}x = \frac{1}{2}\left(\int \mathrm{d}x - \int \cos x\mathrm{d}x\right)$

$$
= \frac {1}{2} (x - \sin x) + C.
$$

以上例题中的被积函数都不是基本积分公式中的函数, 但通过一些初等的代数变换后就可以利用基本积分公式了.

# 5.4.3 不定积分的第一类换元积分法

换元积分法的实质就是把复合函数的求导法则反过来用于求不定积分.

设  $y = F(u),u = g(x)$  ，根据复合函数的求导法则，有

$$
\frac {\mathrm {d}}{\mathrm {d} x} F [ g (x) ] = F ^ {\prime} (u) g ^ {\prime} (x).
$$

若已知  $F^{\prime}(u) = f(u)$  ，则  $\int f(u)\mathrm{d}u = F(u) + C$  ，即

$$
\int f (g (x)) g ^ {\prime} (x) \mathrm {d} x = F (g (x)) + C.
$$

在求不定积分  $\int \varphi (x)\mathrm{d}x$  时，可将其中的被积函数设想为

$$
\varphi (x) = f (g (x)) g ^ {\prime} (x),
$$

然后可得

$$
\begin{array}{l} \int \varphi (x) \mathrm {d} x = \int f (g (x)) g ^ {\prime} (x) \mathrm {d} x = \int f (u) \mathrm {d} u \\ = F (u) + C = F (g (x)) + C. \\ \end{array}
$$

此方法称为第一类换元积分法, 或称“凑微分法”, 就是在被积函数中凑出一个微分  $g'(x) \mathrm{d}x = \mathrm{d}g(x)$ , 使得  $\varphi(x) \mathrm{d}x = f(g(x)) g'(x) \mathrm{d}x = f(u) \mathrm{d}u$ , 而  $f(u)$  有原函数  $F(u)$ , 于是就可得到  $\varphi(x)$  的原函数  $F(g(x)) + C$ . 请看下面的例题, 仔细体会“凑微分”法.

例5.4.5 计算  $\int \frac{1}{3 + 2x}\mathrm{d}x.$

解 令  $u = 3 + 2x$  ，则  $\mathrm{d}u = 2\mathrm{d}x$  ，于是

$$
\begin{array}{l} \int \frac {1}{3 + 2 x} d x = \frac {1}{2} \int \frac {1}{3 + 2 x} (3 + 2 x) ^ {\prime} d x = \frac {1}{2} \int \frac {1}{u} d u = \frac {1}{2} \ln | u | + C \\ = \frac {1}{2} \ln | 3 + 2 x | + C. \\ \end{array}
$$

例5.4.6 计算  $\int 2x\mathrm{e}^{x^2 +1}\mathrm{d}x.$

解 观察被积函数, 发现  $2x = (x^{2} + 1)^{\prime}$ . 故令  $u = x^{2} + 1$ , 则  $\mathrm{d}u = 2x\mathrm{d}x$ . 于是

$$
\begin{array}{l} \int 2 x \mathrm {e} ^ {x ^ {2} + 1} \mathrm {d} x = \int \mathrm {e} ^ {x ^ {2} + 1} (x ^ {2} + 1) ^ {\prime} \mathrm {d} x = \int \mathrm {e} ^ {x ^ {2} + 1} \mathrm {d} (x ^ {2} + 1) \\ = \int \mathrm {e} ^ {u} \mathrm {d} u = \mathrm {e} ^ {u} + C = \mathrm {e} ^ {x ^ {2} + 1} + C. \\ \end{array}
$$

在运用第一类换元法比较熟练后，中间变量  $u$  可以不写出来而直接进行计算

例5.4.7 计算  $\int \frac{1}{x}\ln x\mathrm{d}x$

解  $\int \frac{1}{x}\ln x\mathrm{d}x = \int \ln x\mathrm{d}\ln x = \frac{1}{2} (\ln x)^2 +C.$

例5.4.8 计算  $\int \frac{1}{x^2}\sin \left(\frac{1}{x} + 1\right)\mathrm{d}x.$

解  $\int \frac{1}{x^2}\sin \left(\frac{1}{x} + 1\right)\mathrm{d}x = -\int \sin \left(\frac{1}{x} + 1\right)\mathrm{d}\left(\frac{1}{x} + 1\right)$

$$
= \cos \left(\frac {1}{x} + 1\right) + C.
$$

例5.4.9 计算  $\int \tan x\mathrm{d}x$

解  $\int \tan x\mathrm{d}x = \int \frac{\sin x}{\cos x}\mathrm{d}x = -\int \frac{\mathrm{d}\cos x}{\cos x} = -\ln |\cos x| + C.$

例5.4.10 计算  $\int \frac{\mathrm{d}x}{a^2 + x^2}$

解  $\int \frac{\mathrm{d}x}{a^2 + x^2} = \int \frac{ad\left(\frac{x}{a}\right)}{a^2\left(1 + \left(\frac{x}{a}\right)^2\right)} = \frac{1}{a}\int \frac{\mathrm{d}\left(\frac{x}{a}\right)}{1 + \left(\frac{x}{a}\right)^2} = \frac{1}{a}\arctan \frac{x}{a} +C.$

例5.4.11 计算  $\int \frac{\mathrm{d}x}{\sqrt{a^2 - x^2}} (a > 0)$

解  $\int \frac{\mathrm{d}x}{\sqrt{a^2 - x^2}} = \int \frac{\mathrm{d}\left(\frac{x}{a}\right)}{\sqrt{1 - \left(\frac{x}{a}\right)^2}} = \arcsin \frac{x}{a} + C.$

例5.4.12 计算  $\int \frac{\mathrm{d}x}{a^2 - x^2} (a > 0)$

解  $\int \frac{\mathrm{d}x}{a^2 - x^2} = \frac{1}{2a}\int \left(\frac{1}{a + x} +\frac{1}{a - x}\right)\mathrm{d}x$

$$
= \frac {1}{2 a} \left[ \int \frac {1}{a + x} d (a + x) - \int \frac {1}{a - x} d (a - x) \right]
$$

$$
\begin{array}{l} = \frac {1}{2 a} [ \ln | a + x | - \ln | a - x | ] + C \\ = \frac {1}{2 a} \ln \left| \frac {a + x}{a - x} \right| + C. \\ \end{array}
$$

例5.4.13 计算  $\int \sec x\mathrm{d}x$

解  $\int \sec x\mathrm{d}x = \int \frac{\cos x}{\cos^2x}\mathrm{d}x = \int \frac{\mathrm{d}(\sin x)}{1 - \sin^2x}$  ，再根据例5.4.12得

$$
\int \sec x \mathrm {d} x = \frac {1}{2} \ln \left| \frac {1 + \sin x}{1 - \sin x} \right| + C.
$$

本题另一解法：

$$
\begin{array}{l} \int \sec x \mathrm {d} x = \int \frac {\sec x (\sec x + \tan x)}{\sec x + \tan x} \mathrm {d} x \\ = \int \frac {\sec^ {2} x + \sec x \tan x}{\sec x + \tan x} d x = \int \frac {d (\sec x + \tan x)}{\sec x + \tan x} \\ = \ln | \sec x + \tan x | + C. \\ \end{array}
$$

上述两种结果只是形式上的不同，不定积分表达式的多样性是一个值得注意的现象. 类似地可得

$$
\int \csc x \mathrm {d} x = \ln {\left| \csc x - \cot x \right|} + C.
$$

例  $5.4.9 \sim$  例5.4.13应作为不定积分的基本公式, 请将它们记住

例5.4.14 计算  $\int \cos^2 x\mathrm{d}x$

解  $\int \cos^2 x\mathrm{d}x = \frac{1}{2}\int (1 + \cos 2x)\mathrm{d}x = \frac{1}{2}\left[\int \mathrm{d}x + \frac{1}{2}\int \cos 2x\mathrm{d}(2x)\right]$

$$
= \frac {1}{2} \left(x + \frac {1}{2} \sin 2 x\right) + C.
$$

例5.4.15 计算  $\int \cos 3x\cos 2xdx$

解  $\int \cos 3x\cos 2x\mathrm{d}x = \int \frac{1}{2} (\cos x + \cos 5x)\mathrm{d}x$

$$
\begin{array}{l} = \frac {1}{2} \left(\int \cos x d x + \int \cos 5 x d x\right) \\ = \frac {1}{2} \sin x + \frac {1}{1 0} \sin 5 x + C. \\ \end{array}
$$

例5.4.16 计算下列不定积分：

(1)  $\int \frac{3}{x^2 - 4x + 5} \mathrm{d}x$ ;

(2)  $\int \frac{x - 2}{x^2 - 4x + 5} \, \mathrm{d}x$ ;

(3)  $\int \frac{6x + 1}{x^2 - 4x + 5} \, \mathrm{d}x$ .

解 (1)  $\int \frac{3}{x^2 - 4x + 5} \, \mathrm{d}x = \int \frac{3\mathrm{d}(x - 2)}{(x - 2)^2 + 1} = 3\arctan (x - 2) + C;$

(2)  $\int \frac{x - 2}{x^2 - 4x + 5} \, \mathrm{d}x = \int \frac{\frac{1}{2}(2x - 4)}{x^2 - 4x + 5} \, \mathrm{d}x = \frac{1}{2} \int \frac{\mathrm{d}(x^2 - 4x + 5)}{x^2 - 4x + 5}$

$$
= \frac {1}{2} \ln | x ^ {2} - 4 x + 5 | + C;
$$

(3)  $\int \frac{6x + 1}{x^2 - 4x + 5}\mathrm{d}x = \int \frac{3(2x - 4) + 13}{x^2 - 4x + 5}\mathrm{d}x$

$$
\begin{array}{l} = \int \frac {3 (2 x - 4)}{x ^ {2} - 4 x + 5} \mathrm {d} x + \int \frac {1 3}{x ^ {2} - 4 x + 5} \mathrm {d} x \\ = 3 \ln | x ^ {2} - 4 x + 5 | + 1 3 \arctan (x - 2) + C. \\ \end{array}
$$

第一换元法有如下几种常见的凑微分形式：

(1)  $\int f(ax + b)\mathrm{d}x = \frac{1}{a}\int f(ax + b)\mathrm{d}(ax + b);$

(2)  $\int f(ax^n + b)x^{n-1} \, \mathrm{d}x = \frac{1}{na} \int f(ax^n + b) \, \mathrm{d}(ax^n + b)$ ;

(3)  $\int f(\mathrm{e}^x)\mathrm{e}^x\mathrm{d}x = \int f(\mathrm{e}^x)\mathrm{d}(\mathrm{e}^x);$

(4)  $\int f\left(\frac{1}{x}\right)\frac{1}{x^2}\mathrm{d}x = -\int f\left(\frac{1}{x}\right)\mathrm{d}\left(\frac{1}{x}\right);$

(5)  $\int f(\ln x)\frac{\mathrm{d}x}{x} = \int f(\ln x)\mathrm{d}(\ln x);$

(6)  $\int f(\sqrt{x})\frac{\mathrm{d}x}{\sqrt{x}} = 2\int f(\sqrt{x})\mathrm{d}(\sqrt{x});$

(7)  $\int f(\sin x)\cos x\mathrm{d}x = \int f(\sin x)\mathrm{d}(\sin x);$

(8)  $\int f(\cos x)\sin x\mathrm{d}x = -\int f(\cos x)\mathrm{d}(\cos x);$

(9)  $\int f(\tan x)\sec^2 x\mathrm{d}x = \int f(\tan x)\mathrm{d}(\tan x);$

(10)  $\int f(\cot x)\csc^2 x\mathrm{d}x = -\int f(\cot x)\mathrm{d}(\cot x);$

(11)  $\int \frac{f(\arcsin x)}{\sqrt{1 - x^2}}\mathrm{d}x = \int f(\arcsin x)\mathrm{d}(\arcsin x);$

(12)  $\int \frac{f(\arctan x)}{1 + x^2} \mathrm{d}x = \int f(\arctan x) \mathrm{d}(\arctan x)$ .

除简单的问题用观察法直接凑微分外，一般情况下要进行处理，如四则运算、代数恒等变形、三角恒等变形或微分运算等.请看下例.

例5.4.17 计算下列不定积分：

(1)  $\int \frac{\mathrm{d}x}{\sqrt{x(1 - x)}};$

(2)  $\int \mathrm{e}^{\mathrm{e}^{x} + x}\mathrm{d}x;$

(3)  $\int \frac{\sqrt{1 + 4\arctan x}}{1 + x^2}\mathrm{d}x;$

(4)  $\int \frac{\cos 2x}{1 + \sin x\cos x}\mathrm{d}x.$

解 (1)  $\int \frac{\mathrm{d}x}{\sqrt{x(1 - x)}} = \int \frac{2\mathrm{d}\sqrt{x}}{\sqrt{1 - (\sqrt{x})^2}} = 2\arcsin \sqrt{x} + C;$

(2)  $\int \mathrm{e}^{\mathrm{e}^x + x} \, \mathrm{d}x = \int \mathrm{e}^{\mathrm{e}^x} \cdot \mathrm{e}^x \, \mathrm{d}x = \int \mathrm{e}^{\mathrm{e}^x} \, \mathrm{d}\mathrm{e}^x = \mathrm{e}^{\mathrm{e}^x} + C;$

(3)  $\int \frac{\sqrt{1 + 4\arctan x}}{1 + x^2}\mathrm{d}x = \int \sqrt{1 + 4\arctan x}\mathrm{d}\arctan x$

$$
= \frac {1}{4} \int \sqrt {1 + 4 \arctan x} d (1 + 4 \arctan x) = \frac {1}{6} (1 + \arctan x) ^ {\frac {3}{2}} + C;
$$

(4)  $\int \frac{\cos 2x}{1 + \sin x\cos x}\mathrm{d}x = \int \frac{\mathrm{d}(1 + \sin x\cos x)}{1 + \sin x\cos x} = \ln (1 + \sin x\cos x) + C.$

对于较复杂的积分式, 如果被积函数是两项的乘积  $f(x)\varphi (x)$ , 也可尝试用凑微分的方法, 只是过程比较复杂, 需要有一定的经验和观察力. 请看下面的例子.

例5.4.18 计算下列不定积分：

(1)  $\int (x\ln x)^{\frac{3}{2}}(\ln x + 1)\mathrm{d}x;$

(2)  $\int \frac{\arctan\frac{1}{x}}{1 + x^2}\mathrm{d}x;$

(3)  $\int \left(1 - \frac{1}{x^2}\right)\mathrm{e}^{x + \frac{1}{x}}\mathrm{d}x;$

(4)  $\int \mathrm{e}^{\mathrm{e}^x\cos x}(\cos x - \sin x)\mathrm{e}^x\mathrm{d}x.$

解 (1) 因为  $(x \ln x)' = \ln x + x \cdot \frac{1}{x} = \ln x + 1$ , 所以

$$
\int (x \ln x) ^ {\frac {3}{2}} (\ln x + 1) d x = \int (x \ln x) ^ {\frac {3}{2}} d (x \ln x) = \frac {2}{5} (x \ln x) ^ {\frac {5}{2}} + C;
$$

(2) 因为  $\left(\arctan \frac{1}{x}\right)' = \frac{1}{1 + \left(\frac{1}{x}\right)^2} \left(-\frac{1}{x^2}\right) = -\frac{1}{1 + x^2}$ , 所以

$$
\int \frac {\arctan \frac {1}{x}}{1 + x ^ {2}} \mathrm {d} x = - \int \arctan \frac {1}{x} \mathrm {d} \left(\arctan \frac {1}{x}\right) = - \frac {1}{2} \arctan^ {2} \frac {1}{x} + C;
$$

(3) 由于  $\left(x + \frac{1}{x}\right)' = 1 - \frac{1}{x^2}$ , 故

$$
\int \left(1 - \frac {1}{x ^ {2}}\right) \mathrm {e} ^ {x + \frac {1}{x}} \mathrm {d} x = \int \mathrm {e} ^ {x + \frac {1}{x}} \mathrm {d} \left(x + \frac {1}{x}\right) = \mathrm {e} ^ {x + \frac {1}{x}} + C;
$$

(4) 由于  $(\mathrm{e}^x\cos x)' = \mathrm{e}^x (\cos x - \sin x)$ , 故

$$
\int \mathrm {e} ^ {\mathrm {e} ^ {x} \cos x} (\cos x - \sin x) \mathrm {e} ^ {x} \mathrm {d} x = \int \mathrm {e} ^ {\mathrm {e} ^ {x} \cos x} \mathrm {d} (\mathrm {e} ^ {\mathrm {e} ^ {x} \cos x}) = \mathrm {e} ^ {\mathrm {e} ^ {x} \cos x} + C.
$$

注 由于积分不像求导那样总有规律可循, 情况也复杂得多, 希望大家通过多做练习来积累求积分的经验.

通过拆项凑微分也是常见的积分方法, 请看下例

例5.4.19 计算下列积分：

(1)  $\int x^3\sqrt{4 - x^2}\mathrm{d}x$

(2)  $\int \frac{\mathrm{e}^{2x}}{1 + \mathrm{e}^x}\mathrm{d}x.$

解 (1)  $\int x^3\sqrt{4 - x^2}\mathrm{d}x = \frac{1}{2}\int x^2\sqrt{4 - x^2}\mathrm{d}x^2$

$$
\begin{array}{l} = \frac {1}{2} \int (4 - x ^ {2} - 4) \sqrt {4 - x ^ {2}} d (4 - x ^ {2}) \\ = \frac {1}{2} \int (4 - x ^ {2}) ^ {\frac {3}{2}} \mathrm {d} (4 - x ^ {2}) - 2 \int (4 - x ^ {2}) ^ {\frac {1}{2}} \mathrm {d} (4 - x ^ {2}) \\ = \frac {1}{5} (4 - x ^ {2}) ^ {\frac {5}{2}} - \frac {4}{3} (4 - x ^ {2}) ^ {\frac {3}{2}} + C; \\ \end{array}
$$

(2)  $\int \frac{\mathrm{e}^{2x}}{1 + \mathrm{e}^x}\mathrm{d}x = \int \frac{\mathrm{e}^x\mathrm{e}^x}{1 + \mathrm{e}^x}\mathrm{d}x = \int \frac{\mathrm{e}^x + 1 - 1}{1 + \mathrm{e}^x}\mathrm{d}\mathrm{e}^x$

$$
= \int \left(1 - \frac {1}{1 + e ^ {x}}\right) d e ^ {x} = e ^ {x} - \ln (1 + e ^ {x}) + C.
$$

# 5.4.4 不定积分的第二类换元积分法

对于不定积分  $\int f(x)\mathrm{d}x$  适当选择变量代换  $x = \varphi (t)$  ，相应地  $\mathrm{dx} = \varphi '(t)\mathrm{dt}$  若变换  $x = \varphi (t)$  的逆变换  $t = \varphi^{-1}(x)$  存在，且较易求得  $f[\varphi (t)]\varphi '(t)$  的原函数  $\Phi (t)$  则可得

$$
\int f (x) \mathrm {d} x = \int f [ \varphi (t) ] \varphi^ {\prime} (t) \mathrm {d} t = \Phi (t) + C = \Phi [ \varphi^ {- 1} (x) ] + C.
$$

这个方法称为第二类换元积分法

例5.4.20 计算  $\int \frac{x\mathrm{d}x}{\sqrt{x - 3}}.$

解 令  $t = \sqrt{x - 3}$ , 得  $x = t^2 + 3 (t > 0)$ , 于是

$$
\begin{array}{l} \int \frac {x \mathrm {d} x}{\sqrt {x - 3}} = \int \frac {t ^ {2} + 3}{t} 2 t \mathrm {d} t = 2 \int (t ^ {2} + 3) \mathrm {d} t \\ = 2 \left(\frac {t ^ {3}}{3} + 3 t\right) + C. \\ \end{array}
$$

再将  $t = \sqrt{x - 3}$  代回, 整理得

$$
\int {\frac {x \mathrm {d} x}{\sqrt {x - 3}}} = \frac {2}{3} (x + 6) (x - 3) ^ {\frac {1}{2}} + C.
$$

注 在使用换元积分法后, 请一定记得将原变量代回

例5.4.21 计算  $\int \frac{\mathrm{d}x}{\sqrt{x} + \sqrt[3]{x}}$

解 希望去掉根号, 故令  $x = t^6$ , 于是

$$
\begin{array}{l} \int \frac {\mathrm {d} x}{\sqrt {x} + \sqrt [ 3 ]{x}} = \int \frac {6 t ^ {5}}{t ^ {3} + t ^ {2}} \mathrm {d} t = 6 \int \frac {t ^ {3}}{t + 1} \mathrm {d} t \\ = 6 \int \left(t ^ {2} - t + 1 - \frac {1}{t + 1}\right) d t \\ = 6 \left(\frac {t ^ {3}}{3} - \frac {t ^ {2}}{2} + t - \ln | t + 1 |\right) + C \\ = 2 \sqrt {x} - 3 \sqrt [ 3 ]{x} + 6 \sqrt [ 6 ]{x} - 6 \ln (\sqrt [ 6 ]{x} + 1) + C. \\ \end{array}
$$

例5.4.22 计算  $\int \sqrt{a^2 - x^2}\mathrm{d}x(a > 0)$

解 要去根号, 故令  $x = a \sin t$ ,  $|t| \leqslant \frac{\pi}{2}$ . 则  $\sqrt{a^2 - x^2} = a |\cos t| = a \cos t$ ,  $\mathrm{d}x = a \cos t \mathrm{~d}t$ . 于是

$$
\int \sqrt {a ^ {2} - x ^ {2}} d x = \int a \cos t a \cos t d t = a ^ {2} \int \cos^ {2} t d t.
$$

利用例5.4.14的结果, 得到

$$
\begin{array}{l} \int \sqrt {a ^ {2} - x ^ {2}} d x = a ^ {2} \left(\frac {1}{2} t + \frac {1}{4} \sin 2 t\right) + C \\ = \frac {a ^ {2}}{2} (t + \sin t \cos t) + C. \\ \end{array}
$$

由于  $x = a\sin t$  ，因此当  $|t|\leqslant \frac{\pi}{2}$  时有  $t = \arcsin \frac{x}{a}$  ，且

$$
\sin t = \frac {x}{a}, \quad \cos t = \frac {\sqrt {a ^ {2} - x ^ {2}}}{a}.
$$

故所求不定积分为

$$
\int \sqrt {a ^ {2} - x ^ {2}} d x = \frac {a ^ {2}}{2} \arcsin \frac {x}{a} + \frac {1}{2} x \sqrt {a ^ {2} - x ^ {2}} + C.
$$

也可根据  $\sin t = \frac{x}{a}$  作辅助直角三角形，从辅助三角形可得  $\cos t = \frac{\sqrt{a^2 - x^2}}{a}$  (图5.6).

例5.4.23 计算  $\int \frac{\mathrm{d}x}{\sqrt{a^2 + x^2}} (a > 0)$

解 令  $x = a \tan t, |t| < \frac{\pi}{2}$ , 则

$$
\sqrt {a ^ {2} + x ^ {2}} = a | \sec t | = a \sec t, \quad \mathrm {d} x = a \sec^ {2} t \mathrm {d} t,
$$

于是

$$
\begin{array}{l} \int \frac {\mathrm {d} x}{\sqrt {a ^ {2} + x ^ {2}}} = \int \frac {a \sec^ {2} t}{a \sec t} \mathrm {d} t = \int \sec t \mathrm {d} t \\ = \ln | \sec t + \tan t | + C. \\ \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/077fd00fb5e62996c16b6edd84398e584ae3258754410d9a3b4f51954fb1be5f.jpg)



图5.6


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/67ac11057eb02b32ec07dc37b9251e7e3a1a1737fd23b682347ac726e5f34561.jpg)



图5.7


借助图5.7中的辅助直角三角形知，若  $\tan t = \frac{x}{a}$  则 $\sec t = \frac{\sqrt{a^2 + x^2}}{a}.$  代入上式，并注意到  $x + \sqrt{a^2 + x^2} >0,$  即得

$$
\begin{array}{l} \int \frac {\mathrm {d} x}{\sqrt {a ^ {2} + x ^ {2}}} = \ln \left| \frac {\sqrt {a ^ {2} + x ^ {2}}}{a} + \frac {x}{a} \right| + C ^ {\prime} \\ = \ln \left(x + \sqrt {a ^ {2} + x ^ {2}}\right) + C, \\ \end{array}
$$

其中  $C = C' - \ln a$ .

例5.4.24 计算  $\int \frac{\mathrm{d}x}{\sqrt{x^2 - a^2}} (a > 0)$

解 被积函数的定义域为  $|x| > a$  ，对  $x > a$  和  $x < -a$  两个区间分别进行讨论

当  $x > a$  时，令  $x = a\sec t,0 <   t <   \frac{\pi}{2}$  ，则

$$
\sqrt {x ^ {2} - a ^ {2}} = a \tan t, \qquad \text {且} \mathrm {d} x = a \sec t \tan t \mathrm {d} t.
$$

于是

$$
\begin{array}{l} \int \frac {\mathrm {d} x}{\sqrt {x ^ {2} - a ^ {2}}} = \int \frac {a \sec t \tan t}{a \tan t} \mathrm {d} t = \int \sec t \mathrm {d} t \\ = \ln | \sec t + \tan t | + C. \\ \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/d57e4a810b5521c21c4362136df30b2d474d5fc4c07e1af71a0204106f7c529b.jpg)



图5.8


借助图5.8中的直角三角形可知，若  $\sec t = \frac{x}{a}$ ，则  $\tan t = \frac{\sqrt{x^2 - a^2}}{a}$ 。代入上式，即得

$$
\begin{array}{l} \int {\frac {\mathrm {d} x}{\sqrt {x ^ {2} - a ^ {2}}}} = \ln \left| \frac {x}{a} + \frac {\sqrt {x ^ {2} - a ^ {2}}}{a} \right| + C ^ {\prime} \\ = \ln | x + \sqrt {x ^ {2} - a ^ {2}} | + C, \\ \end{array}
$$

其中  $C = C' - \ln a$ .

当  $x < -a$  时, 可令

$$
x = a \sec t, \quad \frac {\pi}{2} <   t <   \pi .
$$

作类似计算, 得到上述相同的结果

例  $5.4.22\sim$  例5.4.24也应作为积分公式将它们记住

关于第二类换元法的积分问题, 变量代换还经常用到倒代换 (即令  $x = \frac{1}{t}$ ), 指数代换 (即令  $a^x = t$ ) 和其他代换.

例5.4.25 计算下列不定积分：

(1)  $\int \frac{\mathrm{d}x}{x^2\sqrt{a^2 + x^2}} (a > 0)$ ;

(2)  $\int \frac{\mathrm{d}x}{x(x^7 + 2)}$ .

解 (1) 令  $x = \frac{1}{t}$ , 则  $\mathrm{d}x = -\frac{1}{t^2} \mathrm{d}t$ , 于是

$$
\int \frac {\mathrm {d} x}{x ^ {2} \sqrt {a ^ {2} + x ^ {2}}} = \int \frac {t ^ {2}}{\sqrt {a ^ {2} + \left(\frac {1}{t}\right) ^ {2}}} \left(- \frac {1}{t ^ {2}}\right) \mathrm {d} t = - \int \frac {| t | \mathrm {d} t}{\sqrt {a ^ {2} t ^ {2} + 1}}.
$$

当  $x > 0$  时,  $t > 0$ , 故

$$
\begin{array}{l} \int \frac {\mathrm {d} x}{x ^ {2} \sqrt {a ^ {2} + x ^ {2}}} = - \frac {1}{2 a ^ {2}} \int \frac {\mathrm {d} (a ^ {2} t ^ {2} + 1)}{\sqrt {a ^ {2} t ^ {2} + 1}} = - \frac {\sqrt {a ^ {2} t ^ {2} + 1}}{a ^ {2}} + C \\ = - \frac {\sqrt {x ^ {2} + a ^ {2}}}{a ^ {2} x} + C. \\ \end{array}
$$

当  $x < 0$  时, 也有相同的结果.

(2) 令  $x = \frac{1}{t}$ , 则  $\mathrm{d}x = -\frac{1}{t^2} \mathrm{d}t$ . 于是

$$
\begin{array}{l} \int \frac {\mathrm {d} x}{x \left(x ^ {7} + 2\right)} = \int \frac {t}{\left(\frac {1}{t}\right) ^ {7} + 2} \left(- \frac {1}{t ^ {2}}\right) \mathrm {d} t = - \int \frac {t ^ {6}}{1 + 2 t ^ {7}} \mathrm {d} t \\ = - \frac {1}{1 4} \int \frac {1}{1 + 2 t ^ {7}} \mathrm {d} (1 + 2 t ^ {7}) = - \frac {1}{1 4} \ln | 1 + 2 t ^ {7} | + C \\ = - \frac {1}{1 4} \ln \left| 1 + \frac {2}{x ^ {7}} \right| + C. \\ \end{array}
$$

例5.4.26 计算  $\int \frac{\mathrm{d}x}{\mathrm{e}^x(1 + \mathrm{e}^{2x})}$

解 令  $\mathrm{e}^x = t, \mathrm{d}x = \frac{\mathrm{d}t}{t}$ . 于是

$$
\begin{array}{l} \int \frac {\mathrm {d} x}{\mathrm {e} ^ {x} \left(1 + \mathrm {e} ^ {2 x}\right)} = \int \frac {1}{t \left(1 + t ^ {2}\right)} \frac {\mathrm {d} t}{t} = \int \left(\frac {1}{t ^ {2}} - \frac {1}{1 + t ^ {2}}\right) \mathrm {d} t \\ = - \frac {1}{t} - \arctan t + C = - \mathrm {e} ^ {- x} - \arctan \mathrm {e} ^ {x} + C. \\ \end{array}
$$

例5.4.27 计算  $\int \frac{\mathrm{e}^x(1 + \mathrm{e}^x)}{\sqrt{1 - \mathrm{e}^{2x}}}\mathrm{d}x.$

解 因被积函数中有  $\sqrt{1 - \mathrm{e}^{2x}}$ ，故可设  $\mathrm{e}^x = \sin t$ ，则  $\mathrm{dx} = \cot t\mathrm{dt}$ 。于是

$$
\begin{array}{l} \int \frac {\mathrm {e} ^ {x} (1 + \mathrm {e} ^ {x})}{\sqrt {1 - \mathrm {e} ^ {2 x}}} \mathrm {d} x = \int \frac {\sin t (1 + \sin t)}{\cos t} \cot t \mathrm {d} t = \int (1 + \sin t) \mathrm {d} t \\ = t - \cos t + C = \arcsin \mathrm {e} ^ {x} - \sqrt {1 - \mathrm {e} ^ {2 x}} + C. \\ \end{array}
$$

# 5.4.5 分部积分法

如果  $u = u(x)$  与  $v = v(x)$  都有连续的导数, 则由函数乘积的微分公式  $\mathrm{d}(uv) = v\mathrm{d}u + u\mathrm{d}v$ , 得  $u\mathrm{d}v = \mathrm{d}(uv) - v\mathrm{d}u$ , 所以有

$$
\int u \mathrm {d} v = u v - \int v \mathrm {d} u \tag {5.4.1}
$$

或

$$
\int u (x) v ^ {\prime} (x) \mathrm {d} x = u (x) v (x) - \int v (x) u ^ {\prime} (x) \mathrm {d} x. \tag {5.4.2}
$$

公式 (5.4.1) 和 (5.4.2) 称为分部积分公式, 当积分  $\int u \mathrm{d}v$  不易计算, 而积分  $\int v \mathrm{d}u$  比较容易计算时, 就可以使用这个公式.

例5.4.28 计算  $\int x\ln x\mathrm{d}x$

解 若令  $\ln x = u, \mathrm{d}v = x\mathrm{d}x = \mathrm{d}\left(\frac{x^2}{2}\right)$ , 则

$$
\begin{array}{l} \int x \ln x \mathrm {d} x = \int \ln x d \left(\frac {x ^ {2}}{2}\right) = \frac {x ^ {2}}{2} \ln x - \int \frac {x ^ {2}}{2} \mathrm {d} (\ln x) \\ = \frac {x ^ {2}}{2} \ln x - \int \frac {x ^ {2}}{2} \frac {1}{x} \mathrm {d} x = \frac {x ^ {2}}{2} \ln x - \frac {1}{2} \int x \mathrm {d} x \\ = \frac {x ^ {2}}{2} \ln x - \frac {x ^ {2}}{4} + C. \\ \end{array}
$$

例5.4.29 计算  $\int x\cos x\mathrm{d}x$

解  $\int x\cos x\mathrm{d}x = \int x\mathrm{d}\sin x = x\sin x - \int \sin x\mathrm{d}x$ $= x\sin x + \cos x + C.$

有时被积函数比较复杂, 需要多次运用分部积分才能求得结果.

例5.4.30 计算  $\int x^{2}\mathrm{e}^{x}\mathrm{d}x$

解  $\int x^{2}\mathrm{e}^{x}\mathrm{d}x = \int x^{2}\mathrm{d}\mathrm{e}^{x} = x^{2}\mathrm{e}^{x} - \int \mathrm{e}^{x}\mathrm{d}x^{2}$

$$
\begin{array}{l} = x ^ {2} \mathrm {e} ^ {x} - 2 \int x \mathrm {e} ^ {x} \mathrm {d} x = x ^ {2} \mathrm {e} ^ {x} - 2 \int x \mathrm {d e} ^ {x} \\ = x ^ {2} \mathrm {e} ^ {x} - 2 \left(x \mathrm {e} ^ {x} - \int \mathrm {e} ^ {x} \mathrm {d} x\right) = x ^ {2} \mathrm {e} ^ {x} - 2 \left(x \mathrm {e} ^ {x} - \mathrm {e} ^ {x}\right) + C \\ = \mathrm {e} ^ {x} (x ^ {2} - 2 x + 2) + C. \\ \end{array}
$$

例5.4.31 计算  $\int \arctan x\mathrm{d}x$

解  $\int \arctan x\mathrm{d}x = x\arctan x - \int x\mathrm{d}\arctan x = x\arctan x - \int \frac{x}{1 + x^2}\mathrm{d}x$

$$
= x \arctan x - \frac {1}{2} \ln (1 + x ^ {2}) + C.
$$

例5.4.32 计算  $\int x\arcsin x\mathrm{d}x$

解  $\int x\arcsin x\mathrm{d}x = \int \arcsin x\mathrm{d}\left(\frac{x^2}{2}\right) = \frac{x^2}{2}\arcsin x - \frac{1}{2}\int x^2\mathrm{d}\arcsin x$

$$
= \frac {x ^ {2}}{2} \arcsin x - \frac {1}{2} \int \frac {x ^ {2}}{\sqrt {1 - x ^ {2}}} \mathrm {d} x.
$$

再用换元法 (令  $x = \sin t$ ) 得

$$
\begin{array}{l} \int \frac {x ^ {2}}{\sqrt {1 - x ^ {2}}} \mathrm {d} x = \int \frac {\sin^ {2} t}{\cos t} \cos t \mathrm {d} t = \int \frac {1 - \cos 2 t}{2} \mathrm {d} t \\ = \frac {1}{2} \left(t - \frac {\sin 2 t}{2}\right) + C = \frac {1}{2} (t - \sin t \cos t) + C \\ = \frac {1}{2} \left(\arcsin x - x \sqrt {1 - x ^ {2}}\right) + C, \\ \end{array}
$$

于是得到

$$
\int x \arcsin x \mathrm {d} x = \frac {1}{4} \left[ (2 x ^ {2} - 1) \arcsin x + x \sqrt {1 - x ^ {2}} \right] + C.
$$

有些不定积分在接连几次分部积分后，会出现与原来不定积分类型相同的项，经移项合并后可得所求结果.

例5.4.33 计算  $\int \mathrm{e}^x\sin x\mathrm{d}x$

解  $\int \mathrm{e}^x\sin x\mathrm{d}x = \int \sin x\mathrm{d}\mathrm{e}^x = \mathrm{e}^x\sin x - \int \mathrm{e}^x\cos x\mathrm{d}x$

$$
\begin{array}{l} = \mathrm {e} ^ {x} \sin x - \int \cos x \mathrm {d e} ^ {x} \\ = \mathrm {e} ^ {x} \sin x - \left(\mathrm {e} ^ {x} \cos x - \int \mathrm {e} ^ {x} (- \sin x) \mathrm {d} x\right) \\ = \mathrm {e} ^ {x} \sin x - \mathrm {e} ^ {x} \cos x - \int \mathrm {e} ^ {x} \sin x \mathrm {d} x, \\ \end{array}
$$

于是

$$
\int \mathrm {e} ^ {x} \sin x \mathrm {d} x = \frac {1}{2} \mathrm {e} ^ {x} (\sin x - \cos x) + C.
$$

例5.4.34 计算  $\int \sec^3 x\mathrm{d}x$

解  $\int \sec^3 x\mathrm{d}x = \int \sec x\mathrm{d}(\tan x) = \sec x\tan x - \int \tan x\mathrm{d}(\sec x)$

$$
\begin{array}{l} = \sec x \tan x - \int \tan^ {2} x \sec x d x \\ = \sec x \tan x - \int (\sec^ {2} x - 1) \sec x d x \\ = \sec x \tan x + \int \sec x d x - \int \sec^ {3} x d x \\ = \sec x \tan x + \ln | \sec x + \tan x | - \int \sec^ {3} x d x, \\ \end{array}
$$

于是

$$
\int \sec^ {3} x d x = \frac {1}{2} (\sec x \tan x + \ln | \sec x + \tan x |) + C.
$$

注 对于分部积分, 恰当选取  $u$  和  $\mathrm{d}v$  是解题的关键, 即使  $\int v \mathrm{~d} u$  比  $\int u \mathrm{~d} v$  更容易积出. 一般来说, 当被积函数为幂函数与对数函数相乘或与反三角函数相乘时, 用幂函数和  $\mathrm{d} x$  来凑成  $\mathrm{d} v$ , 对数函数或反三角函数作为  $u$ . 因为  $\mathrm{d} u$  之后就不再有对数函数或反三角函数了. 而被积函数为幂函数与三角函数或指数函数相乘时, 用三角函数或指数函数先和  $\mathrm{d} x$  凑成  $\mathrm{d} v$ , 幂函数作为  $u$ . 当被积函数为三角函数与指数函数相乘时, 则需进行二次分部积分后移项才能解决问题.

例5.4.35 计算  $\int \frac{\ln x}{(1 - x)^2}\mathrm{d}x.$

解 根据  $u$  和  $\mathrm{d}v$  的选取原则, 可选  $u = \ln x, \mathrm{d}v = \frac{\mathrm{d}x}{(1 - x)^2}$ . 于是

$$
\begin{array}{l} \int \frac {\ln x}{(1 - x) ^ {2}} \mathrm {d} x = \int \ln x \mathrm {d} \frac {1}{1 - x} = \frac {\ln x}{1 - x} - \int \frac {\mathrm {d} x}{x (1 - x)} \\ = \frac {\ln x}{1 - x} - \int \left(\frac {1}{x} + \frac {1}{1 - x}\right) d x = \frac {\ln x}{1 - x} - \ln | x | + \ln | 1 - x | + C. \\ \end{array}
$$

例5.4.36 计算  $\int \frac{x\cos x}{\sin^3x}\mathrm{d}x.$

解 先用三角函数凑微分.所谓凑微分，实质就是先求一个不定积分：

$$
\int \frac {\cos x}{\sin^ {3} x} \mathrm {d} x = \int \frac {\mathrm {d} \sin x}{\sin^ {3} x} = - \frac {1}{2 \sin^ {2} x} + C.
$$

于是

$$
\begin{array}{l} \int {\frac {x \cos x}{\sin^ {3} x}} \mathrm {d} x = \int x \mathrm {d} \left(- \frac {1}{2 \sin^ {2} x}\right) = - \frac {x}{2 \sin^ {2} x} + \int {\frac {\mathrm {d} x}{2 \sin^ {2} x}} \\ = - \frac {x}{2 \sin^ {2} x} - \frac {1}{2} \cot x + C. \\ \end{array}
$$

例5.4.37 计算  $\int \frac{x^2\mathrm{e}^x}{(x + 2)^2}\mathrm{d}x.$

解 若凑  $\mathrm{e}^x\mathrm{d}x = \mathrm{d}\mathrm{e}^x$  ，则做分部积分后  $\mathrm{e}^x\mathrm{d}\left[\frac{x^2}{(x + 2)^2}\right]$  不易运算. 因此可考虑凑微分  $\frac{\mathrm{d}x}{(x + 2)^2} = \mathrm{d}\left(\frac{-1}{x + 2}\right)$ . 于是

$$
\begin{array}{l} \int \frac {x ^ {2} \mathrm {e} ^ {x}}{(x + 2) ^ {2}} \mathrm {d} x = \int x ^ {2} \mathrm {e} ^ {x} \mathrm {d} \left(- \frac {1}{x + 2}\right) = - \frac {x ^ {2} \mathrm {e} ^ {x}}{x + 2} + \int \frac {1}{x + 2} \left(x ^ {2} \mathrm {e} ^ {x}\right) ^ {\prime} \mathrm {d} x \\ = - \frac {x ^ {2} \mathrm {e} ^ {x}}{x + 2} + \int \frac {1}{x + 2} (2 x \mathrm {e} ^ {x} + x ^ {2} \mathrm {e} ^ {x}) \mathrm {d} x = - \frac {x ^ {2} \mathrm {e} ^ {x}}{x + 2} + \int x \mathrm {e} ^ {x} \mathrm {d} x \\ = - \frac {x ^ {2} \mathrm {e} ^ {x}}{x + 2} + \int x \mathrm {d e} ^ {x} = - \frac {x ^ {2} \mathrm {e} ^ {x}}{x + 2} + x \mathrm {e} ^ {x} - \mathrm {e} ^ {x} + C. \\ \end{array}
$$

例5.4.38 计算  $I_{n} = \int \frac{\mathrm{d}x}{(x^{2} + a^{2})^{n}}$  ，其中  $n$  为正整数

解  $I_{n} = \frac{1}{a^{2}}\int \frac{(x^{2} + a^{2}) - x^{2}}{(x^{2} + a^{2})^{n}}\mathrm{d}x = \frac{1}{a^{2}} I_{n - 1} - \frac{1}{a^{2}}\int \frac{x^{2}}{(x^{2} + a^{2})^{n}}\mathrm{d}x.$

又

$$
\begin{array}{l} \int \frac {x ^ {2}}{(x ^ {2} + a ^ {2}) ^ {n}} \mathrm {d} x = - \frac {1}{2 (n - 1)} \int x \mathrm {d} \left[ \frac {1}{(x ^ {2} + a ^ {2}) ^ {n - 1}} \right] \\ = - \frac {1}{2 (n - 1)} \left[ \frac {x}{(x ^ {2} + a ^ {2}) ^ {n - 1}} - \int \frac {\mathrm {d} x}{(x ^ {2} + a ^ {2}) ^ {n - 1}} \right] \\ = - \frac {1}{2 (n - 1)} \left[ \frac {x}{(x ^ {2} + a ^ {2}) ^ {n - 1}} - I _ {n - 1} \right], \\ \end{array}
$$

将上式代入  $I_{n}$  的表达式，得

$$
I _ {n} = \frac {1}{a ^ {2}} I _ {n - 1} + \frac {1}{2 (n - 1) a ^ {2}} \left[ \frac {x}{(x ^ {2} + a ^ {2}) ^ {n - 1}} - I _ {n - 1} \right],
$$

即

$$
I _ {n} = \frac {x}{2 (n - 1) a ^ {2} \left(x ^ {2} + a ^ {2}\right) ^ {n - 1}} + \frac {2 n - 3}{2 (n - 1) a ^ {2}} I _ {n - 1}.
$$

以此作递推公式, 并由  $I_{1} = \frac{1}{a}\arctan \frac{x}{a} + C$ , 容易得到  $I_{n}$ .

# 5.4.6 有理函数的积分

设有理分式  $R(x) = \frac{P(x)}{Q(x)}$ ，其中  $P(x)$  为  $n$  次多项式， $Q(x)$  为  $m$  次多项式，且  $P(x)$  与  $Q(x)$  之间没有公因式（即  $R(x)$  为既约分式）。当  $n < m$  时，称  $R(x)$  为有理真分式。当  $n \geqslant m$  时，称  $R(x)$  为有理假分式。有理假分式总可利用多项式的除法化为多项式与有理真分式之和，而多项式的不定积分是容易计算的，因此只要研究有理真分式的不定积分问题即可。

设  $R(x) = \frac{P(x)}{Q(x)}$  为既约有理真分式, 由代数学可知,  $Q(x)$  在实数范围内总可以分解为一些因式 (一次二项式或有虚根的二次三项式) 的乘积, 即

$$
Q (x) = b _ {0} (x - a) ^ {\alpha} \cdot \cdot \cdot (x - b) ^ {\beta} (x ^ {2} + p x + q) ^ {\gamma} \cdot \cdot \cdot (x ^ {2} + r x + s) ^ {\mu}.
$$

此时有理真分式  $\frac{P(x)}{Q(x)}$  可以分解成如下部分分式之和：

$$
\begin{array}{l} \frac {P (x)}{Q (x)} = \frac {A _ {1}}{x - a} + \frac {A _ {2}}{(x - a) ^ {2}} + \dots + \frac {A _ {\alpha}}{(x - a) ^ {\alpha}} \\ + \dots \\ + \frac {B _ {1}}{x - b} + \frac {B _ {2}}{(x - b) ^ {2}} + \dots + \frac {B _ {\beta}}{(x - b) ^ {\beta}} \\ + \frac {C _ {1} x + D _ {1}}{x ^ {2} + p x + q} + \frac {C _ {2} x + D _ {2}}{(x ^ {2} + p x + q) ^ {2}} + \dots + \frac {C _ {\lambda} x + D _ {\lambda}}{(x ^ {2} + p x + q) ^ {\lambda}} \\ + \dots \\ + \frac {E _ {1} x + F _ {1}}{x ^ {2} + r x + s} + \frac {E _ {2} x + F _ {2}}{(x ^ {2} + r x + s) ^ {2}} + \dots + \frac {E _ {\mu} x + F _ {\mu}}{(x ^ {2} + r x + s) ^ {\mu}}, \\ \end{array}
$$

其中  $A_{1}, A_{2}, \cdots, A_{\alpha}, \cdots, B_{1}, B_{2}, \cdots, B_{\beta}, C_{1}, C_{2}, \cdots, C_{\lambda}, D_{1}, D_{2}, \cdots, D_{\lambda}, \cdots, E_{1}, E_{2}, \cdots, E_{\mu}, F_{1}, F_{2}, \cdots, F_{\mu}$  都是常数。确定这些常数通常有两种方法：一种方法是将分解式两端消去分母，得到一个  $x$  的恒等式。比较恒等式两端  $x$  的同次幂项的系数，可得出一组线性方程。解这个方程组，即可求出这些常数。另一种方法是将两端消去分母后，给  $x$  以适当的值代入恒等式，从而可得一组线性方程。解此方程组，也可求出这些常数。

例5.4.39 计算  $\int \frac{3x + 4}{x^2 + x - 6}\mathrm{d}x.$

解 由于被积函数的分母  $x^{2} + x - 6 = (x + 3)(x - 2)$  ，因而被积函数可以写成

$$
\frac {3 x + 4}{x ^ {2} + x - 6} = \frac {A _ {1}}{x + 3} + \frac {A _ {2}}{x - 2}. \tag {5.4.3}
$$

为确定  $A_{1}, A_{2}$  的值, 在等式两边同乘以  $(x + 3)(x - 2)$ , 得

$$
3 x + 4 = A _ {1} (x - 2) + A _ {2} (x + 3) = \left(A _ {1} + A _ {2}\right) x + \left(- 2 A _ {1} + 3 A _ {2}\right). \tag {5.4.4}
$$

比较等式两边  $x$  的同次幂项的系数，得

$$
\left\{ \begin{array}{l} 3 = A _ {1} + A _ {2}, \\ 4 = - 2 A _ {1} + 3 A _ {2}, \end{array} \right.
$$

解得  $A_{1} = 1, A_{2} = 2$

另一种方法是在(5.4.4)式中分别令  $x = 2$  和  $x = -3$  ，可得

$$
\left\{ \begin{array}{l} 6 + 4 = 5 A _ {2}, \\ - 9 + 4 = - 5 A _ {1}, \end{array} \right.
$$

同样可解得  $A_{1} = 1, A_{2} = 2$ . 因此

$$
\frac {3 x + 4}{x ^ {2} + x - 6} = \frac {1}{x + 3} + \frac {2}{x - 2},
$$

于是所求不定积分为

$$
\begin{array}{l} \int \frac {3 x + 4}{x ^ {2} + x - 6} d x = \int \frac {d x}{x + 3} + 2 \int \frac {d x}{x - 2} \\ = \ln | x + 3 | + 2 \ln | x - 2 | + C. \\ \end{array}
$$

例5.4.40 计算  $\int \frac{2x + 2}{(x - 1)(x^2 + 1)^2}\mathrm{d}x.$

解设  $\frac{2x + 2}{(x - 1)(x^2 + 1)^2} = \frac{A}{x - 1} +\frac{Bx + C}{x^2 + 1} +\frac{Dx + E}{(x^2 + 1)^2}$  ，两边同乘以  $(x - 1)$  · $(x^{2} + 1)^{2}$  ，得

$$
2 x + 2 = A \left(x ^ {2} + 1\right) ^ {2} + (B x + C) (x - 1) \left(x ^ {2} + 1\right) + (D x + E) (x - 1).
$$

比较等式两边  $x$  的同次幂项的系数得

$$
\left\{ \begin{array}{l} 0 = A + B, \\ 0 = C - B, \\ 0 = 2 A + B - C + D, \\ 2 = C - B + E - D, \\ 2 = A - C - E, \end{array} \right.
$$

由此解出  $A = 1, B = C = -1, D = -2, E = 0$ . 故

$$
\frac {2 x + 2}{(x - 1) \left(x ^ {2} + 1\right) ^ {2}} = \frac {1}{x - 1} - \frac {x + 1}{x ^ {2} + 1} - \frac {2 x}{\left(x ^ {2} + 1\right) ^ {2}},
$$

于是

$$
\begin{array}{l} \int \frac {2 x + 2}{(x - 1) (x ^ {2} + 1) ^ {2}} \mathrm {d} x = \int \frac {\mathrm {d} x}{x - 1} - \int \frac {x + 1}{x ^ {2} + 1} \mathrm {d} x - \int \frac {2 x \mathrm {d} x}{(x ^ {2} + 1) ^ {2}} \\ = \ln | x - 1 | - \frac {1}{2} \ln (x ^ {2} + 1) - \arctan x + \frac {1}{x ^ {2} + 1} + C. \\ \end{array}
$$

当有理分式分解为多项式及部分分式之和后，只出现多项式、  $\frac{A}{(x - a)^n}$  及 $\frac{Cx + D}{(x^2 + px + q)^n}$  三类函数.前两类积分很简单,下面讨论积分  $\int \frac{Cx + D}{(x^2 + px + q)^n}\mathrm{d}x.$

把分母中的二次因式配方得  $x^{2} + px + q = \left(x + \frac{p}{2}\right)^{2} + q - \frac{p^{2}}{4}$ , 此时一定有  $q - \frac{p^{2}}{4} > 0$ . 令  $x + \frac{p}{2} = t, q - \frac{p^{2}}{4} = a^{2}, D - \frac{Cp}{2} = b$ , 则  $Cx + D = Ct + b$ . 于是

$$
\int \frac {C x + D}{(x ^ {2} + p x + q) ^ {n}} d x = \int \frac {C t d t}{(t ^ {2} + a ^ {2}) ^ {n}} + \int \frac {b d t}{(t ^ {2} + a ^ {2}) ^ {n}}.
$$

当  $n = 1$  时, 有

$$
\int \frac {C x + D}{x ^ {2} + p x + q} \mathrm {d} x = \frac {C}{2} \ln | x ^ {2} + p x + q | + \frac {b}{a} \arctan \frac {x + \frac {p}{2}}{a} + c;
$$

当  $n > 1$  时, 有

$$
\int_ {1} ^ {\infty} \frac {C x + D}{(x ^ {2} + p x + q) ^ {n}} \mathrm {d} x = - \frac {C}{2 (n - 1) (t ^ {2} + a ^ {2}) ^ {n - 1}} + b \int \frac {\mathrm {d} t}{(t ^ {2} + a ^ {2}) ^ {n}},
$$

而  $\int \frac{\mathrm{d}t}{(t^2 + a^2)^n}$  的求法可由例5.4.38得到

由此, 从理论上讲, 一切有理函数的不定积分总可以用初等函数表示出来. 但一般来讲, 把有理真分式分解成部分分式的积分方法, 计算繁, 工作量大, 因此在实际计算中, 常常采用一些特殊的技巧.

例5.4.41 计算  $\int \frac{\mathrm{d}x}{x^4(x^2 + 1)}$

解 方法一：设  $\frac{1}{x^4(x^2 + 1)} = \frac{A}{x} +\frac{B}{x^2} +\frac{C}{x^3} +\frac{D}{x^4} +\frac{Ex + F}{x^2 + 1}$  去分母并比较两端  $x$  的同次幂函数，可得  $A = C = E = 0, B = -1, D = F = 1.$  于是

$$
\begin{array}{l} \int \frac {\mathrm {d} x}{x ^ {4} (x ^ {2} + 1)} = \int \frac {- 1}{x ^ {2}} \mathrm {d} x + \int \frac {1}{x ^ {4}} \mathrm {d} x + \int \frac {1}{x ^ {2} + 1} \mathrm {d} x \\ = \frac {1}{x} - \frac {1}{3 x ^ {3}} + \arctan x + C. \\ \end{array}
$$

方法二：设  $x = \frac{1}{t},\mathrm{d}x = -\frac{1}{t^2}\mathrm{d}t.$  于是

$$
\begin{array}{l} \int \frac {\mathrm {d} x}{x ^ {4} \left(x ^ {2} + 1\right)} = - \int \frac {t ^ {4}}{t ^ {2} + 1} \mathrm {d} t = - \int \left(t ^ {2} - 1 + \frac {1}{t ^ {2} + 1}\right) \mathrm {d} t \\ = - \frac {t ^ {3}}{3} + t - \arctan t + C \\ = - \frac {1}{3 x ^ {3}} + \frac {1}{x} - \arctan \frac {1}{x} + C. \\ \end{array}
$$

方法三：设  $x = \tan t, \mathrm{d}x = \sec^2 t\mathrm{d}t.$  于是

$$
\begin{array}{l} \int \frac {\mathrm {d} x}{x ^ {4} \left(x ^ {2} + 1\right)} = \int \frac {\mathrm {d} t}{\tan^ {4} t} = \int \cot^ {2} t \left(\csc^ {2} t - 1\right) \mathrm {d} t \\ = - \frac {1}{3} \cot^ {3} t - \int \cot^ {2} t d t \\ = - \frac {1}{3} \cot^ {3} t + \cot t + t + C \\ = - \frac {1}{3 x ^ {3}} + \frac {1}{x} + \arctan x + C. \\ \end{array}
$$

例5.4.42 计算  $\int \frac{x^9 - 8}{x^{10} + 8x}\mathrm{d}x.$

解  $\int \frac{x^9 - 8}{x^{10} + 8x}\mathrm{d}x = \int \frac{(x^9 - 8)x^8}{x^9(x^9 + 8)}\mathrm{d}x$

$$
= \frac {1}{9} \int \frac {2 x ^ {9} - (x ^ {9} + 8)}{x ^ {9} (x ^ {9} + 8)} \mathrm {d} x ^ {9} = \frac {2}{9} \ln | x ^ {9} + 8 | - \ln | x | + C.
$$

# 5.4.7 三角函数有理式的积分

三角函数有理式是指由三角函数和常数经过有限次四则运算构成的函数。根据三角学可知， $\sin x$  和  $\cos x$  都可以用  $\tan \frac{x}{2}$  的有理式表示，即

$$
\sin x = 2 \sin \frac {x}{2} \cos \frac {x}{2} = \frac {2 \tan \frac {x}{2}}{\sec^ {2} \frac {x}{2}} = \frac {2 \tan \frac {x}{2}}{1 + \tan^ {2} \frac {x}{2}},
$$

$$
\cos x = \cos^ {2} \frac {x}{2} - \sin^ {2} \frac {x}{2} = \frac {1 - \tan^ {2} \frac {x}{2}}{1 + \tan^ {2} \frac {x}{2}}.
$$

如果作变换  $t = \tan \frac{x}{2}, x = 2\arctan t,$  那么

$$
\sin x = \frac {2 t}{1 + t ^ {2}}, \qquad \cos x = \frac {1 - t ^ {2}}{1 + t ^ {2}}, \qquad \mathrm {d} x = \frac {2}{1 + t ^ {2}} \mathrm {d} t.
$$

于是三角函数有理式的不定积分就化为  $t$  的有理函数的不定积分，上述代换又称为“万能代换”

例5.4.43 计算  $\int \frac{\mathrm{d}x}{a + b\cos x} (a > b > 0).$

解 令  $t = \tan \frac{x}{2}$ , 可得

$$
\begin{array}{l} \int \frac {\mathrm {d} x}{a + b \cos x} = \int \frac {\frac {2}{1 + t ^ {2}} \mathrm {d} t}{a + b \frac {1 - t ^ {2}}{1 + t ^ {2}}} = \frac {2}{\sqrt {a ^ {2} - b ^ {2}}} \int \frac {\sqrt {\frac {a - b}{a + b}}}{1 + \frac {a - b}{a + b} t ^ {2}} \mathrm {d} t \\ = \frac {2}{\sqrt {a ^ {2} - b ^ {2}}} \arctan \left(\sqrt {\frac {a - b}{a + b}} \tan \frac {x}{2}\right) + C. \\ \end{array}
$$

虽然三角函数有理式的不定积分都可以用万能代换  $t = \tan \frac{x}{2}$  化成有理函数的不定积分，但是往往得到的有理函数的积分比较繁，在很多情况下可以用其他更方便的方法来解。

例5.4.44 计算  $\int \frac{\sin x}{1 + \sin x} \, \mathrm{d}x$ .

解  $\int \frac{\sin x}{1 + \sin x} \mathrm{d}x = \int \frac{\sin x(1 - \sin x)}{\cos^2 x} \mathrm{d}x = \int \frac{\sin x}{\cos^2 x} \mathrm{d}x - \int \frac{1 - \cos^2 x}{\cos^2 x} \mathrm{d}x$

$$
= \frac {1}{\cos x} - \tan x + x + C.
$$

例5.4.45 计算  $\int \frac{\mathrm{d}x}{1 + \sin^2 x}$

解  $\int \frac{\mathrm{d}x}{1 + \sin^2 x} = \int \frac{\mathrm{d} \tan x}{\frac{1}{\cos^2 x} + \tan^2 x} = \int \frac{\mathrm{d} \tan x}{1 + 2 \tan^2 x}$

$$
= \frac {1}{\sqrt {2}} \arctan (\sqrt {2} \tan x) + C.
$$

例5.4.46 计算  $\int \frac{\mathrm{d}x}{\sin^3 x \cos x}$ .

解  $\frac{1}{\sin^3 x \cos x} = \frac{\sin^2 x + \cos^2 x}{\sin^3 x \cos x} = \frac{1}{\sin x \cos x} + \frac{\cos x}{\sin^3 x} = 2 \csc 2x + \frac{\cos x}{\sin^3 x},$  于是

$$
\begin{array}{l} \int \frac {\mathrm {d} x}{\sin^ {3} x \cos x} = 2 \int \csc 2 x \mathrm {d} x + \int \frac {\mathrm {d} \sin x}{\sin^ {3} x} \\ = \ln | \csc 2 x - \cot 2 x | + \int \frac {\mathrm {d} \sin x}{\sin^ {3} x} \\ = \ln | \csc 2 x - \cot 2 x | - \frac {1}{2 \sin^ {2} x} + C. \\ \end{array}
$$

例5.4.47 计算  $\int \frac{\sin x}{\sin x + \cos x} \, \mathrm{d}x.$

解  $\int \frac{\sin x}{\sin x + \cos x} \mathrm{d}x = \int \frac{(\sin x + \cos x) - (\cos x - \sin x) - \sin x}{\sin x + \cos x} \mathrm{d}x$

$$
\begin{array}{l} = \int d x - \int \frac {d (\sin x + \cos x)}{\sin x + \cos x} - \int \frac {\sin x}{\sin x + \cos x} d x \\ = x - \ln | \sin x + \cos x | - \int \frac {\sin x}{\sin x + \cos x} d x, \\ \end{array}
$$

移项后除以2，可得

$$
\int {\frac {\sin x}{\sin x + \cos x}} \mathrm {d} x = \frac {x}{2} - \frac {1}{2} \ln | \sin x + \cos x | + C.
$$

# 5.4.8 简单无理函数的积分

下面通过例子介绍  $\sqrt[n]{\frac{ax + b}{cx + d}}$  和  $x$  的有理式（即由  $\sqrt[n]{\frac{ax + b}{cx + d}}, x$  和常数经过有限次四则运算构成的简单无理函数）的不定积分. 这种简单无理函数的不定积分往往可以通过变换

$$
t = \sqrt [ n ]{\frac {a x + b}{c x + d}}
$$

化成  $t$  的有理函数的不定积分

例5.4.48 计算  $\int \frac{1}{x}\sqrt{\frac{1 + x}{x}}\mathrm{d}x.$

解 令  $t = \sqrt{\frac{1 + x}{x}}$  ，于是  $t^2 = \frac{1 + x}{x}, x = \frac{1}{t^2 - 1}, \mathrm{d}x = -\frac{2t}{(t^2 - 1)^2} \mathrm{d}t.$  从而

$$
\begin{array}{l} \int \frac {1}{x} \sqrt {\frac {1 + x}{x}} \mathrm {d} x = \int (t ^ {2} - 1) t \frac {- 2 t}{(t ^ {2} - 1) ^ {2}} \mathrm {d} t \\ = - 2 \int \frac {t ^ {2}}{t ^ {2} - 1} d t = - 2 \int \left(1 + \frac {1}{t ^ {2} - 1}\right) d t \\ = - 2 t - \ln \left| \frac {t - 1}{t + 1} \right| + C \\ = - 2 t + 2 \ln (t + 1) - \ln | t ^ {2} - 1 | + C \\ = - 2 \sqrt {\frac {1 + x}{x}} + 2 \ln \left(\sqrt {\frac {1 + x}{x}} + 1\right) + \ln | x | + C. \\ \end{array}
$$

例5.4.49 计算  $\int \frac{\mathrm{d}x}{\sqrt[3]{(x - 1)^2(x + 2)}}.$

解 由于  $\sqrt[3]{(x - 1)^2(x + 2)} = (x + 2)\sqrt[3]{\left(\frac{x - 1}{x + 2}\right)^2}$ , 若令  $t^3 = \frac{x - 1}{x + 2}$ , 则有

$$
x = \frac {1 + 2 t ^ {3}}{1 - t ^ {3}}, \quad \mathrm {d} x = \frac {9 t ^ {2}}{(1 - t ^ {3}) ^ {2}} \mathrm {d} t.
$$

代入原式, 化简得

$$
\begin{array}{l} \int \frac {\mathrm {d} x}{\sqrt [ 3 ]{(x - 1) ^ {2} (x + 2)}} = \int \frac {3}{1 - t ^ {3}} \mathrm {d} t = \int \left(\frac {1}{1 - t} + \frac {t + 2}{1 + t + t ^ {2}}\right) \mathrm {d} t \\ = - \ln | 1 - t | + \frac {1}{2} \int \frac {1 + 2 t}{1 + t + t ^ {2}} \mathrm {d} t + \frac {3}{2} \int \frac {\mathrm {d} t}{\frac {3}{4} + \left(\frac {1}{2} + t\right) ^ {2}} \\ = - \ln | 1 - t | + \frac {1}{2} \ln | 1 + t + t ^ {2} | + \sqrt {3} \arctan \frac {1 + 2 t}{\sqrt {3}} + C ^ {\prime} \\ = - \frac {3}{2} \ln | \sqrt [ 3 ]{x + 2} - \sqrt [ 3 ]{x - 1} | \\ + \sqrt {3} \arctan \frac {\sqrt [ 3 ]{x + 2} + 2 \sqrt [ 3 ]{x - 1}}{\sqrt {3} \sqrt [ 3 ]{x + 2}} + C. \\ \end{array}
$$

# 习题 5.4

1. 计算下列不定积分：

(1)  $\int \left(\sqrt[3]{x} -\frac{1}{\sqrt{x}}\right)\mathrm{d}x;$

(3)  $\int \left(1 - \frac{1}{x}\right)\sqrt{x\sqrt{x}}\mathrm{d}x;$

(5)  $\int \frac{3x^4 + 3x^2 + 1}{x^2 + 1}\mathrm{d}x;$

(7)  $\int \mathrm{e}^x\left(1 - \frac{\mathrm{e}^{-x}}{x}\right)\mathrm{d}x;$

(9)  $\int \sec x (\sec x - \tan x) \, \mathrm{d}x$ ;

(11)  $\int \cos^2{\frac{x}{2}}\mathrm{d}x;$

(13)  $\int \frac{\mathrm{d}x}{1 - \cos 2x};$

(2)  $\int (2^x + x^2)\mathrm{d}x;$

(4)  $\int \frac{\sqrt{x^2 + x^{-2} + 2}}{x^2}\mathrm{d}x;$

(6)  $\int \frac{x^2}{1 + x^2} \, \mathrm{d}x$ ;

(8)  $\int a^x (1 + \mathrm{e}^{-x})\mathrm{d}x;$

(10)  $\int \cot^2 x\mathrm{d}x;$

(12)  $\int \frac{\cos 2x}{\cos x + \sin x} \, \mathrm{d}x;$

(14)  $\int \frac{\cos 2x}{\cos^2 x \sin^2 x} \, \mathrm{d}x.$

2. 用第一类换元法计算下列不定积分：

(1)  $\int \mathrm{e}^{3x}\mathrm{d}x;$

(3)  $\int \frac{\mathrm{d}x}{1 - 2x}$ ;

(5)  $\int \frac{x}{\sqrt{2 - 3x^2}}\mathrm{d}x;$

(7)  $\int \frac{1}{x^2} \sin \frac{1}{x} \, \mathrm{d}x$ ;

(9)  $\int \frac{\mathrm{d}x}{x\ln x};$

(11)  $\int \frac{\mathrm{e}^x\mathrm{d}x}{\sqrt{1 - \mathrm{e}^{2x}}}\mathrm{d}x;$

(13)  $\int \frac{\mathrm{e}^x}{1 + 4\mathrm{e}^{2x}}\mathrm{d}x;$

(15)  $\int \frac{\mathrm{e}^x}{1 + \mathrm{e}^x}\mathrm{d}x;$

(17)  $\int \frac{\mathrm{d}x}{\mathrm{e}^x + \mathrm{e}^{-x}};$

(19)  $\int \sin^3 x\cos^2 x\mathrm{d}x;$

(21)  $\int \frac{\sin x + \cos x}{\sqrt[3]{\sin x - \cos x}}\mathrm{d}x;$

(23)  $\int \sin^2 x\mathrm{d}x;$

(25)  $\int \sin 2x\cos 3x\mathrm{d}x;$

(2)  $\int (3x + 2)^5\mathrm{d}x;$

(4)  $\int \frac{\mathrm{d}x}{\sqrt[3]{2 - 3x}};$

(6)  $\int \frac{\sin\sqrt{x}}{\sqrt{x}}\mathrm{d}x;$

(8)  $\int \frac{\tan\sqrt{x}}{\sqrt{x}}\mathrm{d}x;$

(10)  $\int \frac{x\mathrm{d}x}{\sqrt{9 - x}};$

(12)  $\int \frac{x\mathrm{d}x}{16 + x^4};$

(14)  $\int \frac{\mathrm{d}x}{2x^2 - 1};$

(16)  $\int \frac{1}{1 + \mathrm{e}^x}\mathrm{d}x;$

(18)  $\int \sin^5 x\cos x\mathrm{d}x;$

(20)  $\int \tan^{10}x\sec^2 x\mathrm{d}x;$

(22)  $\int \tan^3 x\sec x\mathrm{d}x;$

(24)  $\int \cos^3 x\mathrm{d}x;$

(26)  $\int \sin 5x\sin 7x\mathrm{d}x;$

(27)  $\int \frac{\mathrm{d}x}{x^2 + 4x + 5}$ ;

(29)  $\int \frac{x + 1}{x^2 + x + 1} \, \mathrm{d}x;$

(31)  $\int \frac{\mathrm{d}x}{(\arcsin x)^2\sqrt{1 - x^2}}.$

(28)  $\int \frac{x + 3}{x^2 + 6x + 1}\mathrm{d}x;$

(30)  $\int \frac{10^{2\arccos x}}{\sqrt{1 - x^2}}\mathrm{d}x;$

3. 用第二类换元法计算下列不定积分：

(1)  $\int \frac{\mathrm{d}x}{1 + \sqrt{x}};$

(3)  $\int \frac{x\mathrm{d}x}{\sqrt{2 + 4x}};$

(5)  $\int \sqrt{\mathrm{e}^x - 1}\mathrm{d}x;$

(7)  $\int \frac{\mathrm{d}x}{(1 - x^2)^{3/2}}$ ;

(9)  $\int \frac{x^2}{\sqrt{1 - x^2}}\mathrm{d}x;$

(11)  $\int \frac{\mathrm{d}x}{\sqrt{(x^2 + 1)^3}};$

(13)  $\int \frac{\mathrm{d}x}{x^4\sqrt{1 + x^2}};$

(15)  $\int \frac{\sqrt{x^2 - a^2}}{x} \, \mathrm{d}x$ ;

(17)  $\int \frac{\mathrm{d}x}{(x^2 - 9)^{3/2}}$ ;

(19)  $\int \frac{\sqrt{a^2 - x^2}}{x^4} \, \mathrm{d}x \quad (a > 0)$ ;

(21)  $\int \frac{\mathrm{d}x}{x(x^7 + 2)};$

(2)  $\int x^3\sqrt{1 + x}\mathrm{d}x;$

(4)  $\int \frac{\mathrm{d}x}{\sqrt{2x - 3} + 1}$ ;

(6)  $\int \frac{\mathrm{d}x}{\sqrt{1 + \mathrm{e}^x}};$

(8)  $\int x^3\sqrt{1 - x^2}\mathrm{d}x;$

(10)  $\int \frac{1}{x^2\sqrt{1 - x^2}}\mathrm{d}x;$

(12)  $\int \frac{\mathrm{d}x}{(a^2 + x^2)^{3/2}}$ ;

(14)  $\int \frac{1}{(1 + x^2)^2}\mathrm{d}x;$

(16)  $\int \frac{\mathrm{d}x}{x\sqrt{x^2 - 1}};$

(18)  $\int \frac{\mathrm{d}x}{x^2\sqrt{4x^2 - 1}};$

(20)  $\int \frac{x + 1}{x^2\sqrt{x^2 - 1}}\mathrm{d}x;$

(22)  $\int \frac{2^x\mathrm{d}x}{1 + 2^x + 4^x}$

4. 用分部积分法计算下列不定积分：

(1)  $\int \ln x\mathrm{d}x;$

(3)  $\int \frac{\ln^3 x}{x^2} \, \mathrm{d}x$ ;

(5)  $\int x^n\ln x\mathrm{d}x;$

(7)  $\int x^2\cos x\mathrm{d}x;$

(9)  $\int \frac{x}{\cos^2 x} \, \mathrm{d}x;$

(11)  $\int x\arctan x\mathrm{d}x;$

(13)  $\int \frac{\arcsin\sqrt{x}}{\sqrt{x}}\mathrm{d}x;$

(2)  $\int \ln^2 x\mathrm{d}x;$

(4)  $\int x^{2}\cos^{2}\frac{x}{2}\mathrm{d}x;$

(6)  $\int x\sin x\mathrm{d}x;$

(8)  $\int x\tan^2 x\mathrm{d}x;$

(10)  $\int \arcsin x \, \mathrm{d}x$ ;

(12)  $\int x^{2}\arctan x\mathrm{d}x;$

(14)  $\int \frac{\arcsin\sqrt{x}}{\sqrt{1 - x}}\mathrm{d}x;$

(15)  $\int \arcsin^2 x\mathrm{d}x;$

(17)  $\int x^{2}\mathrm{e}^{x}\mathrm{d}x;$

(19)  $\int \mathrm{e}^{-2x}\sin \frac{x}{2}\mathrm{d}x;$

(21)  $\int \mathrm{e}^x\sin^2 x\mathrm{d}x;$

5. 计算下列有理函数的不定积分：

(1)  $\int \frac{\mathrm{d}x}{x^2 - x - 6};$

(3)  $\int \frac{1}{(1 + 2x)(1 + x^2)}\mathrm{d}x;$

(5)  $\int \frac{x^4 - x^3}{x^2 + 1} \, \mathrm{d}x$ ;

(7)  $\int \frac{\mathrm{d}x}{(x^2 + 1)(x^2 + x + 1)};$

(16)  $\int x\mathrm{e}^{-x}\mathrm{d}x;$

(18)  $\int \mathrm{e}^{2x}\cos 3x\mathrm{d}x;$

(20)  $\int \cos (\ln x)\mathrm{d}x;$

(22)  $\int x f''(x) \mathrm{d}x.$

(2)  $\int \frac{x - 2}{x^2 + 2x + 3}\mathrm{d}x;$

(4)  $\int \frac{\mathrm{d}x}{x + x^3}$ ;

(6)  $\int \frac{x^2 + 1}{(x + 1)^2(x - 1)}\mathrm{d}x;$

(8)  $\int \frac{x^2 + 2}{(x^2 + x + 1)^2}\mathrm{d}x.$

6. 计算下列三角函数有理式的不定积分：

(1)  $\int \frac{\mathrm{d}x}{3 + \cos x};$

(3)  $\int \frac{\mathrm{d}x}{3\sin x + 4\cos x};$

(5)  $\int \frac{\mathrm{d}x}{1 + \sin x + \cos x};$

(7)  $\int \frac{2 - \sin x}{2 + \cos x} \, \mathrm{d}x$ ;

(2)  $\int \frac{\mathrm{d}x}{2 - \sin x};$

(4)  $\int \frac{\cot x}{1 + \cos x} \, \mathrm{d}x$ ;

(6)  $\int \frac{\sin^2 x}{1 + \sin^2 x} \, \mathrm{d}x$ ;

(8)  $\int \frac{\mathrm{d}x}{\sin^2 x + 2\cos^2 x}$ .

7. 计算下列简单无理函数的不定积分：

(1)  $\int \sqrt{\frac{1 - x}{1 + x}}\mathrm{d}x;$

(3)  $\int \frac{\sqrt{x + 1} - \sqrt{x - 1}}{\sqrt{x + 1} + \sqrt{x - 1}}\mathrm{d}x;$

(2)  $\int \frac{\mathrm{d}x}{\sqrt{x^2 - 2x - 3}};$

(4)  $\int \frac{\mathrm{d}x}{\sqrt[3]{(x + 1)^2(x - 1)^4}}.$

# 5.5 定积分的积分法

由牛顿-莱布尼茨公式，求定积分的问题可以归结为求被积函数的原函数或不定积分的问题.因此与不定积分各种积分法相对应，有定积分的积分法

# 5.5.1 直接利用牛顿-莱布尼茨公式

例5.5.1 求定积分  $\int_{-1}^{1}\frac{\mathrm{d}x}{1 + x^2}$  的值

解 根据基本积分和牛顿-莱布尼茨公式, 得

$$
\begin{array}{l} \int_ {- 1} ^ {1} \frac {\mathrm {d} x}{1 + x ^ {2}} = \left. \arctan x \right| _ {- 1} ^ {1} = \arctan 1 - \arctan (- 1) \\ = \frac {\pi}{4} - \left(- \frac {\pi}{4}\right) = \frac {\pi}{2}. \\ \end{array}
$$

例5.5.2 计算定积分  $\int_{-1}^{3}|2 - x|\mathrm{d}x.$

解 由于被积函数有绝对值, 先将绝对值去掉, 再分区间积分. 因为

$$
| 2 - x | = \left\{ \begin{array}{l l} 2 - x, & x \leqslant 2, \\ x - 2, & x > 2, \end{array} \right.
$$

由定积分的可加性, 得

$$
\begin{array}{l} \int_ {- 1} ^ {3} | 2 - x | \mathrm {d} x = \int_ {- 1} ^ {2} (2 - x) \mathrm {d} x + \int_ {2} ^ {3} (x - 2) \mathrm {d} x \\ = \left. \left(2 x - \frac {1}{2} x ^ {2}\right) \right| _ {- 1} ^ {2} + \left(\frac {x ^ {2}}{2} - 2 x\right) \bigg | _ {2} ^ {3} \\ = 4 \frac {1}{2} + \frac {1}{2} = 5. \\ \end{array}
$$

例5.5.3 计算  $\int_0^\pi \sqrt{1 - \sin^2x}\mathrm{d}x.$

解  $\int_0^\pi \sqrt{1 - \sin^2x}\mathrm{d}x = \int_0^\pi \sqrt{\cos^2x}\mathrm{d}x = \int_0^\pi |\cos x|\mathrm{d}x$

$$
= \int_ {0} ^ {\frac {\pi}{2}} \cos x d x + \int_ {\frac {\pi}{2}} ^ {\pi} (- \cos x) d x
$$

$$
= \sin x \left| _ {0} ^ {\frac {\pi}{2}} - \sin x \right| _ {\frac {\pi}{2}} = 2.
$$

# 5.5.2 定积分的换元积分法

设函数  $f(x)$  在  $[a,b]$  上连续，  $f(x)$  在  $[a,b]$  上的原函数为  $F(x)$  ，函数  $\varphi (t)$  满足  $\varphi (\alpha) = a,\varphi (\beta) = b$  当  $t$  在  $[\alpha ,\beta ]$  或  $[\beta ,\alpha ]$  )上变化时，  $a\leqslant \varphi (t)\leqslant b$  ，且  $\varphi^{\prime}(t)$  在 $[\alpha ,\beta ]$  (或  $[\beta ,\alpha ]$  )上连续，则

$$
\begin{array}{l} \int_ {a} ^ {b} f (x) \mathrm {d} x = F (x) \left| _ {a} ^ {b} = F (b) - F (a) = F (\varphi (\beta)) - F (\varphi (\alpha)) \right. \\ = \int_ {\alpha} ^ {\beta} f (\varphi (t)) \varphi^ {\prime} (t) \mathrm {d} t. \tag {5.5.1} \\ \end{array}
$$

从左到右使用公式 (5.5.1), 相当于不定积分的第二类换元法; 从右到左使用此公式, 相当于不定积分的第一类换元法.

变换函数  $x = \varphi(t)$  若取单调函数, 就可以保证满足换元积分公式的条件: 当  $\alpha \leqslant t \leqslant \beta$  (或  $\beta \leqslant t \leqslant \alpha$ ) 时,  $a \leqslant \varphi(t) \leqslant b$ .

注 定积分换元法与不定积分换元法的区别在于：定积分换元时要将原来变量  $x$  的积分限换成相应于新变量  $t$  的积分限，在求出原函数后不需要换回到原来的变量  $x$ ，只需直接代入新变量的上下限。请看下面的例题。

例5.5.4 计算  $\int_0^4\frac{x + 2}{\sqrt{2x + 1}}\mathrm{d}x.$

解此题无法用基本积分公式，而且被积函数的分母中含有根号，试去掉根号

设  $\sqrt{2x + 1} = t$ ，则  $x = \frac{t^2 - 1}{2}, \mathrm{d}x = t\mathrm{d}t.$  当  $x = 0$  时,  $t = 1$ ；当  $x = 4$  时,  $t = 3$ 。于是

$$
\begin{array}{l} \int_ {0} ^ {4} \frac {x + 2}{\sqrt {2 x + 1}} d x = \int_ {1} ^ {3} \frac {\frac {t ^ {2} - 1}{2} + 2}{t} t d t = \frac {1}{2} \int_ {1} ^ {3} (t ^ {2} + 3) d t \\ = \frac {1}{2} \left(\frac {t ^ {3}}{3} + 3 t\right) \Big | _ {1} ^ {3} = \frac {2 2}{3}. \\ \end{array}
$$

例5.5.5 计算  $\int_{\frac{1}{\sqrt{2}}}^{1} \frac{\sqrt{1 - x^2}}{x^2} \mathrm{d}x.$

解 要去根号, 可设  $x = \sin t$ , 则  $\sqrt{1 - x^2} = |\cos t|$ ,  $\mathrm{d}x = \cos t \mathrm{~d}t$ . 当  $x = \frac{1}{\sqrt{2}}$  时,  $t = \frac{\pi}{4}$ ;  $x = 1$  时,  $t = \frac{\pi}{2}$ . 于是

$$
\begin{array}{l} \int_ {\frac {1}{\sqrt {2}}} ^ {1} \frac {\sqrt {1 - x ^ {2}}}{x ^ {2}} \mathrm {d} x = \int_ {\frac {\pi}{4}} ^ {\frac {\pi}{2}} \frac {\cos^ {2} t}{\sin^ {2} t} \mathrm {d} t = \int_ {\frac {\pi}{4}} ^ {\frac {\pi}{2}} (\csc^ {2} t - 1) \mathrm {d} t \\ = (- \cot t - t) \left| \begin{array}{l} \frac {\pi}{2} \\ \frac {\pi}{4} \end{array} \right. = 1 - \frac {\pi}{4}. \\ \end{array}
$$

例5.5.6 证明：若  $f(x)$  在  $[-a, a]$  上连续且为偶函数，则

$$
\int_ {- a} ^ {a} f (x) \mathrm {d} x = 2 \int_ {0} ^ {a} f (x) \mathrm {d} x.
$$

证 因为  $\int_{-a}^{a} f(x) \mathrm{d}x = \int_{-a}^{0} f(x) \mathrm{d}x + \int_{0}^{a} f(x) \mathrm{d}x,$  对右边第一个积分作变量代换  $x = -t$ , 则有  $\mathrm{d}x = -\mathrm{d}t$ . 当  $x$  从  $-a$  变到 0 时,  $t$  由  $a$  递减到 0. 注意到  $f(x)$  在  $[-a, a]$  上是偶函数, 可得

$$
\int_ {- a} ^ {0} f (x) \mathrm {d} x = - \int_ {a} ^ {0} f (- t) \mathrm {d} t = \int_ {0} ^ {a} f (t) \mathrm {d} t = \int_ {0} ^ {a} f (x) \mathrm {d} x,
$$

所以

$$
\int_ {- a} ^ {a} f (x) \mathrm {d} x = 2 \int_ {0} ^ {a} f (x) \mathrm {d} x.
$$

类似地可以证明：若  $f(x)$  在  $[-a, a]$  上连续且为奇函数，则

$$
\int_ {- a} ^ {a} f (x) \mathrm {d} x = 0.
$$

利用上述结论, 常可简化偶函数或奇函数在对称于原点的区间上定积分的计算.

例5.5.7 计算  $\int_{-1}^{1}\frac{1 + \sin x}{1 + x^2}\mathrm{d}x.$

解  $\frac{1 + \sin x}{1 + x^2} = \frac{1}{1 + x^2} +\frac{\sin x}{1 + x^2}$  因为  $\frac{1}{1 + x^2}$  是偶函数，  $\frac{\sin x}{1 + x^2}$  是奇函数，所以

$$
\int_ {- 1} ^ {1} \frac {1 + \sin x}{1 + x ^ {2}} \mathrm {d} x = 2 \int_ {0} ^ {1} \frac {\mathrm {d} x}{1 + x ^ {2}} = 2 \arctan x \Big | _ {0} ^ {1} = \frac {\pi}{2}.
$$

例5.5.8 证明：若  $f(x)$  在  $[0,1]$  上连续，则

$$
\int_ {0} ^ {\frac {\pi}{2}} f (\sin x) \mathrm {d} x = \int_ {0} ^ {\frac {\pi}{2}} f (\cos x) \mathrm {d} x.
$$

证 设  $x = \frac{\pi}{2} - t$ , 则  $\mathrm{d}x = -\mathrm{d}t$ . 当  $x = 0$  时,  $t = \frac{\pi}{2}$ ;  $x = \frac{\pi}{2}$  时,  $t = 0$ . 于是

$$
\begin{array}{l} \int_ {0} ^ {\frac {\pi}{2}} f (\sin x) \mathrm {d} x = - \int_ {\frac {\pi}{2}} ^ {0} f \left[ \sin \left(\frac {\pi}{2} - t\right) \right] \mathrm {d} t \\ = \int_ {0} ^ {\frac {\pi}{2}} f (\cos t) d t = \int_ {0} ^ {\frac {\pi}{2}} f (\cos x) d x. \\ \end{array}
$$

由于在第一象限内  $\cos x = \sqrt{1 - \sin^2 x}, \sqrt{1 - \cos^2 x} = \sin x$ ，因此例 5.5.8 隐含着若被积函数为  $\sin x, \cos x$  的函数，则在 0 到  $\frac{\pi}{2}$  积分时， $\sin x$  和  $\cos x$  可以互换。这一结论有时会给计算带来方便。

例5.5.9 计算  $I = \int_{0}^{\frac{\pi}{2}}\frac{\sin^{3}x - \cos^{3}x}{2 - \sin x - \cos x}\mathrm{d}x.$

解 由例5.5.8可得  $I = \int_{0}^{\frac{\pi}{2}}\frac{\cos^{3}x - \sin^{3}x}{2 - \cos x - \sin x}\mathrm{d}x = -I,$  因而  $I = 0$

例5.5.10 计算  $I = \int_{0}^{\frac{\pi}{2}}\frac{\cos x}{\sin x + \cos x}\mathrm{d}x.$

解 因为  $I = \int_{0}^{\frac{\pi}{2}}\frac{\cos x}{\sin x + \cos x}\mathrm{d}x = \int_{0}^{\frac{\pi}{2}}\frac{\sin x}{\cos x + \sin x}\mathrm{d}x,$  所以

$$
\begin{array}{l} 2 I = \int_ {0} ^ {\frac {\pi}{2}} \frac {\cos x}{\sin x + \cos x} d x + \int_ {0} ^ {\frac {\pi}{2}} \frac {\sin x}{\cos x + \sin x} d x \\ = \int_ {0} ^ {\frac {\pi}{2}} \frac {\cos x + \sin x}{\sin x + \cos x} d x = \int_ {0} ^ {\frac {\pi}{2}} d x = \frac {\pi}{2}. \\ \end{array}
$$

故

$$
I = \frac {\pi}{4}.
$$

# 5.5.3 定积分的分部积分法

由不定积分的分部积分公式, 马上可得定积分的分部积分公式为

$$
\int_ {a} ^ {b} u (x) \mathrm {d} v (x) = [ u (x) v (x) ] \Big | _ {a} ^ {b} - \int_ {a} ^ {b} v (x) \mathrm {d} u (x). \tag {5.5.2}
$$

分部积分法的要点就是通过微分交换, 使得右边的积分比左边容易找到原函数.

例5.5.11 计算  $\int_0^2 x\mathrm{e}^x\mathrm{d}x$  和  $\int_0^{\frac{\pi}{2}}x^2\cos x\mathrm{d}x.$

解  $\int_0^2 x\mathrm{e}^x\mathrm{d}x = \int_0^2 x\mathrm{d}\mathrm{e}^x = x\mathrm{e}^x\Big|_0^2 -\int_0^2\mathrm{e}^x\mathrm{d}x$

$$
= 2 \mathrm {e} ^ {2} - \mathrm {e} ^ {x} \Big | _ {0} ^ {2} = \mathrm {e} ^ {2} + 1.
$$

请读者计算后一个积分.

例5.5.12 计算  $\int_{\frac{1}{\mathrm{e}}}^{\mathrm{e}}|\ln x|\mathrm{d}x$  和  $\int_{1}^{\mathrm{e}}x^{2}\ln x\mathrm{d}x.$

解  $\int_{\frac{1}{\mathrm{e}}}^{\mathrm{e}}|\ln x|\mathrm{d}x = -\int_{\frac{1}{\mathrm{e}}}^{\mathrm{l}}\ln x\mathrm{d}x + \int_{1}^{\mathrm{e}}\ln x\mathrm{d}x$

$$
\begin{array}{l} = - \left(x \ln x \Big | _ {\frac {1}{e}} ^ {1} - \int_ {\frac {1}{e}} ^ {1} d x\right) + x \ln x \Big | _ {1} ^ {e} - \int_ {1} ^ {e} d x \\ = - \frac {1}{\mathrm {e}} + \left(1 - \frac {1}{\mathrm {e}}\right) + \mathrm {e} - (\mathrm {e} - 1) = 2 - \frac {2}{\mathrm {e}}. \\ \end{array}
$$

请通过计算  $\int_{1}^{\mathrm{e}}x^{2}\ln x\mathrm{d}x$  ，找出含有对数函数的分部积分的规律

例5.5.13 设  $I_{n} = \int_{0}^{\frac{\pi}{2}}\sin^{n}x\mathrm{d}x,$  证明

$$
I _ {n} = \left\{ \begin{array}{l l} { \frac {n - 1}{n} \cdot \frac {n - 3 \cdots 3}{n - 2 \cdots 4} \cdot \frac {1}{2} \cdot \frac {\pi}{2},} & {n \text {为 正 偶 数},} \\ { \frac {n - 1}{n} \cdot \frac {n - 3 \cdots 4}{n - 2 \cdots 5} \cdot \frac {2}{3},} & {n \text {为 大 于} 1 \text {的 正 奇 数}.} \end{array} \right.
$$

证 当  $n \geqslant 2$  时，

$$
\begin{array}{l} I _ {n} = \int_ {0} ^ {\frac {\pi}{2}} \sin^ {n - 1} x \mathrm {d} (- \cos x) \\ = - (\sin^ {n - 1} x \cos x) \left| \begin{array}{l} \frac {\pi}{2} \\ 0 \end{array} + (n - 1) \int_ {0} ^ {\frac {\pi}{2}} \cos^ {2} x \sin^ {n - 2} x \mathrm {d} x \right. \\ = (n - 1) \int_ {0} ^ {\frac {\pi}{2}} (1 - \sin^ {2} x) \sin^ {n - 2} x d x \\ = (n - 1) \int_ {0} ^ {\frac {\pi}{2}} \sin^ {n - 2} x \mathrm {d} x - (n - 1) \int_ {0} ^ {\frac {\pi}{2}} \sin^ {n} x \mathrm {d} x \\ = (n - 1) I _ {n - 2} - (n - 1) I _ {n}, \\ \end{array}
$$

因此  $I_{n} = \frac{n - 1}{n} I_{n - 2}.$

由此递推公式可得

$$
I _ {n} = \frac {n - 1}{n} I _ {n - 2} = \frac {n - 1}{n} \frac {n - 3}{n - 2} I _ {n - 4} = \dots ,
$$

即

$$
I _ {n} = \left\{ \begin{array}{l l} { \frac {n - 1}{n} \cdot \frac {n - 3 \cdots 3}{n - 2 \cdots 4} \cdot \frac {1}{2} I _ {0},} & {n \text {为 正 偶 数},} \\ { \frac {n - 1}{n} \cdot \frac {n - 3 \cdots 4}{n - 2 \cdots 5} \cdot \frac {2}{3} I _ {1},} & {n \text {为 大 于} 1 \text {的 正 奇 数}.} \end{array} \right.
$$

而  $I_0 = \int_0^{\frac{\pi}{2}}\mathrm{d}x = \frac{\pi}{2},I_1 = \int_0^{\frac{\pi}{2}}\sin x\mathrm{d}x = 1,$  因此

$$
I _ {n} = \left\{ \begin{array}{l l} { \frac {n - 1}{n} \cdot \frac {n - 3 \cdots 3}{n - 2 \cdots 4} \cdot \frac {1}{2} \cdot \frac {\pi}{2},} & {n \text {为 正 偶 数},} \\ { \frac {n - 1}{n} \cdot \frac {n - 3 \cdots 4}{n - 2 \cdots 5} \cdot \frac {2}{3},} & {n \text {为 大 于} 1 \text {的 正 奇 数}.} \end{array} \right.
$$

由例5.5.8可得  $\int_0^{\frac{\pi}{2}}\sin^n x\mathrm{d}x = \int_0^{\frac{\pi}{2}}\cos^n x\mathrm{d}x,$  再利用本例结果马上可得

$$
\int_ {0} ^ {\frac {\pi}{2}} \sin^ {4} x \mathrm {d} x = \frac {3}{4} \frac {1}{2} \frac {\pi}{2} = \frac {3 \pi}{1 6};
$$

$$
\int_ {0} ^ {\frac {\pi}{2}} \cos^ {5} x \mathrm {d} x = \frac {4}{5} \frac {2}{3} = \frac {8}{1 5}.
$$

# 习题 5.5

1. 计算下列定积分：

(1)  $\int_{1}^{2}\left(x^{2} + \frac{1}{x^{4}}\right)\mathrm{d}x;$

(3)  $\int_0^1\frac{\mathrm{e}^x - \mathrm{e}^{-x}}{2}\mathrm{d}x;$

(5)  $\int_0^{2\pi}|\sin x|\mathrm{d}x;$

2. 计算下列定积分：

(1)  $\int_{-1}^{1}\frac{x}{5 - 4x}\mathrm{d}x;$

(3)  $\int_0^{\frac{\pi}{2}}\sin x\cos^3 x\mathrm{d}x;$

(5)  $\int_0^\pi (1 - \sin^3 x)\mathrm{d}x;$

(7)  $\int_0^\pi \sqrt{\sin^3x - \sin^5x}\mathrm{d}x;$

(2)  $\int_{-\frac{1}{2}}^{\frac{1}{2}}\frac{\mathrm{d}x}{\sqrt{1 - x^2}};$

(4)  $\int_0^2 |1 - x|\mathrm{d}x;$

(6)  $\int_0^2\max \left\{x,x^2\right\} \mathrm{d}x.$

(2)  $\int_{\underline{1}}^{\mathrm{e}}\frac{\ln^{2}x}{x}\mathrm{d}x;$

(4)  $\int_0^1\frac{1}{1 + \mathrm{e}^x}\mathrm{d}x;$

(6)  $\int_0^{\frac{\pi}{2}}\frac{\cos x}{1 + \sin^2x}\mathrm{d}x;$

(8)  $\int_0^{\sqrt{2}}\sqrt{2 - x^2}\mathrm{d}x;$

(9)  $\int_{1}^{\sqrt{3}}\frac{\mathrm{d}x}{x^{2}\sqrt{1 + x^{2}}};$

(10)  $\int_{\frac{1}{2}}^{1} \frac{\mathrm{d}x}{x \sqrt{1 - x^2}};$

(11)  $\int_{1}^{\mathrm{e}^{2}}\frac{\mathrm{d}x}{x\sqrt{1 + \ln x}};$

(12)  $\int_{\frac{3}{4}}^{1} \frac{\mathrm{d}x}{\sqrt{1 - x} - 1}$ ;

(13)  $\int_{-2}^{0}\frac{\mathrm{d}x}{x^2 + 2x + 2};$

(14)  $\int_{\frac{1}{4}}^{\frac{1}{2}}\frac{\arcsin\sqrt{x}}{\sqrt{x(1 - x)}}\mathrm{d}x;$

(15)  $\int_{a}^{2a}\frac{\sqrt{x^2 - a^2}}{x^4}\mathrm{d}x\quad (a > 0);$

(16)  $\int_0^{\ln 2}\sqrt{1 - \mathrm{e}^{-2x}}\mathrm{d}x;$

(17)  $\int_0^a\frac{\mathrm{d}x}{x + \sqrt{a^2 - x^2}} (a > 0).$

3. 利用函数的奇偶性计算下列积分：

(1)  $\int_{-2}^{2}x^{2}\ln \left(x + \sqrt{1 + x^{2}}\right)\mathrm{d}x;$

(2)  $\int_{-\frac{\pi}{2}}^{\frac{\pi}{2}}x^{2}\arctan x\mathrm{d}x;$

(3)  $\int_{-\frac{\pi}{2}}^{\frac{\pi}{2}} 4 \cos^4 x \, \mathrm{d}x$ ;

(4)  $\int_{-\frac{1}{2}}^{\frac{1}{2}}\frac{(\arcsin x)^2}{\sqrt{1 - x^2}}\mathrm{d}x.$

4. 设  $f(x)$  是在  $(- \infty, + \infty)$  上以  $T$  为周期的连续函数. 证明对任何实数  $a$  有

$$
\int_ {a} ^ {a + T} f (x) \mathrm {d} x = \int_ {0} ^ {T} f (x) \mathrm {d} x.
$$

5. 设  $f(x)$  在  $[a, b]$  上连续，证明： $\int_{a}^{b} f(x) \mathrm{d}x = \int_{a}^{b} f(a + b - x) \mathrm{d}x.$

6. 计算下列定积分：

(1)  $\int_0^1 x\mathrm{e}^{-x}\mathrm{d}x;$

(2)  $\int_0^{e - 1}x\ln (x + 1)\mathrm{d}x;$

(3)  $\int_0^{\frac{\pi}{2}}\mathrm{e}^{2x}\cos x\mathrm{d}x;$

(4)  $\int_{\frac{\pi}{4}}^{\frac{\pi}{3}} \frac{x}{\sin^2 x} \, \mathrm{d}x;$

(5)  $\int_0^1 x\arctan x\mathrm{d}x;$

(6)  $\int_0^\pi (x\sin x)^2\mathrm{d}x;$

(7)  $\int_{1}^{\mathrm{e}}\sin (\ln x)\mathrm{d}x;$

(8)  $\int_0^1\frac{\ln(1 + x)}{(2 - x)^2}\mathrm{d}x.$

7. 设  $f(x)$  在  $[a, b]$  上有二阶连续导数，又  $f(a) = f'(a) = 0$ ，证明

$$
\int_ {b} ^ {a} f (x) \mathrm {d} x = \frac {1}{2} \int_ {b} ^ {a} f ^ {\prime \prime} (x) (x - b) ^ {2} \mathrm {d} x.
$$

# 5.6 定积分的近似计算

利用牛顿-莱布尼茨公式，使计算定积分方便了很多，但首先要找到被积函数的原函数。而很多初等函数的原函数却不易求得，甚至不能用初等函数表示，如看似简单的积分  $\int_0^1\frac{\sin x}{x}\mathrm{d}x$  和  $\int_0^1\mathrm{e}^{-x^2}\mathrm{d}x$ 。另外，许多实际问题通常会归结为复杂的数

学模型, 这些模型的解析解一般很难求得, 而且在多数情况下也不需要知道解析解. 因此, 用数值计算的方法求定积分的近似值是解决这个问题的一个有效途径. 随着计算机运算能力的快速提高, 近似计算越来越受到关注. 下面介绍三种定积分近似计算的公式.

# 5.6.1 矩形法

矩形法与定积分定义类似, 将定积分对应的曲边梯形分成若干个窄的小曲边梯形, 以直边代替小曲边梯形的顶部曲边, 用小矩形代替小曲边梯形, 这些小矩形面积的和就是定积分的近似值 (图5.9).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/3637db1a9a2b7aecf717cf992a210904d15f58e7736e284e59e8348d1df9148e.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/989984371ee763c6c050b01bb7720f8d10f32d7d2e5bd6ac5116a34d7df36f4f.jpg)



图5.9


具体方法如下：

将积分区间  $[a,b]n$  等分，分点为

$$
a = x _ {0} <   x _ {1} <   \dots <   x _ {n - 1} <   x _ {n} = b,
$$

每个小区间长度为  $\Delta x = \frac{b - a}{n}$ . 设  $y_{i} = f(x_{i})$  ( $i = 1,2,\dots,n$ ) 是分点  $x_{i}$  的函数值，取小区间的左端点或右端点的函数值作为小矩形的高，这样  $n$  个小矩形的面积分别是  $y_{i-1}\Delta x$  或  $y_{i}\Delta x$  ( $i = 1,2,\dots,n$ ). 于是

$$
\begin{array}{l} \int_ {a} ^ {b} f (x) \mathrm {d} x \approx \sum_ {i = 1} ^ {n} y _ {i - 1} \Delta x = \Delta x \sum_ {i = 1} ^ {n} y _ {i - 1} \tag {5.6.1} \\ = \frac {b - a}{n} \left(y _ {0} + y _ {1} + \dots + y _ {n - 1}\right), \\ \end{array}
$$

或

$$
\int_ {a} ^ {b} f (x) \mathrm {d} x \approx \frac {b - a}{n} \left(y _ {1} + y _ {2} + \dots + y _ {n}\right). \tag {5.6.1'}
$$

公式(5.6.1)、  $(5.6.1^{\prime})$  都称为定积分的矩形近似公式

# 5.6.2 梯形法

如果在每个小区间  $[x_{i - 1}, x_i]$  上用小梯形面积  $\frac{\Delta x}{2} (y_{i - 1} + y_i)$  代替小曲边梯形面积, 就得到了定积分的梯形近似公式 (图5.10):

$$
\begin{array}{l} \int_ {a} ^ {b} f (x) \mathrm {d} x \approx \frac {\Delta x}{2} \sum_ {i = 1} ^ {n} \left(y _ {i - 1} + y _ {i}\right) \\ = \frac {b - a}{n} \left(\frac {y _ {0} + y _ {n}}{2} + y _ {1} + y _ {2} + \dots + y _ {n - 1}\right). \tag {5.6.2} \\ \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/eaae12110cbfeb6f8c844b26bab118d412f494b304391ff670c1f53e0b78ad96.jpg)



图5.10


梯形近似公式实际上是两个矩形公式 (5.6.1) 和  $(5.6.1^{\prime})$  的平均值, 所以比矩形公式更精确一些.

例5.6.1 用矩形法和梯形法计算定积分  $\int_0^1\mathrm{e}^{-x^2}\mathrm{d}x$  的近似值（取  $n = 10$ ）

解 将  $[0,1]$  分成 10 等分，分点为  $x_{i} = \frac{i}{10} (i = 1,2,\dots ,10)$ . 小区间长度  $\Delta x = \frac{1}{10}$ ，分点的函数值  $y_{i} = \mathrm{e}^{-x_{i}^{2}} (i = 1,2,\dots ,n)$ . 用计算器计算可得

$$
\begin{array}{l} y _ {0} = 1. 0 0 0 0 0, \quad y _ {1} = 0. 9 9 0 0 5, \quad y _ {2} = 0. 9 6 0 7 9, \quad y _ {3} = 0. 9 1 3 9 3, \\ y _ {4} = 0. 8 5 2 1 4, \quad y _ {5} = 0. 7 7 8 8 0, \quad y _ {6} = 0. 6 9 7 6 8, \quad y _ {7} = 0. 6 1 2 6 3, \\ y _ {8} = 0. 5 2 7 2 9, \quad y _ {9} = 0. 4 4 4 8 6, \quad y _ {1 0} = 0. 3 6 7 8 8. \\ \end{array}
$$

由公式 (5.6.1) 得

$$
\int_ {0} ^ {1} \mathrm {e} ^ {- x ^ {2}} \mathrm {d} x \approx \frac {1}{1 0} (y _ {0} + y _ {1} + \dots + y _ {9}) \approx 0. 7 7 7 8 2.
$$

由公式  $(5.6.1^{\prime})$  得

$$
\int_ {0} ^ {1} \mathrm {e} ^ {- x ^ {2}} \mathrm {d} x \approx \frac {1}{1 0} (y _ {1} + y _ {2} + \dots + y _ {1 0}) \approx 0. 7 1 4 6 1.
$$

求上面两式的平均值，得梯形公式的近似值为

$$
\int_ {0} ^ {1} \mathrm {e} ^ {- x ^ {2}} \mathrm {d} x \approx \frac {1}{2} (0. 7 7 7 8 2 + 0. 7 1 4 6 1) \approx 0. 7 4 6 2 1.
$$

如果在矩形公式中不是用端点函数值作为矩形的高，而是用小区间的中点作为小区间的高，计算精度将大大提高.设  $\bar{x}_i = \frac{x_{i - 1} + x_i}{2}$ $(i = 1,2,\dots ,n)$  ，则

$$
\int_ {0} ^ {1} f (x) \mathrm {d} x = \Delta x \sum_ {i = 1} ^ {n} f (\bar {x} _ {i}). \tag {5.6.3}
$$

关于梯形公式和矩形中点公式的计算精度, 有下面的定理

定理5.6.1 设  $x \in [a, b]$  时，有  $|f''(x)| \leqslant K$ 。用  $E_T$  和  $E_M$  分别表示梯形公式和矩形中点公式的绝对误差限，则有估计式

$$
\left| E _ {T} \right| \leqslant \frac {K (b - a) ^ {3}}{1 2 n ^ {2}}, \quad \left| E _ {M} \right| \leqslant \frac {K (b - a) ^ {3}}{2 4 n ^ {2}}.
$$

可见, 矩形中点公式的精度要高于梯形公式. 下面用中点公式计算  $\int_0^1\mathrm{e}^{-x^2}\mathrm{d}x$

$$
\begin{array}{l} \int_ {0} ^ {1} \mathrm {e} ^ {- x ^ {2}} \mathrm {d} x \approx \frac {1}{1 0} \left(\mathrm {e} ^ {- 0. 0 5 ^ {2}} + \mathrm {e} ^ {- 0. 1 5 ^ {2}} + \mathrm {e} ^ {- 0. 2 5 ^ {2}} + \mathrm {e} ^ {- 0. 3 5 ^ {2}} + \mathrm {e} ^ {- 0. 4 5 ^ {2}} \right. \\ + \mathrm {e} ^ {- 0. 5 5 ^ {2}} + \mathrm {e} ^ {- 0. 6 5 ^ {2}} + \mathrm {e} ^ {- 0. 7 5 ^ {2}} + \mathrm {e} ^ {- 0. 8 5 ^ {2}} + \mathrm {e} ^ {- 0. 9 5 ^ {2}}) \\ = 0. 1 \times (0. 9 9 7 5 0 + 0. 9 7 7 7 5 + 0. 9 3 9 4 1 + 0. 8 8 4 7 1 + 0. 8 1 6 6 9 \\ + 0. 7 3 8 9 7 + 0. 6 5 5 4 1 + 0. 5 6 9 7 8 + 0. 4 8 5 5 4 + 0. 4 0 5 5 5) \\ \approx 0. 7 4 7 1 3. \\ \end{array}
$$

由于  $\left(\mathrm{e}^{-x^2}\right)'' = (4x^2 - 2)\mathrm{e}^{-x^2}$ , 当  $x \in [0,1]$  时,  $0 \leqslant x^2 \leqslant 1$ . 因此

$$
0 \leqslant \left| (4 x ^ {2} - 2) e ^ {- x ^ {2}} \right| \leqslant 2.
$$

根据定理5.6.1, 取  $K = 2$ , 得到绝对误差限

$$
\left| E _ {M} \right| \leqslant \frac {2 (1 - 0) ^ {3}}{2 4 \times 1 0 ^ {2}} \approx 0. 0 0 0 8 3.
$$

而梯形公式的绝对误差限为

$$
\left| E _ {T} \right| \leqslant \frac {2 (1 - 0) ^ {3}}{1 2 \times 1 0 ^ {2}} \approx 0. 0 0 1 6 7.
$$

# 5.6.3 抛物线法

上面的所有近似公式都是用直线代替曲线进行近似计算, 计算精度不可能很高. 虽然现在计算机运算速度已经很高, 但是提高近似公式的精度仍然很有必要. 因为对于计算速度, 无论怎么快都不过分.

下面简单介绍用抛物线取代曲边梯形的曲边而得到的近似计算公式, 这个公式称为辛普森 (Simpson,1710~1761) 公式.

将区间  $[a, b]$  分成  $2n$  等分 (一定要偶数), 分点为

$$
a = x _ {0} <   x _ {1} <   x _ {2} <   \dots <   x _ {2 n - 1} <   x _ {2 n} = b.
$$

与分点对应的函数值为  $y_0, y_1, y_2, \dots, y_{2n}$ . 现在用抛物线替代曲边梯形的曲边，进行近似计算. 抛物线是二次曲线，因此可以用三个点确定一条抛物线. 对于相邻的两个小区间，如  $[x_0, x_1], [x_1, x_2]$  上的曲边  $f(x)$ ，用过三点  $(x_0, y_0), (x_1, y_1), (x_2, y_2)$  的抛物线替代. 由于抛物线的定积分很容易计算，所以这个替代是可行的. 下面省略推导过程，直接给出抛物线的近似计算公式：

$$
\begin{array}{l} \int_ {a} ^ {b} f (x) \mathrm {d} x \approx \frac {b - a}{6 n} \sum_ {i = 1} ^ {n} \left(y _ {2 i - 2} + 4 y _ {2 i - 1} + y _ {2 i}\right) \\ = \frac {b - a}{6 n} \left[ y _ {0} + y _ {2 n} + 2 \left(y _ {2} + y _ {4} + \dots + y _ {2 n - 2}\right) \right. \tag {5.6.4} \\ + 4 \left(y _ {1} + y _ {3} + \dots + y _ {2 n - 1}\right) ]. \\ \end{array}
$$

例5.6.2 用抛物线近似公式计算  $\int_0^1\mathrm{e}^{-x^2}\mathrm{d}x$  (取  $2n = 10$

解 根据公式(5.6.4)，有

$$
\begin{array}{l} \int_ {0} ^ {1} \mathrm {e} ^ {- x ^ {2}} \mathrm {d} x \approx \frac {1}{3 \times 1 0} [ y _ {0} + y _ {1 0} + 2 (y _ {2} + y _ {4} + y _ {6} + y _ {8}) \\ \left. + 4 \left(y _ {1} + y _ {3} + y _ {5} + y _ {7} + y _ {9}\right) \right] \\ = \frac {1}{3 0} (1. 3 6 7 8 8 + 2 \times 3. 0 3 7 9 0 + 4 \times 3. 7 4 0 2 7) \\ = 0. 7 4 6 8 3. \\ \end{array}
$$

定理5.6.2 设在区间  $[a,b]$  上, 有  $|f^{(4)}(x)|\leqslant K$  ，用  $E_{S}$  表示抛物线公式的绝对误差，则

$$
\left| E _ {S} \right| \leqslant \frac {K (b - a) ^ {5}}{1 8 0 n ^ {4}}.
$$

注上面四个近似计算公式可以用来计算那些难以求得原函数的定积分，甚至都不必知道被积函数的表达式，只要知道在一系列等距离点上的函数值即可。这在应用时是很有用的，如当我们知道了某河床截面上若干个等距离点的深度，就可以求出河床的截面积，以此计算出河床的最大流量。所以定积分的近似计算公式很有实用价值。

# 习题 5.6

1. 根据  $\int_{1}^{2}\frac{\mathrm{d}x}{x} = \ln 2$  ，利用定积分的梯形和矩形中点的近似计算公式，求  $\ln 2$  的值（取  $n = 10$  ，精确到小数后4位).

2. 已知  $\int_0^1\frac{\mathrm{d}x}{1 + x^2} = \frac{\pi}{4}$ , 用梯形公式和抛物线公式估计  $\pi$  的近似值 (取  $n = 10$ ).

3. 某河床的横断面的数据如图 5.11 所示, 请根据图示的尺寸用梯形法计算出断面的面积.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/4b678582911c4505ec7ff4655635d24eb10c3894daca6f3aa411d359949593e1.jpg)



图5.11


# 5.7 广义积分

回想一下定积分的定义, 首先要求积分区间有限, 被积函数有界. 这是因为积分和的介点是任意取的, 如果积分区间无限或函数无界, 就会造成积分和不存在. 但是, 为了解决某些问题, 有时不得不考察无限区间上的积分或无界函数的积分. 而且, 从几何意义上考虑, 即便积分区间无限或被积函数无界, 如果被积函数围成的曲边梯形的面积有确定的值, 也应该有适当的方法去解决这个问题, 这便是下面要讨论的广义积分.

# 5.7.1 无限区间上的广义积分

定义5.7.1 设函数  $f(x)$  在  $[a, +\infty)$  上有定义，且对任意  $A$  ( $A > a$ ),  $f(x)$  在  $[a, A]$  上可积。若极限

$$
\lim  _ {A \rightarrow + \infty} \int_ {a} ^ {A} f (x) \mathrm {d} x = I \tag {5.7.1}
$$

存在, 则称极限  $I$  为函数  $f(x)$  在无穷区间  $[a, +\infty)$  上的广义积分, 记作  $\int_{a}^{+\infty} f(x) \mathrm{d}x$ , 即

$$
\int_ {a} ^ {+ \infty} f (x) \mathrm {d} x = \lim  _ {A \rightarrow + \infty} \int_ {a} ^ {A} f (x) \mathrm {d} x.
$$

此时也称广义积分  $\int_{a}^{+\infty} f(x) \mathrm{d}x$  收敛。若极限 (5.7.1) 不存在，则称广义积分  $\int_{a}^{+\infty} f(x) \mathrm{d}x$  发散。

类似地, 设函数  $f(x)$  在  $(- \infty, a]$  上有定义, 且对任意  $A (A < a)$ ,  $f(x)$  在  $[A, a]$  上可积. 若极限

$$
\lim  _ {A \rightarrow - \infty} \int_ {A} ^ {a} f (x) \mathrm {d} x = I \tag {5.7.2}
$$

存在, 则称极限  $I$  为函数  $f(x)$  在无穷区间  $(-\infty, a]$  上的广义积分, 记作  $\int_{-\infty}^{a} f(x) \mathrm{d}x$ , 即

$$
\int_ {- \infty} ^ {a} f (x) \mathrm {d} x = \lim  _ {A \rightarrow - \infty} \int_ {A} ^ {a} f (x) \mathrm {d} x.
$$

此时也称广义积分  $\int_{-\infty}^{a}f(x)\mathrm{d}x$  收敛．若极限(5.7.2）不存在，则称广义积分 $\int_{-\infty}^{a}f(x)\mathrm{d}x$  发散.

对于在  $(- \infty, + \infty)$  上的广义积分  $\int_{-\infty}^{+\infty} f(x) \mathrm{d}x$ ，其收敛性这样定义：对某一确定的  $a$ ，若广义积分  $\int_{-\infty}^{a} f(x) \mathrm{d}x$  与  $\int_{a}^{+\infty} f(x) \mathrm{d}x$  都收敛，则称广义积分  $\int_{-\infty}^{+\infty} f(x) \mathrm{d}x$

收敛, 且

$$
\int_ {- \infty} ^ {+ \infty} f (x) \mathrm {d} x = \int_ {- \infty} ^ {a} f (x) \mathrm {d} x + \int_ {a} ^ {+ \infty} f (x) \mathrm {d} x.
$$

否则 (即广义积分  $\int_{-\infty}^{a} f(x) \mathrm{d}x$  与  $\int_{a}^{+\infty} f(x) \mathrm{d}x$  中至少有一个发散), 则称广义积分  $\int_{-\infty}^{+\infty} f(x) \mathrm{d}x$  发散.

上述广义积分统称为无限区间上的广义积分. 由定义5.7.1, 计算无限区间积分时, 一般应先在有限区间上计算定积分, 然后再取极限. 为方便起见, 这两个步骤可以简写成

$$
\int_ {a} ^ {+ \infty} f (x) \mathrm {d} x = F (x) \Big | _ {a} ^ {+ \infty} = F (+ \infty) - F (a),
$$

其中  $F(+\infty)$  应理解为极限  $\lim_{A\to +\infty}F(A)$

例5.7.1 计算广义积分  $\int_0^{+\infty}x\mathrm{e}^{-x^2}\mathrm{d}x.$

解  $\int_0^{+\infty}x\mathrm{e}^{-x^2}\mathrm{d}x = -\frac{1}{2}\int_0^{+\infty}\mathrm{e}^{-x^2}\mathrm{d}(-x^2) = -\frac{1}{2}\mathrm{e}^{-x^2}\bigg|_0^{+\infty} = 0 - \left(-\frac{1}{2}\right) = \frac{1}{2}.$

例5.7.2 计算广义积分  $\int_{-\infty}^{+\infty}\frac{\mathrm{d}x}{x^2 + 4x + 9}.$

解  $\int_{-\infty}^{+\infty}\frac{\mathrm{d}x}{x^2 + 4x + 9} = \int_{-\infty}^{0}\frac{\mathrm{d}x}{(x + 2)^2 + 5} +\int_{0}^{+\infty}\frac{\mathrm{d}x}{(x + 2)^2 + 5}$

$$
\begin{array}{l} = \frac {1}{\sqrt {5}} \arctan \left. \frac {x + 2}{\sqrt {5}} \right| _ {- \infty} ^ {0} + \frac {1}{\sqrt {5}} \arctan \left. \frac {x + 2}{\sqrt {5}} \right| _ {0} ^ {+ \infty} \\ = \frac {1}{\sqrt {5}} \arctan \frac {2}{\sqrt {5}} - \left(- \frac {\pi}{2 \sqrt {5}}\right) + \frac {\pi}{2 \sqrt {5}} - \frac {1}{\sqrt {5}} \arctan \frac {2}{\sqrt {5}} \\ = \frac {\pi}{\sqrt {5}}. \\ \end{array}
$$

例5.7.3 讨论广义积分  $\int_{a}^{+\infty}\frac{\mathrm{d}x}{x^p} (a > 0)$  的敛散性

解 当  $p \neq 1$  时，

$$
\int_ {a} ^ {+ \infty} \frac {\mathrm {d} x}{x ^ {p}} = \left. \frac {x ^ {1 - p}}{1 - p} \right| _ {a} ^ {+ \infty} = \left\{ \begin{array}{l l} + \infty , & p <   1, \\ - \frac {a ^ {1 - p}}{1 - p}, & p > 1; \end{array} \right.
$$

当  $p = 1$  时，

$$
\int_ {a} ^ {+ \infty} \frac {\mathrm {d} x}{x} = \ln x \Big | _ {a} ^ {+ \infty} = + \infty .
$$

故当  $p > 1$  时, 广义积分  $\int_{a}^{+\infty}\frac{\mathrm{d}x}{x^p}$  收敛, 其值为  $\frac{a^{1 - p}}{p - 1}$ ; 当  $p \leqslant 1$  时, 广义积分  $\int_{a}^{+\infty}\frac{\mathrm{d}x}{x^p}$  发散.

# 5.7.2 无界函数的广义积分

定义5.7.2 设  $\lim_{x\to b^{-}}f(x) = \infty$  (或  $\lim_{x\to a^{+}}f(x) = \infty$ ), 对任意小的正数  $\varepsilon, f(x)$  在  $[a,b - \varepsilon]$  (或在  $[a + \varepsilon,b]$ ) 上可积. 若极限

$$
\lim  _ {\varepsilon \rightarrow 0 ^ {+}} \int_ {a} ^ {b - \varepsilon} f (x) \mathrm {d} x = I \quad (\text {或} \lim  _ {\varepsilon \rightarrow 0 ^ {+}} \int_ {a + \varepsilon} ^ {b} f (x) \mathrm {d} x = I) \tag {5.7.3}
$$

存在, 则称极限  $I$  为无界函数  $f(x)$  在区间  $[a,b)$  (或  $(a,b]$ ) 上的广义积分, 记为  $I = \int_{a}^{b} f(x) \mathrm{d}x$ . 此时也称广义积分  $\int_{a}^{b} f(x) \mathrm{d}x$  收敛.

若极限(5.7.3)不存在, 则称广义积分  $\int_{a}^{b}f(x)\mathrm{d}x$  发散

设  $c$  是区间  $[a, b]$  内的一点，且  $\lim_{x \to c} f(x) = \infty$ 。如果广义积分  $\int_{a}^{c} f(x) \mathrm{d}x$  与  $\int_{c}^{b} f(x) \mathrm{d}x$  都收敛，则称广义积分  $\int_{a}^{b} f(x) \mathrm{d}x$  收敛，且

$$
\int_ {a} ^ {b} f (x) \mathrm {d} x = \int_ {a} ^ {c} f (x) \mathrm {d} x + \int_ {c} ^ {b} f (x) \mathrm {d} x.
$$

若广义积分  $\int_{a}^{c}f(x)\mathrm{d}x$  与  $\int_c^b f(x)\mathrm{d}x$  中至少有一个发散, 则称广义积分  $\int_{a}^{b}f(x)\mathrm{d}x$  发散.

当  $\lim_{x\to b^{-}}f(x) = \infty$  (或  $\lim_{x\to a^{+}}f(x) = \infty)$  时，广义积分  $\int_{a}^{b}f(x)\mathrm{d}x = \lim_{\varepsilon \to 0^{+}}F(x)\Big|_{a}^{b - \varepsilon}$  （或  $\lim_{\varepsilon \to 0^{+}}F(x)\Big|_{a + \varepsilon}^{b}$  ）也可写成

$$
\int_ {a} ^ {b} f (x) \mathrm {d} x = F (x) \Big | _ {a} ^ {b}.
$$

这时用  $b$  (或  $a$ ) 代入  $F(x)$  可能无意义, 应理解为  $\lim_{x \to b^{-}} F(x)$  (或  $\lim_{x \to a^{+}} F(x)$ ).

例5.7.4 计算  $\int_0^1\ln x\mathrm{d}x.$

解  $\int_0^1\ln x\mathrm{d}x = x\ln x\Big|_0^1 -\int_0^1\mathrm{d}x = 0 - 0 - 1 = -1.$

例5.7.5 计算  $\int_{-1}^{1}\frac{\mathrm{d}x}{x^2}.$

解 因为  $\lim_{x\to 0}\frac{1}{x^2} = \infty$  ，所以  $\int_{-1}^{1}\frac{1}{x^2}\mathrm{d}x = \int_{-1}^{0}\frac{\mathrm{d}x}{x^2} +\int_{0}^{1}\frac{\mathrm{d}x}{x^2}$  而

$$
\int_ {0} ^ {1} \frac {\mathrm {d} x}{x ^ {2}} = - \frac {1}{x} \Big | _ {0} ^ {1} = + \infty ,
$$

所以原广义积分发散

在例5.7.5中，若忽略了  $x = 0$  是被积函数的无穷间断点就会得到以下错误结论：

$$
\int_ {- 1} ^ {1} \frac {\mathrm {d} x}{x ^ {2}} = - \frac {1}{x} \Big | _ {- 1} ^ {1} = - 2.
$$

由于无界函数的广义积分与定积分形式上完全一致, 因此, 在计算有限区间积分时应注意被积函数是否有界. 如果错把这类广义积分当定积分计算, 就可能得出错误的结论. 一般来说, 若在被积区间内有被积函数的无穷间断点, 应该用无穷间断点将原积分区间分割成若干个小区间, 然后再对每个小区间进行积分. 也就是说积分时, 无穷间断点应为被积区间的端点.

例5.7.6 讨论广义积分  $\int_0^1\frac{\mathrm{d}x}{x^p}$  的敛散性

解 当  $p = 1$  时，

$$
\int_ {0} ^ {1} \frac {\mathrm {d} x}{x} = \ln x \Big | _ {0} ^ {1} = + \infty ;
$$

当  $p < 1$  时，

$$
\int_ {0} ^ {1} \frac {1}{x ^ {p}} \mathrm {d} x = \left. \frac {x ^ {1 - p}}{1 - p} \right| _ {0} ^ {1} = \frac {1}{1 - p};
$$

当  $p > 1$  时，

$$
\int_ {0} ^ {1} \frac {1}{x ^ {p}} \mathrm {d} x = \left. \frac {x ^ {1 - p}}{1 - p} \right| _ {0} ^ {1} = + \infty .
$$

因此当  $p < 1$  时, 广义积分  $\int_0^1\frac{\mathrm{d}x}{x^p}$  收敛, 其值为  $\frac{1}{1 - p}$ ; 当  $p \geqslant 1$  时, 广义积分  $\int_0^1\frac{\mathrm{d}x}{x^p}$  发散.

请读者将例5.7.6与例5.7.3进行比较，记住这个规律

# 习题 5.7

1. 判断下列广义积分的敛散性. 若收敛, 则求其值:

(1)  $\int_{1}^{+\infty}\mathrm{e}^{x}\mathrm{d}x;$

(2)  $\int_0^{+\infty}x\mathrm{e}^{-x}\mathrm{d}x;$

(3)  $\int_{-\infty}^{+\infty}\frac{\mathrm{d}x}{\mathrm{e}^x + \mathrm{e}^{-x}};$

(4)  $\int_0^{+\infty}\frac{\sin x}{\mathrm{e}^x}\mathrm{d}x;$

(5)  $\int_{-\infty}^{+\infty}\frac{\mathrm{d}x}{x^2 + 2x + 2};$

(6)  $\int_0^{+\infty}\mathrm{e}^{-\sqrt{x}}\mathrm{d}x;$

(7)  $\int_{-1}^{1}\frac{1}{\sqrt{1 - x^2}}\mathrm{d}x;$

(8)  $\int_0^1\frac{x\mathrm{d}x}{\sqrt{1 - x^2}};$

(9)  $\int_{1}^{2}\frac{x\mathrm{d}x}{\sqrt{x - 1}};$

(10)  $\int_{1}^{\mathrm{e}}\frac{\mathrm{d}x}{x\sqrt{1 - (\ln x)^2}};$

(11)  $\int_{-3}^{2}\frac{\mathrm{d}x}{x^2};$

(12)  $\int_0^2\frac{\mathrm{d}x}{(1 - x)^3}.$

2. 当  $k$  为何值时, 广义积分  $\int_{2}^{+\infty} \frac{\mathrm{d}x}{x(\ln x)^{k}}$  收敛? 当  $k$  为何值时, 广义积分发散?

3. 设  $\int_{1}^{+\infty}\frac{(b - a)x + a}{2x^2 + ax}\mathrm{d}x = 0,$  求常数  $a,b$  的值

# 第5章总练习题

1. 求下列不定积分：

(1)  $\int \frac{1}{x^2} \mathrm{e}^{\frac{1}{x}} \, \mathrm{d}x$ ;

(3)  $\int \frac{x}{(1 + x^2)^{3/2} \mathrm{d}x}$ ;

(5)  $\int \frac{1}{(1 + x^2)\arctan x}\mathrm{d}x;$

(7)  $\int \tan^4 x\mathrm{d}x;$

(9)  $\int \frac{\sin x\cos x}{1 + \sin^4x}\mathrm{d}x;$

(11)  $\int \frac{1}{\sin 2x\cos x}\mathrm{d}x;$

(13)  $\int \frac{\mathrm{d}x}{\sin^2 x \cos x}$ ;

(15)  $\int \frac{1 + \tan x}{\sin 2x}\mathrm{d}x;$

(17)  $\int \frac{\arctan\sqrt{x}}{\sqrt{x}(1 + x)}\mathrm{d}x;$

(19)  $\int \frac{\mathrm{d}x}{(a^2 - x^2)^{5/2}}$ ;

(21)  $\int \frac{\sqrt{x^2 + a^2}}{x^2} \mathrm{d}x$ ;

(23)  $\int \frac{\mathrm{d}x}{x(x^6 + 4)};$

(25)  $\int (x\sin x)^{2}\mathrm{d}x;$

(27)  $\int \sqrt{1 - x^2} \arcsin x \, \mathrm{d}x$ ;

(29)  $\int \frac{x\mathrm{e}^x}{(1 + \mathrm{e}^x)^2}\mathrm{d}x;$

(31)  $\int \frac{\ln x}{(1 + x^2)^{3/2}} \, \mathrm{d}x$ ;

(33)  $\int \frac{1}{x(x^{10} + 1)^2}\mathrm{d}x;$

(2)  $\int \frac{x}{(1 - x)^3} \, \mathrm{d}x$ ;

(4)  $\int \frac{(\ln x + 1)^2}{x} \, \mathrm{d}x$ ;

(6)  $\int \frac{1 + \cos x}{x + \sin x} \mathrm{d}x$ ;

(8)  $\int \sec^4 x\mathrm{d}x;$

(10)  $\int \frac{\cos 2x\mathrm{d}x}{1 + \sin x\cos x};$

(12)  $\int \frac{1 - \sin x}{1 + \sin x} \, \mathrm{d}x$ ;

(14)  $\int \frac{\sin^2 x}{(x \cos x - \sin x)^2} \, \mathrm{d}x;$

(16)  $\int \frac{\ln(x + 1) - \ln x}{x(x + 1)}\mathrm{d}x;$

(18)  $\int \frac{1 + \ln x}{(x\ln x)^2}\mathrm{d}x;$

(20)  $\int \frac{\mathrm{d}x}{x + \sqrt{1 - x^2}};$

(22)  $\int \frac{1}{x^2\sqrt{x^2 - a^2}}\mathrm{d}x;$

(24)  $\int \frac{\mathrm{d}x}{x\sqrt{1 - x^4}};$

(26)  $\int \mathrm{e}^{2x} (\tan x + 1)^2 \, \mathrm{d}x$ ;

(28)  $\int \frac{\arctan\mathrm{e}^x}{\mathrm{e}^{2x}}\mathrm{d}x;$

(30)  $\int \ln^2\left(x + \sqrt{1 + x^2}\right)\mathrm{d}x;$

(32)  $\int \frac{x^{11}}{x^8 + 3x^4 + 2}\mathrm{d}x;$

(34)  $\int \frac{1}{x}\sqrt{\frac{x + 1}{x - 1}}\mathrm{d}x;$

(35)  $\int \frac{1}{1 + \sqrt{x} + \sqrt{1 + x}}\mathrm{d}x;$

(36)  $\int \sqrt{\frac{\mathrm{e}^x - 1}{\mathrm{e}^x + 1}}\mathrm{d}x.$

2. 设  $f(x)$  的一个原函数为  $\frac{\sin x}{x}$ ，求  $\int xf'(2x)\mathrm{d}x$ .

3. 设  $f(x) = \mathrm{e}^{-x}$ ，求  $\int \frac{f'(\ln x)}{x} \, \mathrm{d}x$ .

4. 设  $f(x^{2} - 1) = \ln \frac{x^{2}}{x^{2} - 2}$ ，且  $f(\varphi(x)) = \ln x$ ，求  $\int \varphi(x) \, \mathrm{d}x$ .

5. 设  $f'(\ln x) = (x + 1)\ln x$ ，求  $f(x)$

6. 设  $\int f'(\sqrt{x}) \mathrm{d}x = x(\mathrm{e}^{\sqrt{x}} + 1) + C,$  求  $f(x)$ .

7. 计算下列极限：

(1)  $\lim_{n\to \infty}\frac{1}{n}\sum_{i = 1}^{n}\sqrt{1 + \frac{i}{n}};$

(2)  $\lim_{n\to \infty}\sum_{i = 1}^{n}\frac{e^{\frac{i}{n}}}{n + ne^{\frac{2i}{n}}};$

(3)  $\lim_{n\to \infty}\frac{1}{n}\left[\sqrt{1 + \cos{\frac{\pi}{n}}} +\sqrt{1 + \cos{\frac{2\pi}{n}}} +\dots +\sqrt{1 + \cos{\frac{n\pi}{n}}}\right]$ ;

(4)  $\lim_{n\to \infty}\left[\frac{\sin\frac{\pi}{n}}{n + 1} +\frac{\sin\frac{2\pi}{n}}{n + \frac{1}{2}} +\dots +\frac{\sin\frac{n\pi}{n}}{n + \frac{1}{n}}\right].$

8. 求  $\frac{\mathrm{d}}{\mathrm{d}x}\int_{0}^{x}\sin (x - t)^{2}\mathrm{d}t.$

9. 设  $f(x)$  连续, 求  $\frac{\mathrm{d}}{\mathrm{d}x}\int_{0}^{x}tf(x^{2} - t^{2})\mathrm{d}t$ .

10. 求  $\frac{\mathrm{d}}{\mathrm{d}x}\int_{x^2}^0 x\cos t^2\mathrm{d}t.$

11. 设  $f(x)$  连续,  $\varphi(x) = \int_{0}^{1} f(xt) \, \mathrm{d}t$ , 且  $\lim_{x \to 0} \frac{f(x)}{x} = A$ . 求  $\varphi'(x)$ , 并讨论  $\varphi'(x)$  在  $x = 0$  的连续性.

12. 求下列定积分：

(1)  $\int_0^1\sqrt{2x - x^2}\mathrm{d}x;$

(2)  $\int_0^{\frac{\pi}{4}}\frac{x}{1 + \cos 2x}\mathrm{d}x;$

(3)  $\int_0^1 x(1 - x^4)^{\frac{3}{2}}\mathrm{d}x;$

(4)  $\int_{-1}^{1}\left(x + \sqrt{1 - x^2}\right)^2\mathrm{d}x;$

(5)  $\int_{1}^{3}f(x - 2)\mathrm{d}x$  ，其中  $f(x) = \left\{ \begin{array}{ll}1 + x^2, & x\leqslant 0,\\ \mathrm{e}^{-x}, & x > 0; \end{array} \right.$

(6)  $\int_{-2}^{2}\max \{1,x^2\} \mathrm{d}x;$

(7)  $\int_0^\pi f(x)\mathrm{d}x$  ，其中  $f(x) = \int_0^x\frac{\sin t}{\pi - t}\mathrm{d}t.$

13. 设  $f(x)$  在区间  $[0, 1]$  上连续，在  $(0, 1)$  内可导，且  $3\int_{2/3}^{1} f(x) \mathrm{d}x = f(0)$ . 证明在  $(0, 1)$  内存在一点  $c$ ，使得  $f'(c) = 0$ .

14. 设  $f(x)$  在区间  $[0, 1]$  上连续且递减, 证明当  $0 < \lambda < 1$  时,  $\int_{0}^{\lambda} f(x) \mathrm{d}x \geqslant \lambda \int_{0}^{1} f(x) \mathrm{d}x$ .

15. 设  $S(x) = \int_0^x |\cos t|\mathrm{d}t,$

(1) 当  $n$  为正整数且  $n\pi \leqslant x < (n + 1)\pi$  时, 证明  $2n \leqslant S(x) \leqslant 2(n + 1)$ ;

(2) 求  $\lim_{x \to \infty} \frac{S(x)}{x}$ .

16. 设  $f(x)$  在  $[0, \pi]$  上可导，且  $\int_0^\pi f(x) \mathrm{d}x = \int_0^\pi f(x) \cos x \mathrm{d}x = 0$ ，证明在  $(0, \pi)$  内至少存在一点  $\xi, f'(\xi) = 0$ .

17. 计算下列广义积分：

(1)  $\int_0^{+\infty}\frac{\mathrm{d}x}{x^2 + 4x + 8};$

(2)  $\int_{2}^{+\infty}\frac{\mathrm{d}x}{(x + 7)\sqrt{x - 2}};$

(3)  $\int_{1}^{+\infty}\frac{\arctan x}{x^2}\mathrm{d}x;$

(4)  $\int_{1}^{\mathrm{e}}\frac{1}{x\sqrt{\ln x}}\mathrm{d}x;$

(5)  $\int_{1 / 2}^{3 / 2}\frac{\mathrm{d}x}{\sqrt{|x - x^2|}}.$

# 第6章 定积分的应用

# 6.1 微元法

很多实际问题可以归结为定积分问题

特殊情况下, 所求量  $F$  是与一个变量  $\pmb{x}$  的变化范围有正比关系的量, 即  $F$  的值为某常数乘以  $\pmb{x}$  的变化范围, 如等高矩形面积为高乘以底边的长度. 物体在恒力作用下作直线运动, 当力与运动方向一致时, 恒力对物体做的功就是该恒力乘以物体所走过的路程. 但在大多数情况下  $F$  与  $\pmb{x}$  不满足恒定的正比例关系, 这个比例系数往往会随  $\pmb{x}$  的变化而变化, 是  $\pmb{x}$  的一个函数  $f(x)$ . 如果  $f(x)$  是连续函数, 那么当  $\pmb{x}$  变化很小的时候,  $f(x)$  的变化也很小, 这时可近似地将  $f(x)$  看成常数. 若  $\pmb{x}$  的变化范围为  $[x, x + \mathrm{d}x]$ , 则所求量  $\pmb{F}$  在  $\pmb{x}$  这一变化范围内变化的近似值就是

$$
\mathrm {d} F (x) = f (x) \mathrm {d} x,
$$

我们称其为所求量  $F$  的微元

微元的一个好处是在一个极小的局部范围内, 将有关变量的计算问题化为常量的计算问题, 这就可以利用一些已知的计算公式. 这是微分的基本思想.

根据定积分的定义可知变量在  $a$  变到  $b$  时所求量的值为

$$
F = \int_ {a} ^ {b} f (x) \mathrm {d} x. \tag {6.1.1}
$$

历史上  $\int_{a}^{b}f(x)\mathrm{d}x$  表示在  $[a,b]$  区间将这些微元加起来的意思，积分号  $\int$  就是由英文字母“和”(Sum)的第一个字母S演变而来的.

# 6.2 平面图形的面积

# 6.2.1 直角坐标系下的面积公式

求由两条连续曲线  $y = f_{1}(x)$  与  $y = f_{2}(x)$  及直线  $x = a, x = b$  所围成的平面图形的面积  $A$  (图6.1).

用微元法：在  $[a, b]$  上任取微小区间  $[x, x + \mathrm{d}x]$ ，根据定积分的定义，在  $[x, x + \mathrm{d}x]$  上的面积微元为

$$
\mathrm {d} A = \left| f _ {2} (x) - f _ {1} (x) \right| \mathrm {d} x.
$$

于是根据公式 (6.1.1), 所求面积为

$$
A = \int_ {a} ^ {b} | f _ {2} (x) - f _ {1} (x) | \mathrm {d} x. \tag {6.2.1}
$$

类似地, 若平面图形由连续曲线  $x = g_{1}(y)$  和  $x = g_{2}(y)$  及直线  $y = c, y = d$  所围成, 则可在区间  $[c,d]$  上任取微小区间  $[y,y + \mathrm{d}y]$ , 得到面积微元  $|g_{2}(y) - g_{1}(y)|\mathrm{d}y$ , 所求面积为 (图6.2)

$$
A = \int_ {c} ^ {d} | g _ {2} (y) - g _ {1} (y) | \mathrm {d} y. \tag {6.2.2}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/a020be6e7304f0bc1dae0c2b17700dc9c31916225aa063ecd39b48ccfd82e6e4.jpg)



图6.1


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/f72634a6e3fc4734f72702e352b8f40daabf74c81cc9e8d01188ee366e749ee8.jpg)



图6.2


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/e561c3d17b89916b03103fb4fbaf13571e1889b1a7d9b615bd54b916458dd4ea.jpg)



图6.3


例6.2.1 计算由曲线  $y = 2 - x^{2}$  和直线  $y = x$  所围成的图形的面积（图6.3）

解 先求出抛物线与直线的交点坐标，即解方程组

$$
\left\{ \begin{array}{l} y = 2 - x ^ {2}, \\ y = x, \end{array} \right.
$$

得交点  $(-2, -2)$  和  $(1, 1)$ , 从而得到此图形在直线  $x = -2$  和  $x = 1$  之间. 取横坐标  $x$  为积分变量, 它的变化区间为  $[-2, 1]$ , 相应于  $[-2, 1]$  上的任一微小区间  $[x, x + \mathrm{d}x]$  的窄条的面积近似于高为  $[(2 - x^2) - x]$ , 底为  $\mathrm{d}x$  的窄矩形面积, 从而得到面积微元

$$
\mathrm {d} A = \left[ \left(2 - x ^ {2}\right) - x \right] \mathrm {d} x.
$$

以  $[(2 - x^2) - x]\mathrm{d}x$  为被积表达式, 在闭区间  $[-2,1]$  上作定积分, 于是所求面积为

$$
A = \int_ {- 2} ^ {1} [ (2 - x ^ {2}) - x ] \mathrm {d} x = \left. \left(2 x - \frac {x ^ {3}}{3} - \frac {x ^ {2}}{2}\right) \right| _ {- 2} ^ {1} = \frac {9}{2}.
$$

例6.2.2 计算由曲线  $y = \sqrt{x - 1}$  直线  $y = \frac{1}{2} x$  及  $x$  轴所围成的图形的面积（图6.4）

解 为求此图形的面积, 取  $y$  作积分变量较为方便 (为什么). 先求曲线  $y = \sqrt{x - 1}$  与直线  $y = \frac{1}{2} x$  的交点坐标. 解方程组

$$
\left\{ \begin{array}{l} y = \sqrt {x - 1}, \\ y = \frac {1}{2} x, \end{array} \right.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/7493c9588c3de46814148bcad159d85416c764dfe47c3e1c6c43a257ec57d97a.jpg)



图6.4


得交点(2,1)，从而知道此图形在  $y = 0$  和  $y = 1$  之间

先将  $y = \sqrt{x - 1}$  与  $y = \frac{1}{2} x$  写成  $x = g(y)$  的形式： $x = y^2 + 1$  和  $x = 2y$ .

相应于  $[0,1]$  上任一小区间  $[y,y + \mathrm{d}y]$  的面积为

$$
\mathrm {d} A = \left[ \left(y ^ {2} + 1\right) - 2 y \right] \mathrm {d} y.
$$

以  $[(y^2 + 1) - 2y]\mathrm{d}y$  为被积表达式, 在闭区间  $[0,1]$  上作定积分, 便得所求面积

$$
A = \int_ {0} ^ {1} [ (y ^ {2} + 1) - 2 y ] \mathrm {d} y = \left(\frac {y}{3} ^ {3} + y - y ^ {2}\right) \Bigg | _ {0} ^ {1} = \frac {1}{3}.
$$

下面讨论参数方程的情形

设平面曲线  $L$  由参数方程

$$
\left\{ \begin{array}{l} x = \varphi (t), \\ y = \psi (t) \end{array} \right.
$$

给出, 求由曲线  $L$  与直线  $x = a, x = b$  和  $x$  轴所围成的曲边梯形的面积  $A$ .

若记  $a = \varphi(\alpha), b = \varphi(\beta)$ ，且设  $\varphi(t), \psi(t)$  和  $\varphi'(t)$  在  $[\alpha, \beta]$ （或  $[\beta, \alpha]$ ）上连续， $\varphi'(t) > 0$ （或  $< 0$ ），则所求面积为

$$
A = \int_ {a} ^ {b} | y | \mathrm {d} x = \int_ {\alpha} ^ {\beta} | \psi (t) | \varphi^ {\prime} (t) \mathrm {d} t. \tag {6.2.3}
$$

例6.2.3 计算椭圆

$$
\left\{ \begin{array}{l} x = a \cos t, \\ y = b \sin t \end{array} \right. \quad (a > 0, b > 0)
$$

的面积  $A$

解 因为椭圆图形对称于  $x$  轴和  $y$  轴, 所以椭圆面积  $A$  为其在第一象限部分图形面积的四倍. 又当  $t$  由  $\frac{\pi}{2}$  变到0时,  $x$  由0递增到  $a$ , 运用公式(6.2.3), 得

$$
\begin{array}{l} A = 4 \int_ {\frac {\pi}{2}} ^ {0} | b \sin t | (a \cos t) ^ {\prime} \mathrm {d} t = 4 a b \int_ {0} ^ {\frac {\pi}{2}} \sin^ {2} \mathrm {d} t \\ = 4 a b \cdot \frac {1}{2} \cdot \frac {\pi}{2} = a b \pi . \\ \end{array}
$$

例6.2.4 计算旋轮线

$$
\left\{ \begin{array}{l l} x = a (t - \sin t), \\ y = a (1 - \cos t), \end{array} \right. \quad a > 0
$$

的一拱与  $x$  轴所围平面图形的面积  $A$  (图6.5).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/51d48a0d7336b9e5a8e6476bcb75482bfb226c54f8be30743334bb6da1112a70.jpg)



图6.5


解 当  $t$  由0变到  $2\pi$  时，曲线正好是一拱.于是

$$
\begin{array}{l} A = \int_ {0} ^ {2 \pi} a (1 - \cos t) (a (t - \sin t)) ^ {\prime} d t \\ = a ^ {2} \int_ {0} ^ {2 \pi} (1 - \cos t) ^ {2} d t \\ = a ^ {2} \int_ {0} ^ {2 \pi} (1 - 2 \cos t + \cos^ {2} t) d t \\ = a ^ {2} \int_ {0} ^ {2 \pi} \left(\frac {3}{2} - 2 \cos t + \frac {1}{2} \cos 2 t\right) d t \\ = a ^ {2} \left(\frac {3}{2} t - 2 \sin t + \frac {1}{4} \sin 2 t\right) \Bigg | _ {0} ^ {2 \pi} = 3 \pi a ^ {2}. \\ \end{array}
$$

# 6.2.2 极坐标系下的面积公式

设连续曲线的极坐标方程为  $r = r(\theta)$  ，如何求由曲线  $r = r(\theta)$  与两条射线

$$
\theta = \alpha , \quad \theta = \beta \quad (0 \leqslant \alpha \leqslant \beta \leqslant 2 \pi)
$$

所围成的平面图形 (简称曲边扇形) 的面积  $A$  (图6.6)?

为了求出在极坐标系下的面积微元，在极角变化区间  $[\alpha, \beta]$  内任取小区间  $[\theta, \theta + \mathrm{d}\theta]$ . 相应于  $[\theta, \theta + \mathrm{d}\theta]$  的微小曲边扇形面积  $\Delta A$  可近似等于半径为  $r(\theta)$ 、圆心角为  $\mathrm{d}\theta$  的小扇形面积，所以极坐标下面积微元为

$$
\mathrm {d} A = \frac {1}{2} r ^ {2} (\theta) \mathrm {d} \theta .
$$

于是，所求面积为

$$
A = \frac {1}{2} \int_ {\alpha} ^ {\beta} r ^ {2} (\theta) \mathrm {d} \theta . \tag {6.2.4}
$$

例6.2.5 求心型线  $r = a(1 + \cos \theta)(a > 0)$  所围图形的面积  $A$

解 如图6.7所示，位于极轴上方的图形的取值范围是  $[0, \pi]$ 。由图形的对称性可得

$$
\begin{array}{l} A = 2 \cdot \frac {1}{2} \int_ {0} ^ {\pi} a ^ {2} (1 + \cos \theta) ^ {2} \mathrm {d} \theta \\ = a ^ {2} \int_ {0} ^ {\pi} (1 + 2 \cos \theta + \cos^ {2} \theta) d \theta \\ = a ^ {2} \left(\frac {3}{2} \theta + 2 \sin \theta + \frac {1}{4} \sin 2 \theta\right) \Bigg | _ {0} ^ {\pi} \\ = \frac {3}{2} \pi a ^ {2}. \\ \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/d10a35c5d32179b2b7c00ac6f095f5b909c7ccf05416d7e10176296e45847082.jpg)



图6.6


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/e83fef81a8641530a58dc9bd5cb1225fd7d36485e6d939b8b7b80f201d295db3.jpg)



图6.7


例6.2.6 计算由两曲线  $r = \sqrt{2}\cos \theta$  及 $r^2 = \sqrt{3}\sin 2\theta$  所围图形的公共部分的面积(图6.8).

解 先求两曲线的交点：

$$
\left\{ \begin{array}{l} r = \sqrt {2} \cos \theta , \\ r ^ {2} = \sqrt {3} \sin 2 \theta . \end{array} \right.
$$

由上述方程组可得  $\tan \theta = \frac{1}{\sqrt{3}}$  因此  $\theta = \frac{\pi}{6}$  于是面积为

$$
S = \frac {1}{2} \int_ {0} ^ {\frac {\pi}{6}} \sqrt {3} \sin 2 \theta \mathrm {d} \theta + \frac {1}{2} \int_ {\frac {\pi}{6}} ^ {\frac {\pi}{2}} 2 \cos^ {2} \theta \mathrm {d} \theta = \frac {\pi}{6}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/5a1f4930dc5f9c55a498e8a47ee5f5c1c57b79d13db6b2305af048e882890ef4.jpg)



图6.8


# 习题 6.2

1. 求下列各曲线所围图形的面积：

(1)  $y = 1 - x^2, y = x + 1$ ;

(2)  $y = \mathrm{e}^{x},y = \mathrm{e}^{-x},x = 1;$

(3)  $y = \sin x(x\in [0,\pi ]),y = 0,y = \frac{1}{2},$

(4)  $y = x, y = x^2, y = 2x$ ;

(5)  $y = \frac{1}{x}, y = 4x, x = 2.$

2. 求由曲线  $y = x^4 - 2x^2 + 3$ 、 $x$  轴及过曲线的两个极小值点且与  $y$  轴平行的直线所围图形的面积.

3. 求曲线  $y = \ln x$  在区间 (2,6) 内的一点，使该点的切线与直线  $x = 2, x = 6$  及  $y = \ln x$  所围成的平面图形的面积最小。

4. 求星形线  $\left\{ \begin{array}{l} x = a \cos^3 t, \\ y = a \sin^3 t \end{array} \right.$  ( $a > 0$ ) 所围图形的面积

5. 求由下列曲线所围图形的面积：

(1)  $r^2 = a^2\cos 2\theta (a > 0)$

(2)  $r = a \sin 3\theta (a > 0)$ ;

(3)  $r = 2a\cos \theta (a > 0)$

6. 求对数螺线  $r = a\mathrm{e}^{\theta}$ $(\pi \leqslant \theta \leqslant \pi)$  及射线  $\theta = \pi$  所围成的图形的面积

7. 求两曲线  $r = \sqrt{2}\sin \theta$  及  $r^2 = \cos 2\theta$  所围图形的公共部分的面积

8. 设曲线  $y = 1 - x^{2}$  ( $0 \leqslant x \leqslant 1$ ),  $x$  轴和  $y$  轴所围区域  $D$  被曲线  $y = ax^{2}$  分成面积相等的两部分, 其中  $a > 0$  是一常数, 试确定  $a$  的值.

# 6.3 体积

# 6.3.1 已知平行截面面积的立体的体积

设空间立体  $\Omega$  介于垂直于  $x$  轴的两平面  $x = a$  与  $x = b (a < b)$  之间（图6.9）

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/f987d409eee975104b3c8e3fa85d4b89e01acbcb61a69817e1175ec62da6397f.jpg)



图6.9


为了求出这个立体的体积, 设过  $x$  轴上任一点  $x (a \leqslant x \leqslant b)$  作垂直于  $x$  轴的平面, 截立体  $\Omega$  所得的截面面积是  $x$  的连续函数  $A(x)$ . 在区间  $[a, b]$  上任取一小区间  $[x, x + \mathrm{d}x]$ , 对应的小空间立体体积近似等于底面积为  $A(x)$ , 高为  $\mathrm{d}x$  的圆柱体体积, 从而得到体积微元  $\mathrm{d}V = A(x) \mathrm{d}x$ . 于是, 空间立体  $\Omega$  的体积为

$$
V = \int_ {a} ^ {b} A (x) \mathrm {d} x. \tag {6.3.1}
$$

在公式 (6.3.1) 中, 关键是求出截面面积应满足的函数  $A(x)$ .

公式 (6.3.1) 还告诉我们, 两个介于  $x = a$  与  $x = b (a < b)$  之间的立体, 不管它们的形状如何, 只要它们在任何一点  $x \in [a, b]$  的截面面积相同, 就有相同的体积.

最早发现这个原理的是我国南北朝时期的数学家祖暅①.

例6.3.1 一平面经过半径为  $a$  的圆柱体的底圆中心并与底面相交成  $\alpha$  角, 计算此平面截圆柱体所得的立体体积 (图6.10).

解取这平面与圆柱体底面的交线为  $x$  轴，底面上过圆心，且垂直于  $x$  轴的直线为  $y$  轴.那么，底圆方程为  $x^{2} + y^{2} = a^{2}$  ，立体中过点  $(x,0)$  且垂直于  $x$  轴的截面是一个直角三角形.它的两条直角边的长分别为  $\sqrt{a^2 - x^2}$  及  $\sqrt{a^2 - x^2}\tan \alpha ,$  故这个直角三角形的截面面积为

$$
A (x) = \frac {1}{2} (a ^ {2} - x ^ {2}) \tan \alpha .
$$

于是，所求立体体积为

$$
\begin{array}{l} V = 2 \int_ {0} ^ {a} \frac {1}{2} \left(a ^ {2} - x ^ {2}\right) \tan \alpha \mathrm {d} x = \tan \alpha \left(a ^ {2} x - \frac {x ^ {3}}{3}\right) \Bigg | _ {0} ^ {a} \\ = \frac {2}{3} a ^ {3} \tan \alpha . \\ \end{array}
$$

本题也可以这样解(图6.11). 立体中过点  $(0, y)$  且垂直于  $y$  轴的截面是一个矩形. 它的底边长为  $2\sqrt{a^2 - y^2}$ , 高为  $y \tan \alpha$ , 故截面矩形的面积为

$$
A (y) = 2 y \tan \alpha \cdot \sqrt {a ^ {2} - y ^ {2}}.
$$

于是, 所求立体体积为

$$
\begin{array}{l} V = \int_ {0} ^ {a} 2 y \tan \alpha \cdot \sqrt {a ^ {2} - y ^ {2}} d y \\ = - \tan \alpha \cdot \int_ {0} ^ {a} \sqrt {a ^ {2} - y ^ {2}} d \left(a ^ {2} - y ^ {2}\right) \\ = - \tan \alpha \cdot \frac {2}{3} (a ^ {2} - y ^ {2}) ^ {\frac {3}{2}} \Bigg | _ {0} ^ {a} = \frac {2}{3} a ^ {3} \tan \alpha . \\ \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/b801c3c21dc8d1c7e26a6b8a891b45b1a0450429b339d14836ebf74b38a65868.jpg)



图6.10


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/3211fd8710a48b8b9589756bb803cbf95cb8194b1af699a2d74c121655bdf7e0.jpg)



图6.11


# 6.3.2 旋转体体积

旋转体就是由一个平面图形绕这个平面内的一条直线旋转一周而成的立体, 所以旋转体的截面面积容易求出.

设旋转体是由连续曲线  $y = f(x)$  ，直线  $x = a,x = b$  及  $\mathcal{X}$  轴所围成的曲边梯形绕  $\mathcal{X}$  轴旋转一周而成，如图6.12所示

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/5487b0194f3550a3da3d14369fcc60cb479e2ec70063d67b6f88cbbc8650fbe8.jpg)



图6.12


过区间  $[a, b]$  上任一点  $x$  作垂直于  $x$  轴的平面截旋转体所得的截面是半径为  $f(x)$  的圆，因而旋转体的截面面积函数为

$$
A (x) = \pi f ^ {2} (x).
$$

由此得旋转体体积公式为

$$
V = \pi \int_ {a} ^ {b} f ^ {2} (x) \mathrm {d} x. \tag {6.3.2}
$$

类似可得，由曲线  $x = \varphi (y)$  直线  $y = c,y = d(c <   d)$  与  $y$  轴所围成的曲边梯形，绕  $y$  轴旋转一周而成的旋转体的体积为

$$
V = \pi \int_ {c} ^ {d} \varphi^ {2} (y) d y.
$$

例6.3.2 计算由摆线  $x = a(t - \sin t), y = a(1 - \cos t)$  的一拱, 直线  $y = 0$  所围成的图形分别绕  $x$  轴、 $y$  轴旋转而成的旋转体的体积.

解 按旋转体体积公式, 所述图形绕  $x$  轴旋转而成的旋转体的体积为

$$
\begin{array}{l} V _ {x} = \int_ {0} ^ {2 \pi a} \pi y ^ {2} (x) \mathrm {d} x = \pi \int_ {0} ^ {2 \pi} a ^ {2} (1 - \cos t) ^ {2} a (1 - \cos t) \mathrm {d} t \\ = \pi a ^ {3} \int_ {0} ^ {2 \pi} (1 - 3 \cos t + 3 \cos^ {2} t - \cos^ {3} t) \mathrm {d} t = 5 \pi^ {2} a ^ {3}. \\ \end{array}
$$

所述图形绕  $y$  轴旋转而成的旋转体的体积可看成平面图形OABC与OBC(图6.13)分别绕  $y$  轴旋转而成的旋转体的体积之差，因此所求体积为

$$
\begin{array}{l} V _ {y} = \int_ {0} ^ {2 a} \pi x _ {2} ^ {2} (y) \mathrm {d} y - \int_ {0} ^ {2 a} \pi x _ {1} ^ {2} (y) \mathrm {d} y \\ = \pi \int_ {2 \pi} ^ {\pi} a ^ {2} (t - \sin t) ^ {2} a \sin t d t - \pi \int_ {0} ^ {\pi} a ^ {2} (t - \sin t) ^ {2} a \sin t d t \\ = - \pi a ^ {3} \int_ {0} ^ {2 \pi} (t - \sin t) ^ {2} \sin t d t = 6 \pi^ {3} a ^ {3}. \\ \end{array}
$$

注 由连续曲线  $y = f(x)$ ，直线  $x = a, x = b, x$  轴围成的曲边梯形绕  $y$  轴旋转所得的旋转体的体积还可以这样计算 (图6.14):

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/ff8cd5f0be25dc0f6b9b9cb398d609959099d0f9e45895ba1d769fbee696aa25.jpg)



图6.13


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/92a09802220fd236930dcc2f687904df2961a5037bcfbaf33bc1228da67842c9.jpg)



图6.14


在区间  $[a, b]$  上任取一微小区间  $[x, x + \mathrm{d}x]$ , 让  $[x, x + \mathrm{d}x]$  为底边,  $y = |f(x)|$  为高的矩形绕  $y$  轴旋转一周, 得体积微元

$$
\mathrm {d} V = 2 \pi x | f (x) | \mathrm {d} x.
$$

于是曲边梯形绕  $y$  轴一周而得的旋转体体积为

$$
V = \int_ {a} ^ {b} 2 \pi x | f (x) | \mathrm {d} x. \tag {6.3.3}
$$

因此对于例6.3.2的  $V$  ，我们可求得它的体积为

$$
\begin{array}{l} V _ {y} = \int_ {0} ^ {2 \pi} 2 \pi x | y (x) | d x = 2 \pi \int_ {0} ^ {2 \pi} a (t - \sin t) a (1 - \cos t) a (1 - \cos t) d t \\ = 6 \pi^ {3} a ^ {3} \\ \end{array}
$$

# 习题 6.3

1. 在半径为  $a$  的球内, 求高为  $h (h \leqslant a)$  的球缺的体积

2. 设一立体, 其底面是半径为  $a$  的圆, 垂直于底面某一直径的截面都是高为  $h$  的等腰三角形, 求这立体的体积.

3. 求两个圆柱体  $x^{2} + y^{2} \leqslant a^{2}$  和  $x^{2} + z^{2} \leqslant a^{2}$  的公共部分的体积

4. 试求由正弦曲线的一段  $(0 \leqslant x \leqslant \pi)$  与  $x$  轴所围图形分别绕  $x$  轴和  $y$  轴旋转一圈所得立体的体积.

5. 求由曲线  $y = 4x$  及  $y = 4x^2$  所围图形绕  $x$  轴旋转所得的立体的体积

6. 设平面图形  $D$  由  $x^{2} + y^{2} \leqslant 2x$  与  $y \geqslant x$  所确定, 求  $D$  绕直线  $x = 2$  旋转一周所得旋转体的体积.

7. 求星形线  $x^{2 / 3} + y^{2 / 3} = a^{2 / 3}$  所围图形绕  $\pmb{x}$  轴旋转所得的立体的体积

8. 求摆线  $x = a(t - \sin t), y = a(1 - \cos t)$  的一拱与  $x$  轴所围图形绕直线  $y = 2a$  旋转所得立体的体积.

# 6.4 平面曲线的弧长与旋转曲面面积

# 6.4.1 平面曲线的弧长

我们知道圆周长是用其内接正  $n$  边形的周长当  $n$  趋于  $+\infty$  时的极限来定义的, 因此平面曲线的弧长的概念也可用类似的方法建立.

设  $A, B$  是曲线弧  $\widehat{AB}$  上的两个端点，在曲线弧  $\widehat{AB}$  上依次任取分点  $A = P_0, P_1, \dots, P_{i-1}, P_i, \dots, P_n = B$ ，用弦将相邻两点连接起来，得到一条内接折线，如图6.15所示。

记每段弦的长度为  $|p_{i - 1}p_i|(i = 1,2,\dots ,n)$  ，且令

$$
\lambda = \max  _ {1 \leqslant i \leqslant n} \left| p _ {i - 1} p _ {i} \right|.
$$

当分点无限增加, 且  $\lambda \to 0$  时, 若折线长度的极限存在, 则称此极限值为曲线弧  $\widehat{AB}$  的长度或弧长. 这时, 称这段曲线弧为可求长的.

当曲线上每一点处都有切线, 且切线随切点的移动而连续转动, 这样的曲线称为光滑曲线, 而光滑曲线弧一定是可求长的.

# 1. 直角坐标情形

设曲线弧由直角坐标方程

$$
y = f (x) \quad (a \leqslant x \leqslant b)
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/71918bf5c5d643a829b84441fa151dcdc45ebd6b1e1ec2b0caaeb7bcf3a31566.jpg)



图6.15


给出, 其中  $f(x)$  在  $[a,b]$  上具有一阶连续导数 (保证曲线可求长)(图6.16). 现在来计算这曲线弧的长度.

取横坐标  $x$  为积分变量，它的变化区间为  $[a,b]$  曲线  $y = f(x)$  上相应于  $[a,b]$  上的任一小区间  $[x,x + \mathrm{d}x]$  的一段弧的长度，可以用该曲线在点  $(x,f(x))$  处的切线上相应的一小段长度来近似代替，从而得到弧长的微分

$$
\mathrm {d} s = \sqrt {(\mathrm {d} x) ^ {2} + (\mathrm {d} y) ^ {2}} = \sqrt {1 + (y ^ {\prime}) ^ {2}} \mathrm {d} x.
$$

于是弧长为

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/5962209d88883e25f2c152cb893ddb83f43f43a77e4a361f5eb839271e4f05ae.jpg)



图6.16


$$
s = \int_ {a} ^ {b} \sqrt {1 + (y ^ {\prime}) ^ {2}} d x. \tag {6.4.1}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/28f8b7ea266d8b2519054a54022a5a9e5fe426c098b539de66d56ac55122ca37.jpg)



图6.17


例6.4.1 求悬链线  $y = \frac{a}{2}\left(\mathrm{e}^{\frac{x}{a}} + \mathrm{e}^{-\frac{x}{a}}\right), a > 0$  在区间  $[-a, a]$  上的弧段的弧长（图6.17）

解 由于

$$
\sqrt {1 + y ^ {\prime 2}} = \sqrt {1 + \frac {1}{4} \left(\mathrm {e} ^ {\frac {x}{a}} - \mathrm {e} ^ {- \frac {x}{a}}\right) ^ {2}} = \frac {1}{2} \left(\mathrm {e} ^ {\frac {x}{a}} + \mathrm {e} ^ {- \frac {x}{a}}\right),
$$

因此弧长为

$$
\begin{array}{l} s = 2 \int_ {0} ^ {a} \frac {1}{2} \left(\mathrm {e} ^ {\frac {x}{a}} + \mathrm {e} ^ {- \frac {x}{a}}\right) \mathrm {d} x \\ = a \left(\mathrm {e} ^ {\frac {x}{a}} - \mathrm {e} ^ {- \frac {x}{a}}\right) \Big | _ {0} ^ {a} = a \left(\mathrm {e} - \mathrm {e} ^ {- 1}\right). \\ \end{array}
$$

# 2. 参数方程情形

当曲线由参数方程

$$
\left\{ \begin{array}{l} x = \varphi (t), \\ y = \psi (t), \end{array} \right. \qquad \alpha \leqslant t \leqslant \beta
$$

表达时，弧微分为

$$
\mathrm {d} s = \sqrt {(\mathrm {d} x) ^ {2} + (\mathrm {d} y) ^ {2}} = \sqrt {\varphi^ {\prime 2} (t) + \psi^ {\prime 2} (t)} \mathrm {d} t.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/e598e79d581a846637d114c4ca46e8d7aee453430f0ccf8c7effc0d3174d621f.jpg)



图6.18


因此, 当  $\varphi(t), \psi(t)$  在  $[\alpha, \beta]$  上都有连续导数且  $\varphi'^2(t) + \psi'^2(t) \neq 0$  时, 曲线的弧长计算公式为

$$
s = \int_ {\alpha} ^ {\beta} \sqrt {\varphi^ {\prime 2} (t) + \psi^ {\prime 2} (t)} \mathrm {d} t, \qquad (6. 4. 2)
$$

其中条件  $\varphi^{\prime}(t),\psi^{\prime}(t)$  连续保证曲线可求长，即定积分存在.

例6.4.2 计算星形线

$$
\left\{ \begin{array}{l} x = a \cos^ {3} t, \\ y = a \sin^ {3} t, \end{array} \right. \qquad \qquad 0 \leqslant t \leqslant 2 \pi
$$

的周长 (图6.18).

解 弧微分为

$$
\mathrm {d} s = \sqrt {\left[ (a \cos^ {3} t) ^ {\prime} \right] ^ {2} + \left[ (a \sin^ {3} t) ^ {\prime} \right] ^ {2}} \mathrm {d} t = 3 | \sin t \cos t | \mathrm {d} t,
$$

从而，所求弧长为

$$
s = 4 \int_ {0} ^ {\frac {\pi}{2}} 3 \sin t \cos t \mathrm {d} t = 6 a.
$$

# 3. 极坐标情形

若曲线由极坐标

$$
r = r (\theta) \quad (\alpha \leqslant \theta \leqslant \beta)
$$

给出, 则相当于以  $\theta$  为参数的曲线弧:

$$
\left\{ \begin{array}{l} x = r (\theta) \cos \theta , \\ y = r (\theta) \sin \theta , \end{array} \right. \qquad \alpha \leqslant \theta \leqslant \beta .
$$

于是弧微分为

$$
\begin{array}{l} \mathrm {d} s = \sqrt {x ^ {\prime 2} (\theta) + y ^ {\prime 2} (\theta)} \mathrm {d} \theta \\ = \sqrt {\left[ r ^ {\prime} (\theta) \cos \theta - r (\theta) \sin \theta \right] ^ {2} + \left[ r ^ {\prime} (\theta) \sin \theta + r (\theta) \cos \theta \right] ^ {2}} \mathrm {d} \theta \\ = \sqrt {r ^ {2} (\theta) + r ^ {\prime 2} (\theta)} d \theta . \\ \end{array}
$$

所求弧长为

$$
s = \int_ {\alpha} ^ {\beta} \sqrt {r ^ {2} (\theta) + r ^ {\prime 2} (\theta)} d \theta . \tag {6.4.3}
$$

例6.4.3 求对数螺线  $r = \mathrm{e}^{a\theta}$  相应于  $\theta = 0$  到  $\theta = \varphi$  的一段弧长（图6.19）

解 弧长微分为

$$
\begin{array}{l} \mathrm {d} s = \sqrt {r ^ {2} (\theta) + r ^ {\prime 2} (\theta)} \mathrm {d} \theta = \sqrt {\left(\mathrm {e} ^ {a \theta}\right) ^ {2} + \left(a \mathrm {e} ^ {a \theta}\right) ^ {2}} \mathrm {d} \theta \\ = \sqrt {1 + a ^ {2}} e ^ {a \theta} d \theta , \\ \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/652ee60e7b9fa39242e56fe3dc5c71ff9dc54ee71f8a97528b39209967b4befe.jpg)



图6.19


于是所求弧长为

$$
s = \int_ {0} ^ {\varphi} \sqrt {1 + a ^ {2}} \mathrm {e} ^ {a \theta} \mathrm {d} \theta = \frac {\sqrt {1 + a ^ {2}}}{a} (\mathrm {e} ^ {a \dot {\varphi}} - 1).
$$

# 6.4.2 旋转曲面面积

由  $[a, b]$  上的连续曲线  $y = f(x) (f(x) \geqslant 0)$  绕  $x$  轴旋转一周所得的曲面称为旋转曲面，如图6.20所示。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/1a114af43742aa33c33d5ceee42af18d03dd49ebb33abf9cc7f6a42d84e9b8d0.jpg)



图6.20


旋转曲面微分  $\mathrm{d}A$  可看作弧长微分ds旋转一周而得，因此

$$
\mathrm {d} A = 2 \pi y \mathrm {d} s = 2 \pi f (x) \sqrt {1 + f ^ {\prime 2} (x)} \mathrm {d} x.
$$

这里假设  $f^{\prime}(x)$  在  $[a,b]$  上连续

由此得到旋转曲面的面积公式为

$$
A = 2 \pi \int_ {a} ^ {b} f (x) \sqrt {1 + f ^ {\prime 2} (x)} d x. \tag {6.4.4}
$$

注 旋转曲面的微分不能用  $2\pi y \mathrm{d}x$ ，因为微元法的关键是微元必须是所求量的主要部分，它们的差是一个关于微元的高阶无穷小。所以在运用微元法时一定要十分小心，防止出现这类问题。

例6.4.4 计算半径为  $R$  的球面面积

解 球面可看作是由半径为  $R$ , 中心在原点的上半圆周  $y = \sqrt{R^2 - x^2} (-R \leqslant x \leqslant R)$  绕  $x$  轴一周所得到的旋转曲面, 因此球面面积为

$$
\begin{array}{l} A = 2 \cdot 2 \pi \int_ {0} ^ {R} \sqrt {R ^ {2} - x ^ {2}} \sqrt {1 + \left(\frac {- x}{\sqrt {R ^ {2} - x ^ {2}}}\right) ^ {2}} d x \\ = 2 \cdot 2 \pi \int_ {0} ^ {R} R \mathrm {d} x = 4 \pi R ^ {2}. \\ \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/ece004e6a2cda834875d2d1d21511021b921f1724a63867b29e5c708f6aa495d.jpg)



图6.21


例6.4.5 汽车前灯的反光镜可以近似地看作是由抛物线  $y^{2} = 10x$  在  $x = 0$  到  $x = 10\mathrm{cm}$  间的一段曲线绕  $x$  轴旋转而成的旋转曲面(图6.21)，求此反光镜的面积

解 由  $y = \sqrt{10x}, y' = \frac{\sqrt{10}}{2\sqrt{x}}$  可得反光镜面积为

$$
\begin{array}{l} A = 2 \pi \int_ {0} ^ {1 0} \sqrt {1 0 x} \sqrt {1 + \frac {5}{2 x}} d x = 2 \pi \int_ {0} ^ {1 0} \sqrt {1 0 x + 2 5} d x \\ = \frac {2 \pi}{1 0} \cdot \frac {2}{3} (1 0 x + 2 5) ^ {\frac {3}{2}} \Big | _ {0} ^ {1 0} = \frac {2 \pi}{1 5} \left(1 2 5 ^ {\frac {3}{2}} - 2 5 ^ {\frac {3}{2}}\right) \\ \approx 5 3 3 (\mathrm {c m} ^ {2}). \\ \end{array}
$$

# 习题 6.4

1. 求下列曲线段的弧长：

(1)  $y^{2} = 4x$ ,  $0 \leqslant x \leqslant 1$ ;

(2)  $y = x^{3 / 2},\quad 0\leqslant x\leqslant 5;$

(3)  $y = \ln x,\quad \sqrt{3}\leqslant x\leqslant \sqrt{8};$

(4)  $x = \frac{1}{4} y^2 -\frac{1}{2}\ln y,\quad 1\leqslant y\leqslant \mathrm{e};$

(5)  $\left\{ \begin{array}{ll}x = t - \sin t,\\ y = 1 - \cos t, \end{array} \right.$ $0\leqslant t\leqslant 2\pi$

(6)  $r = a(1 + \cos \theta),\quad a > 0.$

2. 求半立方抛物线  $y^{2} = \frac{2}{3}(x - 1)^{3}$  被抛物线  $y^{2} = \frac{x}{3}$  截得的一段弧的长度.

3. 求阿基米德螺线  $r = a\theta (a > 0)$  相当于  $\theta$  从0到  $2\pi$  一段的弧长

4. 在摆线  $x = a(t - \sin t), y = a(1 - \cos t)$  上求分第一拱成 1:3 的点的坐标

5. 求下列曲线段绕  $x$  轴旋转所得的旋转曲面的面积：

(1)  $y = ax,0\leqslant x\leqslant H;$

(2)  $y = \sqrt{25 - x^2}, - 2\leqslant x\leqslant 3;$

(3)  $y = \frac{1}{3} x^3, 1 \leqslant x \leqslant \sqrt{7}$ .

6. 过原点作曲线  $y = \sqrt{x - 1}$  的切线, 求由此曲线、切线及  $x$  轴所围成的平面图形绕  $x$  轴旋转所得立体的表面积.

# 6.5 若干物理应用

# 6.5.1 物体的质量

由初等物理学知识知道, 体 (面或线) 密度为常数  $\mu$  、体积 (面积或长度) 为  $A$  的物体质量为  $m = \mu A$ . 若其密度  $\mu$  不是常数, 而是位置的函数, 则我们可用定积分的方法, 即用密度  $\mu$  为常数的质量计算公式计算质量微元, 然后对质量微元积分而得物体的质量.

例6.5.1 半径  $R = 2\mathrm{cm}$  的圆片(图6.22)，其各点的面密度与该点到圆心的距离的平方成正比.已知圆片边沿处之面密度为  $8\mathrm{g} / \mathrm{cm}^2$  ，求该圆片的质量.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/5362df9d9fa89e8769d0ae9a352ce1caba880492f0786b0cf3cb3fb2e2c5f067.jpg)



图6.22


解 由题设, 到圆心的距离为  $r$  的点的面密度  $\mu = kr^2$ . 又因为圆片边沿处之面密度为  $8\mathrm{g} / \mathrm{cm}^2$ , 即当  $r = 2$  时,  $\mu = 8$ . 代入上式得  $k = 2$ . 所以圆片的密度为

$$
\mu = 2 r ^ {2}.
$$

为便于求解, 取  $x$  轴, 使原点  $O$  为圆片中心. 在  $x$  轴的区间  $[0,2]$  内任取小区间  $[x,x + \mathrm{d}x]$ . 内径为  $x$ , 外径为  $x + \mathrm{d}x$  的圆环上的面密度可近似地等于常数  $\mu \approx 2x^2$ , 圆环的面积近似等于  $2\pi x\mathrm{d}x$ , 因而圆环的质量微元为

$$
\mathrm {d} m = 2 x ^ {2} 2 \pi x \mathrm {d} x = 4 \pi x ^ {3} \mathrm {d} x.
$$

于是圆片的质量为

$$
m = \int_ {0} ^ {2} 4 \pi x ^ {3} \mathrm {d} x = 1 6 \pi (\mathrm {g}).
$$

# 6.5.2 引力

质量分别为  $m_{1}, m_{2}$ , 相距为  $r$  的两质点间的引力大小为

$$
F = G \frac {m _ {1} m _ {2}}{r ^ {2}},
$$

其中  $G$  为引力系数, 引力的方向为沿着两质点的连线方向.

若要计算一根细棒对一个质点的引力, 则由于细棒上各点与该质点距离不一, 故各点对该质点的引力也不一. 但我们可以利用上述公式先求出引力微元, 然后通过积分求得引力.

例6.5.2 设有一长度为  $l$ , 线密度为  $\mu$  的均匀细棒, 在其中垂线上距棒  $a$  单位处有一质量为  $m$  的质点  $M$ , 试计算该棒对质点  $M$  的引力.

解 如图6.23所示, 使棒位于  $x$  轴上, 质点  $M$  位于  $y$  轴上, 棒的中点为原点  $O$ . 设  $[x, x + \mathrm{d}x]$  为  $\left[-\frac{l}{2}, \frac{l}{2}\right]$  上任一小区间, 把细直棒上相应于  $[x, x + \mathrm{d}x]$  的一段近似地看成质点, 其质量为  $\mu \mathrm{d}x$ , 与  $M$  的距离  $r = \sqrt{a^2 + x^2}$ . 因此可得引力微元

$$
\mathrm {d} F = G \cdot \frac {m \mu \mathrm {d} x}{a ^ {2} + x ^ {2}},
$$

从而可得  $\mathrm{d}F$  在垂直方向的分力微元

$$
\mathrm {d} F _ {y} = G \frac {a m \mu \mathrm {d} x}{\left(a ^ {2} + x ^ {2}\right) ^ {3 / 2}}.
$$

于是得引力在垂直方向的分力

$$
\begin{array}{l} F _ {y} = \int_ {- \frac {l}{2}} ^ {\frac {l}{2}} \frac {G a m \mu}{\left(a ^ {2} + x ^ {2}\right) ^ {3 / 2}} d x \\ = \frac {2 G m \mu l}{a} \cdot \frac {1}{\sqrt {4 a ^ {2} + l ^ {2}}}. \\ \end{array}
$$

由对称性知, 引力在水平方向的分力  $F_{x} = 0$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/e3bfa1b053ed3ff6a9a84a4617ee0404d1d730a96783c33b85243f9574189dec.jpg)



图6.23


# 6.5.3 液体的压力

若物体表面均匀受压, 其压强为  $P$ , 物体表面积为  $A$ , 则物体表面所受的压力  $F = PA$ . 若物体放在液体中, 则在深度为  $h$  处的压强为

$$
P = \rho g h,
$$

其中  $\rho$  为液体的密度,  $g = 9.8\mathrm{N / kg}$ . 由于  $h$  在变, 所以  $P$  不是常量. 因此要求物体在液体中所受的压力, 应先通过上述公式求出压力微元, 然后通过积分求得总压力.

例6.5.3 设一竖直的圆形闸门, 其半径为  $a \mathrm{~m}$ . 当水平齐闸门中心时, 求闸门所受的压力.

解如图6.24所示，取  $x$  轴方向向下，在  $[0,a]$  上取小区间  $[x,x + \mathrm{d}x]$  ，闸门的从水下深度  $x$  到  $x + \mathrm{d}x$  的小长条（图中阴影部分）上的压强可近似地看成常数 $P\approx \rho gx$  ，而小长条面积近似于

$$
2 \sqrt {a ^ {2} - x ^ {2}} d x.
$$

因而小长条上所受压力的近似值，即压力微元

$$
\mathrm {d} F = 2 \rho g x \sqrt {a ^ {2} - x ^ {2}} \mathrm {d} x,
$$

于是闸门所受的压力

$$
\begin{array}{l} F = 2 \times 9. 8 \times \int_ {0} ^ {a} x \sqrt {a ^ {2} - x ^ {2}} d x \\ = - \frac {1 9 . 6}{3} \left(a ^ {2} - x ^ {2}\right) ^ {\frac {3}{2}} \Bigg | _ {0} ^ {a} = 6. 5 3 3 a ^ {3} (\mathrm {N}). \\ \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/529e327646a7f774476053438fa10fc00029fdc68a74a829762da5e8b7686471.jpg)



图6.24


# 6.5.4 功

在与物体运动方向一致的恒力  $F$  的作用下，物体移动了距离  $S$  时，力  $F$  对物体所做的功为

$$
W = F \cdot S.
$$

当  $F$  或  $S$  不是常数时，就需用功微元进行积分来计算

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/a7fe4039861668bfe695420ea869420c61b9e9d7123949c8ab34ef289dad6134.jpg)



图6.25


例6.5.4 一圆柱形水池，池口直径为  $4\mathrm{m}$  ，深  $3\mathrm{m}$  池中盛满了水，求将全部池水抽到池口外所做的功(图6.25).

解取  $x$  轴方向向下，池顶部为原点，积分区间是[0,3].在[0,3]内取小区间  $[x,x + \mathrm{d}x]$  ，相应的这层薄水与池面的距离可近似看成常量  $x$  ，这层薄水的体积近似为 $\pi \cdot 2^{2}\mathrm{d}x\mathrm{m}^{3}$  ，其重量为  $9.8\pi \cdot 2^{2}\mathrm{d}x\mathrm{N}$  .抽出这层水所做的功的微元为

$$
\mathrm {d} W = 9. 8 \cdot 4 \pi x \mathrm {d} x.
$$

于是将全部水抽出池口外所做的功

$$
W = 9. 8 \times 4 \pi \int_ {0} ^ {3} x \mathrm {d} x = 1 7 6. 4 \pi \approx 5 5 4 (\mathrm {J}).
$$

例6.5.5 半径为  $R$ , 相对密度为  $\rho$  (大于1) 的球沉入深为  $H(H > 2R)$  的水池底. 现将其从水中取出, 须做多少功 (图6.26)?

解 取  $x$  轴方向向上, 球中心为原点. 任取小区间  $[x, x + \mathrm{d}x] \subset [-R, R]$ , 球的这层小薄片体积为  $\pi (R^2 - x^2) \mathrm{d}x$ . 将其移至水面时移动的距离为  $H - R - x$ , 所受力为

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/fe2e121a8424e4bfcff533b8b437c3053eb63975358ee613f2f35ed14d86b4d6.jpg)



图6.26


$$
g (\rho - 1) \pi (R ^ {2} - x ^ {2}) d x.
$$

因而移至水面所做的功是

$$
\mathrm {d} W _ {1} = g (\rho - 1) (H - R - x) \pi (R ^ {2} - x ^ {2}) \mathrm {d} x.
$$

要将球移出水池, 还要移动  $R + x$  的距离, 此时要克服的重力是  $g\rho$ . 因此将此薄片从水面移出水池所做的功为

$$
\mathrm {d} W _ {2} = g \rho (R + x) \pi \left(R ^ {2} - x ^ {2}\right) \mathrm {d} x.
$$

于是该薄片的功微元为

$$
\begin{array}{l} \mathrm {d} W = \mathrm {d} W _ {1} + \mathrm {d} W _ {2} \\ = g \pi [ (\rho - 1) (H - R - x) + \rho (R + x) ] (R ^ {2} - x ^ {2}) \mathrm {d} x \\ = \pi g (H \rho - H + R + x) (R ^ {2} - x ^ {2}) \mathrm {d} x. \\ \end{array}
$$

从而将球提出水池所做的功为

$$
\begin{array}{l} W = \int_ {- R} ^ {R} \pi g (H \rho - H + R + x) \left(R ^ {2} - x ^ {2}\right) \mathrm {d} x \\ = \pi g (H \rho - H + R) \left[ R ^ {2} x - \frac {x ^ {3}}{3} \right] \Bigg | _ {- R} ^ {R} \\ = \frac {4}{3} \pi g R ^ {3} (H \rho - H + R). \\ \end{array}
$$

# 习题 6.5

1. 一轴长  $l = 8 \mathrm{~m}$ , 其每点处线密度  $\mu$  与该点到两端的距离之积成正比. 已知轴在中点的线密度  $\mu = 8 \mathrm{~kg} / \mathrm{m}$ , 求轴的质量.

2. 其形状为曲线  $y = x^{2} (0 \leqslant x \leqslant 1)$  的曲杆, 线密度  $\mu(x) = x$ , 求曲线杆的质量.

3. 质量为  $M_{1}$  的均匀细棒长为  $l$ , 其延长线左侧  $m$  处有一质量为  $M_{2}$  的小球, 求棒对小球的引力.

4. 一底为  $8\mathrm{cm}$ , 高为  $6\mathrm{cm}$  的等腰三角形片, 铅直地沉没在水中, 顶在上, 底在下且与水面平行, 而顶离水面  $3\mathrm{cm}$ , 试求它每面所受的压力.

5. 圆柱形汽油罐的高为  $3.5 \mathrm{~m}$ , 底圆半径为  $1.5 \mathrm{~m}$ , 汽油密度为  $900 \mathrm{~kg} / \mathrm{m}^{3}$ , 求汽油对罐壁的压力.

6. 一条原长  $100\mathrm{cm}$  的弹簧, 每压缩  $1\mathrm{cm}$  需力  $5\mathrm{N}$ , 求该弹簧从  $80\mathrm{cm}$  的长度压缩到  $60\mathrm{cm}$  的长度时外力所做的功.

7. 用铁锤将一铁钉击入木板; 设木板对铁钉的阻力与铁钉击入木板的深度成正比. 在击第一次时, 将铁钉击入木板  $1 \mathrm{~cm}$ , 如果铁锤每次打击所做的功相等, 问锤击第二次时, 铁钉又击入多少?

8. 半径为  $r$  m 的半球形水池装满水, 计算将池中的水全部抽出所做的功.

9. 在底面积为  $S$  的圆柱形容器中盛有一定量的气体。气体压强为  $P$ ，在等温条件下，由于气体的膨胀，把容器中的一个活塞（面积为  $S$ ）从离底面距离  $a$  处推移到离底面距离  $b$  处，求在移动过程中，气体压力所做的功。

# 第6章总练习题

1. 设当  $x \in [2,4]$  时，有不等式  $ax + b \geqslant \ln x$ ，其中  $a, b$  为常数。试求使积分  $I = \int_{2}^{4} (ax + b - \ln x) \mathrm{d}x$  取得最小值的  $a$  和  $b$ .

2. 设由曲线  $y = x^2 + \frac{1}{2}$ ,  $x = a$ ,  $(a > 0)$ ,  $x$  轴和  $y$  轴围成的曲边梯形的面积为  $D_1$ , 以此曲边梯形的顶点为顶点的梯形面积为  $D_2$ , 证明  $\frac{D_2}{D_1} < \frac{3}{2}$ .

3. 求由曲线  $r = 3\cos \theta$  及  $r = 1 + \cos \theta$  所围图形的公共部分的面积

4. 设抛物线  $y = ax^{2} + bx + c$  通过点 (0,0), 且当  $x \in [0,1]$  时,  $y \geqslant 0$ . 试确定  $a, b, c$  的值, 使得抛物线  $y = ax^{2} + bx + c$  与直线  $x = 1, y = 0$  所围图形的面积为  $\frac{4}{9}$ , 且使该图形绕  $x$  轴旋转而成的旋转体的体积最小.

5. 求圆盘  $(x - 2)^{2} + y^{2} \leqslant 1$  绕  $y$  轴旋转而成的旋转体的体积

6. 求曲线  $y = \ln \cos x \left(0 \leqslant x \leqslant a < \frac{\pi}{2}\right)$  的弧长

7. 求曲线  $r = \frac{1}{1 + \cos\theta} (-\frac{\pi}{2}\leqslant \theta \leqslant \frac{\pi}{2})$  的弧长

8. 设星形线  $x = a\cos^3 t, y = a\sin^3 t$  上每一点处的线密度的大小等于该点到原点距离的立方，在原点  $O$  处有一单位质点，求星形线在第一象限的弧段对这质点的引力。

9. 有一椭圆薄板, 长半轴为  $a$ , 短半轴为  $b$ , 薄板直立于水中, 水的比重为  $\sigma$ , 其短半轴与水面相齐, 求水对薄板的侧压力.

10. 为消除井底的淤泥, 用缆绳将抓斗放入井底, 抓起淤泥后提出井口. 已知井深  $30 \mathrm{~m}$ , 抓斗自重  $400 \mathrm{~N}$ , 缆绳每米重  $50 \mathrm{~N}$ , 抓斗抓起淤泥重  $2000 \mathrm{~N}$ , 提升速度为  $3 \mathrm{~m} / \mathrm{s}$ . 在提升过程中, 淤泥以  $20 \mathrm{~N} / \mathrm{s}$  的速度从抓斗缝隙中漏掉. 现将抓起的淤泥的抓斗提升到井口, 问克服重力需做多少功 (抓斗的高度及位于井口上方的缆绳长度忽略不计).

# 第7章 空间解析几何

解析几何是沟通代数方程与几何图形的学科. 平面解析几何研究的是平面图形与一元函数的关系, 比较直观. 空间图形 (曲线或曲面) 研究的是空间解析几何. 空间解析几何的研究方法与平面解析几何不同, 主要用向量代数的方法. 在空间解析几何中, 利用空间直角坐标系, 以两个坐标变量表示自变量, 一个坐标变量表示函数, 就可以用曲面表示二元函数的图像. 这样就将二元函数与曲面联系起来了. 至于更多自变量的函数图像, 可以由二元函数的图像想象.

空间解析几何的知识对学习多元微积分是十分必要的

# 7.1 空间直角坐标系

在空间中以定点  $O$  为公共原点作三条两两垂直的数轴, 且一般有相同的长度单位, 它们分别称为  $x$  轴 (横轴)、 $y$  轴 (纵轴)、 $z$  轴 (竖轴), 通称为坐标轴, 构成空间直角坐标系, 记作  $Oxyz$ .

画坐标系时，习惯上把  $x$  轴， $y$  轴置于水平面上， $z$  轴垂直向上，且符合右手法则：以右手的拇指和食指分别指向  $x$  轴和  $y$  轴的正向，这时中指的指向与  $z$  轴正向在  $xOy$  平面的同侧。称这种坐标系为右手系(图7.1)，否则称为左手系。我们通常使用右手系。

每两条坐标轴确定一个平面, 即平面  $xOy$ 、 $yOz$  和  $zOx$ , 统称为坐标平面. 三个坐标平面把整个空间分成八个卦限 (图7.2).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/7e666dc5116f0b28e838a7fd06908676060e33e83c08361e5b3af3ddd1e07355.jpg)



图7.1


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/4a23c0cfd3a083ee45b5cc8e97b3393c150ce58e10b7d0240cfda72158d4fafc.jpg)



图7.2


在空间直角坐标系中，过任一点  $P$  作垂直于  $x$  轴、 $y$  轴和  $z$  轴的三个平面，它们与各轴的交点为  $A, B$  和  $C$ （图7.3），这三点在各轴上的坐标依次为  $x, y$  和  $z$ 。于是点  $P$  确定了有序数组  $(x, y, z)$ 。反之，任意给出一个有序数组  $(x, y, z)$ ，过三轴上坐标为  $x, y$  和  $z$  的点作垂直于所在坐标轴的平面，它们交于唯一确定的点  $P$ 。这样，空间中的点  $P$  与有序数组  $(x, y, z)$  就

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/f4eebd2c10596528aebe1154aee55915eb3c5fe3b47864c141ba8c5e434560e1.jpg)



图7.3


建立了一一对应的关系.称  $(x,y,z)$  为点  $P$  的坐标，记作  $P(x,y,z)$  ：  $x$  、  $y$  和  $z$  依次称为点  $P$  的横坐标、纵坐标和竖坐标

例7.1.1 设空间中的两点  $P_{1}(x_{1},y_{1},z_{1})$  和  $P_{2}(x_{2},y_{2},z_{2})$ . 求线段  $P_{1}P_{2}$  的中点  $P_{0}$  的坐标

解设  $P_{0}(x_{0},y_{0},z_{0})$  ，由图7.4可见，  $P_{1}$  、  $P_{2}$  和  $P_{0}$  在  $\mathcal{X}$  轴上的射影分别是 $A_{1},A_{2}$  和  $A_0$  ，对应于  $\mathcal{X}$  轴的坐标分别为  $x_{1},x_{2}$  和  $x_0,A_0$  是  $A_{1}A_{2}$  的中点.因此  $x_0 =$ $\frac{x_1 + x_2}{2}$  .类似地，  $y_{0} = \frac{y_{1} + y_{2}}{2},z_{0} = \frac{z_{1} + z_{2}}{2}$  故中点  $P_{0}\left(\frac{x_{1} + x_{2}}{2},\frac{y_{1} + y_{2}}{2},\frac{z_{1} + z_{2}}{2}\right)$

例7.1.2 求点  $P(2, - 1,2)$  关于坐标平面  $xOy,z$  轴和原点的对称点的坐标

解如图7.5所示，(1)  $P$  在  $xOy$  面上的射影为  $M$  (2, -1, 0)，故  $P$  关于  $xOy$  面的对称点为  $P_{1}(2, -1, -2)$

(2)  $P$  在  $z$  轴上的射影为  $N(0,0,2)$ , 故  $P$  关于  $z$  轴的对称点为  $P_{2}(-2,1,2)$ ;

(3)  $P$  关于原点对称的点  $P_{3}(-2,1, - 2)$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/433ec27d9adfa023b717c61cafa827bd50fc8553d5ba2bc5f087668c4c15990c.jpg)



图7.4


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/a5f2a750d737a0b8c6d8e00e57775c8654934714a59e8a0d30933c0ffdf23bfa.jpg)



图7.5


设空间两点  $P_{1}(x_{1},y_{1},z_{1})$  和  $P_{2}(x_{2},y_{2},z_{2})$  ，如图7.6所示.过点  $P_{1}$  和  $P_{2}$  作各坐标轴的垂直平面，围成一个长方体．由于  $P_{1}$  和  $P_{2}$  的距离即对角线长，于是两点  $P_{1}$  与  $P_{2}$  间的距离为

$$
\left| P _ {1} P _ {2} \right| = \sqrt {\left| P _ {1} M \right| ^ {2} + \left| M N \right| ^ {2} + \left| N P _ {2} \right| ^ {2}}.
$$

因为  $|P_{1}M| = |A_{1}A_{2}| = |x_{2} - x_{1}|$ , 而  $|MN| = |y_{2} - y_{1}|$ ,  $|NP_{2}| = |z_{2} - z_{1}|$ , 故

$$
\left| P _ {1} P _ {2} \right| = \sqrt {\left(x _ {2} - x _ {1}\right) ^ {2} + \left(y _ {2} - y _ {1}\right) ^ {2} + \left(z _ {2} - z _ {1}\right) ^ {2}}.
$$

特别地，点  $P(x,y,z)$  与原点的距离是

$$
\left| O P \right| = \sqrt {x ^ {2} + y ^ {2 ^ {\prime}} + z ^ {2}}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/f24d427e4641dbd59e5ccd3b86a2ffa653e2c4d6bc27f68338fb0b1ba177b493.jpg)



图7.6


例7.1.3 在  $y$  轴上求一点  $P$ , 使  $P$  到点  $A(2,5,3)$  与  $B(-3,1,-6)$  的距离相等.

解 设点  $P$  的坐标为  $(0, y, 0)$ , 由  $|PA| = |PB|$ , 得

$$
\sqrt {(2 - 0) ^ {2} + (5 - y) ^ {2} + (3 - 0) ^ {2}} = \sqrt {(- 3 - 0) ^ {2} + (1 - y) ^ {2} + (- 6 - 0) ^ {2}}.
$$

解方程, 得  $y = -1$ . 故点  $P$  的坐标为  $(0, -1, 0)$ .

# 习题 7.1

1. 设点  $A(2, -3, 4)$ , 求:

(1) 点  $A$  关于坐标平面  $yOz$  的对称点的坐标；

(2) 点  $A$  关于坐标轴  $Ox$  的对称点的坐标；

(3) 点  $A$  关于原点的对称点的坐标；

(4) 点  $A$  到坐标平面  $yOz$  的距离;

(5) 点  $A$  到坐标轴  $Ox$  的距离;

(6) 点  $A$  到原点的距离

2. 在  $x$  轴上求点  $P$ , 使点  $P$  到点  $A(1, -3, 6)$  的距离为 7.

3. 设直线过点  $A(6, 4, 2)$  且垂直于坐标平面  $yOz$ , 在这条直线上求一点  $P$ , 使它与点  $B(0, 4, 0)$  的距离为 7.

4. 设  $\Delta ABC$  的三顶点分别为  $A(4,1,9), B(10,-1,6), C(2,4,3)$ ，试证  $\Delta ABC$  是等腰直角三角形。

# 7.2 向量及其线性运算, 向量的坐标

# 7.2.1 向量的基本运算

空间中向量的定义及有关概念, 如向量的模、相等的向量、负向量、零向量、单位向量、向量的加法、减法及数乘向量等与平面上的向量完全一样. 我们仅罗列于下, 不再作详细阐述.

向量——既有大小、又有方向的量, 用有向线段表示, 记为  $\overrightarrow{AB}, a$  等.

向量的模——向量的大小，也即有向线段的长度，记作  $|\overrightarrow{AB}|, |\alpha|$ 。

相等的向量——模相等, 且方向相同的向量, 记作  $\pmb{a} = \pmb{b}$

负向量——模相等, 方向相反的向量, 记作  $\pmb{a} = -\pmb{b}$

零向量——模为零的向量, 记作 0.

单位向量——模为1的向量，与  $a(\neq 0)$  同向的单位向量记作  $\pmb{a}^{0}$

向量的加法——如图7.7(a)，作平行四边形  $OACB$ ，使  $\overrightarrow{OA} = a, \overrightarrow{OB} = b$ ，称  $\overrightarrow{OC}$  是  $a, b$  的和，记作  $a + b$ ，即  $\overrightarrow{OC} = \overrightarrow{OA} + \overrightarrow{OB}$ （平行四边形法则）；或  $\overrightarrow{OC} = \overrightarrow{OA} + \overrightarrow{AC}$ （三角形法则）。

向量的减法——已知向量  $\pmb{a}$ ， $\pmb{b}$ 。若有向量  $\pmb{x}$ ，使  $\pmb{b} + \pmb{x} = \pmb{a}$ ，称  $\pmb{x}$  是  $\pmb{a}$  与  $\pmb{b}$  的差，记作  $\pmb{x} = \pmb{a} - \pmb{b}$ 。如图7.7(b)，若  $\overrightarrow{OA} = \pmb{a}$ ， $\overrightarrow{OB} = \pmb{b}$ ，则  $\overrightarrow{BA} = \pmb{a} - \pmb{b}$ 。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/d731e2d9497b760e7571f95a6743064cfd157acf0a0eb8c5db3ad5109ba03977.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/94f90b157f9820a4f9d5c1d4151329b592aca5d9a63d1bffc674f9824fea7dbf.jpg)



(b)



图7.7


数乘向量——数  $\lambda$  与向量  $\pmb{a}$  的积是一个向量, 其模  $|\lambda \pmb{a}| = |\lambda ||\pmb{a}|$ , 其方向当  $\lambda > 0$  时, 与  $\pmb{a}$  同向; 当  $\lambda < 0$  时, 与  $\pmb{a}$  反向.

向量的加法与实数加法一样满足以下性质：

(1)  $\mathbf{a} + \mathbf{b} = \mathbf{b} + \mathbf{a}$  (交换律);

(2)  $(\pmb{a} + \pmb{b}) + \pmb{c} = \pmb{a} + (\pmb{b} + \pmb{c})$  (结合律);

(3)  $\pmb{a} + \pmb{0} = \pmb{a}$ ;

(4)  $\pmb{a} + (-\pmb{a}) = \pmb{0}$ .

数乘向量满足以下性质：

(1)  $1 \cdot \pmb{a} = \pmb{a}$ ;

(2)  $\lambda (\mu \pmb {a}) = (\lambda \mu)$ $\pmb{a}$  (结合律）；

(3)  $(\lambda + \mu)\pmb{a} = \lambda \pmb{a} + \mu \pmb{a}$  (分配律)；

(4)  $\lambda (\pmb {a} + \pmb {b}) = \lambda \pmb {a} + \lambda \pmb{b}$  (分配律).

由上述定义可知

$$
\overrightarrow {O A _ {1}} + \overrightarrow {A _ {1} A _ {2}} + \dots + \overrightarrow {A _ {n - 1} A _ {n}} = \overrightarrow {O A _ {n}} (\text {多 边 形 法 则}),
$$

$$
(- 1) \cdot \boldsymbol {a} = - \boldsymbol {a}, \quad a ^ {0} = \frac {1}{| \boldsymbol {a} |} \boldsymbol {a}.
$$

向量的加法和数乘, 统称为向量的线性运算

# 7.2.2 向量的坐标 向量运算的坐标表示

设直角坐标系  $Oxyz$ , 沿  $x$  轴、 $y$  轴和  $z$  轴正向的三个单位向量称为坐标向量, 分别记作  $\pmb{i}, \pmb{j}$  和  $\pmb{k}$ .

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/f55470eebc508739cc24e5e0b31647fdefcab5c73f3ef82a05250bb7ca7082a5.jpg)



图7.8


设向量  $\overrightarrow{OP}$  的终点为  $P(x,y,z)$ ，称  $\overrightarrow{OP}$  为点  $P$  的位置向量。由7.1节中图7.3的作法可得图7.8。

由加法定义可知

$$
\begin{array}{l} \overrightarrow {O P} = \overrightarrow {O A} + \overrightarrow {A Q} + \overrightarrow {Q P} \\ = \overrightarrow {O A} + \overrightarrow {O B} + \overrightarrow {O C}. \\ \end{array}
$$

由数乘向量定义，得

$$
\overrightarrow {O A} = x \mathbf {i}, \quad \overrightarrow {O B} = y \mathbf {j}, \quad \overrightarrow {O C} = z \mathbf {k},
$$

故

$$
\overrightarrow {O P} = x \boldsymbol {i} + y \boldsymbol {j} + z \boldsymbol {k}.
$$

简记为  $\overrightarrow{OP} = (x,y,z)$ , 且称向量  $\overrightarrow{OP}$  的坐标为  $(x,y,z)$ . 因此, 点  $P$  的位置向量的坐标与点  $P$  的坐标相同. 显然

$$
\boldsymbol {i} = (1, 0, 0), \quad \boldsymbol {j} = (0, 1, 0), \quad \boldsymbol {k} = (0, 0, 1).
$$

下面用坐标来表示向量的线性运算

设  $\pmb{a} = (a_{1}, a_{2}, a_{3}), \pmb{b} = (b_{1}, b_{2}, b_{3}), \lambda$  是实数, 则

$$
\begin{array}{l} \boldsymbol {a} \pm \boldsymbol {b} = \left(a _ {1} \boldsymbol {i} + a _ {2} \boldsymbol {j} + a _ {3} \boldsymbol {k}\right) \pm \left(b _ {1} \boldsymbol {i} + b _ {2} \boldsymbol {j} + b _ {3} \boldsymbol {k}\right) \\ = \left(a _ {1} \pm b _ {1}\right) \boldsymbol {i} + \left(a _ {2} \pm b _ {2}\right) \boldsymbol {j} + \left(a _ {3} \pm b _ {3}\right) \boldsymbol {k}, \\ \lambda \boldsymbol {a} = \lambda \left(a _ {1} \boldsymbol {i} + a _ {2} \boldsymbol {j} + a _ {3} \boldsymbol {k}\right) = \lambda a _ {1} \boldsymbol {i} + \lambda a _ {2} \boldsymbol {j} + \lambda a _ {3} \boldsymbol {k}, \\ \end{array}
$$

即

$$
\begin{array}{l} \boldsymbol {a} \pm \boldsymbol {b} = (a _ {1} \pm b _ {1}, a _ {2} \pm b _ {2}, a _ {3} \pm b _ {3}), \\ \lambda \boldsymbol {a} = (\lambda a _ {1}, \lambda a _ {2}, \lambda a _ {3}). \\ \end{array}
$$

由数乘向量定义易知, 非零向量  $\pmb{a}$  与  $\pmb{b}$  平行的充要条件是存在实数  $\lambda$ , 使得  $\pmb{a} = \lambda \pmb{b}$ . 用坐标表示就是  $(a_{1}, a_{2}, a_{3}) = (\lambda b_{1}, \lambda b_{2}, \lambda b_{3})$ , 即

$$
a _ {1} = \lambda b _ {1}, \quad a _ {2} = \lambda b _ {2}, \quad a _ {3} = \lambda b _ {3}
$$

或

$$
\frac {a _ {1}}{b _ {1}} = \frac {a _ {2}}{b _ {2}} = \frac {a _ {3}}{b _ {3}} = \lambda .
$$

注 当  $b_{1}, b_{2}, b_{3}$  中有一个为零, 如  $b_{1} = 0, b_{2}, b_{3} \neq 0$  时, 应理解为  $\frac{a_{2}}{b_{2}} = \frac{a_{3}}{b_{3}}$  且  $a_{1} = 0$ ; 当  $b_{1}, b_{2}, b_{3}$  中有两个为零, 如  $b_{1} = b_{2} = 0, b_{3} \neq 0$  时, 应理解为  $a_{1} = a_{2} = 0, a_{3} \neq 0$ .

设两点  $P_{1}(x_{1},y_{1},z_{1})$  和  $P_{2}(x_{2},y_{2},z_{2})$  ，则由减法定义得

$$
\overrightarrow {P _ {1} P _ {2}} = \overrightarrow {O P _ {2} ^ {\prime}} - \overrightarrow {O P _ {1} ^ {\prime}}.
$$

但  $\overrightarrow{OP_1} = (x_1,y_1,z_1),\overrightarrow{OP_2} = (x_2,y_2,z_2)$  ，故

$$
\overrightarrow {P _ {1} P _ {2}} = \left(x _ {2} - x _ {1}, y _ {2} - y _ {1}, z _ {2} - z _ {1}\right).
$$

例7.2.1 设  $\pmb{a} = (4, -1, 3)$ ,  $\pmb{b} = (5, 2, -2)$ , 点  $A(6, -3, 3)$ . 求:

(1)  $2a + 3b$

(2) 点  $B$  坐标, 使  $\overrightarrow{AB} = -2a$ ;

(3)  $xOy$  面上的点  $C$  的坐标, 使  $\overrightarrow{AC} / / a$ .

解 (1)  $2a + 3b = 2(4, -1, 3) + 3(5, 2, -2) = (8, -2, 6) + (15, 6, -6)$

$$
= (2 3, 4, 0).
$$

(2)  $\overrightarrow{OB} = \overrightarrow{OA} +\overrightarrow{AB} = \overrightarrow{OA} -2a$

$$
= (6, - 3, 3) - 2 (4, - 1, 3) = (6, - 3, 3) - (8, - 2, 6) = (- 2, - 1, - 3).
$$

所以点  $B$  的坐标为  $(-2, -1, -3)$

(3) 设点  $C(x, y, 0)$ , 则  $\overrightarrow{AC} = (x - 6, y + 3, -3)$ . 因为  $\overrightarrow{AC} // a$ , 所以

$$
\frac {x - 6}{4} = \frac {y + 3}{- 1} = \frac {- 3}{3}.
$$

解得  $x = 2, y = -2$ ，所以点  $C$  的坐标为  $(2, -2, 0)$

# 习题 7.2

1. 设  $2\pmb{a} + \pmb{b} = (4, 2, 3)$ ,  $\pmb{a} - \pmb{b} = (-1, 4, 3)$ , 求:

(1)  $a, b$ ;

(2)  $a + b$

(3)  $|\pmb{a} + \pmb{b}|$ ;

(4)  $|\textbf{a}| + |\textbf{b} |$

2. 已知两点  $P_{1}(4,2,1)$  和  $P_{2}(3,-2,2)$ , 求与向量  $\overrightarrow{P_1P_2}$  平行的单位向量  $\pmb{e}$ .

3. 设点  $A(2,0,-5)$ ,  $\overrightarrow{AB}=(3,-1,2)$ , 求点  $B$  的坐标

4. 设空间中有一直线过点  $M(0,1,-2)$ , 直线平行于向量  $\pmb{a} = (2,1,-2)$ , 求直线上点  $N$  的坐标, 使  $|MN| = 6$ .

# 7.3 向量的数量积、向量积

# 7.3.1 向量的数量积

设向量  $\pmb{a},\pmb{b}$  的夹角为  $\theta$  ，则称实数  $|\pmb {a}||\pmb {b}|\cos \theta$  为向量  $\pmb{a}$  与  $\pmb{b}$  的数量积，记作 $\pmb {a}\cdot \pmb{b}$  ，即

$$
\boldsymbol {a} \cdot \boldsymbol {b} = | \boldsymbol {a} | | \boldsymbol {b} | \cos \theta .
$$

数量积也称为内积或点积

当  $\pmb{a}$  或  $\pmb{b}$  为零向量时, 零向量的方向可看作是任意的, 这时定义中  $\theta$  是不确定的. 但因为模等于零, 所以总有  $a \cdot b = 0$ .

数量积有以下性质：

(1)  $\pmb{a} \cdot \pmb{b} = \pmb{b} \cdot \pmb{a}$ ;

(2)  $(\lambda \pmb{a}) \cdot \pmb{b} = \pmb{a} \cdot (\lambda \pmb{b}) = \lambda (\pmb{a} \cdot \pmb{b})$ ， $\lambda$  是实数 (结合律);

(3)  $(\pmb{a} + \pmb{b}) \cdot \pmb{c} = \pmb{a} \cdot \pmb{c} + \pmb{b} \cdot \pmb{c}, \pmb{a} \cdot (\pmb{b} + \pmb{c}) = \pmb{a} \cdot \pmb{b} + \pmb{a} \cdot \pmb{c}$  (分配律);

另外, 记  $\pmb{a} \cdot \pmb{a} = \pmb{a}^2$ , 则因为  $\pmb{a}^2 = |\pmb{a}||\pmb{a}|\cos 0$ , 所以有

(4)  $\pmb{a}^2 = |\pmb{a}|^2$  或  $|\pmb{a}| = \sqrt{\pmb{a}^2}$ ;

又为了方便, 认为零向量与任何向量都是垂直的, 则有

(5)  $\mathbf{a} \bot \mathbf{b} \Leftrightarrow \mathbf{a} \cdot \mathbf{b} = 0$ .

这是因为  $\pmb{a} \cdot \pmb{b} = |\pmb{a}||\pmb{b}|\cos \theta$ ，故

$$
\pmb {a} \cdot \pmb {b} = 0   \Leftrightarrow   | \pmb {a} | = 0   \text {或}   | \pmb {b} | = 0   \text {或}   \cos \theta = 0
$$

$$
\Leftrightarrow \pmb {a} = 0   \text {或}   \pmb {b} = 0   \text {或}   \theta = 9 0 ^ {\circ}.
$$

在空间直角坐标系  $Oxyz$  中, 设向量  $\pmb{a} = (a_{1}, a_{2}, a_{3}), \pmb{b} = (b_{1}, b_{2}, b_{3})$ , 则

$$
\begin{array}{l} \boldsymbol {a} \cdot \boldsymbol {b} = \left(a _ {1} \boldsymbol {i} + a _ {2} \boldsymbol {j} + a _ {3} \boldsymbol {k}\right) \cdot \left(b _ {1} \boldsymbol {i} + b _ {2} \boldsymbol {j} + b _ {3} \boldsymbol {k}\right) \\ = a _ {1} b _ {1} \boldsymbol {i} ^ {2} + a _ {1} b _ {2} (\boldsymbol {i} \cdot \boldsymbol {j}) + a _ {1} b _ {3} (\boldsymbol {i} \cdot \boldsymbol {k}) \\ + a _ {2} b _ {1} (\boldsymbol {j} \cdot \boldsymbol {i}) + a _ {2} b _ {2} \boldsymbol {j} ^ {2} + a _ {2} b _ {3} (\boldsymbol {j} \cdot \boldsymbol {k}) \\ + a _ {3} b _ {1} (\boldsymbol {k} \cdot \boldsymbol {i}) + a _ {3} b _ {2} (\boldsymbol {k} \cdot \boldsymbol {j}) + a _ {3} b _ {3} \boldsymbol {k} ^ {2}. \\ \end{array}
$$

由于坐标向量  $\pmb{i},\pmb{j},\pmb{k}$  是两两垂直的单位向量，所以

$$
\boldsymbol {i} ^ {2} = \boldsymbol {j} ^ {2} = \boldsymbol {k} ^ {2} = 1,
$$

$$
\boldsymbol {i} \cdot \boldsymbol {j} = \boldsymbol {j} \cdot \boldsymbol {k} = \boldsymbol {k} \cdot \boldsymbol {i} = 0.
$$

因此得到

$$
\boldsymbol {a} \cdot \boldsymbol {b} = a _ {1} b _ {1} + a _ {2} b _ {2} + a _ {3} b _ {3}.
$$

由 (4) 得

$$
| \pmb {a} | = \sqrt {a _ {1} ^ {2} + a _ {2} ^ {2} + a _ {3} ^ {2}}.
$$

当  $a, b \neq 0$  时，记  $a, b$  的夹角为  $\theta$ ，则

$$
\cos \theta = \frac {\boldsymbol {a} \cdot \boldsymbol {b}}{| \boldsymbol {a} | | \boldsymbol {b} |} = \frac {a _ {1} b _ {1} + a _ {2} b _ {2} + a _ {3} b _ {3}}{\sqrt {a _ {1} ^ {2} + a _ {2} ^ {2} + a _ {3} ^ {2}} \sqrt {b _ {1} ^ {2} + b _ {2} ^ {2} + b _ {3} ^ {2}}}.
$$

例7.3.1 设  $a = 2i + 2j - k, b = i - j + k,$  求：

(1)  $\pmb{a} \cdot \pmb{b}$ ; (2)  $\pmb{a}, \pmb{b}$  的夹角  $\theta$ .

解 (1)  $\pmb{a} \cdot \pmb{b} = 2 \cdot 1 + 2 \cdot (-1) + (-1) \cdot 1 = -1$ .

(2)  $|a| = \sqrt{2^2 + 2^2 + (-1)^2} = 3, |b| = \sqrt{1^2 + (-1)^2 + 1^2} = \sqrt{3}$ , 故

$$
\cos \theta = \frac {\boldsymbol {a} \cdot \boldsymbol {b}}{| \boldsymbol {a} | | \boldsymbol {b} |} = \frac {- \sqrt {3}}{9}, \quad \theta = \pi - \arccos  \frac {\sqrt {3}}{9}.
$$

例7.3.2 设  $a, b$  是非零向量，证明向量  $a - \lambda b$  垂直于  $b$ ，其中  $\lambda = \frac{a \cdot b}{|b|^2}$

证 因为  $(\pmb{a} - \lambda \pmb{b}) \cdot \pmb{b} = \pmb{a} \cdot \pmb{b} - \lambda \pmb{b}^2 = \pmb{a} \cdot \pmb{b} - \frac{\pmb{a} \cdot \pmb{b}}{|\pmb{b}|^2} |\pmb{b}|^2 = 0$  故  $\pmb{a} - \lambda \pmb{b}$  垂直于  $\pmb{b}$ .

向量可以用方向、模来描述, 这是向量的几何表示; 在空间直角坐标系中向量又可以用坐标来确定, 这是向量的代数表示. 它们之间有何关系呢?

设非零向量  $\pmb{a}$  与三个坐标轴正向的夹角分别为  $\alpha, \beta, \gamma$ $(0 \leqslant \alpha, \beta, \gamma \leqslant \pi)$ , 则称  $\alpha, \beta, \gamma$  为向量  $\pmb{a}$  的方向角. 称方向角的余弦  $\cos \alpha, \cos \beta, \cos \gamma$  为向量  $\pmb{a}$  的方向余弦 (图7.9).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/4ec1699872c2be29f1729cdccf2fc05a3e4dc06b4b9e4f5399f411c157fd0fa1.jpg)



图7.9


方向角完全能确定向量的方向

设  $\pmb{a} = (a_{1}, a_{2}, a_{3})$ ，则

$$
\cos \alpha = \frac {\boldsymbol {a} \cdot \boldsymbol {i}}{| \boldsymbol {a} | | \boldsymbol {i} |} = \frac {a _ {1}}{| \boldsymbol {a} |} = \frac {a _ {1}}{\sqrt {a _ {1} ^ {2} + a _ {2} ^ {2} + a _ {3} ^ {2}}};
$$

同样,

$$
\cos \beta = \frac {a _ {2}}{| \boldsymbol {a} |} = \frac {a _ {2}}{\sqrt {a _ {1} ^ {2} + a _ {2} ^ {2} + a _ {3} ^ {2}}}, \quad \cos \gamma = \frac {a _ {3}}{| \boldsymbol {a} |} = \frac {a _ {3}}{\sqrt {a _ {1} ^ {2} + a _ {2} ^ {2} + a _ {3} ^ {2}}}.
$$

于是, 向量  $\pmb{a}$  的单位向量

$$
\boldsymbol {a} ^ {0} = \frac {1}{| \boldsymbol {a} |} \boldsymbol {a} = \frac {\left(a _ {1} , a _ {2} , a _ {3}\right)}{\sqrt {a _ {1} ^ {2} + a _ {2} ^ {2} + a _ {3} ^ {2}}} = (\cos \alpha , \cos \beta , \cos \gamma).
$$

就是说, 向量  $\pmb{a}$  的单位向量  $\pmb{a}^{0}$  的分量就是向量  $\pmb{a}$  的方向余弦. 由  $|\pmb{a}^{0}| = 1$ , 易知

$$
\cos^ {2} \alpha + \cos^ {2} \beta + \cos^ {2} \gamma = 1.
$$

例7.3.3 已知两点  $P_{1}(1, -2, 3), P_{2}(-3, 2, 1)$ ，求向量  $\overrightarrow{P_{1}P_{2}}$  的模、方向余弦和它的单位向量  $\pmb{p^{0}}$ .

解  $\overrightarrow{P_1P_2} = (-3 - 1,2 - (-2),1 - 3) = (-4,4, - 2)$

$$
\begin{array}{l} \left| \overrightarrow {P _ {1} P _ {2}} \right| = \sqrt {(- 4) ^ {2} + 4 ^ {2} + (- 2) ^ {2}} = 6, \\ \cos \alpha = - \frac {2}{3}, \quad \cos \beta = \frac {2}{3}, \quad \cos \gamma = - \frac {1}{3}, \\ \boldsymbol {p} ^ {0} = \left( \begin{array}{c c} - \frac {2}{3}, & \frac {2}{3}, - \frac {1}{3} \end{array} \right). \\ \end{array}
$$

# 7.3.2 向量的向量积

如图7.10所示，设向量  $\pmb{a},\pmb{b}$  的夹角为  $\theta$  ，向量  $\pmb{a},\pmb{b}$  的向量积是一个向量，记为 $\pmb {a}\times \pmb{b}$  ，它的模

$$
\left| \boldsymbol {a} \times \boldsymbol {b} \right| = \left| \boldsymbol {a} \right| \left| \boldsymbol {b} \right| \sin \theta ,
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/7f10c77ad066bc89eb66db200cef686fbac978777fb6d7f0fd8be5dfd314c2f2.jpg)



图7.10


它的方向垂直于  $\pmb{a}$  ，又垂直于  $\pmb{b}$  ，且  $\pmb{a},\pmb{b},\pmb{a}\times \pmb{b}$  构成右手系.当  $\pmb{a}$  或  $\pmb{b}$  为零向量时，  $|\pmb {a}\times \pmb {b}| = 0$  ，故

$$
\boldsymbol {a} \times \boldsymbol {b} = \boldsymbol {0}.
$$

向量积也称为外积或叉积

向量的向量积有以下性质：

(1)  $\pmb{a} \times \pmb{b} = -\pmb{b} \times \pmb{a}$  (反交换律);

(2)  $(\lambda \pmb{a}) \times \pmb{b} = \pmb{a} \times (\lambda \pmb{b}) = \lambda (\pmb{a} \times \pmb{b}), \lambda$  是实数 (结合律);

(3)  $(\pmb{a} + \pmb{b}) \times \pmb{c} = \pmb{a} \times \pmb{c} + \pmb{b} \times \pmb{c}, \pmb{a} \times (\pmb{b} + \pmb{c}) = \pmb{a} \times \pmb{b} + \pmb{a} \times \pmb{c}$  (分配律).

另外, 因为  $\pmb{a} \times \pmb{a} = -\pmb{a} \times \pmb{a}$ , 所以

(4)  $\pmb{a} \times \pmb{a} = 0$ ;

又为了方便, 认为零向量与任何向量都是平行的, 则有

(5)  $\mathbf{a} / / \mathbf{b} \Leftrightarrow \mathbf{a} \times \mathbf{b} = \mathbf{0}$ .

这是因为

$$
\begin{array}{l} \boldsymbol {a} \times \boldsymbol {b} = \mathbf {0} \Leftrightarrow | \boldsymbol {a} \times \boldsymbol {b} | = | \boldsymbol {a} | | \boldsymbol {b} | \sin \theta = 0 \\ \Leftrightarrow | \pmb {a} | = 0   \text {或}   | \pmb {b} | = 0   \text {或}   \sin \theta = 0 \\ \Leftrightarrow \pmb {a} = \pmb {0}   \text {或}   \pmb {b} = \pmb {0}   \text {或}   \theta = 0, \pi . \\ \end{array}
$$

另外，向量积的几何意义是

(6)  $|\pmb{a} \times \pmb{b}|$  等于以向量  $\pmb{a}, \pmb{b}$  为邻边的平行四边形的面积.

在空间直角坐标系  $Oxyz$  中, 设向量  $\pmb{a} = (a_{1}, a_{2}, a_{3}), \pmb{b} = (b_{1}, b_{2}, b_{3})$ , 则

$$
\begin{array}{l} \boldsymbol {a} \times \boldsymbol {b} = \left(a _ {1} \boldsymbol {i} + a _ {2} \boldsymbol {j} + a _ {3} \boldsymbol {k}\right) \times \left(b _ {1} \boldsymbol {i} + b _ {2} \boldsymbol {j} + b _ {3} \boldsymbol {k}\right) \\ = a _ {1} b _ {1} (\boldsymbol {i} \times \boldsymbol {i}) + a _ {1} b _ {2} (\boldsymbol {i} \times \boldsymbol {j}) + a _ {1} b _ {3} (\boldsymbol {i} \times \boldsymbol {k}) \\ + a _ {2} b _ {1} (\boldsymbol {j} \times \boldsymbol {i}) + a _ {2} b _ {2} (\boldsymbol {j} \times \boldsymbol {j}) + a _ {2} b _ {3} (\boldsymbol {j} \times \boldsymbol {k}) \\ + a _ {3} b _ {1} (\boldsymbol {k} \times \boldsymbol {i}) + a _ {3} b _ {2} (\boldsymbol {k} \times \boldsymbol {j}) + a _ {3} b _ {3} (\boldsymbol {k} \times \boldsymbol {k}). \\ \end{array}
$$

由于

$$
\boldsymbol {i} \times \boldsymbol {i} = \boldsymbol {j} \times \boldsymbol {j} = \boldsymbol {k} \times \boldsymbol {k} = \mathbf {0},
$$

$$
\boldsymbol {i} \times \boldsymbol {j} = \boldsymbol {k}, \boldsymbol {j} \times \boldsymbol {k} = \boldsymbol {i}, \boldsymbol {k} \times \boldsymbol {i} = \boldsymbol {j}, \boldsymbol {j} \times \boldsymbol {i} = - \boldsymbol {k}, \boldsymbol {k} \times \boldsymbol {j} = - \boldsymbol {i}, \boldsymbol {i} \times \boldsymbol {k} = - \boldsymbol {j},
$$

所以

$$
\boldsymbol {a} \times \boldsymbol {b} = (a _ {2} b _ {3} - a _ {3} b _ {2}) \boldsymbol {i} + (a _ {3} b _ {1} - a _ {1} b _ {3}) \boldsymbol {j} + (a _ {1} b _ {2} - a _ {2} b _ {1}) \boldsymbol {k}.
$$

为了便于记忆, 可用三阶行列式记成

$$
\boldsymbol {a} \times \boldsymbol {b} = \left| \begin{array}{c c c} \boldsymbol {i} & \boldsymbol {j} & \boldsymbol {k} \\ a _ {1} & a _ {2} & a _ {3} \\ b _ {1} & b _ {2} & b _ {3} \end{array} \right| = \left(\left| \begin{array}{c c c} a _ {2} & a _ {3} \\ b _ {2} & b _ {3} \end{array} \right|, - \left| \begin{array}{c c c} a _ {1} & a _ {3} \\ b _ {1} & b _ {3} \end{array} \right|, \left| \begin{array}{c c c} a _ {1} & a _ {2} \\ b _ {1} & b _ {2} \end{array} \right|\right) ^ {\text {①}}.
$$

例7.3.4 设  $a = 2i - 2j - k, b = i - k,$  求同时垂直于  $\pmb{a}$  和  $\pmb{b}$  的单位向量

解 所求向量平行于  $a \times b$

$$
\boldsymbol {a} \times \boldsymbol {b} = \left| \begin{array}{c c c} \boldsymbol {i} & \boldsymbol {j} & \boldsymbol {k} \\ 2 & - 2 & - 1 \\ 1 & 0 & - 1 \end{array} \right| = \left(\left| \begin{array}{c c} - 2 & - 1 \\ 0 & - 1 \end{array} \right|, - \left| \begin{array}{c c} 2 & - 1 \\ 1 & - 1 \end{array} \right|, \left| \begin{array}{c c} 2 & - 2 \\ 1 & 0 \end{array} \right|\right) = (2, 1, 2),
$$

$$
\left| \boldsymbol {a} \times \boldsymbol {b} \right| = \sqrt {2 ^ {2} + 1 ^ {2} + 2 ^ {2}} = 3,
$$

所以单位向量为  $\pm \frac{1}{|\pmb{a}\times\pmb{b}|}\cdot \pmb {a}\times \pmb {b} = \pm \left(\frac{2}{3},\frac{1}{3},\frac{2}{3}\right).$

例7.3.5 设三角形顶点为  $A(0, -2, 1), B(4, 0, -1), C(-1, -2, 3)$ ，求  $\triangle ABC$  的面积.

解 三角形的面积等于以  $\overrightarrow{AB}, \overrightarrow{AC}$  为邻边的平行四边形的面积的一半, 由向量积的模的几何意义可知

$$
S = \frac {1}{2} \left| \overrightarrow {A B} \times \overrightarrow {A C} \right|.
$$

因为  $\overrightarrow{AB} = (4,2, - 2),\overrightarrow{AC} = (-1,0,2)$  ，所以

$$
\overrightarrow {A B} \times \overrightarrow {A C} = \left| \begin{array}{c c c} \boldsymbol {i} & \boldsymbol {j} & \boldsymbol {k} \\ 4 & 2 & - 2 \\ - 1 & 0 & 2 \end{array} \right| = (4, - 6, 2),
$$

于是

$$
S = \frac {1}{2} \sqrt {4 ^ {2} + (- 6) ^ {2} + 2 ^ {2}} = \frac {1}{2} \sqrt {5 6} = \sqrt {1 4}.
$$

$$
\left| \begin{array}{c c} a _ {1} & a _ {2} \\ b _ {1} & b _ {2} \end{array} \right| = a _ {1} b _ {2} - a _ {2} b _ {1},
$$

$$
\begin{array}{l} \left| \begin{array}{l l l} a _ {1} & a _ {2} & a _ {3} \\ b _ {1} & b _ {2} & b _ {3} \\ c _ {1} & c _ {2} & c _ {3} \end{array} \right| = a _ {1} \left| \begin{array}{l l} b _ {2} & b _ {3} \\ c _ {2} & c _ {3} \end{array} \right| - a _ {2} \left| \begin{array}{l l} b _ {1} & b _ {3} \\ c _ {1} & c _ {3} \end{array} \right| + a _ {3} \left| \begin{array}{l l} b _ {1} & b _ {2} \\ c _ {1} & c _ {2} \end{array} \right| \\ = a _ {1} b _ {2} c _ {3} + a _ {2} b _ {3} c _ {1} + a _ {3} b _ {1} c _ {2} - a _ {1} b _ {3} c _ {2} - a _ {2} b _ {1} c _ {3} - a _ {3} b _ {2} c _ {1}. \\ \end{array}
$$

# *7.3.3 向量的混合积

设向量  $\pmb{a},\pmb{b},\pmb{c}$  ，则称实数  $(\pmb {a}\times \pmb {b})\cdot \pmb{c}$  为向量  $\pmb{a}$ $b,c$  的混合积.

如图7.11所示，设向量  $\pmb{a},\pmb{b},\pmb{c}$  有公共始点  $o$  三个向量张成一个平行六面体．  $\pmb{a}\times \pmb{b}$  是垂直于向量  $\pmb{a},\pmb{b}$  所确定的底平面  $OAB$  的向量,记  $\pmb {a}\times \pmb{b}$  和 $\pmb{c}$  的夹角为  $\theta ,$  则

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/a0eec4858dd65b3b343a9860260d7169cc4ff92f549cc97109f5da9cc46e4043.jpg)



图7.11


$$
(\boldsymbol {a} \times \boldsymbol {b}) \cdot \boldsymbol {c} = | \boldsymbol {a} \times \boldsymbol {b} | | \boldsymbol {c} | \cos \theta .
$$

由于  $|\pmb{a} \times \pmb{b}|$  等于以  $\pmb{a}, \pmb{b}$  为邻边的底面平行四边形的面积  $S$ ,  $|\pmb{c}||\cos \theta|$  等于平行六面体的高  $h$ , 所以  $|(a \times b) \cdot c| = |a \times b||c||\cos \theta| = Sh$ . 于是可知混合积的几何意义:

$\left|\left(\boldsymbol{a} \times \boldsymbol{b}\right) \cdot \boldsymbol{c}\right|$  等于  $\boldsymbol{a}, \boldsymbol{b}, \boldsymbol{c}$  所张成的平行六面体的体积, 且当  $\boldsymbol{a}, \boldsymbol{b}, \boldsymbol{c}$  成右手系时,  $\theta$  是锐角,  $(\boldsymbol{a} \times \boldsymbol{b}) \cdot \boldsymbol{c} > 0$ ; 当  $\boldsymbol{a}, \boldsymbol{b}, \boldsymbol{c}$  成左手系时,  $\theta$  是钝角,  $(\boldsymbol{a} \times \boldsymbol{b}) \cdot \boldsymbol{c} < 0$ .

由此可以推得混合积的以下性质：

(1)  $(\pmb{a} \times \pmb{b}) \cdot \pmb{c} = (\pmb{b} \times \pmb{c}) \cdot \pmb{a} = (\pmb{c} \times \pmb{a}) \cdot \pmb{b}$

$$
= - (\boldsymbol {b} \times \boldsymbol {a}) \cdot \boldsymbol {c} = - (\boldsymbol {c} \times \boldsymbol {b}) \cdot \boldsymbol {a} = - (\boldsymbol {a} \times \boldsymbol {c}) \cdot \boldsymbol {b};
$$

(2) 三向量  $\pmb{a}, \pmb{b}, \pmb{c}$  共面  $\Leftrightarrow (\pmb{a} \times \pmb{b}) \cdot \pmb{c} = 0$ . 特别地, 当  $\pmb{a}, \pmb{b}, \pmb{c}$  中有两个向量相等时, 混合积为 0, 即  $(\pmb{a} \times \pmb{a}) \cdot \pmb{b} = (\pmb{a} \times \pmb{b}) \cdot \pmb{a} = (\pmb{a} \times \pmb{b}) \cdot \pmb{b} = 0$ .

在空间直角坐标系中, 设  $\pmb{a} = (a_{1}, a_{2}, a_{3}), \pmb{b} = (b_{1}, b_{2}, b_{3}), \pmb{c} = (c_{1}, c_{2}, c_{3})$ , 由向量积、数量积和三阶行列式的计算公式可得

$$
\begin{array}{l} \left(\boldsymbol {a} \times \boldsymbol {b}\right) \cdot \boldsymbol {c} = (\boldsymbol {b} \times \boldsymbol {c}) \cdot \boldsymbol {a} = \left(\left| \begin{array}{l l} b _ {2} & b _ {3} \\ c _ {2} & c _ {3} \end{array} \right|, - \left| \begin{array}{l l} b _ {1} & b _ {3} \\ c _ {1} & c _ {3} \end{array} \right|, & \left| \begin{array}{l l} b _ {1} & b _ {2} \\ c _ {1} & c _ {2} \end{array} \right|\right) \cdot \left(a _ {1}, a _ {2}, a _ {3}\right) \\ = a _ {1} \left| \begin{array}{c c} b _ {2} & b _ {3} \\ c _ {2} & c _ {3} \end{array} \right| - a _ {2} \left| \begin{array}{c c} b _ {1} & b _ {3} \\ c _ {1} & c _ {3} \end{array} \right| + a _ {3} \left| \begin{array}{c c} b _ {1} & b _ {2} \\ c _ {1} & c _ {2} \end{array} \right| = \left| \begin{array}{c c c} a _ {1} & a _ {2} & a _ {3} \\ b _ {1} & b _ {2} & b _ {3} \\ c _ {1} & c _ {2} & c _ {3} \end{array} \right|. \\ \end{array}
$$

例7.3.6 已知四面体的四个顶点为  $A(2, -1, 2), B(2, 3, 0), C(0, 3, 2), D(0, -1, 0)$ ，求四面体的体积  $V$  和点  $A$  到平面  $BCD$  的距离  $d$ .

解  $\overrightarrow{DA} = (2,0,2),\overrightarrow{DB} = (2,4,0),\overrightarrow{DC} = (0,4,2)$  因为四面体的体积是由  $\overrightarrow{DA},\overrightarrow{DB}$  和  $\overrightarrow{DC}$  所张成的平行六面体的体积的  $1 / 6$  ，所以

$$
V = \frac {1}{6} \left| \begin{array}{c c c} 2 & 0 & 2 \\ 2 & 4 & 0 \\ 0 & 4 & 2 \end{array} \right| = \frac {1 6}{3}.
$$

以  $\overrightarrow{DB},\overrightarrow{DC}$  为邻边的三角形的面积为

$$
S = \frac {1}{2} \left| \overrightarrow {D B} \times \overrightarrow {D C} \right| = \frac {1}{2} | (8, - 4, 8) | = \frac {1}{2} \cdot 1 2 = 6.
$$

由于  $V = \frac{1}{3} Sd,$  故  $d = \frac{3V}{S} = \frac{16}{6} = \frac{8}{3}.$

# 习题 7.3

1. 已知  $\pmb{a} = 3\pmb{i} + 2\pmb{j} - \pmb{k}, \pmb{b} = -4\pmb{i} + 2\pmb{j} - \pmb{k}$ , 求:

(1)  $\mathbf{a} \cdot \mathbf{b}$ ;

(2)  $(2\pmb{a})\cdot (3\pmb{b})$

(3)  $(\pmb{a} + \pmb{b})^2$

(4)  $\pmb{a},\pmb{b}$  的夹角  $\theta$

(5)  $(\pmb{a} + \pmb{b}) \cdot (\pmb{a} - \pmb{b})$

2. 证明向量  $\pmb{x} = (\pmb{a} \cdot \pmb{c})\pmb{b} - (\pmb{b} \cdot \pmb{c})\pmb{a}$  与向量  $\pmb{c}$  垂直

3. 设  $a = 12i + 9j - 5k, b = 4i + 3j - 5k,$  求  $\lambda$  ，使  $a - \lambda b$  垂直于  $\pmb{a}$  ：

4. 求以下行列式的值：

(1)  $\left| \begin{array}{ll}1 & -2\\ 3 & -4 \end{array} \right|$

(2)  $\left| \begin{array}{cc}1 & 3\\ \cdot -2 & -4 \end{array} \right|$

(3)  $\left| \begin{array}{rrr}a & b & c\\ 1 & -2 & -1\\ 2 & -1 & 3 \end{array} \right|;$

(4)  $\left| \begin{array}{rrr}2 & -3 & 1\\ 1 & -1 & 3\\ 1 & -2 & 0 \end{array} \right|$

5. 已知向量  $a = (-3,2, - 6)$  ，求向量  $\pmb{a}$  的模、方向余弦、方向角，以及向量  $\pmb{a}$  的单位向量  $\pmb{a}^{0}$

6. 设平行四边形  $ABCD$  的顶点为  $A(3,0,-1)$ ,  $B(4,-3,0)$  和  $C(5,-1,2)$ , 求:

(1) 点  $D$  的坐标；

(2) 平行四边形的面积

7. 求同时垂直于向量  $\pmb{a} = (3,6,8)$  和  $\pmb{x}$  轴的单位向量

8. 已知向量  $\pmb{a} = (2, -3, 1), \pmb{b} = (1, -1, 3), \pmb{c} = (1, -2, 0)$ ，求：

(1)  $\pmb{a} \times \pmb{b}$ ;

(2)  $(2\pmb{a})\times (3\pmb {b})$

(3)  $(\pmb{a} + \pmb{b}) \times (\pmb{a} - \pmb{b})$

(4)  $(\pmb{a} \times \pmb{b}) \cdot \pmb{c}$ .

9. 已知三角形三顶点为  $A(1, -2, 0)$ ,  $B(0, -1, -2)$  和  $C(2, 0, -4)$ , 求  $BC$  边上的高的长度.

10. 判断下列各组向量是否共面：

(1)  $\pmb{a} = 3\pmb{i} - 2\pmb{j} - \pmb{k}, \pmb{b} = 5\pmb{i} + 4\pmb{j} - 3\pmb{k}, \pmb{c} = 11\pmb{i} - \pmb{k};$

(2)  $\pmb{a} = (0, -1, 3), \pmb{b} = (2, -2, 0), \pmb{c} = (-1, 2, -3)$ .

11. 计算由向量  $a, b, c$  张成的平行六面体体积：

(1)  $\mathbf{a} = \mathbf{i}, \mathbf{b} = \mathbf{i} + \mathbf{j}, \mathbf{c} = \mathbf{i} + \mathbf{j} + \mathbf{k};$

(2)  $\pmb{a} = (-1, 1, 2), \pmb{b} = (1, -1, 3), \quad \pmb{c} = (2, 1, 1)$ .

12. 已知四面体的顶点为  $A(2, -1, 2), B(2, 3, 0), C(0, -3, 2), D$  在  $\pmb{y}$  轴上，四面体的体积为5，求点  $D$  的坐标

13. 设  $(\pmb{a} \times \pmb{b}) \cdot \pmb{c} = 2$ ，求  $[(a + b) \times (b + c)] \cdot (c + a)$  的值

# 7.4 平面的方程

设平面过点  $P_0(x_0, y_0, z_0)$ , 且垂直于非零向量  $\pmb{n} = (A, B, C)$ , 这平面的位置就

完全确定了. 我们称向量  $\pmb{n}$  为平面的法向量

设点  $P(x,y,z)$  是平面上的任一点(图7.12)，则  $\overrightarrow{P_0P} \perp \mathbf{n}$ ，于是

$$
\boldsymbol {n} \cdot \overrightarrow {P _ {0} P} = 0.
$$

而  $\overrightarrow{P_0P} = (x - x_0,y - y_0,z - z_0)$  ，故平面上任一点  $P$  的坐标满足方程

$$
A (x - x _ {0}) + B (y - y _ {0}) + C (z - z _ {0}) = 0. \tag {7.4.1}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/630b815c26d302afe98feed9526f5659e533e37f7c71575b7f75428eb8507091.jpg)



图7.12


方程 (7.4.1) 称为平面的点法式方程

整理方程(7.4.1)，记  $D = -(Ax_0 + By_0 + Cz_0)$  ，方程(7.4.1）可写成

$$
A x + B y + C z + D = 0 (A 、 B 、 C \text {不 全 为 零}). \tag {7.4.2}
$$

对方程(7.4.2)，不妨假设  $A\neq 0$  ，则(7.4.2)又可写成

$$
A \left[ x - \left(- \frac {D}{A}\right) \right] + B (y - 0) + C (z - 0) = 0,
$$

这说明(7.4.2)是过点  $\left(-\frac{D}{A},0,0\right)$  ，法向量为  $(A,B,C)$  的平面的方程.可见，任一平面可用三元一次方程(7.4.2)来表示，而任一三元一次方程(7.4.2)总表示一平面因此，方程(7.4.2)称为平面的一般式方程

例7.4.1 已知平面过三点  $P_{1}(1,0,1), P_{2}(0,-4,2), P_{3}(2,-2,3)$ ，求平面方程

解 由于向量  $\overrightarrow{P_1P_2},\overrightarrow{P_1P_3}$  都垂直于平面的法向量, 故可以取法向量

$$
\boldsymbol {n} = \overrightarrow {P _ {1} P _ {2}} \times \overrightarrow {P _ {1} P _ {3}} = (- 1, - 4, 1) \times (1, - 2, 2) = (- 6, 3, 6).
$$

又平面过点  $P_{1}(1,0,1)$  ，用点法式方程得到平面方程

$$
- 6 (x - 1) + 3 (y - 0) + 6 (z - 1) = 0,
$$

即  $2x - y - 2z = 0$

例7.4.2 已知两点  $M(2, -1, -3)$  和  $N(0, 3, -1)$ , 求线段  $MN$  的垂直平分面的方程.

解 这平面过线段  $MN$  的中点  $(1, 1, -2)$ , 且法向量  $\pmb{n} = \overrightarrow{MN} = (-2, 4, 2)$ , 所以平面方程为

$$
- 2 (x - 1) + 4 (y - 1) + 2 (z + 2) = 0,
$$

即  $x - 2y - z - 1 = 0$

例7.4.3 求过点  $(1, -1, 3)$  且平行于平面  $\Pi: x - 2y + 3z - 4 = 0$  的平面方程

解法一 所求平面平行于已知平面, 法向量就是平面  $\Pi$  的法向量  $\pmb{n} = (1, -2, 3)$ , 所以所求平面方程为

$$
(x - 1) - 2 (y + 1) + 3 (z - 3) = 0,
$$

即  $x - 2y + 3z - 12 = 0$

解法二 所求平面与已知平面的法向量相同, 故可设所求平面为

$$
x - 2 y + 3 z + D = 0.
$$

将点  $(1, -1, 3)$  的坐标代入以上方程，得

$$
1 - 2 \cdot (- 1) + 3 \cdot 3 + D = 0,
$$

所以  $D = -12$  ，所求方程为

$$
x - 2 y + 3 z - 1 2 = 0.
$$

对于一些特殊形式的三元一次方程(7.4.2)所表示的平面, 其位置也是特殊的:

(1) 当  $D = 0$  时, 方程 (7.4.2) 成为  $Ax + By + Cz = 0$ , 表示的平面过原点;

(2) 当  $C = 0$  时, 方程 (7.4.2) 成为  $Ax + By + D = 0$ , 表示的平面平行于  $z$  轴;

(3) 当  $B = C = 0$  时, 方程 (7.4.2) 成为  $Ax + D = 0$ , 表示的平面平行于平面  $yOz$ .

特别地, 当  $C = D = 0$  时, 平面过  $z$  轴; 当  $B = C = D = 0$  时, 平面即  $yOz$  平面.

同样, 当  $A = 0, B = 0, A = B = 0$  或  $A = B = D = 0$  等情况, 也有类似的结论.

例7.4.4 求过  $y$  轴和点  $(-3,1,2)$  的平面方程

解 由上面讨论, 可设平面方程为  $Ax + Cz = 0$ . 把点  $(-3,1,2)$  代入, 得

$$
- 3 A + 2 C = 0.
$$

取非零解  $A = 2, C = 3$  ，得所求方程为

$$
2 x + 3 z = 0.
$$

现在考虑两个平面的夹角 (指两平面所成的 4 个二面角中不大于直角的二面角的平面角). 设两平面方程为

$$
\Pi_ {i}: A _ {i} x + B _ {i} y + C _ {i} z + D _ {i} = 0, \quad i = 1, 2.
$$

如图7.13所示，记  $\Pi_1$  和  $\Pi_2$  的夹角为  $\theta$  ，它们的法向量 $\pmb{n}_1$  和  $\pmb{n}_2$  的夹角为  $\varphi$  ，则

$$
\theta = \left\{ \begin{array}{l l} \varphi , & \quad 0 \leqslant \varphi \leqslant \pi / 2, \\ \pi - \varphi , & \quad \pi / 2 <   \varphi \leqslant \pi , \end{array} \right.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/ee0bd60245de57e97cbef4458ede9ce4e2459e66256707b7b6344ebca171c228.jpg)



图7.13


因此

$$
\cos \theta = | \cos \phi | = \frac {| \boldsymbol {n} _ {1} \cdot \boldsymbol {n} _ {2} |}{| \boldsymbol {n} _ {1} | | \boldsymbol {n} _ {2} |} = \frac {\left| A _ {1} A _ {2} + B _ {1} B _ {2} + C _ {1} C _ {2} \right|}{\sqrt {A _ {1} ^ {2} + B _ {1} ^ {2} + C _ {1} ^ {2}} \sqrt {A _ {2} ^ {2} + B _ {2} ^ {2} + C _ {2} ^ {2}}}.
$$

特别地, 两平面互相垂直的充要条件是  $A_{1}A_{2} + B_{1}B_{2} + C_{1}C_{2} = 0$ .

例7.4.5 求两平面  $x - y + 2z - 1 = 0$  和  $x + y - z - 6 = 0$  的夹角

解 两平面的法向量分别是  $\pmb{n}_1 = (1, -1, 2)$ ,  $\pmb{n}_2 = (1, 1, -1)$ . 于是

$$
\cos \theta = \frac {| \pmb {n} _ {1} \cdot \pmb {n} _ {2} |}{| \pmb {n} _ {1} | | \pmb {n} _ {2} |} = \frac {2}{\sqrt {6} \sqrt {3}} = \frac {\sqrt {2}}{3},
$$

故两平面的夹角  $\theta = \arccos \frac{\sqrt{2}}{3}$

例7.4.6 设平面  $\Pi$  过两点  $M(2, -1, -3)$  和  $N(0, 3, -1)$ , 且垂直于平面  $\Pi_1: 2x - 2y + z - 3 = 0$ , 求平面  $\Pi$  的方程.

解法一 设所求平面的法向量为  $\pmb{n} = (A, B, C)$ , 则  $\pmb{n}$  垂直于  $\overrightarrow{MN} = (-2, 4, 2)$ . 又  $\pmb{n}$  垂直于平面  $\Pi_1$  的法向量  $\pmb{n}_1 = (2, -2, 1)$ , 所以

$$
\left\{ \begin{array}{l} - 2 A + 4 B + 2 C = 0, \\ 2 A - 2 B + C = 0. \end{array} \right.
$$

解得  $A = -2C, B = -3C / 2.$  令  $C = 2$  ，则  $\pmb {n} = (-4, - 3,2)$  .由点法式方程得平面方程

$$
- 4 (x - 0) - 3 (y - 3) + 2 (z + 1) = 0,
$$

即  $4x + 3y - 2z - 11 = 0$

解法二 所求平面的法向量  $\pmb{n}$  既垂直于  $\overrightarrow{MN} = (-2,4,2)$ , 又垂直于平面  $\Pi_1$  的法向量  $n_1 = (2, -2, 1)$ , 所以

$$
\boldsymbol {n} = \overrightarrow {M N} \times \boldsymbol {n} _ {1} = (- 2, 4, 2) \times (2, - 2, 1) = (8, 6, - 4).
$$

由点法式方程得平面方程

$$
8 (x - 0) + 6 (y - 3) - 4 (z + 1) = 0,
$$

即  $4x + 3y - 2z - 11 = 0$

# 习题 7.4

1. 求下列各平面的方程：

(1) 过点  $(2, -1, 3)$ , 且法向量为  $(-2, 1, 1)$ ;

(2) 过点  $(2, -1, 3)$ , 且垂直于  $y$  轴;

(3) 过点  $(2, -1, 3)$ , 且平行于平面  $3x - 7y + 5z - 12 = 0$ ;

(4) 过点  $(2, -1, 3)$ , 且与两平面  $x - y + z - 1 = 0$  和  $2x + y + z - 1 = 0$  都垂直;

(5) 过两点  $(4,0,-2)$  和  $(5,1,7)$  且平行于  $x$  轴；

(6) 已知点  $M(3, -1, 2)$  和  $N(4, -2, -1)$ , 过点  $M$  且垂直于  $\overrightarrow{MN}$ ;

(7) 过三点  $(0, 0, 0)$ ,  $(1, 2, 3)$  和  $(2, -1, 3)$ ;

(8) 过点  $(2, -1, 3)$  和  $(1, 2, 3)$ , 且与平面  $x - y + z + 2 = 0$  垂直.

2. 指出下列平面对于原点、坐标轴或坐标平面的位置关系：

(1)  $x = 0$  (2)  $z + 1 = 0;$

(3)  $2x + 3z - 1 = 0;$  (4)  $y - z = 0$

(5)  $2x - y + 3z = 0$

3. 设平面过坐标轴上的三点  $A(a,0,0),B(0,b,0)$  和  $C(0,0,c)$ ，其中  $a,b,c$  均不为 0，为平面在三坐标轴上的截距，证明平面方程为

$$
\frac {x}{a} + \frac {y}{b} + \frac {z}{c} = 1.
$$

4. 求三平面  $x + 3y + z - 1 = 0, 2x - y - z = 0$  和  $-x + 2y + 2z - 3 = 0$  的交点.

5. 求两平面  $2x - y + z - 6 = 0$  和  $x + y + 2z - 5 = 0$  的夹角.

6. 在  $z$  轴上求一点  $P$ , 使点  $P$  与点  $A(4,2,1)$  的连线平行于平面  $2x - 3y + z - 7 = 0$ .

7. 求过点  $(1,2,-4)$  和  $x$  轴的平面方程

8. 设平面过原点及点  $(6, -3, 2)$ , 且与平面  $4x - y + 2z = 8$  垂直, 求平面方程

9. 已知点  $A(2, -4, 1)$  和平面  $\Pi : x + 3y - z = 0$ , 求点  $A$  关于平面  $\Pi$  的对称点的坐标

# 7.5 空间直线的方程

设直线过点  $P_{0}(x_{0},y_{0},z_{0})$  ，且平行于非零向量  $\pmb {v} = (l,m,n)$  ，这条直线的位置就完全确定了.我们称这个向量  $\pmb{v}$  为直线的方向向量.

设点  $P(x,y,z)$  是直线上的任一点(图7.14)，则 $\overrightarrow{P_0P} / / \pmb {v}$  所以存在  $\pmb{t}$  ，使

$$
\overline {{P _ {0} P}} = t \boldsymbol {v}.
$$

而  $\overrightarrow{P_0P} = (x - x_0,y - y_0,z - z_0)$  ，所以

$$
\left(x - x _ {0}, y - y _ {0}, z - z _ {0}\right) = t (l, m, n).
$$

写成坐标形式, 即

$$
\left\{ \begin{array}{l} x = x _ {0} + t l, \\ y = y _ {0} + t m, \\ z = z _ {0} + t n, \end{array} \right. \tag {7.5.1}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/c22d3adadb35b4d9773a60c4dc353465d7a52dec96ac6b9d85cb5472961ace7b.jpg)



图7.14


方程组 (7.5.1) 称为直线的参数方程,  $t$  称为参数. 在  $(- \infty, +\infty)$  中  $t$  的值与直线上的点一一对应.

在方程组 (7.5.1) 中消去  $t$ , 得

$$
\frac {x - x _ {0}}{l} = \frac {y - y _ {0}}{m} = \frac {z - z _ {0}}{n} \quad (= t), \tag {7.5.2}
$$

方程 (7.5.2) 称为直线的点向式方程或标准方程

注 方程 (7.5.2) 可理解为比例式, 当分母为零时, 分子也为零, 如  $l = 0$  时, 直线方程就是  $\left\{ \begin{array}{l} x - x_0 = 0, \\ \frac{y - y_0}{m} = \frac{z - z_0}{n}. \end{array} \right.$

例7.5.1 求过两点  $P(-3,2,4)$  和  $Q(6,2,2)$  的直线的方程

解 直线过点  $P$ , 且方向向量  $\pmb{v} = \overrightarrow{PQ} = (9,0,-2)$ , 用点向式方程得直线方程

$$
\frac {x + 3}{9} = \frac {y - 2}{0} = \frac {z - 4}{- 2}.
$$

例7.5.2 求过点  $A(4, -1, 3)$  且平行于直线  $\frac{x - 6}{2} = \frac{y}{1} = \frac{z + 1}{-5}$  的直线方程. 解 直线过点  $A$ , 方向向量即已知直线的方向向量  $\pmb{v} = (2, 1, -5)$ , 故直线方程为

$$
\frac {x - 4}{2} = \frac {y + 1}{1} = \frac {z - 3}{- 5}.
$$

任何直线都可以看成过这条直线的两平面的交线, 所以直线总可表示成

$$
\left\{ \begin{array}{l} A _ {1} x + B _ {1} y + C _ {1} z + D _ {1} = 0, \\ A _ {2} x + B _ {2} y + C _ {2} z + D _ {2} = 0 \end{array} \quad \left(A _ {1}: B _ {1}: C _ {1} \neq A _ {2}: B _ {2}: C _ {2}\right). \right. \tag {7.5.3}
$$

方程组 (7.5.3) 中的两个方程分别表示一个平面, 由于法向量不平行, 它们必然相交. 方程组 (7.5.3) 称为直线的一般式方程

例7.5.3 把直线的一般式方程

$$
\left\{ \begin{array}{l} x + 6 y - 4 z + 2 = 0, \\ x + y + z - 3 = 0 \end{array} \right.
$$

化成点向式方程

分析 为求直线点向式方程, 需确定直线上一点及方向向量  $\pmb{v}$ . 显然  $\pmb{v}$  与两平面的法向量都垂直, 所以可取它们的向量积.

解 在方程组中令  $z = 0$  ，化成

$$
\left\{ \begin{array}{l} x + 6 y = - 2, \\ x + y = 3, \end{array} \right.
$$

解得  $x = 4, y = -1$ ，故直线过点  $P_{0}(4, -1, 0)$ ，方向向量

$$
\boldsymbol {v} = (1, 6, - 4) \times (1, 1, 1) = (1 0, - 5, - 5),
$$

所以直线的点向式方程为  $\frac{x - 4}{2} = \frac{y + 1}{-1} = \frac{z}{-1}$ .

例7.5.4 求直线  $L: \frac{x}{3} = \frac{y - 2}{-2} = \frac{z + 4}{2}$  与平面  $\Pi: 2x - 3y + 2z - 2 = 0$  的交点坐标.

解 把直线方程写成参数式方程

$$
\left\{ \begin{array}{l} x = 3 t, \\ y = 2 - 2 t, \\ z = - 4 + 2 t, \end{array} \right.
$$

代入平面方程, 得

$$
2 \cdot 3 t - 3 (2 - 2 t) + 2 (- 4 + 2 t) - 2 = 0.
$$

解得  $t = 1$  .再代入直线参数方程，得  $x = 3,y = 0,z = -2,$  故交点为  $(3,0, - 2)$

# 习题 7.5

1. 求下列直线的方程：

(1) 过两点  $P(3, -2, 1)$  和  $Q(-1, 0, 2)$ ;

(2) 过点  $(3, -2, 1)$ , 且垂直于平面  $3x - y - 4 = 0$ ;

(3) 过点  $(3, -2, 1)$ , 且平行于直线  $\left\{ \begin{array}{l} x + y - 2z - 2 = 0, \\ x + 2y - z + 1 = 0; \end{array} \right.$

(4) 过点  $(3, -2, 1)$ , 且平行于两平面  $x + 2z - 1 = 0$  和  $y - 3z = 0$ .

2. 求下列平面方程：

(1) 过点  $(3, 1, -2)$ , 且垂直于直线  $\frac{x - 2}{2} = \frac{y}{-3} = \frac{z + 2}{-1}$ ;

(2) 过点  $(3, 1, -2)$  及直线  $\frac{x - 2}{2} = \frac{y}{-3} = \frac{z + 2}{-1}$ ;

(3) 过点  $(3, 1, -2)$  且平行于两直线  $\frac{x}{1} = \frac{y - 2}{-2} = \frac{z + 3}{-3}$  和  $\frac{x - 2}{0} = \frac{y + 1}{1} = \frac{z - 2}{1}$ ;

(4) 过两条平行直线  $\frac{x + 3}{3} = \frac{y + 2}{-2} = z$  和  $\frac{x + 3}{3} = \frac{y + 4}{-2} = z + 1$ .

3. 求点  $A(-1, 2, 0)$  在平面  $\Pi: x + 2y - z + 1 = 0$  上的投影点的坐标, 并求点  $A$  到平面  $\Pi$  的距离.

4. 已知两直线  $l_{1}: \left\{ \begin{array}{l} x + 3y + 2z + 1 = 0, \\ 2x - y - 10z + 1 = 0 \end{array} \right.$  和  $l_{2}: \left\{ \begin{array}{l} x - y = 6, \\ 2y + z = 3, \end{array} \right.$  求两直线的夹角.

5. 已知直线  $l$  过点  $(1,1,0)$ ，且与两直线  $l_{1}: \frac{x - 1}{1} = \frac{y - 2}{0} = \frac{z - 3}{-1}$  和  $l_{2}: \frac{x + 2}{2} = \frac{y - 1}{1} = \frac{z}{1}$  都垂直，求直线  $l$  的方程

6. 求与两条直线  $l_{1}$ :  $\left\{ \begin{array}{l} x = 1, \\ y = -1 + t, \\ z = 2 + t \end{array} \right.$  及  $l_{2}$ :  $\frac{x + 1}{1} = \frac{y + 2}{2} = \frac{z - 1}{1}$  都平行, 且过原点的平面方程.

7. 求过直线  $l_{1}: \frac{x - 1}{1} = \frac{y - 2}{0} = \frac{z - 3}{-1}$  且平行于直线  $l_{2}: \frac{x + 2}{2} = \frac{y - 1}{1} = \frac{z}{1}$  的平面方程.

8. (选择题) 设有直线  $l: \left\{ \begin{array}{l} x + 3y + 2z + 1 = 0, \\ 2x - y - 10z + 1 = 0 \end{array} \right.$  和平面  $\Pi: 4x - 2y + z - 2 = 0$ ，则（）

(A)  $l$  平行于  $\Pi$

(B)  $l$  在  $\Pi$  上

(C)  $l$  垂直于  $\Pi$

(D)  $l$  与  $\Pi$  斜交

# 7.6 曲面与空间曲线

设在空间直角坐标系中有一个曲面  $S$  和一个三元方程  $F(x,y,z) = 0$ , 如果把曲面看作点的集合, 满足

$$
S = \left\{\left(x, y, z\right) \mid F (x, y, z) = 0 \right\},
$$

那么就称方程  $F(x,y,z) = 0$  是曲面  $S$  的方程，曲面  $S$  是方程  $F(x,y,z) = 0$  的曲面

因此, 点  $P_{0}(x_{0},y_{0},z_{0})$  在曲面  $S$  上的充要条件是  $F(x_0,y_0,z_0) = 0$

考虑以点  $P_0(x_0,y_0,z_0)$  为球心，  $r$  为半径的球面的方程

设  $P(x,y,z)$  是球面上的任一点, 则  $|P_0P| = r$ . 可得方程

$$
\sqrt {(x - x _ {0}) ^ {2} + (y - y _ {0}) ^ {2} + (z - z _ {0}) ^ {2}} = r,
$$

即

$$
\left(x - x _ {0}\right) ^ {2} + \left(y - y _ {0}\right) ^ {2} + \left(z - z _ {0}\right) ^ {2} = r ^ {2}. \tag {7.6.1}
$$

反过来, 若点  $P(x,y,z)$  的坐标满足方程 (7.6.1), 则  $|P_0P| = r$ , 即点  $P$  在球面上. 因此方程 (7.6.1) 是球面的方程.

特别地, 以原点为球心,  $r$  为半径的球面方程是

$$
x ^ {2} + y ^ {2} + z ^ {2} = r ^ {2}. \tag {7.6.2}
$$

例7.6.1 方程  $x^{2} + y^{2} + z^{2} - 4x + 4y - 2z - 3 = 0$  表示什么曲面？

解 配方得

$$
(x - 2) ^ {2} + (y + 2) ^ {2} + (z - 1) ^ {2} = 1 2.
$$

可见, 方程表示球心为  $(2, -2, 1)$ , 半径为  $2\sqrt{3}$  的球面.

空间曲线可以看成是两个曲面的交线. 设两个曲面  $S_{1}$  和  $S_{2}$  的方程分别是

$$
F (x, y, z) = 0 \text {和} G (x, y, z) = 0,
$$

它们的交线是曲线  $C$  ，则曲线  $C$  的方程是

$$
\left\{ \begin{array}{l} F (x, y, z) = 0, \\ G (x, y, z) = 0. \end{array} \right. \tag {7.6.3}
$$

方程组 (7.6.3) 称为曲线的一般方程

例7.6.2 考察方程组  $\left\{ \begin{array}{ll}x^{2} + y^{2} + z^{2} = 8,\\ z = 2 \end{array} \right.$  所表示的曲线

解 第一个方程表示半径为  $2\sqrt{2}$  的球面, 第二个方程表示平行于平面  $xOy$  的平面. 由于球心  $O$  到平面  $z = 2$  的距离为 2, 故平面与球面相交, 交线是一个圆. 这圆在平面  $z = 2$  上, 圆心是  $(0,0,2)$ , 半径为  $\sqrt{8 - 2^2} = 2$ .

把曲线看成一个质点  $P$  在空间中运动的轨迹, 在时间  $t \in [a, b]$  时, 设质点  $P$  的坐标是  $(x, y, z)$ . 显然  $x, y$  和  $z$  都是  $t$  的函数, 即有

$$
\left\{ \begin{array}{l} x = x (t), \\ y = y (t), \\ z = z (t), \end{array} \right. \quad a \leqslant t \leqslant b. \tag {7.6.4}
$$

方程 (7.6.4) 称为曲线的参数方程,  $t$  称为参数

例7.6.3 写出圆  $\left\{ \begin{array}{ll}x^{2} + y^{2} + z^{2} = 8,\\ z = 2 \end{array} \right.$  的参数方程

解设圆上任一点  $P$  的坐标为  $(x,y,z)$  (图7.15), 作点  $P$  在面  $xOy$  上的射影  $Q$ , 再作点  $Q$  到  $Ox$  轴上的射影  $R$ . 由例7.6.2, 可知  $\overrightarrow{QP} = 2k$ . 记轴  $Ox$  轴正向到  $OQ$  的有向角为  $\theta$ , 易知

$$
\overrightarrow {O R} = 2 \cos \theta i, \quad \overrightarrow {R Q} = 2 \sin \theta j,
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/a0e54fb51d8b783cf3bc44e65bd2fcec045ce8d48674994f602a228affb87854.jpg)



图7.15


所以

$$
\overrightarrow {O P} = \overrightarrow {O R} + \overrightarrow {R Q} + \overrightarrow {Q P} = 2 \cos \theta i + 2 \sin \theta j + 2 k.
$$

于是参数方程为

$$
\left\{ \begin{array}{l} x = 2 \cos \theta , \\ y = 2 \sin \theta , \\ z = 2, \end{array} \right. \quad 0 \leqslant \theta <   2 \pi .
$$

# 习题 7.6

1. 求到点  $A(4,0,0)$  及面  $yOz$  的距离相等的点的轨迹方程

2. 设空间两点  $A, B$  的距离为 6, 动点  $P$  到点  $A$  的距离等于到点  $B$  的距离的一半, 求动点  $P$  的轨迹方程.

3. 求下列球面方程：

(1) 球心在点  $A(1,0,-1)$ , 且过点  $(-2,2,5)$ ;

(2) 一条直径的两个端点是  $A(7, -1, -2)$  和  $B(1, 3, 0)$ .

4. 求下列球面的球心和半径：

(1)  $x^{2} + y^{2} + z^{2} - 6x + 8y + 2z + 10 = 0;$

(2)  $x^{2} + y^{2} + z^{2} + 2x - 4y = 0.$

5. 指出下列方程组在平面直角坐标系和空间直角坐标系中分别表示什么图形：

(1)  $\left\{ \begin{array}{ll}y = 5x + 1,\\ y = 3x - 3; \end{array} \right.$

(2)  $\left\{ \begin{array}{ll} \frac{x^2}{6} + \frac{y^2}{3} = 1, \\ x + 2y = 0. \end{array} \right.$

# 7.7 旋转面、柱面

# 7.7.1 旋转面

设曲线  $C$  和直线  $L$  在同一平面内, 曲线  $C$  绕直线  $L$  旋转一周所成的曲面称为旋转面(图7.16), 曲线  $C$  称为母线, 直线  $L$  称为旋转轴.

适当选取坐标系可使母线和旋转轴在坐标面上, 且旋转轴是坐标轴. 设旋转轴为  $z$  轴, 母线在  $yOz$  平面上, 且方程为

$$
\left\{ \begin{array}{l} F (y, z) = 0, \\ x = 0. \end{array} \right. \tag {7.7.1}
$$

这里, 方程组 (7.7.1) 中第二个方程表示  $yOz$  平面. 满足 (7.7.1) 的点的坐标为  $(0, y, z)$ , 其中  $y, z$  满足第一个方程. 因而方程组 (7.7.1) 不妨看成平面直角坐标系  $yOz$  中某曲线的方程.

现在考虑旋转面方程

设旋转面上的任一点  $P(x,y,z)$  (图7.17), 由曲线  $C$  上的点  $P_{1}(0,y_{1},z_{1})$  绕  $z$  轴旋转而得, 故有

$$
F (y _ {1}, z _ {1}) = 0.
$$

由于点  $P$  和点  $P_{1}$  到  $\pmb{z}$  轴的距离相等，所以

$$
\sqrt {x ^ {2} + y ^ {2}} = | y _ {1} | \text {或} y _ {1} = \pm \sqrt {x ^ {2} + y ^ {2}}.
$$

显然  $z_{1} = z$  ，故点  $P$  的坐标满足

$$
F \left(\pm \sqrt {x ^ {2} + y ^ {2}}, z\right) = 0, \tag {7.7.2}
$$

这就是曲线 (7.7.1) 绕  $z$  轴旋转所得的旋转面方程

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/dd23222795d6bef1e5129c0af2cc435ac656ab5846075bafb70257d0b068214e.jpg)



图7.16


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/6cb3e72f22adfc3015e18843d30719eb62a1ad7232be4dbd80276f0efe45651e.jpg)



图7.17


注 严格地说, 还应证明坐标满足 (7.7.2) 的点必须在旋转面上, 请读者自行验证. 后面关于柱面的方程也是这样.

同样, 曲线 (7.7.1) 绕  $y$  轴旋转所得的旋转面方程为

$$
F \left(y, \pm \sqrt {x ^ {2} + z ^ {2}}\right) = 0.
$$

例7.7.1  $yOz$  面上的椭圆  $\left\{ \begin{array}{l} \frac{y^2}{a^2} + \frac{z^2}{b^2} = 1, \\ x = 0 \end{array} \right.$ $(a > b > 0)$  分别绕  $z$  轴,  $y$  轴旋转, 所得曲面称为旋转椭球面(图7.18), 方程为

$$
{\frac {x ^ {2}}{a ^ {2}}} + {\frac {y ^ {2}}{a ^ {2}}} + {\frac {z ^ {2}}{b ^ {2}}} = 1, \qquad {\frac {x ^ {2}}{b ^ {2}}} + {\frac {y ^ {2}}{a ^ {2}}} + {\frac {z ^ {2}}{b ^ {2}}} = 1.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/2a3d6830234e84c7581899181f10f26996678403782b1245ad4f2e9436a53e34.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/2b71376e530a379804d42a15b9ba08899ce856d148d36046e74607e2d045ec14.jpg)



图7.18


例7.7.2  $yOz$  面上的双曲线  $\left\{ \begin{array}{l} \frac{y^2}{a^2} - \frac{z^2}{b^2} = 1, \\ x = 0 \end{array} \right.$ $(a,b > 0)$  分别绕  $z$  轴， $y$  轴旋转，所得曲面称为旋转单叶双曲面、旋转双叶双曲面(图7.19)，方程为

$$
\frac {x ^ {2}}{a ^ {2}} + \frac {y ^ {2}}{a ^ {2}} - \frac {z ^ {2}}{b ^ {2}} = 1, \quad - \frac {x ^ {2}}{b ^ {2}} + \frac {y ^ {2}}{a ^ {2}} - \frac {z ^ {2}}{b ^ {2}} = 1.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/e395af8844cb9843431ca85068c67479ff2209bc64c200992a9ff63412c1a783.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/27ad60bc15a237558e6ce3835190e21de7ac7b28a791b6e36014ccbbf63382d2.jpg)



图7.19


例7.7.3  $yOz$  面上的抛物线  $\left\{ \begin{array}{ll} y^2 = 2pz, \\ x = 0 \end{array} \right.$ $(p > 0)$  绕  $z$  轴旋转所得的旋转面称为旋转抛物面(图7.20)，方程为

$$
x ^ {2} + y ^ {2} = 2 p z.
$$

例7.7.4  $yOz$  面上过原点的直线  $\left\{ \begin{array}{ll} z = ay, \\ x = 0 \end{array} \right.$  绕  $z$  轴旋转所得的旋转面称为圆锥面(图7.21)，方程为  $z = \pm a\sqrt{x^2 + y^2}$ ，即

$$
z ^ {2} = a ^ {2} \left(x ^ {2} + y ^ {2}\right).
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/c3a6fe0a097fa38ca9894e1fa49c09f1eae9a36a70176a83aace6fa66bbe1fa3.jpg)



图7.20


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/1df2808314a968a361b579533f0475f097ac7420b66001c0ed3ba390ae16efbd.jpg)



图7.21


# 7.7.2 柱面

直线  $L$  沿着一条空间曲线  $C$  平行移动所成的曲面称为柱面(图7.22)，曲线  $C$  称为柱面的准线，直线的任一位置称为直母线。

适当选取坐标系, 可使直母线平行于坐标轴, 而把柱面与坐标面的交线作为准线. 设柱面直母线平行于  $z$  轴, 准线  $C$  在  $xOy$  面上, 方程为

$$
\left\{ \begin{array}{l} F (x, y) = 0, \\ z = 0. \end{array} \right. \tag {7.7.3}
$$

考虑柱面的方程. 设柱面上的任一点  $P(x,y,z)$  (图7.23), 点  $P$  所在的直母线过准线  $C$  上的点  $P_{1}(x_{1},y_{1},0)$ , 故有

$$
F (x _ {1}, y _ {1}) = 0.
$$

而  $PP_{1}$  平行于  $\textit{\textbf{z}}$  轴,故  $x_{1} = x,y_{1} = y$  ，所以点  $P$  的坐标  $(x,y,z)$  满足

$$
F (x, y) = 0.
$$

这就是以曲线  $C$  为准线, 母线平行于  $z$  轴的柱面方程

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/afd1fa6661b5dd345b5c5383ce8c06a5f9018d5153a760d35e713c1d449a042a.jpg)



图7.22


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/774371330c8255ed12d9e07a480efe2e76401a02b17225990038baad58a4e8dc.jpg)



图7.23


可见, 不含变量  $z$  的方程表示母线平行于  $z$  轴的柱面.

类似地, 不含变量  $x, y$  的方程  $F(y, z) = 0$ ,  $F(x, z) = 0$ , 分别表示母线平行于  $x$  轴、 $y$  轴的柱面.

例7.7.5 方程  $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1, \frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$  和  $x^2 = 2py$  都表示母线平行于  $z$  轴的柱面 (图7.24), 分别称为椭圆柱面、双曲柱面和抛物柱面.

在重积分、曲面积分和实际应用中常常要考虑空间曲线在坐标平面上的投影曲线. 设空间曲线  $C$  的方程为

$$
\left\{ \begin{array}{l} F (x, y, z) = 0, \\ G (x, y, z) = 0, \end{array} \right. \tag {7.7.4}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/ba3442be2e4430f3f393ffe595500ee44dcd9648061e0de6f771d4bc2c169031.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/f8b714f622ae3a948ff9d6230172cd2b9fa6b082abbe65084fe6cdf792ce7126.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/a5f27aa7a342fca18091b0c89314c31b6ff786edf4581702048f4f2f84409023.jpg)



图7.24


即  $C$  是两曲面  $S_{1}:F(x,y,z) = 0$  和  $S_{2}:G(x,y,z) = 0$  的交线．如果消去  $\textit{\textbf{z}}$  得到方程 $f(x,y) = 0,$  那么曲线  $C$  的方程又可写成

$$
\left\{ \begin{array}{l} F (x, y, z) = 0, \\ f (x, y) = 0. \end{array} \right. \tag {7.7.5}
$$

这是因为方程组（7.7.4）和（7.7.5）一般是同解的，但方程组（7.7.5）意味着曲线  $C$  是曲面  $S_{1}:F(x,y,z) = 0$  和  $S:f(x,y) = 0$  的交线(图7.25).而曲面  $S$  是母线平行于  $\textit{\textbf{z}}$  轴的柱面，所以柱面  $S$  是过  $C$  且母线平行于  $\textit{\textbf{z}}$  轴的柱面，称为曲线  $C$  到坐标平面  $xOy$  的投影柱面.投影柱面与坐标平面  $xOy$  的交线  $C_1$  称为曲线 $C$  在坐标平面  $xOy$  上的投影曲线，曲线  $C_1$  的方程为

$$
\left\{ \begin{array}{l} f (x, y) = 0, \\ z = 0. \end{array} \right.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/a1c230b8ea6dffb467497edbc65f8547ec7422e660350a8dc45ee16b4e05edc3.jpg)



图7.25


类似地, 在 (7.7.4) 中消去  $x$  或  $y$ , 就得到曲线对坐标平面  $yOz$  或  $zOx$  的投影柱面方程

$$
g (y, z) = 0   \text {或}   h (x, z) = 0.
$$

相应的投影曲线方程为

$$
\left\{ \begin{array}{l l} {g (y, z) = 0,} \\ {x = 0} \end{array} \right. \quad \text {或} \quad \left\{ \begin{array}{l l} {h (x, z) = 0,} \\ {y = 0.} \end{array} \right.
$$

例7.7.6 求Viviani曲线  $\left\{ \begin{array}{ll}x^{2} + y^{2} + z^{2} = a^{2},\\ x^{2} + y^{2} - ax = 0 \end{array} \right.$  在三个坐标平面上的投影曲线的方程.

解第一个方程表示球面，第二个方程可写成

$$
\left(x - \frac {a}{2}\right) ^ {2} + y ^ {2} = \left(\frac {a}{2}\right) ^ {2}.
$$

这是母线平行于  $z$  轴的圆柱面, 方程不含  $z$ , 所以就是曲线对  $xOy$  平面的投影柱面 (图7.26).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/fa6fb522d7c34fda69eb97149aa3aa0a13bbcb84a0538b07b80f7da7c9db9015.jpg)



图7.26


两个方程相减, 消去  $y$ , 就得到对  $zOx$  平面的投影柱面方程

$$
z ^ {2} = - a (x - a).
$$

从这方程解出  $x$ , 代入第一个方程, 消去  $x$ , 就得到对  $yOz$  平面的投影柱面方程

$$
z ^ {4} + a ^ {2} y ^ {2} - a ^ {2} z ^ {2} = 0.
$$

所以Viviani曲线在  $xOy,yOz$  和  $zOx$  平面上的投影曲线分别为

$$
\left\{ \begin{array}{l l} {\left(x - \frac {a}{2}\right) ^ {2} + y ^ {2} = \left(\frac {a}{2}\right) ^ {2},} & {\left\{ \begin{array}{l l} {z ^ {4} + a ^ {2} y ^ {2} - a ^ {2} z ^ {2} = 0,} \\ {x = 0} \end{array} \right. \text {和}} \\ {z = 0,} \end{array} \right. \quad \left\{ \begin{array}{l l} {z ^ {2} = - a (x - a),} \\ {y = 0.} \end{array} \right.
$$

# 习题 7.7

1. 把  $xOy$  平面上的抛物线  $\left\{ \begin{array}{ll} x^2 = 2y, \\ z = 0 \end{array} \right.$  绕  $y$  轴旋转，求所得的旋转面方程，并画简图

2. 把  $zOx$  平面上的圆  $\left\{ \begin{array}{ll} x^2 + z^2 = 4, \\ y = 0 \end{array} \right.$  绕  $z$  轴旋转，求所得的旋转面方程

3. 把  $yOz$  平面上的双曲线  $\left\{ \begin{array}{l} z^2 - 4y^2 = 16, \\ x = 0 \end{array} \right.$  分别绕  $z$  轴和  $y$  轴旋转，求所得旋转面的方程，并画简图。

4. 指出下列旋转面的母线和旋转轴，并说出曲面的名称：

(1)  $x^{2} + 2y^{2} + z^{2} = 1$

(2)  $x - y^{2} - z^{2} = 0$

(3)  $x^{2} + y^{2} = 4z^{2}$

(4)  $4x^{2} - y^{2} - z^{2} = 4$ .

5. 指出下列方程在平面直角坐标系和空间直角坐标系中各表示什么图形，并画简图：

(1)  $x + y = 1$

(2)  $y = x^2$

6. 考察曲面  $\frac{x^2}{2} - \frac{y^2}{25} + \frac{z^2}{4} = 1$  与下列平面的交线, 并判断交线是什么曲线:

(1)  $y = 5$

(2)  $z = 2$

(3)  $x = 1$

(4)  $x = 2$

7. 求曲线  $\left\{ \begin{array}{l} \frac{x^2}{4} + \frac{y^2}{9} - \frac{z^2}{2} = 1, \\ x - z = 0 \end{array} \right.$  对坐标平面  $xOy$  的投影柱面的方程

8. 求下列曲线在坐标平面  $xOy$  上的投影曲线方程：

(1)  $\left\{ \begin{array}{ll}x^{2} + y^{2} + 9z^{2} = 1,\\ z^{2} = x^{2} + y^{2}; \end{array} \right.$

(2)  $\left\{ \begin{array}{ll}y = 2xz,\\ x + y + z = 1. \end{array} \right.$

9. 求母线平行于  $x$  轴, 准线方程为  $\left\{ \begin{array}{l} 2x^{2} + y^{2} + z^{2} = 16, \\ x^{2} - y^{2} + z^{2} = 0 \end{array} \right.$  的柱面方程

# 7.8 二次曲面

在平面解析几何中，由二元二次方程

$$
a _ {1} x ^ {2} + a _ {2} y ^ {2} + b x y + c _ {1} x + c _ {2} y + d = 0 \text {(其 中} a _ {1}, a _ {2}, b \text {不 全 为} 0)
$$

表示的曲线称为二次曲线。在一些特殊情形下，二次曲线可能是两条相交、平行或重合直线。一般地，二次曲线是椭圆、双曲线或抛物线。这时选择适当的坐标系，可以使其方程化成最简形式，即大家熟知的标准方程。

同样, 在空间解析几何中, 由三元二次方程

$$
a _ {1} x ^ {2} + a _ {2} y ^ {2} + a _ {3} z ^ {2} + b _ {1} x y + b _ {2} y z + b _ {3} z x + c _ {1} x + c _ {2} y + c _ {3} z + d = 0
$$

(其中  $a_1, a_2, a_3, b_1, b_2, b_3$  不全为0)

表示的曲面称为二次曲面. 在一些特殊情形下, 二次曲面可能是一对相交、平行或重合平面, 也可能是二次柱面、或二次锥面. 一般地, 二次曲面是椭球面、单叶双曲面、双叶双曲面、椭圆抛物面或双曲抛物面. 这时选择适当的坐标系, 可使方程化成标准方程.

表7.1显示了这5种曲面的标准方程、对称性和大致形状

以下两个例子说明这5种曲面的对称性和形状是如何认定的.

例7.8.1 讨论椭球面  $\frac{x^2}{a^2} +\frac{y^2}{b^2} +\frac{z^2}{c^2} = 1(a,b,c > 0)$  的对称性

解 设点  $P(x,y,z)$  在曲面上, 则  $(x,y,z)$  满足椭球面方程. 于是  $(-x,y,z), (x,-y,z)$  和  $(x,y,-z)$  也满足椭圆面方程. 这说明点  $P$  关于三个坐标平面的对称点都在曲面上, 所以曲面关于三个坐标平面对称. 又  $(x,-y,-z), (-x,y,-z)$  和  $(-x,-y,z)$  也满足椭球面方程, 这说明点  $P$  关于三个坐标轴的对称点都在曲面上, 所以曲面关于三个坐标轴对称. 最后, 由于  $(-x,-y,-z)$  也满足椭球面方程, 所以曲面关于原点对称.

其他曲面的对称性都可以类似推得

例7.8.2 讨论双曲抛物面  $\frac{x^2}{a^2} -\frac{y^2}{b^2} = 2z(a,b > 0)$  的形状

解 考虑一族平行于坐标平面的平面与曲面的交线的形状, 以此来判断曲面的形状, 这种方法称为平行截线法.

首先考虑三个坐标平面  $xOy, yOz$  和  $zOx$  分别与曲面的交线 (称为主截线), 方程依次为

$$
C _ {1}: \left\{ \begin{array}{l l} {{ \frac {x ^ {2}}{a ^ {2}} - \frac {y ^ {2}}{b ^ {2}} = 0,}} \\ {{z = 0.}} \end{array} \right. C _ {2}: \left\{ \begin{array}{l l} {{y ^ {2} = - 2 b ^ {2} z,}} \\ {{x = 0}} \end{array} \right. \text {和} C _ {3}: \left\{ \begin{array}{l l} {{x ^ {2} = 2 a ^ {2} z,}} \\ {{y = 0.}} \end{array} \right.
$$

分别表示两条相交直线、开口向下的抛物线和开口向上的抛物线.

再看平行于  $xOy$  面的平面  $z = h$  与曲面的交线, 方程为

$$
\left\{ \begin{array}{l} \frac {x ^ {2}}{a ^ {2}} - \frac {y ^ {2}}{b ^ {2}} = 2 h, \\ z = h. \end{array} \right.
$$

当  $h > 0$  时, 方程为

$$
\left\{ \begin{array}{l} \frac {x ^ {2}}{\left(a \sqrt {2 h}\right) ^ {2}} - \frac {y ^ {2}}{\left(b \sqrt {2 h}\right) ^ {2}} = 1, \\ z = h. \end{array} \right.
$$

这是实轴平行于  $x$  轴的双曲线, 其顶点  $\left(\pm a\sqrt{2h}, 0, h\right)$  在曲面与坐标面  $zOx$  的交线  $C_3$  上. 当  $|h| \to 0$  时, 顶点无限趋近于  $z$  轴; 当  $|h|$  变大时, 顶点渐渐远离  $z$  轴.


表7.1


<table><tr><td>曲面名称</td><td>标准方程</td><td>对称面</td><td>对称轴</td><td>对称中心</td><td>图像</td></tr><tr><td>椭球面</td><td>\(\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}=1\)(a,b,c&gt;0)</td><td>三坐标面</td><td>三坐标轴</td><td>原点</td><td>x y</td></tr><tr><td>单叶双曲面</td><td>\(\frac{x^2}{a^2}+\frac{y^2}{b^2}-\frac{z^2}{c^2}=1\)(a,b,c&gt;0)</td><td>三坐标面</td><td>三坐标轴</td><td>原点</td><td>x y</td></tr><tr><td>双叶双曲面</td><td>\(\frac{x^2}{a^2}+\frac{y^2}{b^2}-\frac{z^2}{c^2}=-1\)(a,b,c&gt;0)</td><td>三坐标面</td><td>三坐标轴</td><td>原点</td><td>x y</td></tr><tr><td rowspan="2">椭圆抛物面</td><td rowspan="2">\(\frac{x^2}{a^2}+\frac{y^2}{b^2}=2z\)(a,b&gt;0)</td><td>zOx面</td><td rowspan="2">z轴</td><td rowspan="2">无</td><td rowspan="2">x y</td></tr><tr><td>yOz面</td></tr><tr><td rowspan="2">双曲抛物面</td><td rowspan="2">\(\frac{x^2}{a^2}-\frac{y^2}{b^2}=2z\)(a,b&gt;0)</td><td>zOx面</td><td rowspan="2">z轴</td><td rowspan="2">无</td><td rowspan="2">x</td></tr><tr><td>yOz面</td></tr></table>

当  $h < 0$  时, 方程为

$$
\left\{ \begin{array}{l} - \frac {x ^ {2}}{\left(a \sqrt {- 2 h}\right) ^ {2}} + \frac {y ^ {2}}{\left(b \sqrt {- 2 h}\right) ^ {2}} = 1, \\ z = h. \end{array} \right.
$$

这是实轴平行于  $y$  轴的双曲线, 其顶点的位置类似于上述的讨论.

综上所述, 曲面形状如表 7.1 所示. 由于形如马鞍, 又称为马鞍面.

其他曲面的形状可类似讨论. 实际上它们的形状与旋转椭圆面、旋转单叶双曲面、旋转双叶双曲面和旋转抛物面是完全类似的. 这一点只需在平面解析几何中比较椭圆和圆的方程及椭圆和圆的图形的关系 (圆在一个方向上压缩或拉伸就得到椭圆), 再与上述四种曲面和相应旋转面的方程及图形类比就可知道.

例7.8.3 当  $k$  取不同实数值时，方程

$$
(k + 3) x ^ {2} - y ^ {2} = (k - 3) z
$$

各表示什么曲面

解 曲面的类型取决于各项系数的符号, 讨论的各种情形如表 7.2 所示.


表7.2


<table><tr><td>k的值</td><td>k&lt;-3</td><td>k=-3</td><td>-3&lt;k&lt;3</td><td>k=3</td><td>k&gt;3</td></tr><tr><td>k+3</td><td>-</td><td>0</td><td>+</td><td>+</td><td>+</td></tr><tr><td>k-3</td><td>-</td><td>-</td><td>-</td><td>0</td><td>+</td></tr><tr><td>曲面的类型</td><td>椭圆抛物面</td><td>抛物柱面</td><td>双曲抛物面</td><td>两个相交平面</td><td>双曲抛物面</td></tr></table>

例7.8.4 画出由下列不等式组所确定的立体的简图：

$$
0 \leqslant x \leqslant 1, \quad 0 \leqslant y \leqslant 1 - x, \quad 0 \leqslant z \leqslant x ^ {2} + y ^ {2}.
$$

解 这个立体是由三个平面  $x = 0, y = 0$  和  $x + y = 1$  所围成的三棱柱在  $xOy$  面之上，旋转抛物面  $x^{2} + y^{2} = z$  之下的部分，主要交线有以下三条：

(1)  $\left\{ \begin{array}{l}x = 0,\\ x^2 +y^2 = z, \end{array} \right.$  即  $\left\{ \begin{array}{ll}x = 0,\\ z = y^2, \end{array} \right.$  是  $yOz$  面上的抛物线；

(2)  $\left\{ \begin{array}{l} y = 0, \\ x^2 + y^2 = z, \end{array} \right.$  即  $\left\{ \begin{array}{l} y = 0, \\ z = x^2, \end{array} \right.$  是  $zOx$  面上的抛物线；

(3)  $\left\{ \begin{array}{ll}x + y = 1,\\ x^2 +y^2 = z \end{array} \right.$  是抛物线，在  $zOx$  面上的投影是  $\left\{ \begin{array}{ll}y = 0,\\ z = 2x^2 -2x + 1. \end{array} \right.$

简图如图7.27所示

例7.8.5 画出由曲面  $z = 1 - y^2$  和  $z = x^2 + 2y^2$  所围成的立体的简图, 并求这两个曲面的交线关于  $xOy$  面的投影柱面的方程.

解 这两个曲面中, 第一个曲面是开口向下且母线平行于  $x$  轴的抛物柱面, 第二个曲面是开口向上的椭圆抛物面, 简图如图 7.28 所示. 消去  $z$  得到关于  $xOy$  面的投影柱面方程为

$$
x ^ {2} + 3 y ^ {2} = 1.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/fc24f16d1df166c1461e3b48f12ff2b3455de69d7b42153a80a89bc7ef8eb028.jpg)



图7.27


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/70c1978dd8fb93e7936ddf21a24890a5fd4f14f2c8b68c46792d08aefc8ad0bb.jpg)



图7.28


# 习题 7.8

1. 在空间直角坐标系中画出下列曲面所围成的立体的简图：

(1)  $x = 0, \quad y = 0, \quad z = 0, \quad 3x + 2y + z = 6$ ;

(2)  $x^{2} + y^{2} = 2 - z, \quad z = 0$ , 且在  $x^{2} + y^{2} = 1$  内的部分.

2. 画出在第一卦限内下列各组曲面所围成的立体的简图：

(1)  $x = 3, \quad y = 1, \quad 2x + 3y + 6z = 12;$

(2)  $x - \sqrt{3} y = 0,\quad \sqrt{3} x - y = 0,\quad z = 0,\quad z = 1 - x^{2} - y^{2}.$

3. 画出由不等式组  $0 \leqslant x \leqslant 1, 0 \leqslant y \leqslant 1, 0 \leqslant z \leqslant x^{2} + y^{2}$  所确定的立体的简图

4. 画出由两曲面  $x^{2} + y^{2} + z^{2} = 8$  和  $x^{2} + y^{2} = 2z$  所围成的立体的简图, 并求这两个曲面的交线在  $xOy$  面上的投影曲线的方程.

# 第7章总练习题

1. 求与平面  $x - y + 2z - 6 = 0$  垂直的单位向量

2. 设向量  $\mathbf{a}, \mathbf{b}$  满足  $|\mathbf{a} + \mathbf{b}| = |\mathbf{a} - \mathbf{b}|$ ,

(1) 求上式成立的充要条件；

(2) 若  $\pmb{a} = (3, -5, 8)$ ,  $\pmb{b} = (-1, 1, z)$ , 求  $z$ .

3. 求  $y$  轴上点  $P$  的坐标, 使点  $P$  到  $A(1, -3, 7)$  和  $B(5, 7, -5)$  的距离相等.

4. 已知  $\triangle ABC$  的顶点  $A(3,2,-1), B(5,-4,7)$  和  $C(-1,1,2)$ ，求  $AB$  边上的中线的长.

5. 已知动点  $M$  到  $xOy$  平面的距离等于到点  $A(1, -1, 2)$  的距离，求点  $M$  的轨迹方程

6. 已知平面过点  $A(2,0,0)$  和  $B(0,0,2)$ , 且与  $xOy$  平面成  $60^{\circ}$  角, 求平面方程

7. 求过点  $(-1, 0, 4)$  且平行于平面  $3x - 4y + z - 10 = 0$ , 又与直线  $\frac{x - 1}{0} = \frac{y}{-3} = \frac{z + 2}{4}$  垂直的直线方程.

8. 设平面过直线  $\left\{ \begin{array}{l} x + y + z = 0, \\ 2x - y + 3z = 0, \end{array} \right.$  且平行于直线  $\frac{x - 2}{6} = \frac{y + 1}{3} = \frac{z}{2}$ , 求平面方程

9. 已知直线  $L$  :  $\left\{ \begin{array}{l} 2y + 3z - 5 = 0, \\ x - 2y + 7 = 0, \end{array} \right.$

(1) 求直线  $L$  在  $yOz$  平面上的投影直线  $L_{1}$  的方程;

(2) 求直线  $L$  与直线  $L_{1}$  的夹角.

10. 求曲线  $\left\{ \begin{array}{ll} z = 2 - x^2 - y^2, \\ z = (x - 1)^2 + (y - 1)^2 \end{array} \right.$  在三个坐标平面上的投影曲线的方程

11. 指出下列方程所表示的曲面的类型：

(1)  $x^{2} + 4y^{2} + z^{2} = 1$  (2)  $x^{2} + y^{2} = 2z$

(3)  $z = \sqrt{x^2 + y^2};$  (4)  $x^{2} - y^{2} = 1.$

12. 画出下列各组曲面所围成的立体的图形的草图：

(1)  $2y^{2} = x, \quad z = 0, \quad \frac{x}{4} + \frac{y}{2} + \frac{z}{4} = 1;$

(2)  $z = \sqrt{x^2 + y^2},\quad z = 2 - x^2 -y^2.$

# 上册各章习题部分解答

# 第1章

1.1

1. (1)  $\{3, -2\}$ ; (2)  $\{(x, y) \mid x^2 + y^2 < 2\}$ .

2. (1)  $(-\infty, -\sqrt{3}) \cup (\sqrt{3}, +\infty)$ ; (2)  $[1, 3) \cup (3, 5]$ .

3. (1)  $U(2.5; 1.5)$ ; (2)  $U\left(\frac{a + b}{2}; \frac{b - a}{2}\right)$ ; (3)  $U\left(\frac{3}{2}; \frac{1}{2}\right)$ ; (4)  $U^{\circ}(9; 2)$ .

4. (1) 下确界 -1, 上确界 1; (2) 下确界 -1, 上确界 1;

(3) 下确界 1, 无上确界; (4) 下确界  $\frac{1}{2}$ , 无上确界.

1.2

1. (1)  $[-2, - 1)\cup (-1,1)\cup (1, + \infty);$  (2)  $(-\infty ,0)\cup (0,3]$  ; (3)  $(-\infty ,0)\cup (0,1)$

(4)  $[-4, -\pi] \cup [0, \pi]$ .

2.(1)  $\left[-\sqrt{2},\sqrt{2}\right]$ ; (2)  $[0,4]$ ; (3)  $\left\{ \begin{array}{ll} [a,2 - a], & 0 \leqslant a \leqslant 1, \\ [-a,2 + a], & -1 \leqslant a \leqslant 0, \\ \varnothing, & \text{其他}. \end{array} \right.$

3.  $f(2 + h) = h^2 + h + 5$ ,  $\frac{f(2 + h) - f(2)}{h} = h + 1$ .

4.  $f(x) = x^{2} - 2, \quad x \neq 1$ .

5.(1)有界；(2)无界；(3)有界；(4)有界

6.(1)无单调性；(2)单调增；(3)单调增

7.(1) 偶函数；(2) 奇函数；(3) 偶函数；(4) 奇函数

8.(1)8；(2)  $2\pi$  ；(3)π；(4)无周期

9.  $f(x)\pm g(x)$  与  $f,g$  同奇偶，当  $f,g$  同奇偶时，非奇非偶，当  $f,g$  不同奇偶；

$f(x)\cdot g(x)$  1  $\begin{array}{l}\text{偶函数，} \\ \text{奇函数，} \end{array}$  当  $f,g$  同为奇函数或偶函数，当  $f,g$  一个为奇函数，另一个为偶函数

10. 提示：令  $g(x) = \frac{f(x) + f(-x)}{2}$ ， $h(x) = \frac{f(x) - f(-x)}{2}$ ，则  $f(x) = g(x) + h(x)$ ，其中  $g(x)$  为偶函数， $h(x)$  为奇函数。

11. (1)  $y = -\sqrt{1 - x^2}$ ,  $x \in [-1,0]$ ; (2)  $y = \frac{1 - x}{1 + x}$ ,  $x \neq -1$ ;

(3)  $y = \mathrm{e}^{x - 1} - 3, \quad x \in \mathbb{R}$ ; (4)  $y = \frac{1}{2}\ln \frac{1 + x}{1 - x}, \quad -1 < x < 1.$

12.  $f(g(x)) = \left\{ \begin{array}{ll}\mathrm{e}^{-1}, & |x| > 1,\\ 1, & |x| = 1,\\ \mathrm{e}, & |x| <   1; \end{array} \right.$ $g(f(x)) = \left\{ \begin{array}{ll}1, & x <   0,\\ 0, & x = 0,\\ -1, & x > 0. \end{array} \right.$

13. (1)  $y = \sqrt[3]{u}, \quad u = \arcsin v, \quad v = \mathrm{e}^{x}$ ;

(2)  $y = \mathbf{e}^u$  ，  $u = \cos v$  ，  $v = x^{2} + 1$

(3)  $y = \arcsin u, \quad u = \sqrt{v}, \quad v = \ln w, \quad w = x^2 - 1.$

15.  $A = 2\pi r^2 + \frac{2V}{r}$ .

# 第2章

2.1

1. (1) 有界, 无单调性, 极限为 0; (2) 有界, 单调增, 极限为 1;

(3) 有界, 单调增, 极限为 1; (4) 无界, 无单调性, 极限不存在;

(5) 无界, 单调减, 极限不存在.

3. (1)  $\{x_{n} \pm y_{n}\}, \{x_{n}y_{n}\}$  可能都收敛, 也可能都发散;

(2)  $\{x_{n} \pm y_{n}\}$  一定发散, 而  $\{x_{n}y_{n}\}$  可能收敛, 也可能发散;

(3) 当数列  $\{y_{n}\}$  有界时,  $\lim_{n\to \infty}x_{n}y_{n} = 0$ ; 当数列  $\{y_{n}\}$  无界时,  $\lim_{n\to \infty}x_{n}y_{n}$  可能存在, 也可能不存在.

4. (1)  $\frac{1}{2}$ ; (2) 0; (3)  $\frac{2}{3}$ ; (4) 2; (5) 1; (6)  $\frac{4}{3}$ ; (7) 1; (8) 1.

5. (1)  $\mathbf{e}^2$ ; (2)e.

6. 提示：可证明  $\{x_{n}\}$  为单调减有界数列，则  $\{x_{n}\}$  收敛。设  $\lim_{n\to \infty}x_n = A$ ，则  $A = \frac{1}{2}\left(A + \frac{1}{A}\right)\Rightarrow A = 1.$

7. 略.

2.2

2. (1)  $\lim_{x\to 0^{-}}f(x) = 1,\lim_{x\to 0^{+}}f(x) = 0,\lim_{x\to 0}f(x)$  不存在；

$$
\lim  _ {x \rightarrow 1 ^ {-}} f (x) = 1, \lim  _ {x \rightarrow 1 ^ {+}} f (x) = 1, \lim  _ {x \rightarrow 1} f (x) = 1;
$$

(2)  $\lim_{x\to 1^{-}}f(x) = \frac{3}{2},\lim_{x\to 1^{+}}f(x) = 1,\lim_{x\to 1}f(x)$  不存在；

$$
\lim  _ {x \rightarrow 2 ^ {-}} f (x) = 4, \lim  _ {x \rightarrow 2 ^ {+}} f (x) = 4, \lim  _ {x \rightarrow 2} f (x) = 4.
$$

3. (1) 不存在；(2) 不存在；(3) 0.

4. (1)  $-\frac{6}{15}$ ; (2)  $\frac{n}{m}$ ; (3) 1; (4)  $-1$ ; (5)  $-1$ ; (6)  $\frac{1}{2a}$ ; (7)  $\frac{1}{2}$ ; (8)  $\frac{\pi}{6}$ ; (9) 1; (10)  $-\frac{1}{2}$ ; (11)  $c$ .

5. (1)  $\frac{3}{5}$ ; (2) 0; (3) -1; (4) 2; (5)  $\sin 2a$ ; (6)  $\mathbf{e}^4$ ; (7)  $\mathbf{e}^2$ ; (8)  $\mathbf{e}^2$ ; (9)  $\mathbf{e}$ ; (10) 1.

7.  $a = 2, f\left(-\frac{\pi}{4}\right) = \frac{4}{\pi}.$

8. -ln3.

9.  $a = 1, b = -1$ .

2.3

1. (1) 错误, 反例:  $\lim_{x \to \infty} [(1 - x) + (1 + x)] = 2$  不是无穷大;

(2) 错误, 反例:  $\lim_{x \to \infty} \frac{\frac{1}{x}}{\frac{1}{x^2}} = \lim_{x \to \infty} x = \infty$  不是无穷小;

(3) 错误, 反例:  $\lim_{x \to 0} x \cdot \frac{1}{x} = 1$  不是无穷大;

(4) 错误, 反例:  $\lim_{x \to \infty} x \cdot \sin \frac{1}{x} = 1$  不是无穷大.

4. (1)  $\beta = o(\alpha)$ ; (2)  $\alpha \sim \beta$ ; (3)  $\alpha = o(\beta)$ ; (4)  $\alpha \sim \beta$ .

5. (1)  $x^3 + x^5 \sim x^3$ ; (2)  $\sqrt{1 + x} - \sqrt{1 - x} \sim x$ ; (3)  $\tan x - \sin x \sim \frac{1}{2} x^3$ .

(4)  $x^{2}\ln^{\frac{2}{3}}(1 + x)\sim x^{2\frac{2}{3}}.$

6. (1) 0; (2)  $\frac{5}{7}$ ; (3)  $\infty$ ; (4) 0; (5)  $\frac{1}{8}$ .

2.4

1. (1) 错误；(2) 错误；(3) 正确；(4) 错误；(5) 错误；(6) 错误

2. 不能

3. (1) 无间断点；

(2)  $x = 0$  ，可去间断点，补充定义  $f(0) = 2$

(3)  $x = 0$  ，可去间断点，补充定义  $f(0) = 0$

(4)  $x = 0$ , 可去间断点, 补充定义  $f(0) = \frac{1}{2}$ ;

(5)  $x = 0$  ，第二类间断点；

(6)  $x = 0$  ，第二类间断点；

(7)  $x = 1$  ，可去间断点，补充定义  $f(1) = -2$  .  $x = 2$  ，第二类间断点；

(8)  $x = 0$ , 第二类间断点;  $x = 1$ , 可去间断点, 补充定义  $f(1) = -\frac{\pi}{2}$ ;

(9)  $x = 1$  ，跳跃间断点；

(10)  $x = 0$  ，可去间断点，补充定义  $f(0) = 3$

(11)  $x = 0$  ，跳跃间断点；

(12)  $x = -1$  ，跳跃间断点

4. (1) 9; (2) e; (3) 1; (4) 4.

6. (1)  $\ln a$ ; (2)  $\mathrm{e}^{-1}$ ; (3)  $\frac{2\pi}{3}$ .

7. 提示：(1) 令  $f(x) = x^{2} \cos x - \sin x, f(\pi) < 0, f\left(\frac{3\pi}{2}\right) > 0$ ;

(2) 令  $f(x) = x - \cos x, f(0) < 0, f\left(\frac{\pi}{2}\right) > 0$ ;

(3) 令  $f(x) = x^{5} - 2x^{2} + x + 1$ ， $f(-1) < 0$ ， $f(1) > 0$ .

8. 提示：令  $h(x) = f(x) - g(x), h(a) < 0, h(b) > 0,$  则存在  $\xi \in (a,b)$ ，使得  $h(\xi) = 0$

9. 提示: 令  $f(x) = x - a \sin x - b$ , 则  $f(0) = -b < 0$ .  $f(a + b) = a + b - a \sin (a + b) - b \geqslant 0$ , 则存在  $\xi \in (0, a + b]$ , 使得  $f(\xi) = 0$ .

# 第2章总练习题

1. 略. 反例:  $\{x_{n}\} = \{(-1)^{n}\}$ , 则  $\lim_{n\to \infty}|x_n| = 1$ , 但  $\lim_{n\to \infty}x_n$  不存在.

3. (1)  $\max \{a, b\}$ ; (2)  $\frac{1}{2}$ ; (3) 1.

4. 提示：证明  $\{x_{n}\}$  是单调有界数列，则  $\lim_{n\to \infty}x_n$  存在。设  $\lim_{n\to \infty}x_n = A$ ，则  $A = 1 + \frac{A}{1 + A}$ 。所以  $\lim_{n\to \infty}x_n = A = \frac{1 + \sqrt{5}}{2}$ 。

5. (1)  $\frac{1}{n}$  (令  $\sqrt[n]{1 + x} = t$ ); (2)  $\frac{3}{2}$ ; (3)  $\mathrm{e}^{-\frac{1}{2}}$ ; (4)  $\frac{1}{1 - x}$ ; (5)  $\mathrm{e}^{\frac{1}{4}\ln abc d}$ .

提示：

$$
\begin{array}{l} \left(\frac {a ^ {x} + b ^ {x} + c ^ {x} + d ^ {x}}{4}\right) ^ {\frac {1}{x}} = \\ \left[ \left(1 + \frac {a ^ {x} - 1 + b ^ {x} - 1 + c ^ {x} - 1 + d ^ {x} - 1}{4}\right) ^ {\frac {4}{a ^ {x} - 1 + b ^ {x} - 1 + c ^ {x} - 1 + d ^ {x} - 1}} \right] ^ {\frac {1}{4}} \left(\frac {a ^ {x} - 1}{x} + \frac {b ^ {x} - 1}{x} + \frac {c ^ {x} - 1}{x} + \frac {d ^ {x} - 1}{x}\right) \\ 6. f (x) = \left\{ \begin{array}{l l} a x ^ {2} + b, & | x | <   1, \\ \frac {1 + a + b}{2}, & x = 1, \\ \frac {- 1 + a - b}{2}, & x = - 1, \\ \frac {1}{x}, & | x | > 1, \end{array} \right. a = 0, b = 1. \\ \end{array}
$$

8. 提示：设  $f(x)$  在  $[a, b]$  上的最大值为  $M$ ，最小值为  $m$ . 则有  $c, d \in [a, b]$ ，使得  $f(c) = M$ ， $f(d) = m$ . 所以  $m \leqslant \frac{f(x_1) + f(x_2) + \cdots + f(x_n)}{n} \leqslant M$ .

令  $h(x) = f(x) - \frac{f(x_1) + f(x_2) + \cdots + f(x_n)}{n}$ ，则  $h(c) \geqslant 0, h(d) \leqslant 0$ 。所以存在  $\xi \in (c,d) \subseteq [a,b]$ ，使得  $h(\xi) = 0$ ，即  $f(\xi) = \frac{f(x_1) + f(x_2) + \cdots + f(x_n)}{n}$ 。

# 第3章

3.1

1. (1)  $27\mathrm{cm / s}$ ; (2)  $24.3\mathrm{cm / s}$ ; (3)  $24\mathrm{cm / s}$ .

2.  $f^{\prime}(x) = a$  4.f'(0).5.  $\phi (a)$  .6.可导.7.a=2,b=-1.

8.  $f(x_0) - x_0 f'(x_0)$ . 9.  $\frac{\mathrm{d}\theta}{\mathrm{d}t}$ . 10.  $\frac{1}{f(t_0)} f'(t_0)$ . 11.  $\frac{\mathrm{d}Q}{\mathrm{d}T}$ . 12.  $N'(t_0)$ .

13. (1) 切线方程为  $4x - y - 4 = 0$ , 法线方程为  $x + 4y - 18 = 0$ ;

(2) 切线方程为  $y - 1 = 0$ ，法线方程为  $x = 0$

(3) 切线方程为  $y - \frac{\sqrt{3}}{2} = \frac{1}{2}\left(x - \frac{\pi}{3}\right)$ ，法线方程为  $y - \frac{\sqrt{3}}{2} = -2\left(x - \frac{\pi}{3}\right)$ .

14. (1) 点  $(0, 0)$ ; (2) 点  $\left(\frac{1}{2}, \frac{1}{4}\right)$ ; (3) 点  $(2, 4)$ .

3.2

1. (1)  $2x + 3\sin x + 2^{x}\ln 2$ ；(2)  $3\sec^2 x - \csc x\cot x$

(3)  $\frac{1}{x} + \frac{2}{\ln 3 \cdot x} + \frac{4}{\ln 10 \cdot x}$ ; (4)  $\frac{7}{8} x^{-\frac{1}{8}}$ ; (5)  $-\frac{2}{x^2} + 4$ ;

(6)  $24x + 13$ ; (7)  $3\mathrm{e}^{x}(\cos x + \sin x)$ ; (8)  $1 + \ln x + \frac{1}{x^2} - \frac{\ln x}{x^2}$ ;

(9)  $\frac{\sin x - 1}{(x + \cos x)^2}$ ; (10)  $-\frac{2}{x(1 + \ln x)^2}$ ; (11)  $\frac{1 - 2x}{(1 - x + x^2)^2}$ ;

(12)  $\frac{2 - 4x}{(1 - x + x^2)^2}$ ; (13)  $2x\ln x\cos x + x\cos x - x^2\ln x\sin x$ ;

(14)  $2x$  arctan  $x$  arc cot  $x + \operatorname{arc}\cot x - \arctan x$ .

2. (1)  $-150(2 - 5x)^{29}$ ; (2)  $-10\cos(1 - 2x)$ ; (3)  $-\sin 2x\mathrm{e}^{-\sin^2 x}$ ;

(4)  $\frac{1}{|x|\sqrt{x^2 - 1}}$ ; (5)  $\frac{1}{\sqrt{x^2 + a^2}}$ ; (6)  $-\frac{1}{1 + x^2}$ ; (7)  $\sec x$ ;

(8)  $\frac{1}{x\ln x\ln(\ln x)}$  (9)  $\frac{1 - \sqrt{1 - x^2}}{x^2\sqrt{1 - x^2}}$  (10)  $\frac{-1}{(1 + x)\sqrt{2x(1 - x)}};$

(11)  $n\sin^{n - 1}x\cos (n + 1)x;$  (12)  $-\tan x\arctan \frac{1}{x} -\frac{\ln\cos x}{1 + x^2}.$

3. (1)  $x\sqrt{\frac{1 - x}{1 + x}}\left(\frac{1}{x} - \frac{1}{1 - x^2}\right)$ ;

(2)  $\frac{x^2}{1 - x}\sqrt[3]{\frac{3 - x}{(3 + x)^2}}\left(\frac{2}{x} +\frac{1}{1 - x} -\frac{1}{3(3 - x)} -\frac{2}{3(3 + x)}\right);$  (3)  $\sqrt[x]{x}\frac{1 - \ln x}{x^2};$

(4)  $x^{x^x}x^{a - 1}(a\ln x + 1) + x^{a^x}a^x\left(\ln a\ln x + \frac{1}{x}\right) + a^{x^x}x^x\ln a(\ln x + 1).$

4. (1)  $\sin 2x\left[f'(\sin^2 x) - f'(\cos^2 x)\right]$ ; (2)  $\frac{g(x)f'(x) - g'(x)f(x)}{g^2(x) + f^2(x)}$ ;

(3)  $[f(x)]^{g(x)}\left[g'(x)\ln f(x) + \frac{g(x)f'(x)}{f(x)}\right]$ .

5.  $(2x\sin x + x^{2}\cos x)u(x^{2}\sin x)$

3.3

1. B.

2. (1)  $\frac{1}{x}$ ; (2)  $2\arctan x + \frac{2x}{1 + x^2}$ ; (3)  $\frac{-x}{(1 + x^2)^{3/2}}$ ; (4)  $-\frac{2}{x}\sin (\ln x)$ .

3. (1)  $(-1)^{n - 1}(n - 1)!x^{-n}$ ; (2)  $(-1)^n\frac{(n - 2)!}{x^{n - 1}} (n > 1)$ ;

(3)  $(-1)^{n - 1}ne^{-x} + (-1)^{n}xe^{-x};$

(4)  $(-1)^{n}\frac{2n!}{(1 + x)^{n + 1}}$ ; (5)  $2^{n - 1}\sin \left[2x + (n - 1)\frac{\pi}{2}\right]$ ;

(6)  $\frac{(-1)^n n!}{2a}\left[\frac{1}{(x - a)^{n + 1}} -\frac{1}{(x + a)^{n + 1}}\right];$

(7)  $3^{n - 2}\left[9x^2 - n(n - 1)\right] \sin \left(3x + \frac{n\pi}{2}\right) - 2n3^{n - 1}x \cos \left(3x + \frac{n\pi}{2}\right) (n > 1)$ ;

(8)  $\mathrm{e}^x\left[x^2 + 2x + 2 + 2n(x + 1) + n(n - 1)\right]$ .

3.4

1. (1)  $-\sqrt{\frac{y}{x}}$ ; (2)  $\frac{\cos(x + y)}{\mathrm{e}^y - \cos(x + y)}$ ; (3)  $-\frac{\mathrm{e}^y + y\mathrm{e}^x}{x\mathrm{e}^y + \mathrm{e}^x}$ ; (4)  $\frac{y - x^2}{y^2 - x}$ ;

(5)  $\frac{1}{x(1 + \ln y)}$ ; (6)  $\frac{x + y}{x - y}$ .

2. 切线方程为  $x + y - \frac{1}{2}\sqrt{2} a = 0$ , 法线方程为  $y - x = 0$ .

3. (1)  $\frac{2(\mathrm{e}^{x + y} - x)(y - \mathrm{e}^{x + y}) - \mathrm{e}^{x + y}(x - y)^2}{(\mathrm{e}^{x + y} - x)^3};$  (2)  $\frac{\mathrm{e}^{2y}(3 - y)}{(2 - y)^3}$ .

4. (1)  $y' = -\frac{b \cos t}{a \sin t}, \quad y'' = -\frac{b}{a^2} \csc^3 t$ ;

(2)  $y^\prime = \frac{\sin t}{1 - \cos t},\quad y^{\prime \prime} = -\frac{1}{(1 - \cos t)^2};$

(3)  $y^\prime = \frac{1}{2(1 + t)^2},\quad y^{\prime \prime} = -\frac{1}{2(1 + t)^4};$

(4)  $y' = \frac{t^2 + 2}{2t}$ ,  $y'' = \frac{(t^2 - 2)(1 + t^2)}{4t^3}$ .

5.  $\frac{1}{f''(x)}$ . 6.  $0.14\mathrm{rad / min}$ . 7.  $0.64\mathrm{cm / min}$ .

8.  $0.875\mathrm{m / s}$  9.  $10\mathrm{cm}^3 /\mathrm{h}$

3.5

2. (1)  $\ln x\mathrm{d}x$  ； (2)  $\mathrm{e}^x (\sin^2 x + \sin 2x)\mathrm{d}x;$

(3)  $\left[-\frac{\sin x}{1 - x^2} + \frac{2x\cos x}{(1 - x^2)^2}\right]\mathrm{d}x;$  (4)  $8x\tan (1 + 2x^{2})\sec^{2}(1 + 2x^{2})\mathrm{d}x;$

(5)  $\frac{\mathrm{d}x}{x(1 + \ln^2 x)}$ ; (6)  $-\frac{2x}{1 + x^4}\mathrm{d}x$ .

3. (1)  $2x$ ; (2)  $x^2 + x$ ; (3)  $-\frac{1}{3}\cos 3x$ ; (4)  $\ln |1 + x|$ ;

(5)  $2\sqrt{x}$ ; (6)  $\arcsin x$ ; (7)  $\frac{1}{3} \mathrm{e}^{3x}$ ; (8)  $\frac{1}{3} \tan 3x$ .

4. (1)  $\frac{\mathrm{e}^x - y\cos(xy)}{\mathrm{e}^y + x\cos(xy)}\mathrm{d}x.$  (2)  $\frac{y}{x}\mathrm{d}x$

5. (1) 2.991; (2) 0.095; (3) 0.810; (4) -0.875.

7.  $15\%$  8.0.66克

# 第3章总练习题

1.  $\mathrm{e}^{2t}(1 + 2t)$ . 2.  $\frac{f'(0)}{2}$ . 3.  $4\sqrt{5}$ .

4.  $\left\{ \begin{array}{ll} - 2, & -1 <   x <   0,\\ 2(x + 1), & 0 <   x <   1. \end{array} \right.$

6.  $q = 2\left(\frac{p}{3}\right)^{3 / 2}.$

8. 提示：本题不能直接套用乘法求导法则。  $f'(x_0) = g'(x_0)\varphi(x_0)$

9.  $f^{\prime}(1) = 1,f(x)$  在  $x = 1$  处不可导

10. (1)  $y' = \frac{\sin\theta}{1 - 2x\cos\theta + x^2}$ ; (2)  $y' = \frac{g'(x)}{g(x)\ln f(x)} - \frac{f'(x)\ln g(x)}{f(x)\ln^2 f(x)}$ .

(3)  $\frac{\mathrm{e}^x}{\sqrt{1 + \mathrm{e}^{2x}}};$  (4)  $\frac{\cos x}{|\cos x|}$ .

11. (1)  $y' = \frac{\ln \cos y - y \cot x}{\ln \sin x + x \tan y}$ ; (2)  $y' = \frac{xy \ln y - y}{x - x^2}$ ; (3)  $y'' = \frac{-2(1 + y^2)}{y^5}$ .

12. (1)  $y' = \tan t, y'' = \frac{\sec^3 t}{at}$ ;

(2)  $y' = (3t + 2)(1 + t), y'' = \frac{(6t + 5)(t + 1)}{t}$ .

13. 切线方程为  $x + 2y - 4 = 0$ ，法线方程为  $2x - y - 3 = 0$ .

14.  $\left(\sqrt{2}\right)^n\mathrm{e}^x\sin \left(x + \frac{n\pi}{4}\right)$

15.  $\frac{100!}{3}\left[\frac{1}{(x - 1)^{101}} -\frac{1}{(x + 2)^{101}}\right].$

16. 提示：将原式化为  $y(1 - ax) = x - a$ .

17.  $f^{\prime}(a) = \cos x,f^{\prime}(2x) = \cos 2x,f^{\prime}[f(x)] = \cos (\sin x),$

$$
[ f (2 x) ] ^ {\prime} = 2 \cos 2 x, \{f [ f (x) ] \} ^ {\prime} = \cos \sin x \cdot \cos x.
$$

18.  $n!f^{n + 1}(x)$

# 第4章

4.1

1.  $\xi$  为  $\frac{1}{2}$  或  $-\frac{1}{2}$ .

2.  $f^{\prime}(x) = 0$  恰有三个实根，分别在  $(1,2),(2,3),(3,4)$  内

3. 提示: 考察  $F(x) = \frac{a_n}{n + 1} x^{n + 1} + \frac{a_{n - 1}}{n} x^n + \dots + a_0x$ .

6. 对  $F(x) = xf(x)$  用拉格朗日定理

4.2

1. (1)  $\ln \frac{a}{b}$ ; (2) 2; (3)  $\frac{1}{2}$ ; (4)  $\infty$ ; (5)  $-\frac{1}{2}$ ; (6) 2; (7) 1;

(8) 1; (9) 3; (10) 2; (11) 2; (12) 1; (13)  $\frac{1}{2}$ ; (14)  $\frac{1}{2}$ ; (15) 0; (16) 0;

(17) 1; (18) 1; (19)  $\mathrm{e}^{-\frac{2}{\pi}}$ ; (20) e; (21) 1; (22) 1.

4.3

1.  $f(x) = x + x^{2} + \frac{x^{3}}{2!} + \dots + \frac{x^{n}}{(n - 1)!} + \frac{(\theta x + 1)\mathrm{e}^{\theta x}}{(n + 1)!} x^{n + 1}$  (0 < θ < 1).

2.  $\cos 2x = 1 - 2x^{2} + \frac{2}{3} x^{4} + \dots + (-1)^{n}\frac{4^{n}}{(2n)!}x^{2n} + o(x^{2n})$ .

3.  $\frac{1}{x} = -\left[1 + (x + 1) + (x + 1)^2 + \dots + (x + 1)^n\right] + (-1)^{n + 1}\frac{(x + 1)^{n + 1}}{[-1 + \theta(x + 1)]}$ $(0 < \theta < 1)$ .

4. (1)  $-\frac{1}{12}$ ; (2)  $\frac{1}{2}$ .

5.  $f(0) = -1,\quad f^{\prime}(0) = 0,\quad f^{\prime \prime}(0) = \frac{4}{3}.$

6.  $a = -\frac{7}{60}, \quad b = \frac{1}{20}, \quad 7$  阶.

7. 提示：利用  $f(2)$  和  $f(0)$  在  $x$  点处的泰勒展开式

8. 0.0953.

4.4

1. (1) 在  $(- \infty, -1]$  及  $[1, +\infty)$  内单调减，在  $[-1, 1]$  内单调增

(2) 在  $[100, +\infty)$  内单调减，在  $[0, 100]$  内单调增

(3) 在  $(- \infty, -1]$  及  $(0, 1]$  内单调减，在  $[-1, 0)$  及  $[1, +\infty)$  内单调增.

(4) 在  $[0, +\infty)$  内单调减，在  $(- \infty, 0]$  内单调增

(5) 在  $[1,2]$  内单调减，在  $[0,1]$  内单调增

(6) 在  $\left[\frac{2}{3}, 1\right]$  内单调减, 在  $\left(-\infty, \frac{2}{3}\right)$  及  $[1, +\infty)$  内单调增.

2. (1) 极大值  $f\left(\frac{3}{2}\right) = \frac{27}{16}$ .

(2) 极大值  $f\left(\frac{1}{2}\right) = \frac{81}{8}\sqrt[3]{18}$ , 极小值  $f(-1) = 0$  和  $f(5) = 0$ .

(3) 极小值  $f\left(\mathrm{e}^{-\frac{1}{2}}\right) = -\frac{1}{2\mathrm{e}}$ .

(4) 极大值  $f(\pm 1) = \frac{1}{\mathrm{e}}$ , 极小值  $f(0) = 0$ .

(5) 极大值  $f(1) = 2$ .

(6) 极小值  $f(1) = 2 - 4\ln 2$ .

(7) 极大值  $f(\mathrm{e}^2) = \frac{4}{\mathrm{e}^2}$ , 极小值  $f(1) = 0$ .

(8) 极大值  $f(1) = \frac{\pi}{4} - \frac{1}{2} \ln 2$ .

4. (1) 最大值  $y(4) = 80$ ，最小值  $y(-1) = -5$ .

(2) 最大值  $y\left(\frac{3}{4}\right) = \frac{5}{4}$ , 最小值  $y(-5) = -5 + \sqrt{6}$ .

(3) 最大值  $y(4) = \frac{3}{5}$ ，最小值  $y(0) = -1$ .

(4) 无最大值, 最小值  $y(\mathrm{e}^{-2}) = -\frac{2}{\mathrm{e}}$ .

5.  $1.8 < f'(1.2) < 2.0$ .

6. 高  $h = 2\sqrt[3]{\frac{v}{2\pi}}$ ，底半径  $r = \sqrt[3]{\frac{v}{2\pi}}$

7.  $\varphi = \frac{2\sqrt{6}\pi}{3}.$  8.  $\varphi = \frac{\pi}{3}.$  9.  $P$  的坐标为  $\left(\frac{2\sqrt{3}}{3},\frac{8}{3}\right).$

10.  $\sqrt[3]{3}$ . 11.  $\frac{32}{81} \pi R^3$ .

4.5

1. (1) 曲线在  $\left(-\infty, \frac{1}{2}\right)$  上凸, 在  $\left(\frac{1}{2}, +\infty\right)$  下凸, 拐点为  $\left(\frac{1}{2}, \frac{13}{2}\right)$ .

(2) 曲线在  $(- \infty, -1)$  及  $(1, +\infty)$  上凸，在  $(-1, 1)$  下凸，拐点为  $(-1, \ln 2), (1, \ln 2)$ .

(3) 曲线在  $(1, +\infty)$  上凸, 在  $(- \infty, 1)$  下凸, 拐点为  $\left(1, \mathrm{e}^{\frac{\pi}{2}}\right)$ .

(4) 曲线在  $(- \infty, -2)$  上凸, 在  $(-2, +\infty)$  下凸, 拐点为  $\left(-2, -\frac{2}{\mathrm{e}^2}\right)$ .

(5) 曲线在  $(- \infty, b)$  上凸, 在  $(1, +\infty)$  下凸, 拐点为  $(b, a)$ .

(6) 曲线在  $(0,1)$  上凸，在  $(1, +\infty)$  下凸，拐点为  $(1, -7)$ .

4.3个.

5. 不是极值点, 是拐点

6. 一个极小值, 两个拐点

7. (1)  $y = -5, x = 2$ ; (2)  $x = -1$ ; (3)  $x = -\frac{1}{\mathrm{e}}, y = x + \frac{1}{\mathrm{e}}$ ; (4)  $y = x, x = 0$ .

8.(1)在  $\left(-\frac{1}{3},1\right)$  内单调减，在  $\left(-\infty , - \frac{1}{3}\right)$  和  $(1, + \infty)$  内单调增，极大值为  $y\left(-\frac{1}{3}\right) =$

$\frac{32}{27}$ , 极小值为  $y(1) = 0$ , 曲线在  $\left(-\infty, \frac{1}{3}\right)$  上凸, 在  $\left(\frac{1}{3}, +\infty\right)$  下凸, 拐点为  $\left(\frac{1}{3}, \frac{16}{27}\right)$ .

(2) 在  $(- \infty, 0)$ ,  $\left(0, \frac{\sqrt[3]{4}}{2}\right)$  内单调减, 在  $\left[\frac{\sqrt[3]{4}}{2}, +\infty\right)$  内单调增, 极小值为  $y\left(\frac{\sqrt[3]{4}}{2}\right) = \frac{3}{2} \sqrt[3]{2}$ , 曲线在  $(-1, 0)$  上凸, 在  $(- \infty, -1)$ ,  $(0, +\infty)$  下凸, 拐点为  $(-1, 0)$ , 渐近线为  $x = 0$ .

(3) 在  $(- \infty, -2)$ ,  $(0, +\infty)$  内单调减, 在  $[-2, 0)$  内单调增, 极小值为  $y(-2) = -3$ , 曲线在  $(- \infty, -3)$  上凸, 在  $(-3, 0)$ ,  $(0, +\infty)$  下凸, 拐点为  $\left(-3, -2\frac{8}{9}\right)$ , 渐近线为  $y = -2, x = 0$ .

(4) 在  $[-5, -1)$  内单调减，在  $(- \infty, -5], (-1, +\infty)$  内单调增，极大值为  $f(-5) = -13.5$  曲线在  $(- \infty, -1), (-1, 1)$  上凸，在  $(1, +\infty)$  下凸，拐点为  $(1, 0)$ ，渐近线为  $x = -1, y = x - 5$

(5) 在  $[1, +\infty)$  内单调减, 在  $(- \infty, 1]$  内单调增, 极大值为  $y(1) = 1$ , 曲线在  $\left(1 - \frac{\sqrt{2}}{2}, 1 + \frac{\sqrt{2}}{2}\right)$  上凸, 在  $(- \infty, 1 - \frac{\sqrt{2}}{2})$ ,  $\left(1 + \frac{\sqrt{2}}{2}, +\infty\right)$  下凸, 拐点为  $\left(1 - \frac{\sqrt{2}}{2}, \frac{1}{\sqrt{\mathrm{e}}}\right)$ ,  $\left(1 + \frac{\sqrt{2}}{2}, \frac{1}{\sqrt{\mathrm{e}}}\right)$ , 渐近线为  $y = 0$ .

(6) 在  $[0, +\infty)$  内单调减，在  $(- \infty, 0]$  内单调增，极大值为  $y(0) = \frac{1}{\sqrt{2\pi}}$ ，曲线在  $(-1, 1)$  上凸，在  $(- \infty, -1)$ ， $(1, +\infty)$  下凸，拐点为  $\left(-1, \frac{1}{\sqrt{2\pi e}}\right), \left(1, \frac{1}{\sqrt{2\pi e}}\right)$ ，渐近线为  $y = 0$ 。

4.6

1.  $\frac{\sqrt{2}}{2}$

2. 在顶点  $\left(-\frac{b}{2a}, \frac{4ac - b^2}{4a}\right)$  处最大曲率为  $K = |2a|$ .

3.  $K = |\cos x|$ ,  $R = |\sec x|$ .

4.  $K = \frac{1}{a\cdot\operatorname{ch}^2\frac{x}{a}},\quad R = a\cdot \operatorname{ch}^2\frac{x}{a}.$

# 第4章总练习题

1. 提示：考察函数  $F(x) = \left| \begin{array}{ccc} f(a) & g(a) & h(a) \\ f(b) & g(b) & h(b) \\ f(x) & g(x) & h(x) \end{array} \right|$ ，并分别取  $g(x) = x, h(x) = 1$  和  $h(x) = 1$  两种情况进行讨论.

3. 提示：设  $F(x) = \frac{1}{2} f^2(x)$ .

4. 提示：设  $G(x) = f(x)\mathrm{e}^x$

6. 提示：利用  $\mathrm{e}^x, \frac{1}{1 + bx}$  的泰勒展开式； $a = \frac{1}{2}, b = -\frac{1}{2}$ .

7. 提示: 分别考虑  $f(x)$  在  $x = a + h$  与  $f'(x)$  在  $x = a + \theta h$  的一阶与二阶的泰勒展开.

8. 提示：对  $f(x), g(x)$  用柯西中值定理

9. 提示：对  $F(x) = \frac{f(x)}{x}, G(x) = \frac{1}{x}$  用柯西中值定理

10. (1) 1; (2)  $\mathrm{e}^2$ ; (3)  $\frac{3}{2}$ ; (4)  $\mathrm{e}^{-\frac{\pi}{2}}$ ; (5)  $\frac{1}{2}$ ; (6)  $-\frac{1}{2}$ ; (7) 2.

11. 提示：证  $\left(\frac{f(x)}{x}\right)' > 0$

12. 极大值  $f(0) = 2$ , 极小值  $f\left(\frac{1}{e}\right) = e^{-\frac{2}{e}}$ .

13. 最大值  $f(-5) = 49$ ，最小值  $f(1) = 1$

14. 提示：反证：考虑最大 (小) 值点

15. 是极小值. 提示: 由  $f''(x) = \frac{1}{x} \left\{ 1 - \mathrm{e}^{-x} - 3x[f'(x)]^2 \right\}$ , 利用洛必达法则.

17. 提示: 将  $f(x)$  在  $x = c$  处泰勒展开, 分别用  $x = 1$  和  $x = 0$  代入, 然后讨论.

19.  $y = -\frac{1}{2} x^2 + \frac{\pi}{2} x + 1 - \frac{\pi^2}{8}$ .

# 第5章

5.1

1.  $\int_{a}^{b}V(t)\mathrm{d}t$  2.  $\int_0^l\mu (x)\mathrm{d}x.$  3.  $\int_{t_1}^{t_2}V(t)\mathrm{d}t.$

5.3

1. (1)  $\frac{1}{3}$ ; (2) 1.

2. (1)  $-\mathrm{e}^{x^2}$ ; (2)  $\frac{3x^2}{\sqrt{1 + x^{12}}} - \frac{2x}{\sqrt{1 + x^8}}$ .

3. cot t. 4.  $-\frac{\cos x^2}{\mathrm{e}^{y^2}}$  5.  $x = 0$  6.  $f(x) - f(a)$

5.4

1. (1)  $\frac{3}{4} x^{\frac{4}{3}} - 2x^{\frac{1}{2}} + C$ ; (2)  $\frac{2^x}{\ln 2} + \frac{1}{3} x^3 + C$ ; (3)  $\frac{4}{7} x^{\frac{7}{4}} - \frac{4}{3} x^{\frac{3}{4}} + C$ ;

(4)  $\pm \left(\ln |x| - \frac{1}{2x^2}\right) + C$  (当  $x > 0$  时取  $+$ , 当  $x < 0$  时取  $-$ );

(5)  $x^{3} + \arctan x + C$ ; (6)  $x - \arctan x + C$ ; (7)  $\mathrm{e}^x - \ln |x| + C$ ;

(8)  $\frac{a^x}{\ln a} + \frac{a^x \mathrm{e}^{-x}}{\ln a - 1} + C;$  (9)  $\tan x - \sec x + C;$  (10)  $-\cot x - x + C;$

(11)  $\frac{1}{2} x + \frac{1}{2}\sin x + C;$  (12)  $\sin x + \cos x + C;$  (13)  $-\frac{1}{2}\cot x + C;$

(14)  $-(\cot x + \tan x) + C$ .

2. (1)  $\frac{1}{3}\mathrm{e}^{3x} + C$ ; (2)  $\frac{1}{18}(3x + 2)^6 + C$ ; (3)  $-\frac{1}{2}\ln |1 - 2x| + C$ ;

(4)  $-\frac{1}{2} (2 - 3x)^{\frac{2}{3}} + C;$  (5)  $-\frac{1}{3} (2 - 3x^2)^{\frac{1}{2}} + C;$  (6)  $-2\cos \sqrt{x} +C;$  (7)  $\cos \frac{1}{x} +C;$

(8)  $-2\ln |\cos \sqrt{x}| + C;$  (9)  $\ln |\ln x| + C;$

(10)  $\frac{2}{3} (9 - x)^{\frac{3}{2}} - 18\sqrt{9 - x} + C;$

(11)  $\arcsin \mathrm{e}^x + C$ ; (12)  $\frac{1}{8}\arctan \frac{x^2}{4} + C$ ; (13)  $\frac{1}{2}\arctan (2\mathrm{e}^x) + C$ ;

(14)  $\frac{1}{2\sqrt{2}}\ln \left|\frac{\sqrt{2}x - 1}{\sqrt{2}x + 1}\right| + C;$  (15)  $\ln (1 + \mathrm{e}^x) + C;$  (16)  $\ln \left|\frac{\mathrm{e}^x}{1 + \mathrm{e}^x}\right| + C;$

(17)  $\arctan \mathrm{e}^x + C$ ; (18)  $\frac{1}{6}\sin^6 x + C$ ; (19)  $-\frac{1}{3}\cos^3 x + \frac{1}{5}\cos^5 x + C$ ;

(20)  $\frac{1}{11} \tan^{11} x + C$ ; (21)  $\frac{3}{2} \sqrt[3]{(\sin x - \cos x)^2} + C$ ; (22)  $\frac{1}{3} \sec^3 x - \sec x + C$ ;

(23)  $\frac{1}{2}\left(x - \frac{1}{2}\sin 2x\right) + C;$  (24)  $\sin x - \frac{\sin^3x}{3} +C;$

(25)  $\frac{1}{2}\cos x - \frac{1}{10}\cos 5x + C;$  (26)  $\frac{1}{4}\sin 2x - \frac{1}{24}\sin 12x + C;$

(27)  $\arctan (x + 2) + C$ ; (28)  $\frac{1}{2} \ln |x^2 + 6x + 1| + C$ ;

(29)  $\frac{1}{2}\ln |x^2 + x + 1| + \frac{1}{\sqrt{3}}\arctan \frac{2x + 1}{\sqrt{3}} + C;$  (30)  $-\frac{10^{2\arccos x}}{2\ln 10} + C;$

(31)  $-\frac{1}{\arcsin x} + C$

3. (1)  $2(\sqrt{x} - \ln(1 + \sqrt{x})) + C$ ; (2)  $\frac{3}{7}(1 + x)^{\frac{7}{3}} - \frac{3}{4}(1 + x)^{\frac{4}{3}} + C$ ;

(3)  $\frac{1}{6}\sqrt{2 + 4x} (x - 1) + C;$  (4)  $\sqrt{2x - 3} -\ln |\sqrt{2x - 3} +1| + C;$

(5)  $2\sqrt{\mathrm{e}^x - 1} - 2\arctan \sqrt{\mathrm{e}^x - 1} + C;$  (6)  $\ln \left|\frac{\sqrt{1 + \mathrm{e}^x} - 1}{\sqrt{1 + \mathrm{e}^x} + 1}\right| + C;$

(7)  $\frac{x}{\sqrt{1 - x^2}} + C;$  (8)  $-\frac{1}{3}(1 - x^2)^{\frac{3}{2}} + \frac{1}{5}(1 - x^2)^{\frac{5}{2}} + C;$

(9)  $\frac{1}{2}\arcsin x - \frac{1}{2} x\sqrt{1 - x^2} + C;$  (10)  $-\frac{\sqrt{1 - x^2}}{x} + C;$  (11)  $\frac{x}{\sqrt{1 + x^2}} + C;$

(12)  $\frac{x}{a^2\sqrt{a^2 + x^2}} + C;$  (13)  $-\frac{\sqrt{(1 + x^2)^3}}{3x^3} + \frac{\sqrt{1 + x^2}}{x} + C;$

(14)  $\frac{x}{2(1 + x^2)} +\frac{1}{2}\arctan x + C;$  (15)  $\sqrt{x^2 - a^2} -a\arccos \left|\frac{a}{x}\right| + C;$

(16)  $\arccos \left|\frac{1}{x}\right| + C;$  (17)  $-\frac{x}{9\sqrt{x^2 - 9}} +C;$  (18)  $\frac{\sqrt{4x^2 - 1}}{x} +C;$

(19)  $-\frac{(a^2 - x^2)^{\frac{3}{2}}}{3a^2x^3} + C;$  (20)  $\frac{\sqrt{x^2 - 1}}{x} + \arccos \left|\frac{1}{x}\right| + C;$

(21)  $-\frac{1}{14}\ln |2 + x^7| + \frac{1}{2}\ln |x| + C;$  (22)  $\frac{2}{\sqrt{3}\ln 2}\arctan \frac{2^{x+1} + 1}{\sqrt{3}} + C.$

4. (1)  $x\ln x - x + C$  (2)  $x\ln^2 x - 2x\ln x + 2x + C;$

(3)  $-\frac{1}{x} (\ln^3 x + 3\ln^2 x + 6\ln x + 6) + C;$

(4)  $\frac{x^3}{6} +\frac{1}{2} x^2\sin x + x\cos x - \sin x + C;$

(5)  $\frac{x^{n + 1}}{n + 1}\left(\ln x - \frac{1}{n + 1}\right) + C;$  (6)  $-x\cos x + \sin x + C;$

(7)  $x^{2}\sin x + 2x\cos x - \dot{2}\sin x + C;$  (8)  $-\frac{1}{2} x^2 +x\tan x + \ln |\cos x| + C;$

(9)  $x \tan x + \ln |\cos x| + C$ ; (10)  $x \arcsin x + \sqrt{1 - x^2} + C$ ;

(11)  $\frac{x^2 + 1}{2}\arctan x - \frac{x}{2} + C$ ; (12)  $\frac{1}{3}x^3\arctan x - \frac{1}{6}x^2 + \frac{1}{6}\ln(1 + x^2) + C$ ;

(13)  $2\sqrt{x}\arcsin \sqrt{x} + 2\sqrt{1 - x} + C;$  (14)  $-2\sqrt{1 - x}\arcsin \sqrt{x} + 2\sqrt{x} + C;$

(15)  $x\arcsin^2 x + 2\sqrt{1 - x^2}\arcsin x - 2x + C;$  (16)  $-\mathrm{e}^{-x}(x + 1) + C;$

(17)  $x^{2}\mathrm{e}^{x} - 2x\mathrm{e}^{x} + 2\mathrm{e}^{x} + C;$  (18)  $\mathrm{e}^{2x}\left(\frac{2}{13}\cos 3x + \frac{3}{13}\sin 3x\right) + C;$

(19)  $-\frac{2}{17}\mathrm{e}^{-2x}\left(\cos \frac{x}{2} +4\sin \frac{x}{2}\right) + C;$  (20)  $\frac{x}{2} [\cos (\ln x) + \sin (\ln x)] + C;$

(21)  $\frac{1}{2}\mathrm{e}^x -\frac{1}{5}\mathrm{e}^x\sin 2x - \frac{1}{10}\mathrm{e}^x\cos 2x + C;$  (22)  $xf^{\prime}(x) - f(x) + C.$

5. (1)  $\frac{1}{5}\ln \left|\frac{x - 3}{x + 2}\right| + C$ ; (2)  $\frac{1}{2}\ln (x^2 + 2x + 3) - \frac{3}{\sqrt{2}}\arctan \frac{x + 1}{\sqrt{2}} + C$ ;

(3)  $\frac{2}{5}\ln |1 + 2x| - \frac{1}{5}\ln (1 + x^2) + \frac{1}{5}\arctan x + C;$  (4)  $\ln |x| - \frac{1}{2}\ln (1 + x^2) + C;$

(5)  $\frac{x^3}{3} - \frac{x^2}{2} - x + \frac{1}{2}\ln (x^2 + 1) + \arctan x + C$ ; (6)  $\frac{1}{x + 1} + \frac{1}{2}\ln |x^2 - 1| + C$ ;

(7)  $-\frac{1}{2}\ln \frac{x^2 + 1}{x^2 + x + 1} +\frac{\sqrt{3}}{3}\arctan \frac{2x + 1}{\sqrt{3}} +C;$

(8)  $\frac{x + 1}{x^2 + x + 1} + \frac{4}{\sqrt{3}} \arctan \frac{2x + 1}{\sqrt{3}} + C.$

6. (1)  $\frac{1}{\sqrt{2}}\arctan{\frac{\tan{\frac{x}{2}}}{\sqrt{2}}} + C;$  (2)  $\frac{2}{\sqrt{3}}\arctan{\frac{2\tan{\frac{x}{2}} - 1}{\sqrt{3}}} + C;$

(3)  $\frac{1}{5}\ln \left|\frac{2\tan\frac{x}{2} + 1}{\tan\frac{x}{2} - 2}\right| + C;$  (4)  $\frac{1}{2}\ln |\tan \frac{x}{2}| - \frac{1}{4}\tan^2{\frac{x}{2}} + C;$

(5)  $\ln |1 + \tan \frac{x}{2}| + C$ ; (6)  $x - \frac{1}{\sqrt{2}} \arctan (\sqrt{2} \tan x) + C$ ;

(7)  $\ln |2 + \cos x| + \frac{4}{\sqrt{3}} \arctan \left(\frac{1}{\sqrt{3}} \tan \frac{x}{2}\right) + C;$  (8)  $\frac{1}{\sqrt{2}} \arctan \frac{\tan x}{\sqrt{2}} + C.$

7. (1)  $\sqrt{1 - x^2} - 2\arctan{\sqrt{\frac{1 - x}{1 + x}}} + C;$  (2)  $\ln |x - 1 + \sqrt{x^2 - 2x - 3}| + C;$

(3)  $\frac{x^2}{2} -\frac{x}{2}\sqrt{x^2 - 1} +\frac{1}{2}\ln |x + \sqrt{x^2 - 1}| + C;$  (4)  $-\frac{3}{2}\sqrt[3]{\frac{x + 1}{x - 1}} +C.$

5.5

1. (1)  $\frac{21}{8}$ ; (2)  $\frac{\pi}{3}$ ; (3)  $\frac{1}{2\mathrm{e}} (\mathrm{e} - 1)^2$ ; (4) 1; (5) 4; (6)  $2\frac{5}{6}$ .

2. (1)  $\frac{5}{8} \ln 3 - \frac{1}{2}$ ; (2)  $\frac{2}{3}$ ; (3)  $\frac{1}{4}$ ; (4)  $1 + \ln \frac{2}{e + 1}$ ; (5)  $\pi - \frac{4}{3}$ ; (6)  $\frac{\pi}{4}$ ; (7)  $\frac{4}{5}$ ;

(8)  $\frac{\pi}{2}$ ; (9)  $\sqrt{2} - \frac{2\sqrt{3}}{3}$ ; (10)  $-\ln |2 - \sqrt{3}|$ ; (11)  $2(\sqrt{3} - 1)$ ; (12)  $1 - 2\ln 2$ ; (13)  $\frac{\pi}{2}$ ;

(14)  $\frac{5}{144}\pi^2$ ; (15)  $\frac{\sqrt{3}}{8a^2}$ ; (16)  $\ln (2 + \sqrt{3}) - \frac{\sqrt{3}}{2}$ ; (17)  $\frac{\pi}{4}$ .

3. (1) 0; (2) 0; (3)  $\frac{3}{2}\pi$ ; (4)  $\frac{\pi^3}{324}$ .

6. (1)  $1 - \frac{2}{\mathrm{e}}$ ; (2)  $\frac{\mathrm{e}^2}{4} - \frac{3}{4}$ ; (3)  $\frac{1}{5} (\mathrm{e}^{\pi} - 2)$ ; (4)  $\left( \frac{1}{4} - \frac{\sqrt{3}}{9} \right) \pi + \frac{1}{2} \ln \frac{3}{2}$ ;

(5)  $\frac{\pi}{4} -\frac{1}{2}$ ; (6)  $\frac{\pi^3}{6} -\frac{\pi}{4}$ ; (7)  $\frac{\mathrm{e}}{2} (\sin 1 - \cos 1) + \frac{1}{2}$ ; (8)  $\frac{1}{3}\ln 2$ .

5.6

1. 0.6938, 0.692. 2. 3.1399, 3.1421. 3. 145.6.

5.7

1.(1)发散； (2)1; (3)  $\frac{\pi}{2}$  ； (4)  $\frac{1}{2}$  ； (5)π; (6)2; (7)π;

(8) 1; (9)  $2\frac{2}{3}$ ; (10)  $\frac{\pi}{2}$ ; (11) 发散; (12) 发散.

2. 当  $K > 1$  时收敛于  $\frac{1}{(K - 1)(\ln 2)^{K - 1}}$ ，当  $K \leqslant 1$  时发散。

3.  $a = b = 0$

# 第5章总练习题

1. (1)  $-\mathrm{e}^{\frac{1}{x}} + C$ ; (2)  $\frac{1}{2(1 - x)^2} - \frac{1}{1 - x} + C$ ; (3)  $-(1 + x^2)^{-\frac{1}{2}} + C$ ;

(4)  $\frac{1}{3} (\ln x + 1)^3 + C$ ; (5)  $\ln |\arctan x| + C$ ; (6)  $\ln |x + \sin x| + C$ ;

(7)  $\frac{1}{3} \tan^3 x - \tan x + x + C$ ; (8)  $\frac{1}{3} \tan^3 x + \tan x + C$ ; (9)  $\frac{1}{2} \arctan \sin^2 x + C$ ;

(10)  $\ln |1 + \sin x\cos x| + C;$  (11)  $\frac{1}{2}\sec x + \frac{1}{2}\ln |\csc x - \cot x| + C;$

(12)  $-x - 2\tan \left(\frac{\pi}{4} -\frac{x}{2}\right) + C;$  (13)  $\ln |\sec x + \tan x| - \frac{1}{\sin x} +C;$  (14)  $-\frac{1}{\tan x - x} +C;$

(15)  $\frac{1}{2}\ln |\tan x| + \frac{1}{2}\tan x + C;$  (16)  $-\frac{1}{2}\left[\ln \frac{x + 1}{x}\right]^2 +C;$  (17)  $(\arctan \sqrt{x})^2 +C;$

(18)  $-\frac{1}{x\ln x} + C;$  (19)  $\frac{1}{3a^4}\left[\frac{3x}{\sqrt{a^2 - x^2}} + \frac{x^3}{\sqrt{(a^2 - x^2)^3}}\right] + C;$

(20)  $\frac{1}{2}\arcsin x + \frac{1}{2}\ln |x + \sqrt{1 - x^2}| + C;$  (21)  $\ln |x + \sqrt{x^2 + a^2}| - \frac{\sqrt{x^2 + a^2}}{x} +C;$

(22)  $\frac{1}{a^2} \frac{\sqrt{x^2 - a^2}}{x} + C$ ; (23)  $-\frac{1}{24} \ln \left| \frac{4}{x^6} + 1 \right| + C$ ; (24)  $-\frac{1}{2} \ln \left| \frac{1}{x^2} + \frac{\sqrt{1 - x^4}}{x^2} \right| + C$ ;

(25)  $\frac{x^3}{6} -\frac{1}{4} x^2\sin 2x - \frac{1}{4} x\cos 2x + \frac{1}{8}\sin 2x + C;$  (26)  $\mathrm{e}^{2x}\tan x + C;$

(27)  $\frac{1}{4} \arcsin^2 x + \frac{x}{2} \sqrt{1 - x^2} \arcsin x - \frac{x^2}{4} + C;$

(28)  $-\frac{1}{2} (\mathrm{e}^{-2x}\arctan \mathrm{e}^x +\mathrm{e}^{-x} + \arctan \mathrm{e}^x) + C;$  (29)  $\frac{x\mathrm{e}^x}{\mathrm{e}^x + 1} -\ln (1 + \mathrm{e}^x) + C;$

(30)  $x\ln^2\left(x + \sqrt{1 + x^2}\right) - 2\sqrt{1 + x^2}\ln \left(x + \sqrt{1 + x^2}\right) + 2x + C;$

(31)  $\frac{x\ln x}{\sqrt{1 + x^2}} -\ln \left(x + \sqrt{1 + x^2}\right) + C;$  (32)  $\frac{1}{4} x^4 +\frac{1}{4}\ln |1 + x^4 | - \ln |x^4 +2| + C;$

(33)  $\ln |x| - \frac{1}{10}\ln |x^{10} + 1| + \frac{1}{10(x^{10} + 1)} +C;$

(34)  $\ln |x + \sqrt{x^2 - 1}| - \arcsin \frac{1}{x} + C(x > 1); - \ln |x + \sqrt{x^2 - 1}| - \arcsin \frac{1}{x} + C(x < - 1);$

(35)  $\sqrt{x} + \frac{x}{2} - \frac{1}{2}\sqrt{x^2 + x} - \frac{1}{4}\ln |x + \frac{1}{2} + \sqrt{x^2 + x}| + C;$

(36)  $\ln |\mathrm{e}^x +\sqrt{\mathrm{e}^{2x} - 1}| - \arccos \mathrm{e}^{-x} + C.$

2.  $\frac{\cos 2x}{4} -\frac{\sin 2x}{4x} +C.$  3.  $\frac{1}{x} +C$

4.  $x + 2\ln |x - 1| + C$  . 5.  $x\mathrm{e}^{x} - \mathrm{e}^{x} + \frac{x^{2}}{2} +C$  . 6.  $\frac{\mathrm{e}^x}{2} (x + 1) + x + C.$

7. (1)  $\frac{2}{3} (2\sqrt{2} - 1)$ ; (2)  $\arctan e - \frac{\pi}{4}$ ; (3)  $\frac{2\sqrt{2}}{\pi}$ ; (4)  $\frac{2}{\pi}$ .

8.  $\sin x^2$ . 9.  $xf(x^{2})$ . 10.  $\int_{x^2}^0\cos t^2\mathrm{d}t - 2x^2\cos x^4$ .

11.  $\varphi'(x) = \left\{ \begin{array}{ll} \frac{A}{2}, & x = 0, \\ \frac{x f(x) - \int_{0}^{x} f(u) \mathrm{d}u}{x^2}, & x \neq 0, \end{array} \right.$ $\varphi'(x)$  在  $x = 0$  处连续

12. (1)  $\frac{\pi}{4}$ ; (2)  $\frac{\pi}{8} - \frac{1}{4} \ln 2$ ; (3)  $\frac{3\pi}{32}$ ; (4) 2; (5)  $\frac{7}{3} - \frac{1}{e}$ ; (6)  $\frac{20}{3}$ ; (7) 2.

15. (2)  $\frac{2}{\pi}$ .

17. (1)  $\frac{\pi}{8}$ ; (2)  $\frac{\pi}{3}$ ; (3)  $\frac{\pi}{4} + \frac{1}{2} \ln 2$ ; (4) 2; (5)  $\frac{\pi}{2} + \ln (2 + \sqrt{3})$ .

# 第6章

6.2

1. (1)  $\frac{1}{6}$ ; (2)  $e + \frac{1}{e} - 2$ ; (3)  $2 - \sqrt{3} + \frac{\pi}{3}$ ; (4)  $\frac{7}{6}$ ; (5)  $\frac{15}{2} - 2\ln 2$ .

2.  $\frac{76}{15}$ . 3.  $(4, \ln 4)$ . 4.  $\frac{3\pi a^2}{8}$ .

5. (1)  $\frac{3}{2}\pi a^2$ ; (2)  $a^2$ ; (3)  $\frac{\pi}{4} a^2$ .

6.  $\frac{a^2}{4} (\mathrm{e}^{2\pi} - \mathrm{e}^{-2\pi})$  7.  $\frac{\pi}{6} +\frac{1 - \sqrt{3}}{2}$  8.3.

6.3

1.  $\pi h^2\left(a - \frac{h}{3}\right)$ . 2.  $\frac{\pi}{2} a^2 h$ . 3.  $\frac{16}{3} a^3$ . 4.  $\frac{1}{2}\pi^2, 2\pi^2$ .

5.  $\frac{32}{15}\pi$ . 6.  $2\pi \left(\frac{\pi}{4} - \frac{1}{3}\right)$ . 7.  $\frac{32}{105}\pi a^3$ . 8.  $7\pi^2 a^3$ .

6.4

1. (1)  $2\sqrt{2} + 2\ln(1 + \sqrt{2})$ ; (2)  $\frac{335}{27}$ ; (3)  $1 + \frac{1}{2}\ln \frac{3}{2}$ ; (4)  $\frac{\mathrm{e}^2 + 1}{4}$ ;

(5) 8; (6)  $8a$ .

2.  $\frac{8}{9}\left[\left(\frac{5}{2}\right)^{\frac{3}{2}} - 1\right]$ . 3.  $\frac{a}{2}\left[2\pi \sqrt{1 + 4\pi^2} + \ln (2\pi + \sqrt{1 + 4\pi^2})\right]$ .

4.  $\left(a\left(\frac{2\pi}{3} -\frac{\sqrt{3}}{2}\right),\frac{3}{2} a\right).$

5. (1)  $\pi a\sqrt{1 + a^2} H^2$ ; (2)  $50\pi$ ; (3)  $\frac{248\sqrt{2}}{9}\pi$ .

6.  $\frac{\pi}{6} (11\sqrt{5} - 1)$ .

6.5

1.  $\frac{128}{3}$  kg. 2.  $\frac{1}{12}(5\sqrt{5} - 1)$ . 3.  $\frac{KM_1M_2}{m(l + m)}$ . 4. 1.65 N.

5. 162067.5π N. 6. 30 J. 7.  $(\sqrt{2} - 1)$  cm.

8.  $\frac{\pi}{4} r^4 g$  J. 9.  $aSP\ln \frac{b}{a}$

# 第6章总练习题

1.  $a = \frac{1}{3}$  2.  $b = \ln 3 - 1$  3.  $\frac{5}{4}\pi$  4.  $a = -\frac{5}{3}, b = 2, c = 0.$

5.  $4\pi^2$  6.  $\ln |\sec a + \tan a|$  7.  $\sqrt{2} +\ln (1 + \sqrt{2})$

8.  $\pmb{F} = \left\{\frac{3}{5} Ga^2, \frac{3}{5} Ga^2\right\}$ . 9.  $\frac{2}{3}\sigma a^2 b$ . 10. 91500 J.

# 第7章

7.1

1. (1)  $(-2, -3, 4)$ ; (2)  $(2, 3, -4)$ ; (3)  $(-2, 3, -4)$ ; (4) 2; (5) 5;

(6)  $\sqrt{29}$ .

2.  $P(-1,0,0)$  或  $(3,0,0)$

3.  $P(3\sqrt{5},4,2)$  或  $(-3\sqrt{5},4,2)$

7.2

1. (1)  $\pmb{a} = (1, 2, 2)$ ,  $\pmb{b} = (2, -2, -1)$ ; (2)  $\pmb{a} + \pmb{b} = (3, 0, 1)$ ; (3)  $|\pmb{a} + \pmb{b}| = \sqrt{10}$ .

(4)  $|\pmb{a}| + |\pmb{b}| = 6$ .

2.  $e = (-\sqrt{2}/6, -2\sqrt{2}/3, \sqrt{2}/6)$  或  $(\sqrt{2}/6, 2\sqrt{2}/3, -\sqrt{2}/6)$ .

3.  $B(5, -1, -3)$ .

4.  $N(4,3, - 6)$  或  $(-4, - 1,2)$

7.3

1. (1) -7; (2) -42; (3) 21; (4)  $\theta = \pi - \arccos \sqrt{6} / 6$ ; (5) -7.

3.  $\lambda = 2.5$

4. (1) 2; (2) 2; (3)  $-7a - 5b + 3c$ ; (4) 2.

5.  $|\pmb{a}| = 7$ ;  $\cos \alpha = -3/7, \cos \beta = 2/7, \cos \gamma = -6/7$ ;  $\alpha = \pi - \arccos(3/7), \beta = \arccos(2/7), \gamma = \pi - \arccos(6/7)$ ;  $\pmb{a}^{\circ} = (-3/7, 2/7, -6/7)$ .

6. (1)  $D(4,2,1)$ ; (2)  $3\sqrt{10}$ .

7.  $(0, 4/5, -3/5)$  或  $(0, -4/5, 3/5)$ .

8. (1)  $(-8, -5, 1)$ ; (2)  $(-48, -30, 6)$ ; (3)  $(16, 10, -2)$ ; (4) 2.

9.  $\sqrt{5}$

10. (1) 不共面；(2) 共面

11. (1) 1; (2) 15.

12.  $(0, -\frac{13}{2}, 0)$  或  $(0, \frac{17}{2}, 0)$ . 13. 4.

7.4

1. (1)  $2x - y - z - 2 = 0$ ; (2)  $y + 1 = 0$ ; (3)  $3x - 7y + 5z - 28 = 0$ ;

(4)  $2x - y - 3z + 4 = 0$ ; (5)  $9y - z - 2 = 0$ ; (6)  $x - y - 3z + 2 = 0$ ;

(7)  $9x + 3y - 5z = 0$ ; (8)  $3x + y - 2z + 1 = 0$ .

2. (1) 平面即坐标平面  $yOz$ ; (2) 平面平行于坐标平面  $xOy$ ; (3) 平面平行于  $y$  轴; (4) 平面过  $x$  轴; (5) 平面过原点.

4.  $(1, - 1,3)$

5.  $60^{\circ}$

6.  $(0,0,3)$  7.  $2y + z = 0$  8.  $2x + 2y - 3z = 0$  9.  $(4,2, - 1)$

7.5

1. (1)  $\frac{x - 3}{4} = \frac{y + 2}{-2} = \frac{z - 1}{-1}$ ;

(2)  $\frac{x - 3}{3} = \frac{y + 2}{-1} = \frac{z - 1}{0}$ ;

(3)  $\frac{x - 3}{3} = \frac{y + 2}{-1} = \frac{z - 1}{1}$ ;

(4)  $\frac{x - 3}{2} = \frac{y + 2}{-3} = \frac{z - 1}{-1}$ .

2. (1)  $2x - 3y - z - 5 = 0$ ; (2)  $x - y + 5z + 8 = 0$ ; (3)  $x - y + z = 0$ ;

(4)  $4x + 3y - 6z + 18 = 0$ .

3.  $(-5 / 3,2 / 3,2 / 3)$  4.  $90^{\circ}$  . 5.  $\frac{x - 1}{1} = \frac{y - 1}{-3} = \frac{z}{1}$  6.  $x - y + z = 0$

7.  $x - 3y + z + 2 = 0$  8.(C).

7.6

1.  $y^{2} + z^{2} - 8x + 16 = 0$

2. 以  $AB$  的中点为原点  $O$ ,  $OB$  为  $x$  轴正向, 建立空间直角坐标系, 则方程为  $(x + 5)^{2} + y^{2} + z^{2} = 16$ .

3. (1)  $(x - 1)^2 + y^2 + (z + 1)^2 = 49$ ; (2)  $(x - 4)^2 + (y - 1)^2 + (z + 1)^2 = 14$ .

4. (1) 球心为  $(3, -4, -1)$ , 半径为 4; (2) 球心为  $(-1, 2, 0)$ , 半径为  $\sqrt{5}$ ;

5. (1) 在平面直角坐标系中表示一点, 在空间直角坐标系中表示一条直线; (2) 在平面直角坐标系中表示两点, 在空间直角坐标系中表示两条平行直线.

7.7

1.  $x^{2} + z^{2} = 2y$

2.  $x^{2} + y^{2} + z^{2} = 4$

3. 绕  $z$  轴旋转, 得  $-4x^{2} - 4y^{2} + z^{2} = 16$ ; 绕  $y$  轴旋转, 得  $x^{2} - 4y^{2} + z^{2} = 16$ .

4. (1) 母线为  $\left\{ \begin{array}{l} 2y^2 + z^2 = 1, \\ x = 0, \end{array} \right.$  或  $\left\{ \begin{array}{l} x^2 + 2y^2 = 1, \\ z = 0, \end{array} \right.$  旋转轴为  $y$  轴，旋转椭球面；

(2) 母线为  $\left\{ \begin{array}{l} x - y^2 = 0, \\ z = 0, \end{array} \right.$  或  $\left\{ \begin{array}{l} x - z^2 = 0, \\ y = 0, \end{array} \right.$  旋转轴为  $x$  轴，旋转抛物面；

(3) 母线为  $\left\{ \begin{array}{ll}x = 2z,\\ y = 0, \end{array} \right.$  或  $\left\{ \begin{array}{ll}y = 2z,\\ x = 0, \end{array} \right.$  旋转轴为  $z$  轴，圆锥面；

(4) 母线为  $\left\{ \begin{array}{l} 4x^2 - y^2 = 4, \\ z = 0, \end{array} \right.$  或  $\left\{ \begin{array}{l} 4x^2 - z^2 = 4, \\ y = 0, \end{array} \right.$  旋转轴为  $x$  轴，旋转双叶双曲面.

5. (1) 在平面直角坐标系中表示一条直线, 在空间直角坐标系中表示一个平面;

(2) 在平面直角坐标系中表示一条抛物线, 在空间直角坐标系中表示抛物柱面.

6. (1) 椭圆; (2) 两条相交直线; (3) 双曲线; (4) 双曲线

7.  $-\frac{x^2}{4} + \frac{y^2}{9} = 1.$

8. (1)  $\left\{ \begin{array}{ll}x^{2} + y^{2} = 1 / 10,\\ z = 0; \end{array} \right.$

(2)  $\left\{ \begin{array}{ll} 2x^2 + 2xy - 2x + y = 0, \\ z = 0. \end{array} \right.$

9.  $3y^{2} - z^{2} = 16$

7.8

1.2.3.4.图略

4.  $\left\{ \begin{array}{ll}x^2 +y^2 = 4,\\ z = 0. \end{array} \right.$

# 第7章总练习题

1.  $\pm \left(\frac{\sqrt{6}}{6}, - \frac{\sqrt{6}}{6},\frac{\sqrt{6}}{3}\right)$

2. (1)  $\pmb{a} \bot \pmb{b}$ ; (2)  $z = 1$ .

3.  $P(0,2,0)$

4.  $\sqrt{30}$

5.  $x^{2} + y^{2} - 2x + 2y - 4z + 6 = 0.$

6.  $x + \sqrt{2} y + z - 2 = 0$  或  $x - \sqrt{2} y + z - 2 = 0$ .

7.  $\frac{x + 1}{13} = \frac{y}{12} = \frac{z - 4}{9}$

8.  $7x - 26y + 18z = 0$

9.(1)  $L_{1}:\left\{ \begin{array}{ll}2y + 3z - 5 = 0,\\ x = 0, \end{array} \right.$

或  $\frac{x}{0} = \frac{y - 1}{3} = \frac{z - 1}{-2}$

(2)  $\arccos (\sqrt{13} /7)$

10. 在  $xOy$  面上投影曲线方程为  $\left\{ \begin{array}{l} x^2 + y^2 - x - y = 0, \\ z = 0; \end{array} \right.$

在  $yOz$  面上投影曲线方程为  $\left\{ \begin{array}{l}2y^{2} + z^{2} + 2yz - 4y - 3z + 2 = 0,\\ x = 0; \end{array} \right.$

在  $zOx$  面上投影曲线方程为  $\left\{ \begin{array}{ll}2x^{2} + z^{2} + 2xz - 4x - 3z + 2 = 0,\\ y = 0. \end{array} \right.$

11. (1) 旋转椭球面;

(2) 旋转抛物面；

(3) 半个圆锥面；

(4) 双曲柱面.

12. 图略

# 附录A 积分表

# （一）含有  $ax + b$  的积分

1.  $\int \frac{\mathrm{d}x}{ax + b} = \frac{1}{a}\ln |ax + b| + C$

2.  $\int (ax + b)^{\mu}\mathrm{d}x = \frac{1}{a(\mu + 1)} (ax + b)^{\mu +1} + C\quad (\mu \neq -1)$

3.  $\int \frac{x}{ax + b}\mathrm{d}x = \frac{1}{a^2} (ax + b - b\ln |ax + b|) + C$

4.  $\int \frac{x^2}{ax + b} \, \mathrm{d}x = \frac{1}{a^3}\left[\frac{1}{2}(ax + b)^2 - 2b(ax + b) + b^2 \ln |ax + b|\right] + C$

5.  $\int \frac{\mathrm{d}x}{x(ax + b)} = -\frac{1}{b}\ln \left|\frac{ax + b}{x}\right| + C$

6.  $\int \frac{\mathrm{d}x}{x^2(ax + b)} = -\frac{1}{bx} +\frac{a}{b^2}\ln \left|\frac{ax + b}{x}\right| + C$

7.  $\int \frac{x}{(ax + b)^2}\mathrm{d}x = \frac{1}{a^2}\left(\ln |ax + b| + \frac{b}{ax + b}\right) + C$

8.  $\int \frac{x^2}{(ax + b)^2} \, \mathrm{d}x = \frac{1}{a^3} \left( ax + b - 2b \ln |ax + b| - \frac{b^2}{ax + b} \right) + C$

9.  $\int \frac{\mathrm{d}x}{x(ax + b)^2} = \frac{1}{b(ax + b)} -\frac{1}{b^2}\ln \left|\frac{ax + b}{x}\right| + C$

# （二）含有  $\sqrt{ax + b}$  的积分

10.  $\int \sqrt{ax + b}\mathrm{d}x = \frac{2}{3a}\sqrt{(ax + b)^3} +C$

11.  $\int x\sqrt{ax + b}\mathrm{d}x = \frac{2}{15a^2} (3ax - 2b)\sqrt{(ax + b)^3} +C$

12.  $\int x^{2}\sqrt{ax + b}\mathrm{d}x = \frac{2}{105a^{3}} (15a^{2}x^{2} - 12abx + 8b^{2})\sqrt{(ax + b)^{3}} +C$

13.  $\int \frac{x}{\sqrt{ax + b}}\mathrm{d}x = \frac{2}{3a^2} (ax - 2b)\sqrt{ax + b} +C$

14.  $\int \frac{x^2}{\sqrt{ax + b}}\mathrm{d}x = \frac{2}{15a^3} (3a^2 x^2 - 4abx + 8b^2)\sqrt{ax + b} + C$

15.  $\int \frac{\mathrm{d}x}{x\sqrt{ax + b}} = \left\{ \begin{array}{ll}\frac{1}{\sqrt{b}}\ln \left|\frac{\sqrt{ax + b} - \sqrt{b}}{\sqrt{ax + b} + \sqrt{b}}\right| + C & (b > 0)\\ \frac{2}{\sqrt{-b}}\arctan \sqrt{\frac{ax + b}{-b}} +C & (b <   0) \end{array} \right.$

16.  $\int \frac{\mathrm{d}x}{x^2\sqrt{ax + b}} = -\frac{\sqrt{ax + b}}{bx} -\frac{a}{2b}\int \frac{\mathrm{d}x}{x\sqrt{ax + b}}$

17.  $\int \frac{\sqrt{ax + b}\mathrm{d}x}{x} = 2\sqrt{ax + b} +b\int \frac{\mathrm{d}x}{x\sqrt{ax + b}}$

18.  $\int \frac{\sqrt{ax + b}\mathrm{d}x}{x^2} = -\frac{\sqrt{ax + b}}{x} +\frac{a}{2}\int \frac{\mathrm{d}x}{x\sqrt{ax + b}}$

# （三）含有  $x^{2} \pm a^{2}$  的积分

19.  $\int \frac{\mathrm{d}x}{x^2 + a^2} = \frac{1}{a}\arctan \frac{x}{a} + C$

20.  $\int \frac{\mathrm{d}x}{(x^2 + a^2)^n} = \frac{x}{2(n - 1)a^2(x^2 + a^2)^{n - 1}} +\frac{2n - 3}{2(n - 1)a^2}\int \frac{\mathrm{d}x}{(x^2 + a^2)^{n - 1}}$

21.  $\int \frac{\mathrm{d}x}{x^2 - a^2} = \frac{1}{2a}\ln \left|\frac{x - a}{x + a}\right| + C$

# （四）含有  $ax^2 + b (a > 0)$  的积分

22.  $\int \frac{\mathrm{d}x}{ax^2 + b} = \left\{ \begin{array}{ll} \frac{1}{\sqrt{ab}}\arctan \sqrt{\frac{a}{b}} x + C & (b > 0)\\ \frac{1}{2\sqrt{-ab}}\ln \left|\frac{\sqrt{a}x - \sqrt{-b}}{\sqrt{a}x + \sqrt{-b}}\right| + C & (b < 0) \end{array} \right.$

23.  $\int \frac{x}{ax^2 + b} \, \mathrm{d}x = \frac{1}{2a} \ln |ax^2 + b| + C$

24.  $\int \frac{x^2}{ax^2 + b}\mathrm{d}x = \frac{x}{a} -\frac{b}{a}\int \frac{\mathrm{d}x}{ax^2 + b}$

25.  $\int \frac{\mathrm{d}x}{x(ax^2 + b)} = \frac{1}{2b}\ln \frac{x^2}{|ax^2 + b|} +C$

26.  $\int \frac{\mathrm{d}x}{x^2(ax^2 + b)} = -\frac{1}{bx} -\frac{a}{b}\int \frac{\mathrm{d}x}{ax^2 + b}$

27.  $\int \frac{\mathrm{d}x}{x^3(ax^2 + b)} = \frac{a}{2b^2}\ln \frac{|ax^2 + b|}{x^2} -\frac{1}{2bx^2} +C$

28.  $\int \frac{\mathrm{d}x}{(ax^2 + b)^2} = \frac{x}{2b(ax^2 + b)} +\frac{1}{2b}\int \frac{\mathrm{d}x}{ax^2 + b}$

# （五）含有  $ax^2 +bx + c(a > 0)$  的积分

29.  $\int \frac{\mathrm{d}x}{ax^2 + bx + c} = \left\{ \begin{array}{ll} \frac{2}{\sqrt{4ac - b^2}}\arctan \frac{2ax + b}{\sqrt{4ac - b^2}} + C & (b^2 < 4ac) \\ \frac{1}{\sqrt{b^2 - 4ac}}\ln \left|\frac{2ax + b - \sqrt{b^2 - 4ac}}{2ax + b + \sqrt{b^2 - 4ac}}\right| + C & (b^2 > 4ac) \end{array} \right.$

30.  $\int \frac{x}{ax^2 + bx + c} \, \mathrm{d}x = \frac{1}{2a} \ln |ax^2 + bx + c| - \frac{b}{2a} \int \frac{\mathrm{d}x}{ax^2 + bx + c}$

# （六）含有  $\sqrt{x^2 + a^2}$  （  $a > 0$  ）的积分

31.  $\int \frac{\mathrm{d}x}{\sqrt{x^2 + a^2}} = \operatorname{arsh}\frac{x}{a} + C_1 = \ln \left(x + \sqrt{x^2 + a^2}\right) + C$

32.  $\int \frac{\mathrm{d}x}{\sqrt{(x^2 + a^2)^3}} = \frac{x}{a^2\sqrt{x^2 + a^2}} + C$

33.  $\int \frac{x}{\sqrt{x^2 + a^2}}\mathrm{d}x = \sqrt{x^2 + a^2} +C$

34.  $\int \frac{x}{\sqrt{(x^2 + a^2)^3}}\mathrm{d}x = -\frac{1}{\sqrt{x^2 + a^2}} +C$

35.  $\int \frac{x^2}{\sqrt{x^2 + a^2}}\mathrm{d}x = \frac{x}{2}\sqrt{x^2 + a^2} -\frac{a^2}{2}\ln \left(x + \sqrt{x^2 + a^2}\right) + C$

36.  $\int \frac{x^2}{\sqrt{(x^2 + a^2)^3}}\mathrm{d}x = -\frac{x}{\sqrt{x^2 + a^2}} +\ln \left(x + \sqrt{x^2 + a^2}\right) + C$

37.  $\int \frac{\mathrm{d}x}{x\sqrt{x^2 + a^2}} = \frac{1}{a}\ln \frac{\sqrt{x^2 + a^2} - a}{|x|} +C$

38.  $\int \frac{\mathrm{d}x}{x^2\sqrt{x^2 + a^2}} = -\frac{\sqrt{x^2 + a^2}}{a^2x} + C$

39.  $\int \sqrt{x^2 + a^2}\mathrm{d}x = \frac{x}{2}\sqrt{x^2 + a^2} +\frac{a^2}{2}\ln \left(x + \sqrt{x^2 + a^2}\right) + C$

40.  $\int \sqrt{(x^2 + a^2)^3} \, \mathrm{d}x = \frac{x}{8} (2x^2 + 5a^2) \sqrt{x^2 + a^2} + \frac{3}{8} a^4 \ln \left(x + \sqrt{x^2 + a^2}\right) + C$

41.  $\int x\sqrt{x^2 + a^2}\mathrm{d}x = \frac{1}{3}\sqrt{(x^2 + a^2)^3} +C$

42.  $\int x^{2}\sqrt{x^{2} + a^{2}}\mathrm{d}x = \frac{x}{8} (2x^{2} + a^{2})\sqrt{x^{2} + a^{2}} -\frac{1}{8} a^{4}\ln \left(x + \sqrt{x^{2} + a^{2}}\right) + C$

43.  $\int \frac{\sqrt{x^2 + a^2}}{x} \, \mathrm{d}x = \sqrt{x^2 + a^2} + a \ln \frac{\sqrt{x^2 + a^2} - a}{|x|} + C$

44.  $\int \frac{\sqrt{x^2 + a^2}}{x^2} \, \mathrm{d}x = -\frac{\sqrt{x^2 + a^2}}{x} + \ln \left(x + \sqrt{x^2 + a^2}\right) + C$

# （七）含有  $\sqrt{x^2 - a^2}$  （  $a > 0$  ）的积分

45.  $\int \frac{\mathrm{d}x}{\sqrt{x^2 - a^2}} = \frac{x}{|x|}\operatorname {arch}\frac{|x|}{a} +C_1 = \ln \left|x + \sqrt{x^2 - a^2}\right| + C$

46.  $\int \frac{\mathrm{d}x}{\sqrt{(x^2 - a^2)^3}} = -\frac{x}{a^2\sqrt{x^2 - a^2}} + C$

47.  $\int \frac{x}{\sqrt{x^2 - a^2}} \, \mathrm{d}x = \sqrt{x^2 - a^2} + C$

48.  $\int \frac{x}{\sqrt{(x^2 - a^2)^3}}\mathrm{d}x = -\frac{1}{\sqrt{x^2 - a^2}} +C$

49.  $\int \frac{x^2}{\sqrt{x^2 - a^2}}\mathrm{d}x = \frac{x}{2}\sqrt{x^2 - a^2} +\frac{a^2}{2}\ln \left|x + \sqrt{x^2 - a^2}\right| + C$

50.  $\int \frac{x^2}{\sqrt{(x^2 - a^2)^3}}\mathrm{d}x = -\frac{x}{\sqrt{x^2 - a^2}} +\ln \left|x + \sqrt{x^2 - a^2}\right| + C$

51.  $\int \frac{\mathrm{d}x}{x\sqrt{x^2 - a^2}} = \frac{1}{a}\arccos \frac{a}{|x|} + C$

52.  $\int \frac{\mathrm{d}x}{x^2\sqrt{x^2 - a^2}} = \frac{\sqrt{x^2 - a^2}}{a^2x} + C.$

53.  $\int \sqrt{x^2 - a^2} \, \mathrm{d}x = \frac{x}{2} \sqrt{x^2 - a^2} - \frac{a^2}{2} \ln |x + \sqrt{x^2 - a^2}| + C$

54.  $\int \sqrt{(x^2 - a^2)^3} \, \mathrm{d}x = \frac{x}{8} (2x^2 - 5a^2) \sqrt{x^2 - a^2} + \frac{3}{8} a^4 \ln |x + \sqrt{x^2 - a^2}| + C$

55.  $\int x\sqrt{x^2 - a^2}\mathrm{d}x = \frac{1}{3}\sqrt{(x^2 - a^2)^3} +C$

56.  $\int x^{2}\sqrt{x^2 - a^2}\mathrm{d}x = \frac{x}{8} (2x^2 -a^2)\sqrt{x^2 - a^2} -\frac{1}{8} a^4\ln \left|x + \sqrt{x^2 - a^2}\right| + C$

57.  $\int \frac{\sqrt{x^2 - a^2}}{x} \, \mathrm{d}x = \sqrt{x^2 - a^2} - a \arccos \frac{a}{|x|} + C$

58.  $\int \frac{\sqrt{x^2 - a^2}}{x^2} \, \mathrm{d}x = -\frac{\sqrt{x^2 - a^2}}{x} + \ln |x + \sqrt{x^2 - a^2}| + C$

# （八）含有  $\sqrt{a^2 - x^2} (a > 0)$  的积分

59.  $\int \frac{\mathrm{d}x}{\sqrt{a^2 - x^2}} = \arcsin \frac{x}{a} + C$

60.  $\int \frac{\mathrm{d}x}{\sqrt{(a^2 - x^2)^3}} = \frac{x}{a^2\sqrt{a^2 - x^2}} + C$

61.  $\int \frac{x}{\sqrt{a^2 - x^2}}\mathrm{d}x = -\sqrt{a^2 - x^2} +C$

62.  $\int \frac{x}{\sqrt{(a^2 - x^2)^3}}\mathrm{d}x = \frac{1}{\sqrt{a^2 - x^2}} +C$

63.  $\int \frac{x^2}{\sqrt{a^2 - x^2}}\mathrm{d}x = -\frac{x}{2}\sqrt{a^2 - x^2} +\frac{a^2}{2}\arcsin \frac{x}{a} +C$

64.  $\int \frac{x^2}{\sqrt{(a^2 - x^2)^3}}\mathrm{d}x = \frac{x}{\sqrt{a^2 - x^2}} -\arcsin \frac{x}{a} +C$

65.  $\int \frac{\mathrm{d}x}{x\sqrt{a^2 - x^2}} = \frac{1}{a}\ln \frac{a - \sqrt{a^2 - x^2}}{|x|} +C$

66.  $\int \frac{\mathrm{d}x}{x^2\sqrt{a^2 - x^2}} = -\frac{\sqrt{a^2 - x^2}}{a^2x} + C$

67.  $\int \sqrt{a^2 - x^2}\mathrm{d}x = \frac{x}{2}\sqrt{a^2 - x^2} +\frac{a^2}{2}\arcsin \frac{x}{a} +C$

68.  $\int \sqrt{(a^2 - x^2)^3} \, \mathrm{d}x = \frac{x}{8} (5a^2 - 2x^2) \sqrt{a^2 - x^2} + \frac{3}{8} a^4 \arcsin \frac{x}{a} + C$

69.  $\int x\sqrt{a^2 - x^2}\mathrm{d}x = -\frac{1}{3}\sqrt{(a^2 - x^2)^3} +C$

70.  $\int x^{2}\sqrt{a^{2} - x^{2}}\mathrm{d}x = \frac{x}{8} (2x^{2} - a^{2})\sqrt{a^{2} - x^{2}} +\frac{1}{8} a^{4}\arcsin \frac{x}{a} +C$

71.  $\int \frac{\sqrt{a^2 - x^2}}{x} \, \mathrm{d}x = \sqrt{a^2 - x^2} + a \ln \frac{a - \sqrt{a^2 - x^2}}{|x|} + C$

72.  $\int \frac{\sqrt{a^2 - x^2}}{x^2} \mathrm{d}x = -\frac{\sqrt{a^2 - x^2}}{x} - \arcsin \frac{x}{a} + C$

# (九) 含有  $\sqrt{\pm ax^2 + bx + c} (a > 0)$  的积分

73.  $\int \frac{\mathrm{d}x}{\sqrt{ax^2 + bx + c}} = \frac{1}{\sqrt{a}}\ln \left|2ax + b + 2\sqrt{a}\sqrt{ax^2 + bx + c}\right| + C$

74.  $\int \sqrt{ax^2 + bx + c}\mathrm{d}x$

$$
= \frac {2 a x + b}{4 a} \sqrt {a x ^ {2} + b x + c} + \frac {4 a c - b ^ {2}}{8 \sqrt {a ^ {3}}} \ln | 2 a x + b + 2 \sqrt {a} \sqrt {a x ^ {2} + b x + c} | + C
$$

75.  $\int \frac{x}{\sqrt{ax^2 + bx + c}} dx$

$$
= \frac {1}{a} \sqrt {a x ^ {2} + b x + c} - \frac {b}{2 \sqrt {a ^ {3}}} \ln | 2 a x + b + 2 \sqrt {a} \sqrt {a x ^ {2} + b x + c} | + C
$$

76.  $\int \frac{\mathrm{d}x}{\sqrt{c + bx - ax^2}} = -\frac{1}{\sqrt{a}}\arcsin \frac{2ax - b}{\sqrt{b^2 + 4ac}} + C$

77.  $\int \sqrt{c + bx - ax^2}\mathrm{d}x = \frac{2ax - b}{4a}\sqrt{c + bx - ax^2} +\frac{b^2 + 4ac}{8\sqrt{a^3}}\arcsin \frac{2ax - b}{\sqrt{b^2 + 4ac}} +C$

78.  $\int \frac{x}{\sqrt{c + bx - ax^2}} dx = -\frac{1}{a}\sqrt{c + bx - ax^2} +\frac{b}{2\sqrt{a^3}}\arcsin \frac{2ax - b}{\sqrt{b^2 + 4ac}} +C$

# （十）含有  $\sqrt{\pm\frac{x - a}{x - b}}$  或  $\sqrt{(x - a)(b - x)}$  的积分

79.  $\int \sqrt{\frac{x - a}{x - b}}\mathrm{d}x = (x - b)\sqrt{\frac{x - a}{x - b}} +(b - a)\ln \left(\sqrt{|x - a|} +\sqrt{|x - b|}\right) + C$

80.  $\int \sqrt{\frac{x - a}{b - x}}\mathrm{d}x = (x - b)\sqrt{\frac{x - a}{b - x}} +(b - a)\arcsin \sqrt{\frac{x - a}{b - a}} +C$

81.  $\int \frac{\mathrm{d}x}{\sqrt{(x - a)(b - x)}} = 2\arcsin \sqrt{\frac{x - a}{b - a}} + C (a < b)$

82.  $\int \sqrt{(x - a)(b - x)}\mathrm{d}x$

$$
= \frac {2 x - a - b}{4} \sqrt {(x - a) (b - x)} + \frac {(b - a) ^ {2}}{4} \arcsin \sqrt {\frac {x - a}{b - a}} + C \quad (a <   b)
$$

# （十一）含有三角函数的积分

83.  $\int \sin x\mathrm{d}x = -\cos x + C$

84.  $\int \cos x\mathrm{d}x = \sin x + C$

85.  $\int \tan x\mathrm{d}x = -\ln |\cos x| + C$

86.  $\int \cot x\mathrm{d}x = \ln |\sin x| + C$

87.  $\int \sec x\mathrm{d}x = \ln \left|\tan \left(\frac{\pi}{4} +\frac{x}{2}\right)\right| + C = \ln |\sec x + \tan x| + C$

88.  $\int \csc x\mathrm{d}x = \ln \left|\tan \frac{x}{2}\right| + C = \ln |\csc x - \cot x| + C$

89.  $\int \sec^2 x\mathrm{d}x = \tan x + C$

90.  $\int \csc^2 x\mathrm{d}x = -\cot x + C$

91.  $\int \sec x\tan x\mathrm{d}x = \sec x + C$

92.  $\int \csc x\cot x\mathrm{d}x = -\csc x + C$

93.  $\int \sin^2 x\mathrm{d}x = \frac{x}{2} -\frac{1}{4}\sin 2x + C$

94.  $\int \cos^2 x\mathrm{d}x = \frac{x}{2} +\frac{1}{4}\sin 2x + C$

95.  $\int \sin^n x\mathrm{d}x = -\frac{1}{n}\sin^{n - 1}x\cos x + \frac{n - 1}{n}\int \sin^{n - 2}x\mathrm{d}x$

96.  $\int \cos^n x\mathrm{d}x = \frac{1}{n}\cos^{n - 1}x\sin x + \frac{n - 1}{n}\int \cos^{n - 2}x\mathrm{d}x$

97.  $\int \frac{\mathrm{d}x}{\sin^n x} = -\frac{1}{n - 1}\frac{\cos x}{\sin^{n - 1}x} +\frac{n - 2}{n - 1}\int \frac{\mathrm{d}x}{\sin^{n - 2}x}$

98.  $\int \frac{\mathrm{d}x}{\cos^n x} = \frac{1}{n - 1}\frac{\sin x}{\cos^{n - 1}x} +\frac{n - 2}{n - 1}\int \frac{\mathrm{d}x}{\cos^{n - 2}x}$

99.  $\int \cos^m x\sin^n x\mathrm{d}x = \frac{1}{m + n}\cos^{m - 1}x\sin^{n + 1}x + \frac{m - 1}{m + n}\int \cos^{m - 2}x\sin^n x\mathrm{d}x$

$$
= - \frac {1}{m + n} \cos^ {m + 1} x \sin^ {n - 1} x + \frac {n - 1}{m + n} \int \cos^ {m} x \sin^ {n - 2} x d x
$$

100.  $\int \sin ax\cos bx\mathrm{d}x = -\frac{1}{2(a + b)}\cos (a + b)x - \frac{1}{2(a - b)}\cos (a - b)x + C$

101.  $\int \sin ax\sin bx\mathrm{d}x = -\frac{1}{2(a + b)}\sin (a + b)x + \frac{1}{2(a - b)}\sin (a - b)x + C$

102.  $\int \cos ax\cos bx\mathrm{d}x = \frac{1}{2(a + b)}\sin (a + b)x + \frac{1}{2(a - b)}\sin (a - b)x + C$

103.  $\int \frac{\mathrm{d}x}{a + b\sin x} = \frac{2}{\sqrt{a^2 - b^2}}\arctan \frac{a\tan\frac{x}{2} + b}{\sqrt{a^2 - b^2}} +C(a^2 >b^2)$

104.  $\int \frac{\mathrm{d}x}{a + b\sin x} = \frac{1}{\sqrt{b^2 - a^2}}\ln \left|\frac{a\tan\frac{x}{2} + b - \sqrt{b^2 - a^2}}{a\tan\frac{x}{2} + b + \sqrt{b^2 - a^2}}\right| + C(a^2 <  b^2)$

105.  $\int \frac{\mathrm{d}x}{a + b\cos x} = \frac{2}{a + b}\sqrt{\frac{a + b}{a - b}}\arctan \left(\sqrt{\frac{a - b}{a + b}}\tan \frac{x}{2}\right) + C$ $(a^2 >b^2)$

106.  $\int \frac{\mathrm{d}x}{a + b\cos x} = \frac{1}{a + b}\sqrt{\frac{a + b}{b - a}}\ln \left|\frac{\tan\frac{x}{2} + \sqrt{\frac{a + b}{b - a}}}{\tan\frac{x}{2} - \sqrt{\frac{a + b}{b - a}}}\right| + C$ $(a^2 <  b^2)$

107.  $\int \frac{\mathrm{d}x}{a^2\cos^2x + b^2\sin^2x} = \frac{1}{ab}\arctan \left(\frac{b}{a}\tan x\right) + C$

108.  $\int \frac{\mathrm{d}x}{a^2\cos^2x - b^2\sin^2x} = \frac{1}{2ab}\ln \left|\frac{b\tan x + a}{b\tan x - a}\right| + C$

109.  $\int x\sin ax\mathrm{d}x = \frac{1}{a^2}\sin ax - \frac{1}{a} x\cos ax + C$

110.  $\int x^{2}\sin ax\mathrm{d}x = -\frac{1}{a} x^{2}\cos ax + \frac{2}{a^{2}} x\sin ax + \frac{2}{a^{3}}\cos ax + C$

111.  $\int x\cos ax\mathrm{d}x = \frac{1}{a^2}\cos ax + \frac{1}{a} x\sin ax + C$

112.  $\int x^{2}\cos ax\mathrm{d}x = \frac{1}{a} x^{2}\sin ax + \frac{2}{a^{2}} x\cos ax - \frac{2}{a^{3}}\sin ax + C$

# （十二）含有反三角函数的积分（其中  $a > 0$ ）

113.  $\int \arcsin \frac{x}{a} \mathrm{d}x = x \arcsin \frac{x}{a} + \sqrt{a^2 - x^2} + C$

114.  $\int x\arcsin{\frac{x}{a}}\mathrm{d}x = \left(\frac{x^2}{2} -\frac{a^2}{4}\right)\arcsin {\frac{x}{a}} + \frac{x}{4}\sqrt{a^2 - x^2} +C$

115.  $\int x^{2}\arcsin{\frac{x}{a}}\mathrm{d}x = \frac{x^3}{3}\arcsin{\frac{x}{a}} + \frac{1}{9}(x^2 + 2a^2)\sqrt{a^2 - x^2} + C$

116.  $\int \arccos \frac{x}{a} \, \mathrm{d}x = x \arccos \frac{x}{a} - \sqrt{a^2 - x^2} + C$

117.  $\int x\arccos \frac{x}{a}\mathrm{d}x = \left(\frac{x^2}{2} -\frac{a^2}{4}\right)\arccos \frac{x}{a} -\frac{x}{4}\sqrt{a^2 - x^2} +C$

118.  $\int x^{2}\arccos \frac{x}{a}\mathrm{d}x = \frac{x^3}{3}\arccos \frac{x}{a} -\frac{1}{9} (x^2 +2a^2)\sqrt{a^2 - x^2} +C$

119.  $\int \arctan{\frac{x}{a}}\mathrm{d}x = x\arctan{\frac{x}{a}} - \frac{a}{2}\ln(a^2 + x^2) + C$

120.  $\int x\arctan{\frac{x}{a}}\mathrm{d}x = \frac{1}{2} (a^2 +x^2)\arctan {\frac{x}{a}} - \frac{a}{2} x + C$

121.  $\int x^{2}\arctan{\frac{x}{a}}\mathrm{d}x = \frac{x^3}{3}\arctan{\frac{x}{a}} - \frac{a}{6}x^2 + \frac{a^3}{6}\ln(a^2 + x^2) + C$

# （十三）含有指数函数的积分

122.  $\int a^x\mathrm{d}x = \frac{1}{\ln a} a^x +C$

123.  $\int \mathrm{e}^{ax}\mathrm{d}x = \frac{1}{a}\mathrm{e}^{ax} + C$

124.  $\int x\mathrm{e}^{ax}\mathrm{d}x = \frac{1}{a^2} (ax - 1)\mathrm{e}^{ax} + C$

125.  $\int x^{n}\mathrm{e}^{ax}\mathrm{d}x = \frac{1}{a} x^{n}\mathrm{e}^{ax} - \frac{n}{a}\int x^{n - 1}\mathrm{e}^{ax}\mathrm{d}x$

126.  $\int x a^x \mathrm{d}x = \frac{x}{\ln a} a^x - \frac{1}{(\ln a)^2} a^x + C$

127.  $\int x^n a^x\mathrm{d}x = \frac{1}{\ln a} x^n a^x -\frac{n}{\ln a}\int x^{n - 1}a^x\mathrm{d}x$

128.  $\int \mathrm{e}^{ax}\sin bx\mathrm{d}x = \frac{1}{a^2 + b^2}\mathrm{e}^{ax}(a\sin bx - b\cos bx) + C$

129.  $\int \mathrm{e}^{ax}\cos bx\mathrm{d}x = \frac{1}{a^2 + b^2}\mathrm{e}^{ax}(b\sin bx + a\cos bx) + C$

130.  $\int \mathrm{e}^{ax}\sin^n bx\mathrm{d}x = \frac{1}{a^2 + b^2n^2}\mathrm{e}^{ax}\sin^{n - 1}bx(a\sin bx - nb\cos bx)$

$$
+ \frac {n (n - 1) b ^ {2}}{a ^ {2} + b ^ {2} n ^ {2}} \int \mathrm {e} ^ {a x} \sin^ {n - 2} b x \mathrm {d} x
$$

131.  $\int \mathrm{e}^{ax}\cos^n bx\mathrm{d}x = \frac{1}{a^2 + b^2n^2}\mathrm{e}^{ax}\cos^{n - 1}bx(a\cos bx + nb\sin bx)$

$$
+ \frac {n (n - 1) b ^ {2}}{a ^ {2} + b ^ {2} n ^ {2}} \int \mathrm {e} ^ {a x} \cos^ {n - 2} b x \mathrm {d} x
$$

# （十四）含有对数函数的积分

132.  $\int \ln x\mathrm{d}x = x\ln x - x + C$

133.  $\int \frac{\mathrm{d}x}{x\ln x} = \ln |\ln x| + C$

134.  $\int x^n\ln x\mathrm{d}x = \frac{1}{n + 1} x^{n + 1}\left(\ln x - \frac{1}{n + 1}\right) + C$

135.  $\int (\ln x)^n\mathrm{d}x = x(\ln x)^n -n\int (\ln x)^{n - 1}\mathrm{d}x$

136.  $\int x^{m}(\ln x)^{n}\mathrm{d}x = \frac{1}{m + 1} x^{m + 1}(\ln x)^{n} - \frac{n}{m + 1}\int x^{m}(\ln x)^{n - 1}\mathrm{d}x$

# （十五）含有双曲函数的积分

137.  $\int \mathrm{sh}x\mathrm{d}x = \mathrm{ch}x + C$

138.  $\int \mathrm{ch}x\mathrm{d}x = \mathrm{sh}x + C$

139.  $\int \mathrm{th}x\mathrm{d}x = \ln \mathrm{ch}x + C$

140.  $\int \mathrm{sh}^2 x\mathrm{d}x = -\frac{x}{2} +\frac{1}{4}\mathrm{sh}2x + C$

141.  $\int \mathrm{ch}^2 x\mathrm{d}x = \frac{x}{2} +\frac{1}{4}\mathrm{sh}2x + C$

# (十六) 定 积 分

142.  $\int_{-\pi}^{\pi}\cos nx\mathrm{d}x = \int_{-\pi}^{\pi}\sin nx\mathrm{d}x = 0$

143.  $\int_{-\pi}^{\pi}\cos mx\sin nx\mathrm{d}x = 0$

144.  $\int_{-\pi}^{\pi}\cos mx\cos nx\mathrm{d}x = \left\{ \begin{array}{ll}0, & m\neq n\\ \pi , & m = n \end{array} \right.$

145.  $\int_{-\pi}^{\pi}\sin mx\sin nx\mathrm{d}x = \left\{ \begin{array}{ll}0, & m\neq n\\ \pi , & m = n \end{array} \right.$

146.  $\int_0^\pi \sin mx\sin nx\mathrm{d}x = \int_0^\pi \cos mx\cos nx\mathrm{d}x = \left\{ \begin{array}{ll}0, & m\neq n\\ \pi /2, & m = n \end{array} \right.$

147.  $I_{n} = \int_{0}^{\frac{\pi}{2}}\sin^{n}x\mathrm{d}x = \int_{0}^{\frac{\pi}{2}}\cos^{n}x\mathrm{d}x$

$$
I _ {n} = \frac {n - 1}{n} I _ {n - 2}
$$

\[
\begin{array}{l}
I_{n} = \frac{n - 1}{n}\cdot \frac{n - 3}{n - 2}\dots \frac{4}{5}\cdot \frac{2}{3} (n\text{为大于} 1\text{的正奇数}), I_{1} = 1\\ 
I_{n} = \frac{n - 1}{n}\cdot \frac{n - 3}{n - 2}\dots \frac{3}{4}\cdot \frac{1}{2}\cdot \frac{\pi}{2} (n\text{为正偶数}), I_{0} = \frac{\pi}{2} 
\end{array}
\]

# 附录B 常用曲线

![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/333ff164a591b98b03a0c6eb1aa3323eaa716eea76d79698ec6ff4f588621b2a.jpg)



图B.1 三次抛物线


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/fa63df87d289df3b2be0d83d7946c73f61587f17f151f20bd8c012b18055e05a.jpg)



图B.2 半立方抛物线


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/ca36239176ab94f71925a290d72a2504c608edeb6ec27a712e435e9eab421993.jpg)



图B.3 概率曲线


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/2ad3bdbf56c48b91cae74da9c473f5f108229fdef8e051517f1d5cdf6f71313d.jpg)



图B.4 箕舌线


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/e61021575848679ae43889a12eeb32f9455b5c8ff96e2cd483d23d12b5c71c82.jpg)



图B.5 蔓叶线


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/a970377a39746ec868958a65b0300365d4c3ef87e7a1e9e7e04fbbb1017d3f9f.jpg)



图B.6 星形线


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/2cb38edd354917988e08b4a300d17ea3901fbccd8b91c7a43433abd9276d3b46.jpg)



图B.7 伯努利双纽线


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/b545dd3e1a1b2c53183b3bbc8144d02e4da7ad877c7ac36ea023f12b25dbe588.jpg)



图B.8 伯努利双纽线


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/24cf7a12cc78d7f88c9a1d8550e0e1ffd9cd5e8b6693b736d7a80f931f7b4026.jpg)



图B.9 三叶玫瑰线


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/eb6d2a72a84206a3c14dc5e16552fb00565538e367c167f6eb6138e8ba5e0998.jpg)



图B.10 三叶玫瑰线


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/49da875e1637e443ef786d10fa84d35c1864856252847d376ebc81bb6320d272.jpg)



图B.12 心形线


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/5005b02a16f44f567a071f1ced3dc7c89e72cec6211dc0dcde2306686ceab552.jpg)



图B.14 对数螺线


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/d683ffac1a1a1afec39d0fc2d15cf2130a8d02689e26ef73015ef8edb3f812bb.jpg)



图B.16 笛卡儿叶形线


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/902615ba02f81a45d3258ed7f697423e03242b0026fdf445b6faa6d59f03800c.jpg)



图B.11 摆线


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/77dfddc12f3e3013d0b40429b5cb9d769f3d8a432ed9668c362c1cd213bd585c.jpg)



图B.13 阿基米德螺线


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/608576af4acfe8a200866f10ba532cc4b33ece41db5f9ffb24559ac74787500c.jpg)



图B.15 双曲螺线


![image](https://cdn-mineru.openxlab.org.cn/result/2026-02-01/5add63f4-89d6-4fd1-aeb4-cee580c4b3d7/448526a356e88d9b2bbe42e7f6ce8c3e2bcbbb6a77411b3d0ebd192324c26f45.jpg)


# 普通高等教育“十一五”国家级规划教材

# 高等数学 (上册)

尊重学生思维发展规律，深入浅出，体系严密，有利教学

用直观例子加深概念理解，强调数学在其他学科中的应用

随书赠送课件光盘，提供更多教学素材

配套学习指导书，加强学生解题能力