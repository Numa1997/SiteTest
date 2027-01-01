#!/usr/bin/env python3
"""One-off edit of 27 December 2026: the Fig. 15 note in Numa's voice (aim first, picture, then formulas) and texts
matched to how the page works now. Whole lines and exact substrings of public/scripts/resonant-note.js; no number,
equation or data block changes. Run once from the repository root."""
import re
P = 'public/scripts/resonant-note.js'
s = open(P, encoding='utf-8').read().split('\n')

def line(n, start, new):
    assert s[n - 1].startswith(start), (n, s[n - 1][:80])
    s[n - 1] = new

def sub(n, old, new):
    assert s[n - 1].count(old) == 1, (n, old[:60], s[n - 1].count(old))
    s[n - 1] = s[n - 1].replace(old, new)

line(71, "'  <div class=\"paper__abstract\">", r"""'  <div class="paper__abstract"><b>Abstract.</b> Our aim is to understand something that sounds impossible. One thin barrier stops most slow electrons: in our running example only 14 in a hundred get through. We put a second, identical barrier behind it, and at one energy every electron gets through. This is <i>resonant tunnelling</i>. We first picture it, then derive it from the Schrödinger equation: the matching rules at an edge, the transfer matrix of one barrier, two barriers as a product and again as a sum over bounces, the width \\(\\Gamma\\) of the peak and the lifetime \\(\\tau=\\hbar/\\Gamma\\) of the wave caught in between. Then we turn every knob the figure offers: the spacing, the height and thickness, three to ten barriers in a row, discs and shells in place of walls, a long packet, and a voltage, which turns the device into a diode whose current falls while the voltage rises. All numbers here are computed, none is a laboratory measurement of ours. The stored runs behind the figure were computed on Kaggle’s GPUs, and for walls an exact one-dimensional theory checks them.</div>',""")

line(77, "'  <p class=\"psec__lead\">Press two", r"""'  <p class="psec__lead">We begin with something you can hold in your hands. Press two panes of glass together and look at a lamp in them at a shallow angle: faint coloured fringes lie across the glass, and they crawl when you press harder. A thin film of air, a few wavelengths of light thick, is trapped between the panes. Each surface reflects a little light (about 4 % for plain glass), and the light bouncing to and fro in the film adds up with itself. For some colours the bounces arrive in step and the pair of surfaces reflects more; for others they cancel and more light goes through. Silver the panes so that each reflects most of the light, and the effect becomes sharp: the pair is opaque to most colours and almost perfectly clear to a few, chosen by the spacing. Such a pair of facing mirrors is called a Fabry–Pérot interferometer; the two mirrors at the ends of a laser form one.</p>',""")

sub(79, "The figure above lets you watch it.", "We can watch this happen in the figure above.")
sub(80, "The barriers are glass solids that never move.", r"The barriers never move. Each is drawn as a grey block as tall as its potential energy \\(V_0\\), and the sheet lies at the height of the packet’s energy \\(E\\) (the dashed outline). Where the block stands above the sheet, the electron can only tunnel.")
sub(80, "to wine (dark red, most positive); in the probability view", "to wine (dark red, most positive), and the tint grows as the square root of the value so that faint waves stay visible; in the probability view")
sub(80, "The 3D run is in wine. For walls, the same problem solved in one dimension on the same grid is dashed in black; section 2 shows why the two must agree.", r"The 3D run is in wine. For walls a one-dimensional curve is dashed in black on top of it; section 2 shows why the two must agree. For a kept first-batch wall run (section 10) the dashed curve was solved separately, so the agreement is a real check. For a rebuilt wall run both curves are the same exact solution, and their agreement proves nothing.")
sub(80, "The grey bands at the ends are where the computation absorbs waves leaving the box, so that they do not come back (section 10).", r"The grey bands at the ends mark where the first batch of runs absorbed waves leaving the box. The corrected disc and shell runs absorb farther out, and the rebuilt walls not at all (section 10), so the probability missing from the box does not compare from one run to another.")

