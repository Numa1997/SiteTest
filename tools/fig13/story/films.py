"""Fig. 13 story: the films and stations shown in place, with what each shows and what to watch for.

Read by tools/fig13/story_build.py. Every word here is page text (HTML, KaTeX allowed), so the German and Arabic pages can translate it.
The descriptions were written from each film's own stills (tools/fig13/book/short/stills.cjs, three frames per film) and its captions;
numbers are the ones the films print on screen. Films 1 to 13 are drawn live in the browser by fig13/gallery.html?only=1&part=N;
films 13 to 15 also exist as recordings in R2 (13 and 14 sit in chapters 17 and 15, 15 at the top of the page).
"""

# number: (title, length, shape 'tall' or 'wide', what it shows, what to watch for)
FILMS = {
    1: ('For رِيمْ: two words written by turning arrows', '1:28', 'tall',
        '640 arrows, each turning at its own steady rate and joined tip to tail, write a name, رِيمْ (Rim), and then فَرَاشَتُكِ, "your '
        'butterfly". The same 640 arrows, with other lengths and other starting angles, then draw the butterfly of chapter 13. Beside it '
        'the tip\'s height runs against time, and below it the tip\'s sideways position, both joined to the drawing by straight lines.',
        'Any closed drawing, handwriting or the pendulum\'s, is a sum of steady rotations (a Fourier series): the arrows are its terms. '
        'In the butterfly the upper rod only swings, out to ±157° and never over the top, while the lower rod whirls round 24 times; '
        'each time the arm is straight, a petal points along the upper rod. The film writes the strike\'s energy as 390.8 J, counted '
        'from the pin; this story counts from both rods hanging still and gets 410.4 J for the same strike (the two zeros differ by 19.6 J).'),
    2: ('The butterfly built by hand from its two waves', '1:05', 'tall',
        'Two plots of one motion and a ruler. Top left: the height of the tip against time. Bottom right: its sideways position against '
        'time, turned upright. A 45° mirror line carries each instant from one time axis to the other. A level line from the height and an '
        'upright line from the sideways position cross at one point. First for a wheel, then for the butterfly strike '
        '\\(p = (3.557, 12.211)\\) kg·m²/s.',
        'The crossing always lands exactly on the tip of the real pendulum, drawn in the top right panel. Nothing is added but straight '
        'lines from the two plots; one lap of crossings is the whole butterfly (chapter 11.2, where the tip is).'),
    3: ('The catch: out of chaos, onto the butterfly', '0:30', 'tall',
        'A motor at the top pin takes a pendulum that tumbles in chaos and puts it on the butterfly, in five phases named at the bottom: '
        'chaos, pump and steer, wait, catch and hold, let go. The readouts give the motor\'s torque against its limit of 60 N·m, the '
        'pendulum\'s energy against the butterfly\'s 410.4 J, and the distance from the butterfly.',
        'In "pump" the motor pushes in step with the upper rod and raises the energy towards 410.4 J. In "catch" the distance falls to '
        'about 0.0001 and the corrections shrink to almost nothing. After "let go" the motor is off, and the pen keeps drawing the '
        'butterfly by itself for a while (chapter 14).'),
    4: ('The dive: from the sheet into one cell', '0:52', 'tall',
        'The sheet of the figure above, a 10 × 10 grid of tip drawings over the glow. The camera dives into the cell struck with '
        '\\(p = (3.557, 12.211)\\) kg·m²/s. There a long exposure of the tip grows, slowed to a quarter of real speed, until one full lap '
        'of light, 2.66 s, has drawn the butterfly.',
        'The inset at the top right draws the momenta \\((p_1, p_2)\\) of the same motion with the same exposure: there it draws no '
        'butterfly at all. The butterfly belongs to the tip, the place on the sheet to the strike (chapter 2.3).'),
    5: ('One motion, six pictures', '1:27', 'tall',
        'The butterfly pendulum and five more pictures of its single motion, driven by one clock: the pendulum; the height of the tip '
        'against time, \\(h = -l(\\cos\\theta_1 + \\cos\\theta_2)\\); the paper of that wave turned by 90°; the fold clock, the elbow\'s '
        'bend \\(\\Delta = \\theta_1 - \\theta_2\\) as a hand on a dial; the bell above the floor; and the butterfly. Each new picture joins '
        'on the next swing.',
        'Every picture is the same 2.66 s lap read another way: count the dips of the height wave (one for every petal), the turns of the '
        'fold clock and the petals of the butterfly, and they agree. Film 6 is the same film laid out for a wide screen.'),
    6: ('One motion, six pictures, wide', '1:27', 'wide', '', ''),
    7: ('Turning the paper: a wheel', '0:28', 'wide',
        'A point on a wheel of radius 2 m turns three times in 6 s. Its height against time is a sine wave. Then the paper with the wave '
        'on it is turned, by an angle \\(\\varphi\\) from 0° to 90°, about the vertical, and seen from the side: the screen shows '
        '\\((r\\cos\\varphi + x\\sin\\varphi,\\ h)\\).',
        'At \\(\\varphi = 90^\\circ\\) the sine wave has become the circle again. A wave against time and a path in a plane are the same '
        'motion seen from two sides; the next film does it for the pendulum.'),
    8: ('Turning the paper: the butterfly', '0:33', 'wide',
        'The same turn of the paper for the butterfly pendulum: the height of its tip against time, \\(h(t) = -l(\\cos\\theta_1 + '
        '\\cos\\theta_2)\\), turned from 0° to 90°.',
        'The height dips towards the pivot once for every petal. As the paper turns past about 85°, the wave closes into the butterfly.'),
    9: ('The bell above the floor', '0:30', 'wide',
        'A picture in three dimensions. On the floor: the tip\'s path, the butterfly, written as \\(r(\\cos\\psi, \\sin\\psi)\\) with '
        '\\(r = 2l\\cos(\\Delta/2)\\) and \\(\\psi = (\\theta_1 + \\theta_2)/2\\). Upwards, the third axis: half the elbow\'s bend, '
        '\\(\\Delta/2\\), an angle (in radians), higher means more bent. The same path lifted to that height draws a bell. Colour does not '
        'measure height: the newest part of the path is bright and older parts fade.',
        'The petals are counted at the bottom left, up to 24, and the wings sit at ±135.6°. Where the arm is straight the bell touches the '
        'floor\'s rim; where the elbow folds, the path climbs (§13.4, why 24 lobes).'),
    10: ('Why the map is an eye, and how it is straightened', '2:10', 'tall',
         'One strike becomes one point of the sheet: across \\(p_1\\), the push on the upper rod; up \\(p_2\\), the push on the lower rod. '
         'A twin started a ten-thousandth of a radian off decides its colour. Then every strike: the dark pupil, the bright iris where '
         'strike and gravity are a match, and the exact shear, stretch and turn that make the eye stand upright, and back.',
         'Two ellipses: the white one, 39.2 J, where both rods can just stand up, and the dashed one, 196 J, five times that. At the end, '
         'on the straightened axes (spin across, fold up), the energy is \\(K = X^2 + Y^2\\), the equal-energy curves are circles, and the '
         'two lashes cross at exactly 60° (chapters 6 to 9).'),
    11: ('Spin and fold in a real pendulum', '1:57', 'tall',
         'What the straight axes mean for real rods. With gravity off (the air-hockey table of chapter 9), push only the lower rod, '
         '\\(p = (0, 1)\\) kg·m²/s: the upper rod turns backwards, \\(\\omega = (-2.57, 6.86)\\) rad/s. Then the strike (3.03, 4.03) split '
         'into spin and fold, and finally a machine with nothing to shear.',
         'The bars: spin 9.3 J plus fold 22.8 J make the total 32.2 J, the energies simply add. In the last scene the lower rod hangs at its '
         'middle, gravity cannot turn it, the rods no longer drag each other, and the twins stay together (chapters 7 and 8).'),
    12: ('The eye, derived step by step', '7:25', 'tall',
         'From the Lagrangian with gravity to the 60° lines in 48 steps and seven parts, each step with its picture and its equation: '
         'the rods, their energies, gravity, the strike, the lean of 22.5° with axes 3.49 : 1, the straight axes and the lashes. The same '
         'derivation as lecture notes, 17 pages: <a href="fig13/straightening-derivation.pdf">PDF</a>.',
         'It is a summary of chapters 1 to 9 in one sitting. Stop it at any step: the step number (for example "25 / 48, how much it leans") '
         'tells you where you are, and the equation at the bottom is the one the chapter derives.'),
}
# where each film block sits: (chapter, part, 'end') -> films, in order; [5, 6] is one block with a second button for the wide version
FILM_PLACES = {('2', '2.3'): [[4]], ('6', '6.1'): [[10]], ('8', '8.1'): [[11]], ('9', '9.1'): [[12]],
               ('11', '11.1'): [[2], [5, 6], [7], [8]], ('13', '13.1'): [[1], [9]], ('14', '14.1'): [[3]]}

