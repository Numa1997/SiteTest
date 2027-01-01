"""27 December 2026: the openings of the Fig. 13 story in Numa's voice ("we", the aim first, the link to what came before).
Run once from the repository root; then tools/fig13/story_build.py. Kept as the record of which paragraphs changed."""
import pathlib
D = pathlib.Path('notes/fig13/readability/chapters')
E = []   # (file prefix, start of the old paragraph, new paragraph or None, mode)

def rep(f, start, new): E.append((f, start, new, 'replace'))
def add(f, before, new): E.append((f, before, new, 'after'))

rep('00', 'Fig. 13 shows a hundred double pendulums', r"""Our aim is simple to say. We hang a double pendulum at rest, strike it once, and ask what we can know about its motion
afterwards. Fig. 13 does this a hundred times over: a cell's place is the strike it received, and the drawing inside is the path
of the tip. Behind the drawings glows a map of 921 600 further strikes, each watched for 6.67 s beside a twin that started
$10^{-4}$ rad apart. Where the two soon drift apart, the map is bright. We call a strike **chaotic by the glow** when its glow
value $v$, a number from 0 to 1 that says how far apart the twins were on average, is above one half.

The result is quite beautiful: the glow has the shape of an eye. Its dark pupil holds the strikes below 9.8 J, which are too
weak to throw the lower rod over the top, and on this short map none of them is chaotic by the glow. Between 29.4 J, enough to
raise the upper rod straight up ($2U_1$), and 39.2 J, enough to raise both ($2U_1 + 2U_2$), 64 % are. There a rod can go over
the top, but gravity still decides which way. Two bright streaks mark the strikes that carry just enough energy to fold the
elbow through; on either side of that border the elbow lingers almost folded, and gravity decides what happens next. The eye
leans by 22.5° because the two rods are tied to each other. Longer watches, the window map to 958 s and the disc map to
3900 s, show calm islands in a chaotic sea. All of these numbers come from computations, not from a pendulum on a bench.""")
rep('00', 'Behind the lamps lies a second picture', r"""Behind the lamps lies a second picture, made with many more pendulums, and it asks another question. It does not ask "what
does this pendulum draw" but "would its twin, tapped almost alike, draw the same". This second picture is the one that glows in
the shape of an eye, and most of our story is spent finding out why.""")
rep('00', 'Every chapter answers one step of it', r"""We answer it one step at a time. Chapters 1 to 4 build the tools: the machine and its equations (1), the strike and
the sheet of strikes (2), the gentle swings, which are regular as long as a linear picture holds, and where that picture fails
(3), and the space of all states, in which order and chaos can be told apart (4). Chapters 5 to 10 then read the eye. Chapters
11 to 14 follow the drawings to a closed orbit, the butterfly, and catch it with a motor. Chapters 15 to 20 watch the strikes
for up to an hour, and chapter 21 says honestly what we have not settled. Appendix A says how the pictures are computed,
appendix B what every mark on every figure means, and appendix C where every outside fact comes from.""")
rep('01', 'A double pendulum is that leg', r"""A double pendulum is that leg, made of two stiff rods and two frictionless hinges. Our aim in this chapter is to turn what
you just felt into equations. It turns out that everything later in this story, the eye, the butterflies, the parting twins,
follows from one function of the two angles and their rates, and we build that function from nothing but the positions of the
two rods.""")
rep('02', 'Fig. 13 is a plan of that hall', r"""Fig. 13 is a plan of that hall: at each pendulum's place lies a photograph of the path its tip traced. We have the machine
from chapter 1; now we must say exactly how we set it going. Hence this chapter fixes which experiments the figure lists, how
each one is drawn, and what the energy of a strike looks like on the table.""")
rep('03', 'This chapter finds the two rhythms', r"""Before we look for chaos, we should understand the case where there is none. We find the two rhythms, their shapes and how a
strike shares its energy between them. At the end we see why this picture makes gentle strikes predictable, and where it
simply stops being true.""")
add('04', 'A weather map shows', r"""The two rhythms of chapter 3 do not survive a hard strike, so we need a way of looking at a motion that does not assume
them. That is what the map of states gives us.""")
rep('05', 'The double pendulum is a stream of that kind', r"""The double pendulum is a stream of that kind, with pools and rapids, and we want to know which is which. So we strike it,
and we strike a **twin** the same way, except that the twin's upper rod starts turned by a ten-thousandth of a radian: 0.1 mm
at the end of a 1 m rod, about the thickness of a hair. Both follow the same equations (1.15) exactly. If they stay side by
side, the motion is predictable, because a small error in how we struck it stays small. If they part, a hair decides the
future. We turn this test into two numbers, a quick verdict over a short watch (the **glow** $v$) and a clock (the **parting
time** $t^*$), and we show that both measure one quantity of the motion, the **Lyapunov exponent** $\sigma$.""")
rep('06', 'The double pendulum has two such ridges', r"""The double pendulum has two such ridges, since each of its rods can be sent over the top. Look at the glow map of chapter 5
and you see the result. In the middle of the window there is a dark patch, the **pupil**; around it a bright ring; far out the
map is dark again except for two thin streaks. Section 6.4 names the inner part of the bright ring, the strikes from 9.8 to
39.2 J, the **iris**; the brightness itself reaches a little further out. We call the whole shape, pupil, iris and streaks,
**the eye**. It is a shape seen on every map of the window, never the name of a set of data. Our aim here is to explain the
pupil and the iris by what the two ridges cost. The lean of the eye comes in chapter 7 and the streaks in chapter 9.""")
rep('07', 'The two rods of the pendulum are joined at the elbow', r"""The two rods of the pendulum are joined at the elbow in the same way, and this joint is why the eye of chapter 6 leans. The
energy costs of chapter 6 did not tell us that. We now find the lean in the machine (the tie $C$), measure it (22.5°, an axis
ratio of 3.49), and state it in its sharpest form: measured by energy, the two pushes $p_1$ and $p_2$ are not at right angles
but at 138.6°.""")
rep('08', 'We now describe the pendulum in the same way', r"""If the two pushes are not at right angles, we have simply chosen awkward coordinates. So we describe the pendulum the way we
described the dancers: by how it turns as a whole (**spin**) and how its elbow bends (**fold**).
Three words stay apart in this story: the **bend** is the angle $\Delta$ at the elbow; a **fold** is a motion that changes the
bend; the pendulum is **folded** when $\Delta = \pi$, the lower rod lying back along the upper, and it **folds through** when
$\Delta$ passes $\pi$ (chapter 9).
We choose the two new angles so that, at the hanging pose, their energies do not mix. Then the energy of every strike is a
plain sum of two squares, $K = X^2 + Y^2$, the tilted ellipses of chapter 7 become circles, and the eye stands upright.
At the end we ask whether this changes the pendulum (it does not) and whether some real machine has the upright map as its
own (it does, which we find rather pleasing).""")
rep('09', 'Far outside the eye (chapter 7)', r"""Now to a puzzle. Far outside the eye (chapter 7) a strike carries ten or a hundred times the 39.2 J that gravity can hold as
height energy. We would expect every such strike to be regular, and nearly all are. Yet two bright streaks run out to the edge
of the sheet. We show that they are the strikes that carry just enough energy to fold the elbow, and that they stand at exactly
60° from a **pure spin** for two equal rods. A pure spin is a strike that turns the straight pendulum as one stick, with no
bend of the elbow at the start (chapter 8: $Y = 0$, $p_\Delta = 0$).""")
rep('10', 'are the only numbers the map depends on', r"""are the only numbers the map depends on, once momentum, energy and time are measured in the pendulum's own units. So far we
have studied one pair of rods; this lets us speak about all of them. We then see how the eye, its lean and its streaks follow
from these two ratios.""")
add('11', "Put your forearm in line", r"""So far we have asked whether two twins stay together. We now return to the drawings themselves, the lamps in the hall, and
ask what decides their shape.""")
rep('12', "Chapter 11 showed that the double pendulum's tip", r"""Chapter 11 showed that the double pendulum's tip draws a rosette whose lobes turn by an angle δ, and that the drawing
closes when δ/2π is a fraction q/k {11:closure}. Without gravity this needs only the right direction of the strike
{11:scaling}. With gravity we must find the closure for the whole motion, and then ask of it the same two questions as of the
swing: does it close, and does a nudge stay small? We answer both with one tool, a map that looks at the pendulum only at the
moments its arms line up.""")
rep('13', 'This chapter puts numbers on that picture', r"""Of all the closed drawings this is our favourite, and we want to understand it completely. So we put numbers on the picture:
the strike that makes it, what the rods do in one lap, why the drawing closes, why it is only weakly unstable, and how hard
the pendulum pulls on its pin.""")
add('14', 'A child on a playground swing', r"""So far we have only watched. Now that we know the butterfly closes and is only weakly unstable, we would like to make a
pendulum draw it, and for that we need hands on the machine.""")
rep('15', "Chapter 5 built the pair of leaves", r"""Chapter 5 built this pair of leaves for the pendulum, the twins, and the stopwatch that times them, the parting time $t^*$
{5:tstar}. Chapter 6 painted the sheet of strikes by a yes or a no: parted within 6.67 s, or not. That throws away most of
what the stopwatch knows. Hence we now keep the whole reading, give every strike of the window its own time, and turn the
sheet into a map of times.""")
rep('16', 'This chapter shows that the wall is the sheet of strikes', r"""The map of times raises a question: why is our sheet of strikes so much calmer than we might expect? The answer is that the
wall is the sheet of strikes of Parts I and II, stood on its edge and folded once, for every strike is a flash with the lower
rod hanging. Each point of the wall stands for two strikes, one on each side of the line where the upper rod is left still; a
book of one strobe branch shows one side directly, and the other side as its point-mirror image. The wall is also not a random
cut through the book. It is a **mirror line** of the time reversal: the book is symmetric about it, and the calm islands of
every page sit on it like beads on a string. That is why the sheet of strikes is so much more orderly than a typical slice of
the pendulum's motion.""")
rep('17', 'Chapter 15 found that some strikes do not part', r"""Chapter 15 found that some strikes do not part for the whole watch, and chapter 16 found these calm strikes strung along
the mirror line. It is not obvious why anything should stay calm in a machine that can throw its rods over the top. So we ask
what holds a calm motion together, and we answer in four steps, each a different picture of the same thing:""")
rep('18', 'A double pendulum struck very hard is that propeller', r"""A double pendulum struck very hard is that propeller. Gravity is then a small shake on a fast, orderly motion, and one might
guess that chaos is simply gone. We ask where it survives when the strike is hard, and how fast it disappears as the strike
grows. It survives on four thin layers only. It does not disappear anywhere in the measured range (to 19 200 J), and it thins a
little more slowly than the simplest theory says, which we did not expect from that theory.""")
rep('19', 'For the double pendulum the two countries are', r"""For the double pendulum the two countries are the strikes that part and the strikes that do not (the parting test, {5:gap}),
and the wobble is how precisely we can set a strike. Our aim is to find out how much a steadier hand actually buys. In
pictures, without the mathematics: film 15, part 3, "A map of every kick", from 2:17.""")
rep('20', 'A kitchen timer that runs one second fast', r"""A kitchen timer that runs one second fast in a minute is fine for an egg. On a marathon it is two minutes out. The longer
the watch, the more the clock's own small errors count. A computed pendulum has such a clock: each step of the computation is
a little wrong, and over an hour the little errors could add up to a different pendulum. So before we believe a long watch, we
must earn it. We watch every strike up to 600 J for 3900 s, 65 minutes, and count how many part and when. We also show why the
computed pendulum can be trusted that long: its energy, which the real pendulum keeps exactly, is kept to eleven digits.""")
rep('21', 'A map of a coastline is honest', r"""A map of a coastline is honest when its legend says what scale it was drawn at, which survey it comes from and which bays
were never visited. We owe you that legend for the whole story. Each limit is stated once, with what it changes and the chapter
where the result it limits lives. Nothing here is a plan of new work; it says what our results do and do not cover.""")

for f, start, new, mode in E:
    p, = D.glob(f + '-*.md'); paras = p.read_text(encoding='utf8').split('\n\n')
    hit = [i for i, x in enumerate(paras) if x.lstrip('\n').startswith(start)]
    assert len(hit) == 1, (f, start, hit)
    i = hit[0]
    if mode == 'replace': paras[i] = new
    else: paras.insert(i + 1, new)     # after the everyday picture: experience first, then the aim
    p.write_text('\n\n'.join(paras), encoding='utf8')
print(len(E), 'paragraphs')
