
= EE5393 Homework 01
Joel Kuehne - kuehn348\@umn.edu

_All results were estimated using my own python-based stochastic simulator. \
I did not use generative AI to do any part of this assignemnt._

== Problem 1

=== Part A

Given the initial state `[110, 26, 55]` the probabilities of the three conditions are as follows:

$
  "Pr"(X_1 >= 150) &approx 0% \
  "Pr"(X_2 < 10) &approx 0% \
  "Pr"(X_3 > 100) &approx 100%
$

An example stochastic simulation is below.

#figure(
  image("./p1a.png", width: 80%),
  caption: [Example stochastic simulation of the situation above.]
)

=== Part B

Given the initial state `[9, 8, 7]` the mean and variance after seven iterations are as follows:

$
  "E"[X_1] &approx 5.83 wide & "Var"[X_1] &approx 5.88 \
  "E"[X_2] &approx 12.5 wide & "Var"[X_3] &approx 8.91 \
  "E"[X_3] &approx 7.80 wide & "Var"[X_2] &approx 8.91 \
$

#pagebreak()

== Problem 2

Running a stochastic simulation for 1000 trials with each MOI value we estimate the probabitlies as follows.

#figure(
  image("p2.png", width: 80%),
  caption: [Plot of "stealth" and "hijack" probabilities over MOI value.]
)

The specific results of the simulation are in the table below.

#figure(
  table(
    columns: 11,
    [*MOI*],
    [*1*], [*2*], [*3*], [*4*], [*5*], [*6*], [*7*], [*8*], [*9*], [*10*],
    [*Stealth*],
    [313], [317], [313], [332], [293], [253], [248], [239], [211], [152],
    [*Hijack*],
    [687], [683], [687], [668], [707], [747], [752], [761], [789], [848],
  )
)

#pagebreak()

== Problem 3

=== Part A

The following set of rections implement $Z_infinity = X_0 log_2(Y_0)$:

#columns(2, gutter: 8pt)[
$
  b &arrow.r a + b \
  a + 2y &arrow.r c + y' + a \
  2c &arrow.r c \
  a &arrow.r emptyset \
  y' &arrow.r y \
  x + c &arrow.r x' + c \
  c + x_"ab" &arrow.r emptyset \
  c_"ab" + x' &arrow.r x + z \
$
#colbreak()
$
  emptyset &arrow.r x_"ab" \
  x + x_"ab" &arrow.r x \
  2x_"ab" &arrow.r x_"ab" \
  emptyset &arrow.r c_"ab" \
  c + c_"ab" &arrow.r c \
  2 c_"ab" &arrow.r c_"ab" \
$
]

The design philosophy behind this set of reactions is that we repeatedly divide the input $Y$ by 2, and add $X$ each time we do. The logarithm and multiplication are in that sense interleaved. These reactions are implemented in the following `.in` and `.r` files.

#columns(2)[
```
b 1 : a 1 b 1 : 0.000001
a 1 y 2 : c 1 yp 1 a 1 : 100
c 2 : c 1 : 100
a 1 : : 1
yp 1 : y 1 : 0.01
x 1 c 1 : xp 1 c 1 : 1
c 1 xab 1 : : 1
cab 1 xp 1 : x 1 z 1 : 1
: xab 1 : 0.001
x 1 xab 1 : x 1 : 1000000
xab 2 : xab : 1000000
: cab 1 : 0.001
c 1 cab 1 : c 1 : 1000000
cab 2 : cab : 1000000
```
#colbreak()
```
b 1 N
a 0 N
y 513 N
yp 0 N
c 0 N
cab 0 N
x 2 N
xp 0 N
xab 0 N
z 0 N
```
]

To demonstrate that this set of chemical reactions is effective, I simulated them in my stochastic simulator for a number of inputs. The response of the CRN to the input $Y_0 = 513$ and $X_0 = 7$ is shown here. By fine tuning rates, we could likely get better accuracy, but this, at least, is proof that the reactions themselves work as intended.

#columns(2)[
  #figure(
    image("p3a1.png"),
    caption: [Plot of Y and Z over time for the stochastic simulation.]
  )
  #colbreak()
  #figure(
    image("p3a2.png"),
    caption: [Histogram showing the final value of Y in the stochastic simulation.]
  )
]

#pagebreak()

=== Part B

The following set of rections implement $X_infinity = 2^(log_2(Y_0))$:

#columns(2, gutter: 8pt)[
$
  b &arrow.r a + b \
  a + 2x &arrow.r c + x' + a \
  2c &arrow.r c \
  a &arrow.r emptyset \
  x' &arrow.r x
$
#colbreak()
$
  m + 2y &arrow.r m + y \
  m &arrow.r emptyset \
  c &arrow.r i \
  i + y &arrow.r i + 2y' \
  i &arrow.r emptyset \
  y' &arrow.r y
$
]

The design philosophy behind this set of reactions is that we repeatedly divide the input $X$ by 2, and double $Y$ each time we do. Similar to the multiplication problem, the computations of the exponent and logarithm are interleaved. $Y$ is reduced to 1 from some small starter concentration by the two reactions with $m$. These reactions are implemented in the following `.in` and `.r` files.

#columns(2)[
```
b 1 : a 1 b 1 : 0.0000000000001
a 1 x 2 : c 1 xp 1 a 1 : 100
c 2 : c 1 : 100
a 1 : : 1
xp 1 : x 1 : 0.01
m 1 y 2 : m 1 y 1 : 10000
m 1 : : 100
c 1 : i 1 : 0.0000000001
i 1 y 1 : i 1 yp 2 : 0.1
i 1 : : 0.001
yp 1 : y 1 : 0.0000001
```
#colbreak()
```
x 32 N
a 0 N
b 1 N
c 0 N
y 10 N
m 5 N
i 0 N
xp 0 N
yp 0 N
```
]

To demonstrate that this set of chemical reactions is effective, I simulated them in my stochastic simulator for a number of different inputs. The response of the CRN to the input $X_0 = 32$ is below. Once again, by fine tuning the rate constants, we could likely achieve better accuracy, but this is enough to demonstrate the correctness of the reactions themselves.

#columns(2)[
  #figure(
    image("p3b1.png"),
    caption: [Plot of X and Y over time for the stochastic simulation.]
  )
  #colbreak()
  #figure(
    image("p3b2.png"),
    caption: [Histogram showing the final value of Y in the stochastic simulation.]
  )
]