line(108, "'  <p class=\"psec__lead\">An electron of mass", r"""'  <p class="psec__lead">Our aim here is to say what moves, and by what rule, before we compute anything. Picture a small soft cloud, about as long as it is wide, drifting towards a flat fence. The cloud is the electron’s wave: where it is dense we are likely to find the electron. Inside the cloud run ripples, like the stripes of a wave on water, and the ripples are what will later add up or cancel. Without a fence the cloud flies straight on and slowly swells. With a fence part of it is thrown back and part seeps through. In formulas, an electron of mass \\(m\\) is described by a wave function \\(\\psi(\\mathbf r,t)\\), the probability of finding it in a small volume \\(d^3r\\) is \\(|\\psi|^2\\,d^3r\\), and \\(\\psi\\) obeys the time-dependent Schrödinger equation,</p>',""")

line(126, "'  <p class=\"psec__lead\">To cross a barrier", r"""'  <p class="psec__lead">We now take one barrier and ask what share of a wave gets across. Two pictures help. Flick a long rope that is knotted to a heavier one: at the knot part of the jolt runs on and part comes back, and so it is with a wave at every edge of a barrier. And hold a glass of water and look down into it: the side wall shines like a mirror, yet where your fingertips press on it you see their ridges, because the light reaches a hair’s breadth beyond the glass and your skin catches it. A wave that cannot travel somewhere still reaches a little way in. A thin barrier is crossed by that reach.</p><p>To make this quantitative we need the wave on one side in terms of the wave on the other. At every edge where \\(V\\) jumps, two things are continuous: the wave \\(\\chi\\) and its slope \\(\\chi\'\\). If \\(\\chi\\) jumped, \\(\\chi\'\\) would be infinite; if \\(\\chi\'\\) jumped, \\(\\chi\'\'\\) would be, and the equation, which ties \\(\\chi\'\'\\) to \\((V-E)\\chi\\), would demand an infinite potential.</p>',""")

line(147, "'  <p class=\"psec__lead\">Two barriers in a row", r"""'  <p class="psec__lead">Here is the puzzle of this figure. One barrier passes 14 % of the wave. Put a second behind it, and common sense says that 14 % of 14 %, about 2 %, should come out. At one energy, all of it comes out. To see why, stand in your mind between two facing mirrors, where one candle becomes a long row of candles: the wave between two barriers bounces to and fro in the same way, and every bounce lets a little out. Whether those little parts add or cancel is the whole story.</p><p>We can write it in two ways. The short way multiplies matrices, with a travel matrix for the stretch between the barriers, \\(\\mathbf M\\,\\mathrm{diag}(e^{-iks},e^{iks})\\,\\mathbf M\\), whose top-left element is \\(1/t_2\\), with \\(t_2\\) the amplitude the pair transmits (the same reasoning as \\(1=w\\,t\\) for one barrier). The longer way adds up every path the electron can take, and it shows the physics, hence we follow it.</p>',""")

line(164, "'  <p class=\"psec__lead\">Push a child", r"""'  <p class="psec__lead">We now ask how sharp the full transmission is, and how long the wave stays caught. Push a child on a swing once per swing, at the top, and each push adds to the last: you feel the swing climb higher in your arms. Push at the wrong rhythm and the pushes work against one another. The bounces between two barriers are such pushes. When each round trip returns the wave in step with the wave just arriving, the bounces add up; otherwise they cancel. The electron then rings between the barriers like the swing. For a while it is held in the well, in a <i>quasi-bound state</i>: a state that would be truly bound if the barriers were infinitely thick, and that here leaks out slowly because they are not.</p>',""")

sub(171, r"and this first resonance is the one at which about half a wavelength fits in the effective width of the well (the two reflection phases, \\(2\\rho\\approx-2\\pi\\), use up one whole turn, so \\(n=0\\) here means half a wavelength; the effective width is the distance between the barriers\u2019 inner faces, 1.5, plus about \\(1/\\kappa=0.63\\) into each barrier, 2.76 in all, within 7 % of the half-wavelength, 2.59; the next paragraphs make this effective width precise). Midway",
    r"and this first resonance is the one at which about half a wavelength fits between the barriers. The two reflection phases, \\(2\\rho\\approx-2\\pi\\), use up one whole turn, hence \\(n=0\\) means half a wavelength. The wave reaches about \\(1/\\kappa=0.63\\) into each barrier, so the well behaves as if it were not 1.5 wide, the distance between the inner faces, but about 2.76; half a wavelength is 2.59, within 7 % of it. The next paragraphs make this effective width precise.</p><p>Midway")