# recorded films already in the chapters: a short "what to watch for" after them
WATCH_14 = ('<div class="story-watch"><p><b>What to watch for.</b> The kick is one strike from hanging still; its point lights up on the map at '
            'the moment its twin parts. Early points are yellow, late ones dark red, and points still black have not parted yet. The "book" '
            'is the pile of strobe pages of chapter 4.4: calm motions stay on smooth curves, chaotic ones spray dots. The map fills fast '
            'between 3 s and 10 s and hardly at all after 100 s (Figure 15.1).</p></div>')
WATCH_13 = ('<div class="story-watch"><p><b>What to watch for.</b> Scene 9, "where the point may be": freeze the pose, and the momenta '
            'that keep the energy fixed form an ellipse that breathes as the pose moves. Scene 21, "two islands": two steady spins, the lower '
            'rod forward on the top island and backwards on the bottom one. Scene 34, "domes and saddles": on dome-like ground (blue) straight '
            'lines lean together and the motion stays calm; on saddle-like ground (red) they lean apart. The same film plays drawn live in '
            'your browser: <a href="fig13/gallery.html?part=13">Film 13, live</a>.</p></div>')

STATION_TEXT = {
    'shapes': ('<div class="story-try"><p><b>The bars.</b> μ, the lower rod\'s mass over the upper rod\'s, and λ, its length over the upper '
               'rod\'s, each from 1/4 to 4. The small square moves both at once. The four buttons walk a line by themselves: the length only, '
               'the mass only, both together, and a short heavy rod becoming a long light one (μλ = 1). The map is the parting-time map for '
               'that shape: across the spin, up the fold, yellow where twins part first, black where they have not parted in 31.9 s.</p>'
               '<p><b>Try this.</b> Each time, read the angle of the lashes from pure spin (the horizontal axis); chapter 10.7 gives it for '
               'any rods. (1) μ = λ = 1, the equal rods: 60.0°. (2) μ = 1, λ = 1/4, a short lower rod: the lashes close in to 33.9°. '
               '(3) μ = 1, λ = 4, a long lower rod: back to exactly 60°, a different shape with the same angle. (4) μ = 4, λ = 2: 72.1°, '
               'the widest in the table of chapter 10.7. (5) Press "short heavy → long light" and compare how much parts with Figure 10.1. '
               'Dots on the bars mark the shapes that were computed; between them the picture is a blend of the nearest four.</p></div>'),
    'butterfly': ('<div class="story-try"><p><b>The controls.</b> "What moves": a wheel, or the butterfly pendulum. "Turning the paper": by '
                  'itself, or by hand with the bar φ, the turn of the paper from 0° to 90°. Run, pause and restart the motion.</p>'
                  '<p><b>Try this.</b> (1) The wheel, turn by hand: at φ = 0 you see a sine wave, at 90° the circle. (2) The butterfly pendulum, '
                  'turn by itself: count the dips of the height wave, one for each petal. (3) Stop at φ = 45°: the picture is half wave, half '
                  'path, the same motion seen at a slant.</p></div>'),
    'hunt': ('<div class="story-try"><p><b>The controls.</b> The garden: every tile is one closed drawing found by Newton\'s method (chapter '
             '12.3); tap one to put it on the bench. The bench: one pendulum, its tip as a long exposure, with the bars \\(p_1\\) and \\(p_2\\) '
             '(the strike, in kg·m²/s) and the time scale. Tap the small sheet to choose any strike.</p>'
             '<p><b>Try this.</b> (1) Put a rotating orbit from the garden on the bench and watch the readouts "mean lobe step δ" and '
             '"δ / 2π, mod 1": a drawing of \\(k\\) lobes closes when δ/2π is a fraction \\(q/k\\) (11.4). (2) Move \\(p_2\\) a little: the '
             'fraction is lost and the lobes creep round. (3) Choose a strike in the bright iris and compare its lobes with a calm one.</p></div>'),
    'catch': ('<div class="story-try"><p><b>The controls.</b> Drag the pendulum anywhere and let go: it tumbles freely. "Choose a pattern" '
              'offers ten rotating orbits and four butterflies; a tap starts the motor at the top pin. "Random chaos" and "Choose a strike" '
              'start it somewhere new; "Let go" switches the motor off.</p>'
              '<p><b>Try this.</b> (1) Throw it hard, wait until it tumbles, then ask for a rotating orbit: half of all tries are caught '
              'within 3 to 6 s. (2) Ask for a butterfly: it takes longer, about 20 s. (3) While it draws one pattern, ask for another: the motor moves it across. (4) Let go and watch how long the pattern '
              'lasts on its own.</p></div>'),
    'eye-live': ('<div class="story-try"><p><b>The controls.</b> Pause, restart from 0 s, and three speeds: real time, 10× and 100× faster '
                 '(at 100× the hour takes 39 s). The picture is the stored parting time of each point; nothing is computed while it plays.</p>'
                 '<p><b>Try this.</b> (1) Play at 100×: the first points light up yellow within seconds, then the lighting slows to a '
                 'trickle. (2) By the end of the hour about 17 % of the 823 471 points have parted (chapter 20.5); the calm far field and '
                 'the islands stay black. (3) Pause late and compare with Figure 20.3, the shorter watch.</p></div>'),
}

