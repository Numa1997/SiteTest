# The eye of the double pendulum

@sub Lecture notes for Fig. 13 of Phyein Usul: what one point of the map is, why the map leans, and why its lashes stand at 60°

@abstract Fig. 13 shows a picture that looks like an eye: a dark pupil, a bright iris, two bright lashes, all leaning to one side. Every point of it is one experiment with a real pendulum. These notes tell, in three acts, what the picture is, why it leans and how to read it straight, and why its lashes stand at exactly 60°. The story follows seven questions, taken in this order: what one point and the two axes are (question 1); where gravity enters, when the energy of a strike contains none (2); what "gravity off" means, why it is allowed and when it is used (7); what in the machine makes the eye lean (3); what the straightening transformation is, why it can be undone and why this one is chosen (4); whether straightening changes the pendulum, and whether a real machine has an upright map (5); and why 60° (6). Each idea starts from something everyday, then states the model, then derives the mathematics step by step; after each formula a sentence says what it means for the pendulum. The last page answers the seven questions in their original order. All numbers are for two equal uniform rods of 1 kg and 1 m under $g = 9.8\ \text{m/s}^2$, but every formula is first written for symbols, so that other rods can be put in. Every number was computed by `tools/fig13/derivation_numbers.py` (SymPy, exact arithmetic), and the figures are drawn from the same formulas by `tools/fig13/derivation_figs.py`.

@part I | What the map is | Question 1: what one point and its two axes are. Question 2: where gravity is. Question 7: what "gravity off" means.

## The machine {#sec:machine}

Hang a broom handle from a hook so that it can swing, and hang a second, equal handle from its lower end by a hinge. Pull the lower handle a little to the side and let go: the top handle starts to swing too, though nobody touched it, and soon the two trade the motion back and forth. Give the lower one a hard flick and it whirls round the hinge while the upper one jerks and wobbles. That is the double pendulum of Fig. 13.

The model replaces the handles by two thin uniform rods, each of mass $m$ and length $l$. The upper rod turns about a fixed **pin**; the lower rod turns about the end of the upper rod, the **elbow**. Two angles fix where everything is: $\theta_1$ of the upper rod and $\theta_2$ of the lower rod, both measured from straight down, counterclockwise positive (Figure @{fig:machine}). We neglect friction at the pin and the elbow, and the thickness of the rods. With $x$ to the right and $y$ upwards, the elbow and the centres of the two rods are at