sub(181, "The 3D runs measure \\\\(\\\\tau\\\\) a third way, by", "The 3D runs give \\\\(\\\\tau\\\\) a third way, by")

line(189, "'  <p class=\"psec__lead\">Everything so far", r"""'  <p class="psec__lead">So far we have a tidy result that the figure seems to contradict: the pair should pass everything, yet most of the packet bounces back. The resolution is that everything so far was for a wave of one exact energy, and a real electron is a localised packet, a sum of waves of many energies. You can hear the same trade: a short tap on a drum has no clear pitch, a long held note on a violin has one. A short packet holds many energies, a long one nearly one, and only the part near the resonance gets the full passage.</p>',""")

line(202, "'  <p class=\"psec__lead\">Blow across", r"""'  <p class="psec__lead">We now move the barriers apart and predict where the resonance goes. Blow across the mouth of a bottle and feel it hum. Drink some, blow again, and the note is lower: the column of air is longer. A guitar string gives a higher note when you press it at a fret and make it shorter. A wave held between two ends has notes set by the distance between them, and the electron trapped between two barriers is such a wave. Hence a wider well should resonate at a lower energy.</p>',""")

line(218, "'  <p class=\"psec__lead\">A cup of hot tea", r"""'  <p class="psec__lead">What happens if we make the barriers taller or thicker? Think of water draining from a bathtub: a narrower drain empties the same tub more slowly, and the tub still loses a fixed share of what is left in each minute. The trapped electron drains through the barriers in the same way. A taller or thicker barrier is a narrower drain.</p>',""")

line(231, "'  <p class=\"psec__lead\">Hang two", r"""'  <p class="psec__lead">Now we add barriers, and something lovely happens: one sharp resonance turns into a whole band. Hang two identical pendulums side by side and join them with a soft spring. Alone, each swings at one frequency. Joined, and you can watch the motion pass from one to the other and back, the pair has two ways to swing: in step, and in opposition. The two frequencies are close but not equal. Three pendulums in a row have three ways, ten have ten, and a long row has so many, so close together, that they fill a whole range of frequencies.</p>',""")

sub(238, "(End of ★.) <b>What (23) says.</b> In plain words:", "(End of ★.) <b>What (23) says.</b>")
sub(238, "The reasons, for readers of the ★: the row passes the electron whole whenever a certain polynomial \\\\(U_{N-1}\\\\) of \\\\(\\\\xi\\\\) is zero, and that polynomial oscillates while \\\\(|\\\\xi|\\\\le1\\\\) and grows without bound outside. In detail: inside", "The reason is that the polynomial \\\\(U_{N-1}\\\\) oscillates while \\\\(|\\\\xi|\\\\le1\\\\) and grows without bound outside: inside")

line(252, "'  <p class=\"psec__lead\">The figure plays", r"""'  <p class="psec__lead">We now say where the pictures come from. The page computes nothing: it plays stored solutions of the three-dimensional equation (1), as a film projector plays a reel. They were made in two steps, and the second step exists because the first one was not good enough. A first batch computed every case on a grid, with the same method and grid as Fig. 14 of this site, <a href="schrodinger-sphere.html">A Wave Packet Meets a Sphere</a>, of which this figure is the continuation. A check against exact answers then showed that the grid had moved the resonances (section 11), and a correction replaced every run that failed the check by one computed without that error. We describe both, because the figure still shows the first-batch runs that passed.</p>',""")

sub(271, "the page checks each file’s SHA-256 as it arrives." if "’" in s[270] else "the page checks each file\\u2019s SHA-256 as it arrives.",
    "the page checks each file’s SHA-256 as it arrives, and a file that does not match is not drawn.")

line(281, "'  <p class=\"psec__lead\">The corrected runs", r"""'  <p class="psec__lead">Our first grid was wrong, and not by a little, and it is worth seeing how we know. The corrected runs put an exact answer beside every wall run (section 10). The first batch’s error can therefore be measured over all ' + v('c_w_n') + ' walls instead of guessed from one, and its cause found by changing one thing at a time.</p>',""")

