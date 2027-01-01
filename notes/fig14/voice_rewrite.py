#!/usr/bin/env python3
"""Fig. 14 lecture note in Numa's voice (30 December 2026), with the texts matched to what the page now stores and plays.
Applies once to the English page. Each edit replaces one passage inside one line, so line links in docs/ keep their places."""
import io
PAGE = 'public/simulations/schrodinger-sphere.html'
E = []
def r(old, new): E.append((old, new))

# ---------- abstract and section 1: the aim first, then the puzzle ----------
r(r'''A ball thrown at a wall comes back; a swell in a harbour runs round a pillar and closes up behind it. A quantum particle does some of each, and the figure above shows how much. In this note we write down''',
  r'''Our aim is to find out what a quantum particle does when it meets an obstacle that, by the rules of classical physics, it cannot enter. A ball thrown at a wall comes back; a swell in a harbour runs round a pillar and closes up behind it. The particle does some of each, and the figure above shows how much of each. To get there we write down''')
r(r'''Every number is measured from the stored runs or by running the page's own code, and every result is checked with the page's own values in a worked example.''',
  r'''All the numbers here are computed, from the stored runs or by running the page's own code; we have measured nothing on a real particle. The main results are checked in worked examples with the page's own values.''')
r(r'''Throw a tennis ball at a garden wall and it comes straight back.''',
  r'''Throw a tennis ball at a garden wall: you hear the smack and it comes straight back to your hand.''')
r(r'''The figure above follows such a wave.''', r'''Our figure follows such a wave.''')
r(r'''Yet at the end of the stored run 63 % of the probability lies ahead of the sphere, 24 % behind it, and 12 % still beside it. This note explains why, and how the computer found these numbers.''',
  r'''From the textbook we would therefore expect the particle to come back. It does not. At the end of the stored run 63 % of the probability lies ahead of the sphere, 24 % behind it, and 12 % still beside it. How does most of the wave get past an obstacle it cannot enter? That is the puzzle of this note, and we shall also see how the computer found these numbers.''')

# ---------- section 2: the picture before the symbols ----------
r(r'''The state of one particle is described by a complex number''',
  r'''Before any symbols, picture a room filled with tiny clock hands, one at every point. Each hand has a length, and it points in some direction on its dial. Where the hands are long, we are likely to find the particle; where they have almost shrunk to nothing, we are not. As time runs the hands turn and grow and shrink, each one nudged by its neighbours, and this moving pattern is all that quantum mechanics says about where the particle is. In symbols, the state of one particle is described by a complex number''')

# ---------- section 3 ----------
r(r'''Before the packet meets the sphere it flies through empty space, \(V = 0\). This free flight already shows''',
  r'''Before the packet meets the sphere it flies through empty space, \(V = 0\), and we shall follow it there first. Picture the group of ripples that a dropped pebble sends over a pond: the group travels, it grows longer as it goes, and the little crests inside it do not keep pace with it. This free flight already shows''')

# ---------- section 4 ----------
r(r'''Before the sphere, we solve the problem every quantum mechanics course solves first:''',
  r'''The sphere is too hard to solve with pencil and paper. Hence we first solve the problem every quantum mechanics course solves first:''')
r(r'''The wave, though, does not stop at the face of the wall.''',
  r'''The wave, though, does not stop at the face of the wall. Light does something you can see with your own eyes. Hold a full glass of water and look in from above at its side: the wall of the glass shines like a mirror, yet the ridges of your fingertips show through it, because just outside the glass, where the reflected light never goes, a fading trace of it is still there for your skin to catch.''')

# ---------- section 5: puzzle, honest failure, resolution ----------
r(r'''If (14) were the whole story,''', r'''Now we can come back to the puzzle. If (14) were the whole story,''')
r(r'''It does not. With the defaults,''', r'''It does not: here the textbook wall simply does not suffice. With the defaults,''')
r(r'''Table 2 and Figure 3 compare the three descriptions.''', r'''Now we put the three descriptions side by side, in Table 2 and Figure 3.''')
r(r'''The classical cloud is close, which tells us''', r'''The classical cloud comes pleasingly close, which tells us''')

# ---------- section 6 ----------
r(r'''Equation (4) has no solution in closed form for a sphere and a packet, so it is solved on a computer.''',
  r'''Equation (4) has no solution in closed form for a sphere and a packet, so we let a computer march the wave forward in small steps of time. In each step the barrier turns the clock hands where it stands, and then the whole wave flies freely for a moment, as if the barrier were not there.''')
r(r'''We measured this with the page's own solver''', r'''We tried this with the page's own solver''')
r(r'''We now measure how far (18) is''', r'''We now ask how far (18) is''')
r(r'''We measured the order with the solver''', r'''We tested the order with the solver''')