$$\mathbf r_{\text{e}} = l\,(\sin\theta_1,\ -\cos\theta_1),\qquad \mathbf r_1 = \tfrac{l}{2}\,(\sin\theta_1,\ -\cos\theta_1),\qquad \mathbf r_2 = \mathbf r_{\text{e}} + \tfrac{l}{2}\,(\sin\theta_2,\ -\cos\theta_2).$$ {#pos}

For the pendulum this says: the centre of the upper rod is half-way to the elbow, and the centre of the lower rod is the elbow plus half a rod in the lower rod's own direction.

@figure machine | The machine. Two equal rods; the upper turns about the pin, the lower about the elbow. The angles $\theta_1$, $\theta_2$ are measured from straight down. The gold dots are the centres $\mathbf r_1$, $\mathbf r_2$ of (@{pos}).

## The energy of motion {#sec:T}

The **upper rod** only turns, about the fixed pin. Cut it into short pieces. A piece of length $ds$ at distance $s$ from the pin has the mass $\tfrac ml\,ds$ and moves at the speed $s\dot\theta_1$, so its kinetic energy is $\tfrac12\cdot\tfrac ml ds\cdot(s\dot\theta_1)^2$. Adding up all pieces from $s = 0$ to $l$ gives $\tfrac12\dot\theta_1^2\cdot\tfrac ml\int_0^l s^2\,ds = \tfrac12\cdot\tfrac{ml^2}{3}\,\dot\theta_1^2$. The number $ml^2/3$ is the rod's **moment of inertia** about its end: it plays for turning the part that mass plays for straight motion. So

$$T_1 = \tfrac12\cdot\frac{ml^2}{3}\,\dot\theta_1^{\,2}.$$ {#T1}

This is the energy of a door swinging on its hinges: the same rod, turning twice as fast, carries four times the energy.

The **lower rod** both rides and turns. Its kinetic energy is that of its centre moving, plus that of its turning about its centre (König's theorem: for any body, kinetic energy = energy of the centre of mass + energy of the motion about it; no mixed term appears, because measured from the centre the pieces of the body lie as much on one side as on the other, and their contributions to it cancel). Differentiating $\mathbf r_2$ in (@{pos}) with respect to time,

$$\dot{\mathbf r}_2 = l\dot\theta_1\,(\cos\theta_1,\ \sin\theta_1) + \tfrac{l}{2}\dot\theta_2\,(\cos\theta_2,\ \sin\theta_2).$$ {#v2}

The centre of the lower rod moves for two reasons: the elbow carries it at speed $l\dot\theta_1$, square to the upper rod, and the lower rod's own turning moves it at speed $\tfrac l2\dot\theta_2$, square to the lower rod. The two unit vectors in (@{v2}) make the angle $\theta_1 - \theta_2$, so their scalar product is $\cos(\theta_1-\theta_2)$, and squaring gives

$$|\dot{\mathbf r}_2|^2 = l^2\dot\theta_1^{\,2} + \tfrac{l^2}{4}\dot\theta_2^{\,2} + l^2\cos(\theta_1-\theta_2)\,\dot\theta_1\dot\theta_2.$$ {#v2sq}

The last term is the one that matters for everything that follows: when the rods point the same way the two motions add, when they are crossed at a right angle they do not mix at all. The lower rod's moment of inertia about its own centre is found like that of the upper rod, now adding up from $s = -l/2$ to $l/2$: $\tfrac ml\int_{-l/2}^{l/2}s^2\,ds = \tfrac{ml^2}{12}$. So

$$T_2 = \tfrac12\,m\,|\dot{\mathbf r}_2|^2 + \tfrac12\cdot\frac{ml^2}{12}\,\dot\theta_2^{\,2}.$$ {#T2}

For the pendulum: the lower rod's energy is that of a mass $m$ carried along at the speed of its middle, plus a small extra for its own spinning.

Adding (@{T1}) and (@{T2}) and collecting the terms in $\dot\theta_1^2$, $\dot\theta_2^2$ and $\dot\theta_1\dot\theta_2$:

$$T = \tfrac12\left[A\,\dot\theta_1^{\,2} + 2C\cos(\theta_1-\theta_2)\,\dot\theta_1\dot\theta_2 + B\,\dot\theta_2^{\,2}\right] = \tfrac12\,\dot{\boldsymbol\theta}^{\mathsf T}M(\theta)\,\dot{\boldsymbol\theta},$$ {#T}

$$\begin{gathered} A = \frac{ml^2}{3} + ml^2 = \frac43\,ml^2,\qquad B = \frac{ml^2}{4} + \frac{ml^2}{12} = \frac13\,ml^2,\qquad C = m\,l\,\frac l2 = \frac12\,ml^2,\\[4pt] M(\theta) = \begin{pmatrix} A & C\cos(\theta_1-\theta_2)\\ C\cos(\theta_1-\theta_2) & B\end{pmatrix}. \end{gathered}$$ {#ABC}

The last form of (@{T}) only packs the three numbers into a table, $M$, so that later steps can be written in one line; multiplied out it is the bracket before it. $M$ is called the **mass matrix**. Each of its numbers is a physical inertia. $A$ is the upper rod about the pin, with the lower rod's whole mass carried at its end ($ml^2/3$ for the rod, $ml^2$ for the load). $B$ is the lower rod about the elbow. $C$ is the **tie**: it is the mass of the lower rod times the length of the upper rod times the distance from the elbow to the lower rod's centre. It exists only because the lower rod rides on the moving end of the upper one. It is the only term that mixes the two angles, and Act II will show that it is the cause of the lean.

## A strike, and what one point of the map is {#sec:strike}

### The blow

Tap a hanging wind chime with a spoon. In the instant after the tap the chime has not moved: it hangs exactly where it hung. But it is already moving, and everything it does later follows from how hard and where the spoon hit. A blow is a large force acting for a very short time $\tau$.

To see what a blow does to the pendulum we need its equations of motion. For a machine described by angles, Newton's $F = ma$ for every piece of every rod can be collected into one equation per angle, Lagrange's equation: Newton's law written in the angles we chose, with the forces at the joints already eliminated. For each angle,

$$\frac{d}{dt}\,\frac{\partial T}{\partial\dot\theta_i} - \frac{\partial T}{\partial\theta_i} = Q_i,\qquad i = 1, 2,$$ {#lagr}

where $Q_i$ is the generalised force on the angle $\theta_i$: for a force $\mathbf F$ acting at the point $\mathbf r$ of the pendulum it is $Q_i = \mathbf F\cdot\partial\mathbf r/\partial\theta_i$, the torque the force exerts on that angle. Every outside force enters this way, gravity too, which Section @{sec:gravity} writes as $Q_i = -\partial V/\partial\theta_i$; during a blow only the blow's force matters, because it is far larger than all the others. For the pendulum (@{lagr}) says: the momentum of each angle grows at the rate of the torque acting on it, corrected by $\partial T/\partial\theta_i$ for the way the rods' geometry changes as they move. The quantity under $d/dt$ gets its own name, the **momentum** of the angle:

$$\begin{gathered} p_i = \frac{\partial T}{\partial\dot\theta_i},\qquad \text{so by (@{T})}\qquad \mathbf p = M(\theta)\,\dot{\boldsymbol\theta}:\\[4pt] p_1 = A\dot\theta_1 + C\cos(\theta_1-\theta_2)\,\dot\theta_2,\quad p_2 = C\cos(\theta_1-\theta_2)\,\dot\theta_1 + B\dot\theta_2. \end{gathered}$$ {#p}

For the pendulum: each momentum is a weighted mixture of the two rods' turning rates, and the mixing weight is again the tie $C$.

Now follow (@{lagr}) through the blow, one small step at a time. The blow lasts from $t = 0$ to $t = \tau$, and we add up (integrate) both sides over that time.

- *The first term on the left.* The integral of a rate of change is the change itself: $\int_0^\tau \tfrac{d}{dt}p_i\,dt = p_i(\tau) - p_i(0) = \Delta p_i$.
- *The second term on the left.* $\partial T/\partial\theta_i$ is built from the angular velocities, which stay finite during the blow. A finite quantity added up over the time $\tau$ gives at most its largest value times $\tau$, which vanishes as the blow gets shorter.
- *The right side.* The force of the blow is huge, of the order of $1/\tau$, so its sum over the time $\tau$ does not vanish. It is called the **impulse** of the blow on that angle, $J_i = \int_0^\tau Q_i\,dt$. A tap, and a blow half as hard that lasts twice as long, leave the same momentum behind, as long as both are over before the rods have moved.
- *The angles.* They change by about (angular velocity) $\times\,\tau$, which also vanishes.

Letting $\tau$ shrink to zero:

$$\boldsymbol\theta \text{ unchanged},\qquad \Delta p_i = J_i = \int \mathbf F\cdot\frac{\partial\mathbf r}{\partial\theta_i}\,dt.$$ {#blow}

For the pendulum this means: a blow leaves the rods where they are and sets their two momenta. It is the precise form of the spoon and the chime.

### What $p_1$ and $p_2$ are

The momenta of (@{p}) are angular momenta, and we can see it by adding up the angular momentum of every small piece of a rod. Angular momentum of a piece about a point is (its distance from the point) $\times$ (its mass) $\times$ (the part of its velocity square to that distance).

*The lower rod, about the elbow.* Take a piece of length $ds$ at distance $s$ from the elbow. Its mass is $\tfrac ml\,ds$. Its velocity has two parts.

- Its own turning about the elbow: speed $s\dot\theta_2$, square to the rod. Its contribution is $s\cdot\tfrac ml ds\cdot s\dot\theta_2$, and adding up from $s = 0$ to $l$ gives $\tfrac ml\dot\theta_2\int_0^l s^2\,ds = \tfrac13ml^2\,\dot\theta_2 = B\,\dot\theta_2$.
- The elbow carrying it along: speed $l\dot\theta_1$, square to the *upper* rod. Only the part of it that is square to the *lower* rod counts, and since the two rods make the angle $\theta_1 - \theta_2$, that part is $l\dot\theta_1\cos(\theta_1-\theta_2)$. Its contribution adds up to $\tfrac ml\,l\dot\theta_1\cos(\theta_1-\theta_2)\int_0^l s\,ds = \tfrac12ml^2\cos(\theta_1-\theta_2)\,\dot\theta_1 = C\cos(\theta_1-\theta_2)\,\dot\theta_1$.

The two together are exactly the $p_2$ of (@{p}).

*The whole pendulum, about the pin.* Three contributions. The upper rod turning about its end: $\tfrac13ml^2\,\dot\theta_1$. The lower rod's turning about its own elbow, which we just found: $p_2$. And the lower rod's mass as a whole, moving with its centre and seen from the pin, $\mathbf r_{\text e}\times m\,\dot{\mathbf r}_2 = ml^2\,\dot\theta_1 + \tfrac12ml^2\cos(\theta_1-\theta_2)\,\dot\theta_2$ by (@{v2}). Collect the terms: $(\tfrac13 + 1)ml^2\dot\theta_1 + C\cos(\theta_1-\theta_2)\dot\theta_2$ is $p_1$, and what is left is $p_2$. The sum is $p_1 + p_2$. So

$$\begin{aligned} p_2 &= \text{angular momentum of the lower rod about the elbow},\\ p_1 + p_2 &= \text{angular momentum of the whole pendulum about the pin}. \end{aligned}$$ {#pmean}

Both are measured in $\text{kg}\,\text{m}^2/\text{s}$. For the pendulum this means: $p_2$ says how hard the lower rod was set spinning about its hinge, and $p_1 + p_2$ how hard the whole thing was set turning about the hook (Figure @{fig:strike}).

### One point of the map

Every experiment of Fig. 13 starts the same way: the pendulum hangs straight down and at rest, $\theta_1 = \theta_2 = 0$, $p_1 = p_2 = 0$. It is struck once, which by (@{blow}) changes only the momenta:

$$(\theta_1,\ \theta_2,\ p_1,\ p_2) = (0,\ 0,\ 0,\ 0)\quad\longrightarrow\quad(0,\ 0,\ p_1,\ p_2).$$ {#state}

Then it is left alone. **One point of the map is one such strike**: across, the $p_1$ it received; up, the $p_2$. The map is the plane $\theta_1 = \theta_2 = 0$ inside the four-dimensional space of states, and its two coordinates are the two angular momenta of (@{pmean}).

@figure strike | A strike on the hanging pendulum sets two numbers: $p_2$, the lower rod's angular momentum about the elbow (wine), and $p_1 + p_2$, the whole pendulum's about the pin (gold). The pair $(p_1, p_2)$ is one point of the sheet. The example $(3.03,\ 4.03)\ \text{kg}\,\text{m}^2/\text{s}$ is the "iris strike" used below.

On this plane the mass matrix is the same for every point, because the angles are the same:

$$\begin{gathered} M_0 \equiv M(0) = \begin{pmatrix} A & C\\ C & B\end{pmatrix} = \begin{pmatrix} \tfrac43 & \tfrac12\\[2pt] \tfrac12 & \tfrac13\end{pmatrix}\ \text{kg}\,\text{m}^2,\qquad \det M_0 = AB - C^2 = \tfrac{7}{36},\\[4pt] M_0^{-1} = \frac{1}{AB - C^2}\begin{pmatrix} B & -C\\ -C & A\end{pmatrix} = \begin{pmatrix} \tfrac{12}{7} & -\tfrac{18}{7}\\[2pt] -\tfrac{18}{7} & \tfrac{48}{7}\end{pmatrix}\ \frac{1}{\text{kg}\,\text{m}^2}. \end{gathered}$$ {#M0}

For the pendulum: at the hanging position the inertias are fixed numbers, so every strike on the map is weighed with the same scales. The rods' angular velocities just after the strike are $\dot{\boldsymbol\theta} = M_0^{-1}\mathbf p$, and the energy the strike gives them, the work done by the hammer, is

$$K(p_1, p_2) = \tfrac12\,\dot{\boldsymbol\theta}^{\mathsf T}M_0\,\dot{\boldsymbol\theta} = \tfrac12\,\mathbf p^{\mathsf T}M_0^{-1}\mathbf p = \frac{B\,p_1^2 - 2C\,p_1p_2 + A\,p_2^2}{2(AB - C^2)} = \frac67\,p_1^2 - \frac{18}{7}\,p_1p_2 + \frac{24}{7}\,p_2^2.$$ {#K}

For the pendulum: the iris strike $(3.03,\ 4.03)$ costs the hammer $K = 32.15\ \text{J}$; the strike $(3.53,\ 1.97)$ costs $6.10\ \text{J}$. Notice that (@{K}) contains $m$ and $l$ (through $A$, $B$, $C$) but no $g$. We come back to that in Section @{sec:gravity}.

### The colour of a point

The map's brightness answers one question about each strike: whether a hair matters. Next to each pendulum a twin is started with its upper rod turned by $10^{-4}\ \text{rad}$, otherwise identical. Both are followed for a watch time (6.67 s for the whole sheet) with the full equations of motion, gravity included. The distance between the two in the four-dimensional state space, capped at 1, is averaged over the watch, and its logarithm sets the brightness: $v = \text{clip}\big(\log(1000\,\bar d)/\log 1000\big)$, the measure of 2swap's swaptube code. **Bright** ($v > 0.5$): the twin went its own way, the motion is chaotic. **Dark**: the twin stayed beside it. Dark does not mean the motion repeats; it means a hair does not matter.

For the iris strike $(3.03,\ 4.03)$ the twins' tips are 0.13 m apart after 2 s and 2.4 m after 4 s: bright. For the strike $(3.53,\ 1.97)$ they stay within 0.0002 m: dark. Doing this for every strike of a fine grid gives Figure @{fig:map}, which shows the middle of the sheet with each strike watched for 26.67 s; the whole sheet on the page is watched for 6.67 s per strike.

@figure map | The map as struck: $p_1$ across, $p_2$ up, each pixel one strike from rest, bright where its twin went its own way (watch 26.67 s). White: the curves $K = 9.8,\ 29.4,\ 39.2\ \text{J}$ of (@{K}). Grey: the spin and fold directions of Act II. Blue: the two streaks of Act III. Picture: `public/images/fig13/eye-struck.webp`, from the GPU chaos map of Fig. 13.

## Where gravity is {#sec:gravity}

A golfer's club touches the ball for about half a millisecond. In that half-millisecond it decides the ball's speed and direction; where the ball lands is decided afterwards, by gravity bending its flight. The same split runs through the map: the strike decides *where a point is*, and gravity, afterwards, decides *what colour it gets*.

Gravity acts on each rod at its centre. With the heights $y_1$, $y_2$ from (@{pos}), the potential energy is

$$\begin{gathered} V = mg\,y_1 + mg\,y_2 = -\tfrac32\,mgl\cos\theta_1 - \tfrac12\,mgl\cos\theta_2 \equiv -U_1\cos\theta_1 - U_2\cos\theta_2,\\[4pt] U_1 = \tfrac32 mgl = 14.7\ \text{J},\quad U_2 = \tfrac12 mgl = 4.9\ \text{J}. \end{gathered}$$ {#V}

The upper rod's $U_1$ is three times the lower rod's because lifting the upper rod also lifts the elbow, and with it the whole lower rod. The total energy, written with the momenta (the Hamiltonian), is

$$H(\theta, \mathbf p) = \tfrac12\,\mathbf p^{\mathsf T}M(\theta)^{-1}\mathbf p + V(\theta).$$ {#H}

On the map every pendulum starts at $\theta = 0$, where $V = -(U_1 + U_2) = -19.6\ \text{J}$ for all of them. So the energy of a point is $H = K - 19.6\ \text{J}$: gravity adds the same constant to every point. It moves no point and does not change the shape of the curves of equal energy, which are the curves $K = \text{const}$ of (@{K}).

What gravity does decide is what can happen next. Sending a rod over the top costs energy, and from hanging still the costs are

$$\text{lower rod up: } 2U_2 = 9.8\ \text{J},\qquad \text{upper rod up (lower hanging from it): } 2U_1 = 29.4\ \text{J},\qquad \text{both up: } 2(U_1 + U_2) = 39.2\ \text{J}.$$ {#thr}

For the pendulum this means: a strike with $K < 9.8\ \text{J}$ can never send any rod over the top. These three numbers contain $g$; they label three of the curves of Figure @{fig:map}, and they give the eye its parts. The motion itself follows from (@{lagr}) with gravity's torque $Q_i = -\partial V/\partial\theta_i$, the derivative $\partial T/\partial\theta_i$ taken at fixed angular velocities:

$$\dot p_1 = \frac{\partial T}{\partial\theta_1} - U_1\sin\theta_1,\qquad \dot p_2 = \frac{\partial T}{\partial\theta_2} - U_2\sin\theta_2.$$ {#pdot}

For the pendulum: each rod's momentum is changed by gravity pulling that rod down, and by the other rod through the tie, which is the $\partial T/\partial\theta_i$ term.

$T$ depends on the angles only through their difference $\theta_1 - \theta_2$, so $\partial T/\partial\theta_1 = -\partial T/\partial\theta_2$, and in the sum the two cancel:

$$\frac{d}{dt}\,(p_1 + p_2) = -U_1\sin\theta_1 - U_2\sin\theta_2 = -\frac{mgl}{2}\,\big(3\sin\theta_1 + \sin\theta_2\big).$$ {#Ldot}

This is the torque of gravity about the pin. For the pendulum it says: only gravity can change the pendulum's total angular momentum, and it does so the more, the further the rods are lifted from hanging. Without gravity $p_1 + p_2$ would never change.

That last remark decides where chaos can live. A pendulum of two rods has two angles. If two quantities never change during its motion, there is no freedom left for chaos: Section @{sec:barrier} shows this concretely, by reducing the motion without gravity to a ball rolling in a one-dimensional valley, which can only roll back and forth or over the top, the same way every time. With gravity only one quantity is fixed, the energy $H$. Without gravity there are two, $H$ and $p_1 + p_2$, and Rafat, Wheatland and Bedding note that the pendulum then "cannot exhibit chaos". So every bright pixel of the map is gravity's doing. The map measures this directly (the shares below are counted on the whole sheet of Fig. 13, 1280 × 720 strikes watched for 6.67 s each):

| Energy of the strike $K$ | What it allows | Chaotic ($v > 0.5$) |
|---|---|---|
| below 9.8 J | no rod over the top: the **pupil** | 0.0 % |
| 9.8 to 29.4 J | the lower rod can go over | 42.4 % |
| 29.4 to 39.2 J | either rod can go over | 63.8 % |
| 39.2 to 78.4 J | both can stand straight up | 32.2 % |
| 78.4 to 196 J | 2 to 5 times what gravity can trade | 8.6 % |
| above 196 J | gravity a small correction | 2.3 % |

The **iris** is the ring where the strike's energy is of the size gravity can give and take: there, at each near miss at the top, gravity decides between going over and falling back, and a hair decides differently. Far out the strike's energy dwarfs gravity's and the motion is calm again, except along two thin lines; Act III explains them.

@box Key result: where gravity is | The place of a point is the strike, $(p_1, p_2)$, and the curves of equal strike energy (@{K}) contain no $g$. Gravity sets the thresholds (@{thr}) that cut the map into pupil and iris, and, through the torque (@{Ldot}), the motion after the strike and so the colour of every point.

## Gravity off: the air-hockey table {#sec:table}

On an air-hockey table the puck floats on a thin cushion of air blown up through hundreds of small holes. Gravity still pulls it down, but the cushion pushes back just as hard, and the puck glides as if gravity were not there. Now lay the double pendulum flat on such a table, with the pin turned into a vertical axle (Figure @{fig:table}). Each rod's weight pulls straight down into the table; the cushion pushes straight up. Both forces are parallel to the axle, so neither can turn a rod about it. The pendulum still has its two rods, its pin, its elbow and its tie; it has lost only gravity's torque.

@figure table | Gravity off. The pendulum lies flat on an air-hockey table; the pin is a vertical axle. Weight ($mg$, blue) and air cushion (gold) are vertical and cancel; neither turns a rod about the axle. Blows are struck in the plane of the table. Right: the same pendulum hanging, where gravity can turn the rods.

In the equations, lying flat is the same as setting $g = 0$: the total energy is then the kinetic energy alone, $E = T$, which right after a strike is the strike energy $K$. The kinetic energy (@{T}) is unchanged, the potential energy (@{V}) is gone, and by (@{Ldot}) the total angular momentum $p_1 + p_2$ is now conserved. "Gravity off" in these notes always means this table.

**Why it is allowed, and where.** The map is always computed with $g = 9.8\ \text{m/s}^2$; the table is used only to understand it, and the replacement is honest in two places.

- *At the strike.* While the pendulum hangs straight down, gravity's torque (@{Ldot}) is zero, because $\sin 0 = 0$. During a blow of 1 ms the iris strike turns the rods by about a hundredth of a radian, and the angular momentum gravity adds in that time is less than $4.3\times10^{-5}\ \text{kg}\,\text{m}^2/\text{s}$, against the strike's $3.03 + 4.03 = 7.06\ \text{kg}\,\text{m}^2/\text{s}$. So the place of every point, and everything the strike does in its first instant, is the same on the table and hanging. Act II uses this: whatever the strike does to the rods at once, it does on the table too.
- *For hard strikes.* Gravity can give or take at most 39.2 J. When the strike carries ten or a hundred times that, gravity bends the motion only a little, and the motion on the table is a good first picture of it. Act III uses this to find the streaks.

It is **not** allowed for the iris, where the strike's energy and gravity's are a match: there gravity is the whole story, and the table would show no chaos at all.

@part II | Why it leans, and how to read it straight | Question 3: what makes the eye lean. Question 4: the transformation, why it can be undone and why this one. Question 5: does the pendulum change, and is there a machine whose map is upright?

## The tie {#sec:tie}

Carry a child on your shoulders and let someone push the child forward by the back: your shoulders are pulled forward, but the child's legs, pressed against your chest, swing back. Two bodies joined at one point cannot be pushed separately. The double pendulum is joined at the elbow, and on the table we can see it plainly.

Twist only the lower rod, so that the strike gives $\mathbf p = (0,\ 1)\ \text{kg}\,\text{m}^2/\text{s}$. Such a strike is a pure twist, two equal and opposite blows on the lower rod close together: it turns the rod without pushing it as a whole, so it acts on $\theta_2$ alone. (A single blow on the lower rod would also push the elbow, and so act on $\theta_1$ too.) By (@{M0}) the rods start with

$$\dot{\boldsymbol\theta} = M_0^{-1}\begin{pmatrix}0\\1\end{pmatrix} = \begin{pmatrix} -C/(AB - C^2)\\ A/(AB - C^2)\end{pmatrix} = \begin{pmatrix} -18/7\\ 48/7\end{pmatrix} = \begin{pmatrix} -2.57\\ 6.86\end{pmatrix}\ \text{rad/s}.$$ {#tieeq}

For the pendulum this means: the upper rod, which nobody touched, starts to turn *backwards*. The elbow moves back at $l\dot\theta_1 = 2.57\ \text{m/s}$ while the tip moves forward at $l(\dot\theta_1 + \dot\theta_2) = 4.29\ \text{m/s}$ (Figure @{fig:tie}). Somewhere between the two a point of the lower rod stands still for an instant: at the depth $d$ below the elbow where $l\dot\theta_1 + d\,\dot\theta_2 = 0$, that is $d = \tfrac{18}{48}\,l = \tfrac38\,l$. The twisted lower rod turns about that point, as a pencil spun between two fingers turns about a point inside itself; so its upper end swings back and takes the elbow with it. The minus sign in (@{tieeq}) is $-C$: no tie, no kick.

The same happens the other way. Push only the upper rod (a blow on it gives $J_2 = 0$, since turning $\theta_2$ does not move any point of the upper rod), $\mathbf p = (1,\ 0)$: $\dot{\boldsymbol\theta} = (12/7,\ -18/7) = (1.71,\ -2.57)\ \text{rad/s}$, and now the lower rod turns backwards. To keep the upper rod still at the first instant, the upper rod must be pushed as well, in exactly the proportion that cancels the kick: setting the first row of $M_0^{-1}\mathbf p$ to zero,

$$B\,p_1 - C\,p_2 = 0\qquad\Longleftrightarrow\qquad p_1 = \frac CB\,p_2 = \frac32\,p_2.$$ {#still}

For the pendulum: a strike $(1.5,\ 1)$ leaves the upper rod still and sets the lower rod turning alone at 3 rad/s. The number $C/B = 3/2$ will come back as the shear of Section @{sec:moves}.

@figure tie | The tie, on the table, just after three strikes on the straight pendulum. Blue arrows: the horizontal velocities of the elbow and the tip. Left: a twist of the lower rod alone moves the elbow backwards. Middle: a push on the upper rod alone moves the tip backwards. Right: with the upper rod pushed 1.5 times as hard, the elbow stays still at the first instant.

## The lean, measured {#sec:lean}

Look again at the strike energy (@{K}): $K = (B p_1^2 - 2C\,p_1p_2 + A p_2^2)/2(AB - C^2)$. Without the tie, $C = 0$, it would be $p_1^2/2A + p_2^2/2B$, and the curves of equal energy would be ellipses with their axes along $p_1$ and $p_2$. The mixed term $-2C\,p_1p_2$ tilts them. To find by how much, write $K = G_{11}p_1^2 + 2G_{12}p_1p_2 + G_{22}p_2^2$ (the numbers $G_{ij}$ are half the entries of $M_0^{-1}$) and look at the plane along axes $u$, $v$ turned by an angle $\varphi$: $p_1 = u\cos\varphi - v\sin\varphi$, $p_2 = u\sin\varphi + v\cos\varphi$. Multiplying out and collecting the terms in $uv$ gives the mixed coefficient $(G_{22} - G_{11})\sin2\varphi + 2G_{12}\cos2\varphi$. The turned axes are the ellipse's own axes exactly when this is zero, which fixes $\varphi$. Along those axes $K = \lambda_-u^2 + \lambda_+v^2$; the two numbers $\lambda_\pm$ are called the eigenvalues of $G$, and since $K = \text{const}$ reaches out to $u = \sqrt{K/\lambda_-}$ and $v = \sqrt{K/\lambda_+}$, the ellipse is $\sqrt{\lambda_+/\lambda_-}$ times longer than wide:

$$\begin{gathered} G = \begin{pmatrix} \tfrac67 & -\tfrac97\\[2pt] -\tfrac97 & \tfrac{24}{7}\end{pmatrix},\qquad \lambda_\pm = \frac{15 \pm 9\sqrt2}{7} = 3.961,\ 0.3246,\\[4pt] \tan 2\varphi_{\text{tilt}} = \frac{2G_{12}}{G_{11} - G_{22}} \ \Rightarrow\ \varphi_{\text{tilt}} = 22.5^\circ,\qquad \frac{\text{long axis}}{\text{short axis}} = \sqrt{\frac{\lambda_+}{\lambda_-}} = 3.49. \end{gathered}$$ {#tilt}

For the pendulum: along the direction $22.5^\circ$ above the $p_1$ axis a strike carries the least energy for its size, so there the pendulum can be struck hardest and still stay in the pupil. That is why the eye is long and leans by $22.5^\circ$ (Figure @{fig:ellipses}).

There is a sharper way to say the same thing, and it needs only three numbers. Let the energy a strike carries be the square of its "length". The unit push on the upper rod, $(1, 0)$, carries $K = \tfrac67\ \text{J}$, so its length is $a = \sqrt{6/7}$. The unit twist of the lower rod, $(0, 1)$, carries $\tfrac{24}{7}\ \text{J}$: $b = \sqrt{24/7}$, twice as long. Both pushes together, $(1, 1)$, carry $\tfrac67 - \tfrac{18}{7} + \tfrac{24}{7} = \tfrac{12}{7}\ \text{J}$, which is *less* than the two alone would add up to. For two arrows of lengths $a$ and $b$ at an angle $\alpha$, the square of their sum is $a^2 + b^2 + 2ab\cos\alpha$ (the law of cosines). So $2ab\cos\alpha = \tfrac{12}{7} - \tfrac{30}{7} = -\tfrac{18}{7}$, which is twice the mixed coefficient $G_{12}$, and

$$\cos\alpha = \frac{G_{12}}{\sqrt{G_{11}\,G_{22}}} = \frac{-C}{\sqrt{AB}} = -\frac34\quad\Rightarrow\quad \alpha = 138.6^\circ.$$ {#alpha}

For the pendulum: by energy, the two pushes are more than half opposed, because each one drives the other rod backwards. The paper draws them at $90^\circ$; measured by the energy they carry, they stand at $138.6^\circ$. That mismatch between the paper and the pendulum is the lean.

@figure ellipses | Left: the curves $K = 9.8,\ 29.4,\ 39.2\ \text{J}$ of (@{K}) on the map's axes. Their long axes lean by $22.5^\circ$. Dotted: the spin and fold directions of Section @{sec:angles}. Right: the two unit pushes drawn so that the square of each length is the energy it carries, and the angle between them is the angle measured by energy, $138.6^\circ$.

@box Key result: the lean | The eye leans because of the tie $C$: a push or twist on one rod drives the other backwards, the strike energy has the cross term $-2C\,p_1p_2$, and measured by energy the two momentum axes stand at $138.6^\circ$, not $90^\circ$.

## The same pendulum, described by other angles {#sec:angles}

Two people dancing can be described by where each of them is, or by where the couple's middle is and how far apart they are. Nothing about the dance changes; only the description does, and the second one is often simpler: the middle moves smoothly across the floor while the separation opens and closes. A figure skater is described best by the turn of the whole body and the opening of the arms. We now describe the pendulum the same way.

### The two new angles

Keep the bend of the elbow as one angle, $\Delta = \theta_2 - \theta_1$, and choose the other, $\varphi$, as a weighted average of $\theta_1$ and $\theta_2$, with weights still to be fixed. Written the other way round, the old angles are

$$\theta_1 = \varphi + a\,\Delta,\qquad \theta_2 = \varphi + (1 + a)\,\Delta,\qquad\text{that is}\qquad \dot{\boldsymbol\theta} = \mathbf e\,\dot\varphi + \mathbf w\,\dot\Delta,\quad \mathbf e = \begin{pmatrix}1\\1\end{pmatrix},\quad \mathbf w = \begin{pmatrix}a\\ 1+a\end{pmatrix}.$$ {#chg}

The pattern $\mathbf e$ turns both rods at the same rate: the pendulum turns as one straight stick, with no bending. The pattern $\mathbf w$ bends the elbow. We fix $a$ by one demand: at the hanging position, the energy of turning and the energy of bending should not mix. Putting (@{chg}) into $T = \tfrac12\dot{\boldsymbol\theta}^{\mathsf T}M_0\dot{\boldsymbol\theta}$,

$$T = \tfrac12\,(\mathbf e^{\mathsf T}M_0\,\mathbf e)\,\dot\varphi^2 + (\mathbf e^{\mathsf T}M_0\,\mathbf w)\,\dot\varphi\dot\Delta + \tfrac12\,(\mathbf w^{\mathsf T}M_0\,\mathbf w)\,\dot\Delta^2,$$ {#Tchg}

For the pendulum: the energy of any motion is a part for turning, a part for bending, and a mixed part; the weights are chosen to remove the mixed part. The middle term vanishes when $\mathbf e^{\mathsf T}M_0\mathbf w = (A + C)\,a + (B + C)(1 + a) = 0$, that is $a = -(B + C)/(A + B + 2C)$. With $I_s \equiv A + B + 2C$:

$$\varphi = \frac{(A + C)\,\theta_1 + (B + C)\,\theta_2}{I_s} = \frac{11\,\theta_1 + 5\,\theta_2}{16},\qquad \Delta = \theta_2 - \theta_1,\qquad \mathbf w = \frac{1}{I_s}\begin{pmatrix} -(B + C)\\ A + C\end{pmatrix} = \begin{pmatrix} -\tfrac{5}{16}\\[2pt] \tfrac{11}{16}\end{pmatrix}.$$ {#angdef}

For the pendulum: $\varphi$ is the direction of the pendulum as a whole, the upper rod counting $11/16$ and the lower $5/16$ because the upper rod carries more inertia about the pin; $\Delta$ is how far the elbow is bent (Figure @{fig:angles}). In the bending pattern $\mathbf w$ the upper rod turns back by $5/16$ while the lower turns forward by $11/16$, in exactly the ratio that keeps the total angular momentum zero.

@figure angles | Left: the two new angles. $\Delta$ is the bend of the elbow; $\varphi = (11\theta_1 + 5\theta_2)/16$ is the pendulum's direction as a whole. Right: the two patterns of motion on the hanging pendulum, with the horizontal velocities of elbow and tip. Spin: both rods turn together, the tip twice as fast as the elbow. Fold: the elbow moves back, the tip forward, and the angular momentum about the pin is zero.

### Their energies

The two numbers left in (@{Tchg}) are inertias. The first is the moment of inertia of the straight stick about the pin, the second that of the bending:

$$I_s = \mathbf e^{\mathsf T}M_0\,\mathbf e = A + B + 2C = \frac83\,ml^2,\qquad \mu = \mathbf w^{\mathsf T}M_0\,\mathbf w = \frac{AB - C^2}{I_s} = \frac{7}{96}\,ml^2,\qquad T = \tfrac12\,I_s\,\dot\varphi^2 + \tfrac12\,\mu\,\dot\Delta^2.$$ {#Tsplit}

The check on $I_s$: a straight stick of mass $2m$ and length $2l$ turning about its end has $\tfrac13(2m)(2l)^2 = \tfrac83 ml^2$. For $\mu$, multiply out $\mathbf w^{\mathsf T}M_0\mathbf w = [A(B+C)^2 - 2C(B+C)(A+C) + B(A+C)^2]/I_s^2$. Expanding the three products and cancelling leaves $AB^2 + A^2B + 2ABC - AC^2 - BC^2 - 2C^3$ in the bracket, which is $AB(A + B + 2C) - C^2(A + B + 2C) = (AB - C^2)\,I_s$; one factor $I_s$ cancels. For the pendulum (@{Tsplit}) says: at the hanging position, every motion is some turning of the whole stick plus some bending of the elbow, and their energies simply add. The bending inertia $\mu$ plays the part of the reduced mass of a two-body problem, the single mass that stands in for two bodies when only their separation matters.

### Their momenta ★

Each new angle has its momentum, defined exactly as in (@{p}): $p_\varphi = \partial T/\partial\dot\varphi = I_s\dot\varphi$ and $p_\Delta = \partial T/\partial\dot\Delta = \mu\dot\Delta$. To connect them with $p_1$ and $p_2$, remember that $T$ depends on $\dot\varphi$ only through $\dot\theta_1$ and $\dot\theta_2$, so a small change of $\dot\varphi$ changes $T$ by way of both. That is the chain rule. From (@{chg}), $\partial\dot\theta_1/\partial\dot\varphi = 1$ and $\partial\dot\theta_2/\partial\dot\varphi = 1$, while $\partial\dot\theta_1/\partial\dot\Delta = -(B+C)/I_s$ and $\partial\dot\theta_2/\partial\dot\Delta = (A+C)/I_s$. Therefore

$$p_\varphi = \sum_i \frac{\partial T}{\partial\dot\theta_i}\,\frac{\partial\dot\theta_i}{\partial\dot\varphi} = p_1 + p_2 \equiv L,\qquad p_\Delta = \sum_i \frac{\partial T}{\partial\dot\theta_i}\,\frac{\partial\dot\theta_i}{\partial\dot\Delta} = \frac{-(B + C)\,p_1 + (A + C)\,p_2}{I_s} = \frac{11\,p_2 - 5\,p_1}{16}.$$ {#pnew}

For the pendulum: the momentum of $\varphi$ is the total angular momentum about the pin, the $p_1 + p_2$ of (@{pmean}), from now on called $L$; the momentum of $\Delta$ measures the bending. In matrix form $(p_\varphi, p_\Delta)^{\mathsf T} = \Lambda^{\mathsf T}\mathbf p$, where $\Lambda = (\mathbf e\ \ \mathbf w)$ is the matrix of (@{chg}): **momenta change with the transpose of the matrix that changes the angles**. That rule holds for any change of angles, and it is the whole mathematical content of what follows.

### The energy in the new names, and the transformation

With $\dot\varphi = L/I_s$ and $\dot\Delta = p_\Delta/\mu$ the energy (@{Tsplit}) of a strike becomes a sum of two squares. Calling their square roots $X$ and $Y$:

$$K = \frac{L^2}{2I_s} + \frac{p_\Delta^2}{2\mu} = X^2 + Y^2,\qquad X = \frac{p_1 + p_2}{\sqrt{2I_s}},\qquad Y = \frac{p_\Delta}{\sqrt{2\mu}} = \sqrt{\frac{\mu}{2}}\,\big(\dot\theta_2 - \dot\theta_1\big).$$ {#XY}

$X^2$ is the **spin** energy, the energy of the pendulum turning as a straight stick with angular momentum $L$; $Y^2$ is the **fold** energy, the energy of bending the elbow. Both $X$ and $Y$ are in $\sqrt{\text J}$. We call the matrix that turns $(p_1, p_2)$ into $(X, Y)$ $\mathcal T$, so as not to confuse it with the kinetic energy $T$. Written out with the numbers of (@{M0}):

$$\begin{pmatrix}X\\Y\end{pmatrix} = \mathcal T\begin{pmatrix}p_1\\p_2\end{pmatrix},\qquad \mathcal T = \begin{pmatrix} \tfrac{\sqrt3}{4} & \tfrac{\sqrt3}{4}\\[3pt] -\tfrac{5\sqrt{21}}{28} & \tfrac{11\sqrt{21}}{28}\end{pmatrix} = \begin{pmatrix} 0.4330 & 0.4330\\ -0.8183 & 1.8003\end{pmatrix}\ \frac{\sqrt{\text J}}{\text{kg}\,\text{m}^2/\text{s}}.$$ {#Tmat}

For the pendulum: the iris strike $(3.03,\ 4.03)$ has $X^2 = 9.35\ \text{J}$ of spin and $Y^2 = 22.81\ \text{J}$ of fold, together the 32.15 J it cost.

**Why $\mathcal T$ can be undone.** A change of angles can always be undone (here $\theta_1 = \varphi - \tfrac{5}{16}\Delta$, $\theta_2 = \varphi + \tfrac{11}{16}\Delta$), and the determinant of $\Lambda$ is $(A + C + B + C)/I_s = 1$. So the change of momenta $\Lambda^{\mathsf T}$ can be undone too, and it keeps areas on the map. $\mathcal T$ adds only the two scale factors $1/\sqrt{2I_s}$ and $1/\sqrt{2\mu}$:

$$\det\mathcal T = \frac{1}{2\sqrt{I_s\,\mu}} = \frac{1}{2\sqrt{\det M_0}} = \frac{3}{\sqrt7} = 1.134,\qquad \mathcal T^{-1} = \begin{pmatrix} \tfrac{11\sqrt3}{12} & -\tfrac{\sqrt{21}}{12}\\[3pt] \tfrac{5\sqrt3}{12} & \tfrac{\sqrt{21}}{12}\end{pmatrix} = \begin{pmatrix} 1.5877 & -0.3819\\ 0.7217 & 0.3819\end{pmatrix}.$$ {#detT}

For the pendulum: every strike has exactly one spin-and-fold name and back, and since $\det\mathcal T \ne 0$ for every real pendulum ($\det M_0 > 0$, the kinetic energy of any motion is positive), this is true for any rods.

**Why this one.** Any matrix with $\mathcal T^{\mathsf T}\mathcal T = G$ makes the energy a sum of squares and the ellipses circles; if $\mathcal T$ is one, $R\mathcal T$ is another for every rotation $R$, because $R^{\mathsf T}R = 1$. The mathematics leaves one angle free. Physics fixes it, twice over. The new $X$ axis ($Y = 0$) is the set of strikes that turn the pendulum without bending it at all; the new $Y$ axis ($X = 0$) is the set that give it no angular momentum about the pin. A rotated $R\mathcal T$ would mix these two, and its axes would mean nothing a person could see. Among all the straightening matrices, $\mathcal T$ of (@{Tmat}) is the one whose axes are motions of the real pendulum.

@box Key result: the transformation | $\mathcal T$ is not a trick done to the picture. It is the momentum map of the same pendulum described by the angles $\varphi = (11\theta_1 + 5\theta_2)/16$ and $\Delta = \theta_2 - \theta_1$, with each momentum divided by $\sqrt{2 \times \text{its inertia}}$. It can be undone because a change of angles can be undone; it is chosen because its axes are pure spin and pure fold.

## The same transformation as three moves {#sec:moves}

To animate it, $\mathcal T$ can be shown as three moves the eye can follow. They are one way to animate it, no more. Completing the square in (@{K}),

$$K = \frac{B}{2(AB - C^2)}\Big(p_1 - \frac CB\,p_2\Big)^2 + \frac{p_2^2}{2B} = \frac67\Big(p_1 - \frac32\,p_2\Big)^2 + \frac32\,p_2^2,$$ {#Kcs}

For the pendulum: the strike energy is the energy of the upper rod's own turning plus that of the push on the lower rod, each counted once. So $\mathcal T = R\,D\,S$ with

$$S = \begin{pmatrix} 1 & -\tfrac32\\ 0 & 1\end{pmatrix}\ \text{(shear)},\qquad D = \begin{pmatrix} \sqrt{6/7} & 0\\ 0 & \sqrt{3/2}\end{pmatrix}\ \text{(stretch)},\qquad R = \text{turn by } -62.11^\circ.$$ {#QDS}

The shear has a meaning of its own. Its amount is the $C/B = 3/2$ of (@{still}), and

$$p_1 - \frac CB\,p_2 = \Big(A\dot\theta_1 + C\dot\theta_2\Big) - \frac CB\Big(C\dot\theta_1 + B\dot\theta_2\Big) = \Big(A - \frac{C^2}{B}\Big)\,\dot\theta_1 = \frac{7}{12}\,\dot\theta_1.$$ {#shear}

For the pendulum: after the shear the horizontal axis measures the upper rod's own angular velocity, with the lower rod's drag taken out. The stretch then makes the two weights equal, so ellipses become circles, and the turn puts the spin direction on the horizontal axis (Figure @{fig:moves}). Figure @{fig:twelve} shows twelve strikes of equal energy named both ways.

@figure moves | $\mathcal T = RDS$ as three moves, applied to the whole plane: the grey grid is the old $p_1, p_2$ grid carried along, the wine curves are $K = 9.8$ and $39.2\ \text{J}$, the dashed lines the spin (gold) and fold (blue) directions. After the turn, spin lies along the horizontal and fold along the vertical.

@figure twelve | The same twelve strikes, each carrying 20 J, named two ways. Left, by the two pushes: a tilted, squashed ring. Right, by spin and fold: a round ring. Gold: pure spin, $(7.10,\ 3.23)$, in the ratio $11 : 5$. Blue: pure fold, $(-1.71,\ 1.71)$, equal and opposite.

## Straightening renames; it moves no rod {#sec:machines}

Straightening moves no rod. Every point of the straightened map is the same strike as before, struck on the same pendulum, followed by the same equations with the same gravity, and it keeps its colour. Only its name changes: instead of "this much push on the upper rod and this much on the lower", it is called "this much spin and this much fold". Figure @{fig:straight} in Act III is Figure @{fig:map} renamed point by point.

Physically, the straightened picture is the map that a pendulum maker would draw whose instruments read $\varphi$ and $\Delta$ instead of $\theta_1$ and $\theta_2$. And there is a real machine whose own controls give exactly these names: a **striking machine** with two strikers (Figure @{fig:strikers}).

**A hammer that gives pure spin.** A horizontal blow of impulse $\Pi$ (in N·s) on the straight hanging pendulum, at a depth $s$ below the pin on the lower rod ($l < s < 2l$), strikes a point whose horizontal position is $x = l\sin\theta_1 + (s - l)\sin\theta_2$: one upper rod down to the elbow, then the rest along the lower rod. By (@{blow}) the impulse on each angle is $\Pi$ times how far a small turn of that angle moves the struck point. At the hanging position $\partial x/\partial\theta_1 = l$ and $\partial x/\partial\theta_2 = s - l$, so $J_1 = \Pi\,l$ and $J_2 = \Pi\,(s - l)$. It is pure spin when $\mathbf p$ points along $M_0\mathbf e = (A + C,\ B + C)$, the momentum of the straight stick turning:

$$\frac{s - l}{l} = \frac{B + C}{A + C}\quad\Longrightarrow\quad s = l\,\frac{I_s}{A + C} = \frac{16}{11}\,l = 1.45\ \text{m},\qquad X = \frac{4\sqrt3}{11}\,\frac{\Pi}{\sqrt m} = 0.630\,\frac{\Pi}{\sqrt m},\quad Y = 0.$$ {#hammer}

For the pendulum: struck there, $0.45\ \text{m}$ below the elbow, the pendulum swings off as one straight stick, and the hammer's impulse reads $X$ directly: 0.630 √J for each N·s on the 1 kg rods.

**A motor that gives pure fold.** A motor at the elbow twists the lower rod one way and, by reaction, the upper rod the other way, with equal and opposite torques. A torque on a rod is the generalised force on that rod's angle, so the motor's angular impulse $\bar J$ (in N·m·s) gives $\mathbf p = (-\bar J,\ \bar J)$. Then $L = p_1 + p_2 = 0$ and, by (@{pnew}), $p_\Delta = \bar J$:

$$X = 0,\qquad Y = \frac{\bar J}{\sqrt{2\mu}} = \sqrt{\frac{48}{7}}\,\frac{\bar J}{l\sqrt m} = 2.62\,\frac{\bar J}{l\sqrt m}.$$ {#motor}

For the pendulum: the motor's kick reads $Y$ directly, 2.62 √J for each N·m·s on 1 kg, 1 m rods. Pure fold holds for every double pendulum, whatever its rods: an elbow motor cannot change the angular momentum about the pin, because its two torques cancel there. The striking machine's two dials are $X$ and $Y$ up to fixed factors, and its own map, drawn on its own dials, is upright with circles of equal energy. It is the same pendulum with different strikers.

**A different machine, with no tie.** The other way to get an upright map is to remove the tie. Hang the lower rod from the elbow by its middle, like a propeller. Then its centre sits at the elbow, so $C = 0$; it is balanced on its pin, so gravity cannot turn it, $U_2 = 0$; and about its middle $B = ml^2/12$. Its strike energy is

$$K = \frac{p_1^2}{2A} + \frac{p_2^2}{2B},$$ {#notie}

with upright ellipses and no transformation needed. But this is a **different machine**. Nothing ties its rods: the upper rod is a plain pendulum carrying a load, the lower rod spins at whatever rate it was struck to, for ever, and no strike is chaotic. Its map is upright and dark everywhere. Our pendulum's map leans *because* its rods are tied, and the tie is also what lets it be chaotic.

@figure strikers | Left: the striking machine. A hammer at $16l/11$ below the pin gives pure spin; a motor at the elbow gives pure fold. Its two dials read $X$ and $Y$. Right: the machine with no tie, its lower rod hung at its middle. Its map is upright, but it is a different machine, and never chaotic.

@part III | Why 60° | Question 6: why the two lashes stand at exactly 60° from pure spin, and why they are bright.

## Spin and fold on the table, at every bend ★ {#sec:barrier}

A figure skater spinning with arms out pulls them in and spins much faster. Her angular momentum is fixed; pulling in lowers her moment of inertia, so her spin energy $L^2/2I$ goes up, and her arm muscles must pay for it. A pendulum folding its elbow does the same: folded, it is a shorter, lighter stick, and turning with the same angular momentum costs more energy.

On the table the angular momentum $L = p_1 + p_2$ never changes (Section @{sec:table}). To follow the elbow at any bend, use the angles $\theta_1$ and $\Delta$, so that $\dot\theta_2 = \dot\theta_1 + \dot\Delta$. With $c = \cos\Delta$, the kinetic energy (@{T}) reads

$$T = \tfrac12\big[I(\Delta)\,\dot\theta_1^2 + 2(B + C c)\,\dot\theta_1\dot\Delta + B\,\dot\Delta^2\big],\qquad I(\Delta) = A + B + 2C\cos\Delta,$$ {#TD}

where $I(\Delta)$ is the moment of inertia of the pendulum frozen with its elbow bent by $\Delta$ (at $\Delta = 0$ it is $I_s$). Three small steps lead from here to the valley. *First*, the angular momentum about the pin is the momentum of $\theta_1$ when the bend is held as the other angle: $L = \partial T/\partial\dot\theta_1 = I\dot\theta_1 + (B + Cc)\dot\Delta$. *Second*, complete the square in $\dot\theta_1$: $I\dot\theta_1^2 + 2(B + Cc)\dot\theta_1\dot\Delta = \tfrac1I\big[I\dot\theta_1 + (B + Cc)\dot\Delta\big]^2 - \tfrac{(B+Cc)^2}{I}\dot\Delta^2 = \tfrac{L^2}{I} - \tfrac{(B+Cc)^2}{I}\dot\Delta^2$. *Third*, put this back into (@{TD}):

$$E = T = \frac{L^2}{2I(\Delta)} + \tfrac12\,\mu(\Delta)\,\dot\Delta^2,\qquad \mu(\Delta) = B - \frac{(B + C\cos\Delta)^2}{I(\Delta)} = \frac{AB - C^2\cos^2\Delta}{I(\Delta)}.$$ {#E}

The last step uses $B\,I - (B + Cc)^2 = AB + B^2 + 2BCc - B^2 - 2BCc - C^2c^2 = AB - C^2c^2$. At $\Delta = 0$ this is (@{Tsplit}) again. For the pendulum (@{E}) says: the elbow moves like a ball rolling in a valley. The height of the valley floor is $L^2/2I(\Delta)$, lowest when the pendulum is straight ($I = I_s$) and highest when it is folded ($I = I_f = A + B - 2C$). Whatever energy is left over moves the elbow (Figure @{fig:barrier}).

This is also the reason the table pendulum can never be chaotic. Solve (@{E}) for the elbow's speed: $\dot\Delta = \pm\sqrt{2\,[E - L^2/2I(\Delta)]/\mu(\Delta)}$. With $E$ and $L$ fixed by the strike, the speed of the elbow at every bend is known in advance. The elbow has no choices to make, and two strikes a hair apart roll through almost the same valley with almost the same speed, so they drift apart only steadily, never explosively. The overall direction $\varphi$ then follows from $L$. Chaos needs something that changes the valley while the ball rolls, and that is gravity's torque.

@figure barrier | The elbow's valley on the table, in units of the spin energy $X^2$. The black curve is $L^2/2I(\Delta) \div X^2 = I_s/I(\Delta)$; at the fold it reaches $I_s/I_f = 4$. A strike $55^\circ$ from pure spin carries $3.04\,X^2$: the elbow turns back at $\Delta = \pm 142^\circ$ and swings. A strike $65^\circ$ from pure spin carries $5.60\,X^2$ and folds through, again and again.

## Why 60° {#sec:sixty}

The elbow folds right through when the energy is more than the top of the valley:

$$E > \frac{L^2}{2I_f} = \frac{I_s}{I_f}\cdot\frac{L^2}{2I_s} = \frac{I_s}{I_f}\,X^2.$$ {#fold}

For equal rods $I_f = A + B - 2C = \tfrac23\,ml^2$. The check: folded, both rods lie along the upper rod's line, the upper from the pin out to $l$, the lower doubled back from $l$ to the pin; each is a rod of length $l$ turning about one end, so $I_f = 2\cdot\tfrac13 ml^2$. That is a quarter of the straight stick's $\tfrac83 ml^2$. **A folded stick is four times easier to turn**, so turning it with the same angular momentum costs four times the energy. With $E = X^2 + Y^2$, the condition (@{fold}) becomes

$$X^2 + Y^2 > 4X^2\quad\Longleftrightarrow\quad Y^2 > 3X^2\quad\Longleftrightarrow\quad \Big|\frac YX\Big| > \sqrt3\quad\Longleftrightarrow\quad \text{the strike lies more than } 60^\circ \text{ from the spin axis}.$$ {#sixty}

For the pendulum: strikes within $60^\circ$ of pure spin bend the elbow and swing it back; strikes beyond $60^\circ$ fold it through, the tip passing through the pin once per turn. The iris strike $(3.03,\ 4.03)$ of Act I is a close case: its fold and spin energies, 22.81 J and 9.35 J, put it 57.4° from pure spin, just inside the border. On the table its elbow would bend as far as 153° and swing back. Checked by running the table pendulum at 40 J: strikes at $50^\circ$, $55^\circ$, $58^\circ$ swing back; at $62^\circ$, $65^\circ$, $70^\circ$ they fold through. For other rods the angle is $\arccos\sqrt{I_f/I_s}$; it is exactly $60^\circ$ because, for two equal uniform rods, $I_s = 4I_f$.

On the map as struck the same border reads $K = (p_1 + p_2)^2/2I_f$. With $1/2I_f = \tfrac34$ and (@{K}) this is $\tfrac67p_1^2 - \tfrac{18}{7}p_1p_2 + \tfrac{24}{7}p_2^2 = \tfrac34(p_1 + p_2)^2$. Multiply by 28: $24p_1^2 - 72p_1p_2 + 96p_2^2 = 21p_1^2 + 42p_1p_2 + 21p_2^2$. Bring everything to one side and divide by 3: $p_1^2 - 38\,p_1p_2 + 25\,p_2^2 = 0$. This is a quadratic equation for the ratio $p_1/p_2$, with the solutions $19 \pm \sqrt{19^2 - 25} = 19 \pm 4\sqrt{21}$. So the border is a pair of straight lines through the centre:

$$p_1 = \big(19 \mp 4\sqrt{21}\big)\,p_2:\qquad p_1 = 0.6697\,p_2\ \ (56.2^\circ \text{ above the } p_1 \text{ axis}),\qquad p_1 = 37.33\,p_2\ \ (1.5^\circ).$$ {#lines}

Both sides of (@{fold}) grow as the square of the strike, so the border depends only on the strike's direction, never on its strength: on the map, the lines run out to the edges.

@figure straight | The map of Figure @{fig:map}, renamed by spin $X$ and fold $Y$: the same strikes, the same colours. The curves of equal energy are circles; the two bright lashes cross at $60^\circ$ from the spin axis, as (@{sixty}) says. Picture: `public/images/fig13/eye-spin-fold.webp`.

## Gravity back on: why the lashes are bright {#sec:lashes}

On the border lines the elbow has exactly enough energy to reach the folded position and none to spare: it creeps up to the top of the valley and takes for ever to get there, like a pendulum given exactly enough to stand on its head. Such a borderline motion is called a **separatrix**: it separates swinging back from folding through. Why for ever? Near the top the valley is a rounded hill, so the energy left for the elbow is proportional to the square of its distance from the top, and its speed is proportional to that distance. A body whose speed is proportional to the distance it still has to go covers half of what is left in equal times: the distance shrinks like $e^{-t/t_0}$ and never reaches zero. A strike a little off the line gets through or turns back, but it lingers near the fold for a time that grows only like the logarithm of how close to the line it was. That lingering is what gives gravity its chance.

Now put the pendulum back on its hook. However hard the strike, gravity's torque (@{Ldot}) changes $L$ a little at every turn, and so moves the top of the valley a little up or down. Far from the border that makes no difference. Near it, the elbow arrives at the fold almost stopped, and there gravity's little push decides whether it goes over or turns back, and decides differently for two strikes a hair apart. The twins part at the first such decision. This is the general rule for a regular system slightly disturbed: chaos appears first in a thin layer around its separatrices. On the map, for strikes above 196 J:

| Direction of the strike, angle from the nearer line (@{lines}) | Chaotic |
|---|---|
| within 0.02 rad ($1.1^\circ$) | 65.9 % |
| 0.02 to 0.05 rad | 13.6 % |
| 0.05 to 0.10 rad | 2.2 % |
| more than 0.10 rad ($5.7^\circ$) | 0.0 % |

On the table, reversing the fold ($Y \to -Y$) changes neither $E$ nor $L$, so the straightened map would be a mirror image about the spin axis. With gravity it nearly is: mirrored strikes get the same verdict 97 % of the time above 196 J and 69 % in the iris, where gravity matters most.

## How the map is computed, and where the model stops {#sec:limits}

Every pixel of the map is two pendulums, the strike and its twin, followed with the full equations (@{H}) by the classical fourth-order Runge–Kutta method with a fixed step of $0.05/120\ \text{s}$, in 64-bit arithmetic (`tools/fig13/chaos_map.py`; the fine maps on graphics cards with `kaggle_fractal.py`, checked against the same code on the processor to $10^{-10}$). The twin starts $10^{-4}$ rad off in $\theta_1$; the distance between the two in the space of $(\theta_1, \theta_2, p_1, p_2)$ is capped at 1, averaged over the watch time, and turned into the brightness $v$ of Section @{sec:strike}. Three things limit what the picture can say. The **watch time** is finite: a strike whose twin needs longer to drift away is painted dark although it is chaotic, so the inner edge of the iris sinks as one watches longer (for strikes close to pure spin, from about 16 J at 6.67 s to about 12 J at 26.67 s). The **model** has thin rigid rods, frictionless joints and a blow of zero duration; a real pendulum loses energy at its joints, so a real twin experiment lasts only seconds. And the **picture** stores each value in 8 bits, which rounds $v$ to about 0.002. A more complete model would add joint friction and the finite size of the rods; the energy thresholds (@{thr}) and the 60° of (@{sixty}), which come from the inertias alone, would not move.

That completes the eye: the **pupil** is where no rod can go over the top; the **iris** is where strike and gravity are a match; the **lashes** are the table's separatrices, made bright by gravity; and the **lean** is the tie between the rods.

@part - | Summary: the seven questions, answered | In their original order, with the equations that carry each answer.

## The answers {#sec:summary}

**1. One point and its axes.** One point is one experiment: the pendulum hangs at rest, is struck once, and is left alone (@{state}). Across is $p_1$, up is $p_2$, in $\text{kg}\,\text{m}^2/\text{s}$: $p_2$ is the angular momentum the strike gives the lower rod about the elbow, $p_1 + p_2$ that of the whole pendulum about the pin (@{pmean}). The brightness says whether a twin struck a hair differently goes its own way.

**2. Where gravity is.** Not in the place of a point, nor in the shape of the curves of equal strike energy (@{K}): the strike is over before gravity acts, and on the hanging pendulum gravity adds the same $-19.6\ \text{J}$ to every point. Gravity is in the thresholds 9.8, 29.4 and 39.2 J (@{thr}) that make pupil and iris, and in the torque (@{Ldot}) that drives the motion after the strike and so decides every colour. Without it the motion would be regular everywhere.

**3. Why the eye leans.** The tie $C = \tfrac12 ml^2$ between the rods. A twist of the lower rod alone turns the upper rod backwards (@{tieeq}); the strike energy gets the cross term $-2C\,p_1p_2$; the curves of equal energy tilt by $22.5^\circ$ (@{tilt}); measured by energy, the two momentum axes stand at $138.6^\circ$ (@{alpha}).

**4. The transformation.** $\mathcal T$ of (@{Tmat}) is the momentum map of the same pendulum described by the angles $\varphi = (11\theta_1 + 5\theta_2)/16$ and $\Delta = \theta_2 - \theta_1$, each momentum divided by $\sqrt{2\times\text{its inertia}}$ (@{pnew}), (@{XY}). It can be undone because a change of angles can be undone ($\det T = 3/\sqrt7$, (@{detT})). It is this one, among all that make the ellipses circles, because its axes are motions of the real pendulum: pure spin and pure fold. Shear, stretch and turn (@{QDS}) are one way to animate it; the shear $3/2 = C/B$ is the tie measured.

**5. The system does not change.** No pendulum moves; each strike keeps its colour and gets a new name. The straightened map is what a striking machine with a hammer at $16l/11$ below the pin (pure spin, (@{hammer})) and a motor at the elbow (pure fold, (@{motor})) would draw on its own dials. A machine with no tie, the lower rod hung at its middle (@{notie}), has an upright map too, but it is a different machine, and never chaotic.

**6. Why 60°.** On the table the elbow moves in a valley $L^2/2I(\Delta)$ (@{E}). It folds through when $E > L^2/2I_f$; a folded stick has a quarter of the straight stick's inertia, so the condition is $Y^2 > 3X^2$ (@{sixty}): beyond $60^\circ$ from pure spin. Near these lines gravity tips the elbow one way or the other, and the lashes turn bright.

**7. Gravity off.** The pendulum lying flat on an air-hockey table, its pin a vertical axle: weight and air cushion are vertical and cannot turn the rods, so $L$ is conserved. It is allowed at the strike, where gravity's torque on the hanging pendulum is zero, and as a first picture for hard strikes, where gravity is a small correction. It is used to see what a strike does (Act II) and to find the lashes (Act III); the map itself is always computed with $g = 9.8\ \text{m/s}^2$.

## Problems {#sec:problems}

- **The other push.** Show from (@{M0}) that a push on the upper rod alone, $\mathbf p = (1, 0)$, starts the tip moving backwards at $0.86\ \text{m/s}$. Which way does the tip move if the upper rod is pushed with $\mathbf p = (2, 1)$?
- **The sweet spot.** A hammer strikes the hanging pendulum horizontally on the upper rod, at depth $s < l$. Show that the strike can never be pure spin, and find the angle of the strike from the spin axis as a function of $s$.
- **Heavier lower rod.** Let the lower rod have mass $3m$ and the upper $m$, both of length $l$. Compute $A$, $B$, $C$, $I_s$, $I_f$ and the angle $\arccos\sqrt{I_f/I_s}$ of the lashes.
- **Gravity during a slow push.** Repeat the estimate of Section @{sec:table} for a push lasting 0.1 s instead of 1 ms. Say whether the map's picture of a "strike" is still honest.

## Sources {#sec:sources}

- 2swap, *Double Pendulums are Chaoticn't* (2025), and the repository swaptube: the map and its brightness measure.
- J. S. Heyl, [*The Double Pendulum Fractal*](https://www.famaf.unc.edu.ar/~vmarconi/fiscomp/Double.pdf) (2008): the momenta of two equal rods and the energy argument for flips.
- M. Z. Rafat, M. S. Wheatland, T. R. Bedding, [*Dynamics of a double pendulum with distributed mass*](https://arxiv.org/abs/0812.0393), arXiv:0812.0393: without gravity the total angular momentum is conserved and the motion cannot be chaotic.
- H. R. Dullin, [*Melnikov's method applied to the double pendulum*](https://secure.maths.usyd.edu.au/u/dullin/preprints/dopePRELIM.pdf), Z. Phys. B 93 (1994): without gravity the pendulum has a stable stretched and an unstable folded motion; the case $C = 0$ is integrable.
- J. A. Shapiro, [Rutgers lecture notes on classical mechanics](https://www.physics.rutgers.edu/~shapiro/507/lects/genshrtpath.pdf): the mass matrix as a metric on configuration space.
- The numbers: `tools/fig13/derivation_numbers.py` (SymPy) and `tools/fig13/spin_fold_check.wl` (Wolfram Language). The map's shares: `tools/fig13/spin_fold.py`, the chaos map of Fig. 13.