line(297, "'  <p class=\"psec__lead\">Shrink the walls", r"""'  <p class="psec__lead">Here we reach what the one-dimensional theory cannot tell us, and only a computation can. Shrink the walls to discs of radius \\(R\\) on the flight axis (in this section \\(R\\) is a radius; the reflection coefficient does not appear). Picture the soft cloud of section 2 meeting a dinner plate in place of a fence: the middle of the cloud is stopped or seeps through, the rim of it simply flows past. The product of section 2 fails, and two new things happen, both visible in the figure.</p>',""")

sub(319, "Put the two barriers in a crystal and the effect becomes a component you can buy.", "Our last aim is a device. Put the two barriers in a crystal and the effect becomes a component you can buy, with a strange habit: turn up the voltage, and over one stretch the current goes down.")

line(369, "'  <p class=\"psec__lead\">Our picture is", r"""'  <p class="psec__lead">We end by saying plainly what we have left out. Our picture is one electron, in a perfect crystal, through fixed barriers, with no friction, like a marble on a perfectly smooth table. Each of these is an approximation worth naming.</p>',""")

open(P, 'w', encoding='utf-8').write('\n'.join(s))

# ---------- the page: texts only ----------
P = 'public/simulations/resonant-tunnelling.html'
h = open(P, encoding='utf-8').read()
def rep(old, new):
    global h
    assert h.count(old) == 1, (old[:70], h.count(old))
    h = h.replace(old, new)
rep("Every frame is from a full 3D solution of the Schrödinger equation, run on Kaggle's GPUs and stored. The page only plays the stored frames back.",
    "The frames are solutions of the Schrödinger equation in three dimensions, computed on Kaggle and stored: full 3D grid runs where they passed a check, exact formulas for the other walls, and runs that use the symmetry about the flight axis for the other discs and for the shells. The page only plays the stored frames back.")
rep("run.prof1d ? 'walls separate: the two must agree' :", "run.prof1d && run.rec.status !== 'rebuilt' ? 'walls separate: the two must agree' : run.prof1d ? 'rebuilt wall: both curves are the same exact solution' :")
rep("if (r.twin) txt +=", "if (r.twin && r.status !== 'rebuilt') txt +=")
rep("height of the sheet: the start peak is drawn at this height", "height of the sheet: how many times the run’s largest |ψ| is drawn at height 1")
rep("The barriers are glass solids at their true place; they do not move.", "The barriers are drawn as blocks as tall as their potential energy, at their true place in the plane; they do not move.")
open(P, 'w', encoding='utf-8').write(h)

P = 'public/scripts/catalog.js'
c = open(P, encoding='utf-8').read()
i = c.index("id: 'resonant-tunnelling'"); j = c.index("id: 'guinness-cart-control'")
e = c[i:j]
for old, new in [
    ("meets two thin barriers in three dimensions: two walls, two discs or two spherical shells.", "meets thin barriers in three dimensions: walls, discs or spherical shells, one to ten in a row."),
    ("115 runs of the full 3D Schrödinger equation on a 192 × 128 × 128 grid, computed on Kaggle GPUs and stored; the page only plays them.", "3,697 runs of the three-dimensional Schrödinger equation, computed on Kaggle and stored; the page only plays them."),
    ("two square barriers (walls, discs or spherical shells) of height 2 and thickness 1;", "one to ten square barriers (walls, discs or spherical shells), height 1.5 to 3, thickness 1 to 2;"),
    ("Strang split-step Fourier on Kaggle GPUs (tools/kaggle/resonant-tunnelling/rt3d.py), 115 runs stored with SHA-256, notebook, version and commit;", "Strang split-step Fourier on Kaggle GPUs, exact scattering states for walls and an axisymmetric reduction for discs and shells; 3,697 runs stored with SHA-256;"),
    ("barrier shape (walls, discs, shells); two or one; disc radius;", "barrier shape (walls, discs, shells); how many; radius; height, thickness and spacing; packet length; voltage;"),
]:
    assert e.count(old) == 1, old[:60]
    e = e.replace(old, new)
open(P, 'w', encoding='utf-8').write(c[:i] + e + c[j:])
