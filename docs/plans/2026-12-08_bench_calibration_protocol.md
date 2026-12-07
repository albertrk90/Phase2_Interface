# Bench calibration protocol: RegoLight brick (8 Dec 2026)

**Purpose:** replace the twin's UNCALIBRATED physics values with measured ones, and check the twin against the real brick in a real seat.

**Time:** about 1½–2 hours at the bench, plus printing beforehand.

**Scope:** RegoLight only. Lunar Lantern comes later.

**Safety:** no robot motion. Section F reads the gripper's existing settings only.

## What the twin needs, and which test gives it

| Twin value (`physics_offline.PARAMS`) | Now | Test | Why it matters |
|---|---|---|---|
| `friction_tpu_pla` (brick on formwork; also the PLA fingertips) | 0.6, guessed | B | Whether an offset brick slides into its seat or sticks |
| `friction_tpu_tpu` (brick on brick) | 0.8, guessed | C | Whether a brick drags its neighbours (propagation) |
| `contact_timeconst_s`, `contact_dampratio` (softness, bounce) | 0.004 s, 1.0 (no bounce), guessed | D | How a released brick lands and settles |
| `brick_mass_g` | 59 g, measured on one brick | A | Whether the spread between prints matters (the twin's mass variants) |
| Overall check (no single value) | n/a | E | Does the real brick do what the twin predicts for the same offset? |
| `grip_force_N`, `finger_speed_mm_s` | 60 N, 100 mm/s, guessed | F | How the pick behaves |

**Not covered in this session:** twist friction (`torsional_friction`) and the release velocity. Both are optional, if time is left over.

## Before the session (printing, about 2–3 hours unattended)

1. **Print 2 more TPU RegoLight bricks** with exactly the same material, slicer profile and infill (3 %) as the existing TPU brick. That gives 3 in all. Label them T1 (the existing one), T2 and T3 with a marker on one face.
2. **Print one flat PLA test plate,** about 150 × 80 × 3 mm.
   - Use the same PLA, layer height and top-surface settings as the formwork, so its surface feels like the formwork's.
   - Use the plate's **top** (last-printed) surface for the tests, not the bed side.
3. **Leave the old PLA brick prints out of these tests.** They are the wrong material, though one is handy as a dummy to practise the release in E.
4. **Clean the plate and bricks** with a dry cloth and handle them as little as possible: skin oil changes friction. Don't use any lubricant or solvent.

## A. Mass (5 min)

- Weigh T1, T2 and T3 three times each, to the scale's resolution.
- Note the scale's resolution.

| Brick | Weighing 1 (g) | 2 (g) | 3 (g) |
|---|---|---|---|
| T1 | | | |
| T2 | | | |
| T3 | | | |

## B. Brick on PLA: incline test (25 min)

**Setup:**
- Put the PLA plate on a stiff board, such as a book or a shelf, that you can tilt slowly from one end.
- Lay the phone flat on the board next to the plate, with the level app showing the angle.
- Set the phone to record video if you can. Then the angle at the moment of slipping can be read off afterwards.

**Which way to face the brick:** each face is a rhombus.
- Point the face's **long diagonal straight down the slope.**
- In that orientation the brick only tips over above 45°.
- Across an edge it can tip from about 30°, which is in the range we're measuring.

**Steps:**
1. Rest the brick on one face, in the centre of the plate, oriented as above.
2. Tilt slowly, about 1° per second.
3. **Static angle:** note the angle when the brick starts to move.
4. **Did it slide or tip?** Note which.
5. **Sliding angle:** lower the slope to about 5° under the static angle. Give the brick a tiny nudge down the slope.
   - If it stops, raise the slope by 1° and nudge again.
   - The **sliding angle** is the lowest angle at which a nudged brick keeps sliding the length of the plate.
6. **Repeats:**
   - 5 repeats on each of 3 different faces, with each face numbered and noted;
   - do this on T1 and on one new brick;
   - wipe the plate between faces.

**If it tips before sliding** (static angle at or near 45°, brick rolls over), use the **drag test** instead:
1. Tie a thread around the lowest part of the brick, close to the plate.
2. Lead the thread horizontally over the edge of the table to a small cup.
3. Add coins slowly until the brick starts to move.
4. Weigh cup + coins. Static friction = (cup + coins mass) ÷ (brick mass).

| Brick | Face | Repeat | Static angle (°) | Slid or tipped | Sliding angle (°) |
|---|---|---|---|---|---|
| T1 | 1 | 1 | | | |
| … | | | | | |

**I'll work out:** friction = tan(angle).
- MuJoCo uses one coefficient, so the twin takes the sliding value.
- The static value is kept as the upper end of the variant range.

## C. Brick on brick: incline test (15 min)

- Fix one TPU brick to the tilting board, a flat face up, with double-sided tape or a little Blu Tack under it.
- Rest a second TPU brick on it **face to face**, faces aligned, long diagonal down the slope.
- Repeat B's steps 2–5 for each of 3 face pairs, 5 repeats each.
- Swap which brick is on top once.

The faces have finger sockets, so note whether the top brick catches on a socket edge. "Catches" is a useful result in its own right.

| Bottom / top brick | Faces | Repeat | Static angle (°) | Slid / tipped / caught | Sliding angle (°) |
|---|---|---|---|---|---|
| | | | | | |

## D. Drop and settle on PLA (25 min)

**What it tells us:** how bouncy and how soft the brick is on landing. The twin currently assumes no bounce at all.

**Setup:**
- Plate flat on the table.
- A ruler standing upright behind the drop point.
- Phone at plate height, 30–50 cm away, recording **slow motion** (240 fps if available), side-on.

**Steps:**
1. Hold the brick by two opposite upper faces, like the gripper does, with its lowest face parallel to the plate.
2. Hold it at the release height, measured from the plate to the brick's lowest point.
3. Open your fingers **sideways and quickly** so you don't push the brick. Practise with a PLA dummy first.
4. Repeat 5 times at each of three heights: **10 mm, 20 mm and 40 mm.** Use T1 and one new brick.

**From the video, note:**
- whether it bounced, and how high (mm, against the ruler);
- the number of bounces;
- whether it slid, turned or rolled on landing;
- the time from first touch to fully still. Count frames: at 240 fps, 1 frame ≈ 4 ms.

| Brick | Height (mm) | Repeat | Bounce height (mm) | Bounces | Slid / turned / rolled | Time to still (s) |
|---|---|---|---|---|---|---|
| | | | | | | |

**I'll fit** `contact_timeconst_s` and `contact_dampratio` by running the same drops in MuJoCo and matching bounce and settle time.

**Keep the videos;** they're the best evidence for the thesis.

## E. The real seat: does the twin predict it? (20 min)

**What it is:** a validation test, not a calibration. It uses the real formwork, mounted the way it sits on the build plate (same orientation, level).

**Setup:**
- Choose one seat that matches a twin placement. Tell me which one, and I'll give you the twin's predictions for the same offsets afterwards; you won't see them beforehand.
- Mark the seat's centre on the formwork with a thin line of tape.
- Mark offsets of **10 mm and 20 mm** along the rail, on both sides.

**Steps:**
1. Hold the brick as in D, in its planned orientation for that seat, centred over a mark.
2. Bring it down until its lowest point is about **5 mm** above where it would touch, then release sideways and quickly as in D.
3. Do 5 repeats at each offset: **0, +10, −10, +20 and −20 mm** along the rail. That's 25 drops, with video for each.
4. After each drop, before touching anything, note the outcome:
   - **seated:** fully in the seat, sitting flat;
   - **off but resting:** stable but not seated; measure with calipers how far its centre is from the seat-centre tape, and judge the tilt by eye;
   - **fell off.**

| Offset (mm) | Repeat | Outcome | Distance from centre (mm) | Tilt (by eye) | Notes |
|---|---|---|---|---|---|
| 0 | 1 | | | | |
| … | | | | | |

**I'll compare** these with the twin's single-placement results for the same seat and offsets. The comparison will also show whether the twin's seated / tolerable boundaries (5 mm / 10 mm) make sense for the real brick.

## F. Gripper settings: read only (5 min)

**Do not move the robot, run a program, or change any setting.** From the gripper's existing configuration, or the taught RegoLight program on the pendant or in the software, note the following as they're already set:
- the gripper model (the twin assumes Robotiq 2F-140);
- grip **force** setting (%, or N if shown);
- finger **speed** setting (%, or mm/s if shown);
- **open** and **close** positions used for the RegoLight pick (mm or %).

A photo of the settings screen is enough.

## After the session

Send me:
- the filled tables, or photos of them;
- the videos from D and E;
- the seat used in E;
- the photo of the gripper settings.

**What I'll do with them:**
1. Set the measured values in the twin, with status MEASURED and their spread.
2. Narrow the variant ranges to the measured spread. The current ±25 % friction guesses are wider than they need to be.
3. Fit the contact softness from D.
4. Report the twin-versus-real comparison from E.

This feeds the rerun after the 8 Dec bug fix. If the measurements come in before the rerun starts, the rerun should use them.
