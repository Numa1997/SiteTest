# Film storyboard: "One line of a larger picture" (draft, 4 December 2026, for Numa's yes)

Made with the skill `explainer-film`; page `tools/fig13/gift/fractal-sheet.html`, MP4 rendered from it. Nothing built yet.

**What the viewer must leave with.** The kick map is not the whole story. Each kick has an energy. All the motions of one energy fill a
3-D space, and a strobe photograph turns that space into a flat sheet. The kicks of that energy are one line down the middle of the sheet,
its mirror line. The bands that stop dead in the kick map are islands on the sheet. The line runs along them, then leaves them.

**Words.** "Sheet" on screen (mathematicians say "leaf": the slices of a stack, like the pages of a book). "Strobe" for the Poincaré section.

**Numbers the film states, and where each comes from** (computed before building; each one gets a check in `FILM.checks()`):
- E = 91.06 J: the energy of border window 2's centre kick (9.9308, 7.6955), from K = (6/7)p₁² − (18/7)p₁p₂ + (24/7)p₂².
- The ellipse K = 91.06 J on the kick map, and the twelve example kicks on it: p₂ evenly spaced in ±7.79, p₁ from the energy.
- Each example's t\*: integrated in the page (RK4, the map's step), compared with the stored map.
- The sheet picture: `F_L1_sheet_E91_4k` (Kaggle run s1), shrunk to 1920 × 1080 by averaging in linear light, watch 319 s.
- Regular example: a start inside the big island (to be picked by computing: no parting within 958 s, dots on a closed curve).
  Chaotic example: a start in the sea (parts within 10 s, dots fill an area).
- Mirror check: run a kick forward 5 s and backward 5 s; the backward motion equals the forward one with angles flipped, to 1e-9.

| # | Kicker | Title | On screen, and what moves | Caption sentence | s | Readout |
|---|---|---|---|---|---|---|
| 1 | ONE PENDULUM | Four numbers tell its future | The pendulum, large. Four dials grow beside it: upper angle, lower angle, upper spin, lower spin. | Two angles say where the rods are, two spins say how they turn; these four numbers fix everything that follows. | 6 | θ₁ θ₂ p₁ p₂ = 0 0 0 0 |
| 2 | THE KICK | Our map starts from hanging still | Both angle dials pinned at zero. Two arrows strike the rods; the spin dials jump; a point appears on the kick map's axes. | Every kick starts with both rods hanging straight down, so only the two spins are free: one point on a flat map. | 7 | p₁ = 9.93, p₂ = 7.70 kg m²/s |
| 3 | THE TWIN | Colour is the time until a hair grows | A faint twin, upper rod turned 0.0001 rad, swings with it; they drift apart; the point takes the colour on the ice-green-yellow bar. | The twin starts a hair apart; the colour is the time until the hair has grown a thousandfold. | 10 | t\* = … s (computed) |
| 4 | EVERY KICK | The map we know | Points fill in, then the eye appears; the camera rests on it. | Done for every kick, this is the map of parting times we have been looking at. | 9 | 3840 × 2160 kicks |
| 5 | SAME ENERGY | Twelve kicks, one energy | Twelve pendulums in a row, each with its own kick; above each an energy bar, all the same height. On the map, their twelve points lie on one ellipse that lights up. | Different kicks can carry the same energy; on the map they all sit on one ellipse. | 10 | E = 91.06 J each |
| 6 | ENERGY IS KEPT | Moving, but on a fence | One of them swings for a while; its four dials change; its energy bar never moves. | As it swings, its four numbers change but its energy does not, so it can only roam where the energy allows. | 9 | E = 91.06 J, drift < 1e-9 J |
| 7 | A WIDER CROWD | Straight-hanging starts are rare | Many pendulums of the same energy, in every pose: rods bent, tilted, moving. Only a few, hanging straight, are lit. | Most states of this energy have the rods bent; our kicks are only the ones that start straight, one thin line of them. | 9 | 4 numbers − 1 rule = 3 free; kicks: 1 |
| 8 | A STROBE | Photograph it at one moment | One pendulum swings under a flashing lamp; at each flash the upper rod is straight down, and a dot marks the lower rod's angle and spin on a new sheet. The regular example's dots trace a closed loop. | Flash a lamp each time the upper rod passes the bottom; a steady motion leaves its dots on a closed loop. | 11 | flashes: n |
| 9 | A RESTLESS ONE | Dots everywhere | The chaotic example under the strobe; its dots spray over a wide patch. | A chaotic motion never repeats, so its dots spread over a whole region of the sheet. | 9 | flashes: n |
| 10 | THE SHEET | Colour every start on the sheet | Each point of the sheet is now a start; the computed 91 J sheet fades in, same colours as the map. | Start a pendulum from every point of the sheet, colour it by its parting time: this is everything of 91 J. | 9 | 3840 × 2160 starts, 95.9 % part within 319 s |
| 11 | OUR KICKS ON IT | The map's ellipse is the sheet's middle line | The lit ellipse from scene 5 lifts off the map, unrolls, and lands on the sheet's vertical centre line; the twelve pendulums travel with it. Colours match point for point. | At the flash our kicks have the lower rod straight too, so they all fall on the sheet's centre line, nowhere else. | 11 | same colour: …% (computed) |
| 12 | THE MIRROR | Played backwards, it is its own mirror | A kicked pendulum runs forward; beside it the same film runs backwards and flipped left to right; they match. The sheet folds about its centre line and the islands match. | A motion that starts hanging straight, run backwards, is its own mirror image; so the sheet is symmetric about our line. | 10 | mirror error 1e-9 rad |
| 13 | AN ISLAND ON THE LINE | Calm water along the middle | Camera into the sheet: the thin black island lying on the centre line, its green fringe, and the band of filaments that cuts across it. | Calm motions gather in islands; one lies right along our line, and a band of restless motion cuts through it. | 9 | island width … rad |
| 14 | THE CUTOFF | Why the black stops dead | Split screen: left, walking along the map's band, the black ends abruptly; right, the same walk on the sheet's line, the island bends away to the sides. | Our line runs along the island, then leaves it where the band crosses; the island goes on, but off our line. | 10 | — |
| 15 | A STACK OF SHEETS | One sheet for every energy | Sheets for several energies stack up like pages; a plane passes through all their centre lines: that plane is the kick map. | Each energy has its own sheet; our map is the plane through all their middle lines, one thin slice of the whole. | 10 | sheets: 91 J (computed) and drawn outlines |
| 16 | BACK | Same map, now in place | Return to the eye, now with a faint ghost of the sheet behind one ellipse. | Nothing in the map changed; we now know it is the mirror line of a much larger picture. | 8 | — |

Total about 147 s, 16 scenes (a little over the usual 130 s; scenes 6 and 9 can be cut if it drags).

**What has to be computed first:** the twelve example kicks and their t\*; the regular and chaotic strobe examples (CPU, minutes);
the mirror check; the sheet shrunk for the film. Scene 15 shows only one computed sheet (91 J). Two more sheets, at about 60 J and 150 J,
would make the stack real: about 1,000 to 2,000 s of GPU time each, or CPU at 480 × 270 in about 10 minutes each. Otherwise they are
drawn as outlines and labelled as not computed.