# ---------- section 7 ----------
r(r'''with \(V_0 = 0\) the measured width \(\sigma_y\)''', r'''with \(V_0 = 0\) the computed width \(\sigma_y\)''')
r(r'''the measured width across the flight''', r'''the computed width across the flight''')

# ---------- section 8: what is stored and what the page plays ----------
r(r'''and 2.6 ms with the measurements of each frame.''', r'''and 2.6 ms with the sums taken at each frame.''')
r(r'''A second generation of 81 runs at \(R = 4\) stores \(\mathrm{Re}\,\psi\) on every point of a box around the sphere (section 9); it was computed with the same solver but stores 32 frames, so its default run ends after 1333 steps at \(t = 13.33\), and its numbers differ slightly from those of the 48-frame run quoted in this section.''',
  r'''A second set of 81 runs at \(R = 4\) stores \(\mathrm{Re}\,\psi\) on every point of a box around the sphere (section 9); the page keeps it for a symmetry check and plays the 48-frame runs. The other shapes and waves of sections 9.1 and 9.2 were computed and stored in the same way, a few thousand runs in all.''')
r(r'''There the page computes a preview in the browser,''', r'''There, for the sphere with a barrier of finite height, the page computes a preview in the browser,''')

# ---------- section 9 ----------
r(r'''they read 0.239, 0.633, 0.123 and 0.0048.''', r'''they read 0.239, 0.631, 0.126 and 0.0039.''')
r(r'''(\(t = 13.33\), the true three-dimensional run)''', r'''(\(t = 13.16\))''')
r(r'''Wells and hard walls are stored for the pillar and the wall; for the sphere they still need runs on Kaggle's graphics cards. Both shapes are easier''',
  r'''All of these are stored for the sphere too; the sphere's wells and its hard ball were computed in full three dimensions, like the soft ball. Pillar and wall are easier''')
r(r'''The coin (a disc across the path) and the tube (a pipe the packet flies through) need new three-dimensional runs on Kaggle's graphics cards; their buttons are shown but not active yet.''',
  r'''Two more barriers, a <em>coin</em> (a disc of radius \(R\), \(1\,a\) thick, facing the packet) and a <em>tube</em> (a wall \(1\,a\) thick at the distance \(R\) from the flight axis, with the packet flying down the middle), are round about the flight axis but let us drop no dimension from the computation. Kaggle therefore solved them in full three dimensions and stored the cut through the axis, as for the sphere. For the sphere, the coin and the tube a hard wall is a potential of height 200, taken with a step four times shorter; no probability is removed, and the wave reaches only about \(0.05\,a\) into the wall.''')
r(r'''Under <em>Wave</em> the page offers two such waves for the particle:''', r'''Under <em>Wave</em> the page offers, first, two such waves that are the same in every direction:''')
r(r'''Waves that are not the same in every direction, a spherical wave from a point beside the barrier, or one meeting a pillar or a wall, are true three-dimensional problems that need runs on Kaggle's graphics cards.''',
  r'''A wave that is not the same in every direction around the barrier is a true three-dimensional problem. Under <em>Spherical, from the side</em> a shell starts at a point \(17\,a\) to the left of the barrier and washes over a ball (\(R = 4\)), a flat wall (\(d = 1\)) or a pillar (\(R = 4\)), for four barrier heights (\(V_0 = -2, 2, 6\) and hard). These runs were computed on Kaggle's graphics cards. Ball and wall are still round about the line from the source, so a cut is enough; the pillar is not, and for it the whole wave is stored too.''')

# ---------- section 10 ----------
r(r'''The computation has its own limits, all measured above:''', r'''The computation has its own limits, all estimated above:''')

# ---------- Figure 2 caption ----------
r(r'''at the 48 stored times of the half-plane run. Fig. 14b of the page draws the curves of the run it plays; at \(R = 4\) that is the true three-dimensional run, with 32 frames, whose curves differ from these by a few thousandths.''',
  r'''at the 48 stored times of the run. These are the curves that Fig. 14b of the page draws.''')

def apply():
    lines = io.open(PAGE, encoding='utf-8').read().split('\n')
    a = next(i for i, l in enumerate(lines) if '<article class="paper"' in l)
    b = next(i for i in range(a, len(lines)) if '</article>' in lines[i])
    bad = []
    for old, new in E:
        if old == new: continue
        hit = [i for i in range(a, b) if old in lines[i]]
        if len(hit) != 1 or lines[hit[0]].count(old) != 1: bad.append((len(hit), old[:80])); continue
        lines[hit[0]] = lines[hit[0]].replace(old, new)
    if bad: raise SystemExit('not applied: %r' % bad)
    io.open(PAGE, 'w', encoding='utf-8').write('\n'.join(lines))
    print('applied')
if __name__ == '__main__': apply()
# one later touch, applied by hand: "Measured on the stored true three-dimensional run" -> "Computed from the stored true three-dimensional run".