# the opening of each part: a title, a sentence, and the plain-words blocks that open it (old Acts I-III, no equations)
PART_OPEN = {
    '0': ('I', 'Foundations', 'The machine, the strike that starts it, and the language of the rest: energy, momenta, phase space.', []),
    '5': ('II', 'Twins and the eye', 'How to tell order from chaos with a twin pendulum, why the map is an eye, why it leans, and how to '
          'read it straight. The part opens with the plain story, no equations, and its live pictures; the chapters then derive it.',
          ['act-1.html', 'act-2.html']),
    '9': ('III', 'Hard strikes, other rods, the tip', 'Why the lashes stand at 60°, what other rods do to the map, and what the tip '
          'draws. Again the plain story first.', ['act-3.html']),
    '12': ('IV', 'Closed orbits, the butterfly, the catch', 'The rare strikes whose drawing closes, the most famous of them, and a motor '
           'that catches a chaotic pendulum onto it.', []),
    '15': ('V', 'The parting time', 'Watching longer: a clock instead of a verdict, the strikes among all motions, and why calm motions '
           'stay calm.', []),
    '18': ('VI', 'High energy, the border, the long watch', 'The four trunks of hard strikes, a fractal border, the disc map watched for '
           'an hour, and what this story cannot claim.', []),
    'A': ('', 'Appendices', 'How the page computes, the register from equation to screen, and the sources.', []),
}


# one plain line at the top of every chapter: what the reader gets from it (shown under the chapter title)
CH_PURPOSE = {
    '0': 'Read this first: what the picture is, how to use the page, and the plan of the story.',
    '1': 'Meet the machine: two rods on a pin, their energy, and the equations that move them.',
    '2': 'What a strike is, and how a whole sheet of strikes becomes one picture.',
    '3': 'What the pendulum does for small swings, where nothing is chaotic yet.',
    '4': 'The map of all motions of a pendulum (phase space), in one chapter.',
    '5': 'How to tell order from chaos: start a twin a hair away and time the moment they part.',
    '6': 'Why the map of strikes looks like an eye, with a dark pupil and a bright iris.',
    '7': 'Why the eye leans to one side, and how to measure the lean.',
    '8': 'Turn the eye upright with two new axes, spin and fold, where energies simply add.',
    '9': 'Switch gravity off, and the dark streaks stand at exactly 60°.',
    '10': 'Change the rods: only two numbers matter, the mass ratio and the length ratio.',
    '11': 'What the tip of the pendulum draws: rosettes, petals, the wave and the bell.',
    '12': 'The rare strikes whose drawing closes on itself, and whether they are stable.',
    '13': 'The most famous closed drawing: the butterfly, and why it has 24 lobes.',
    '14': 'A motor at the top pin catches a tumbling pendulum onto the butterfly.',
    '15': 'The parting time drawn as a map: a clock instead of a yes-or-no verdict.',
    '16': 'Where the strikes we watch sit among all possible motions of the pendulum.',
    '17': 'Why calm motions stay calm: a ruler for the pendulum.',
    '18': 'At high energy the hard strikes line up on four trunks.',
    '19': 'Zoom into the border of the eye: a fractal that looks straight.',
    '20': 'Watch the disc map for an hour of pendulum time.',
    '21': 'What this story cannot claim, and what is still open.',
    'A': 'How the page computes every number and picture it shows.',
    'B': 'The register from each equation to the code line and the pixel on screen.',
    'C': 'The sources used, and how far each was checked.',
    'D': 'How the long computations were run on Kaggle GPUs, step by step.',
}
