# Twin physics: decisions before building (4 Dec 2026, DRAFT for the researcher)

Inputs:
- Methodology V18 (27 Nov), especially §1.2–1.4, 2.1.1, 2.1.4, 2.2.5–2.2.7, 2.3.3–2.3.4, 2.4.3.1–2.4.3.3, 3.3.1 and 4.2–4.3;
- the ChatGPT brief (4 Dec);
- the read-only survey of the twin on `albert-phase2-alpha`;
- the researcher's notes:
  - main data on the twin (24 participants), then 4–5 participants on the real robot;
  - keep everything as realistic as possible;
  - elements are 3D-printed TPU, and spares exist;
  - lunar gravity is an idea to consider.

Status of each item: **proposed** (my recommendation, awaiting the researcher's decision) or **decided**.

## 0. Researcher decisions (4 Dec, later)
- **P1 accepted:** the twin's verified state is the scoring ground truth; physical correspondence is a separate, reported question. V18 §2.2.7 and §2.4.3.1 to be reworded.
- **P5:** left to Claude. Adopted: if only the seat is compromised, place anyway and let contact decide (recorded as consequential or obstructed); if the approach path is blocked, stop and raise a facilitator task (recorded as obstructed or failed).
- **P10 accepted:** physics keeps running during the SAGAT mask.
- **P11 accepted:** Earth gravity for the participant study; lunar gravity as an exploratory RQ1a sweep.
- **P14:** no fixed time limit ("as much time as we need"), so the fuller validation in P8 is in scope.
- **Materials:** formwork PLA; elements TPU, probably "TPU 85" (most likely Shore 85A, to be confirmed from the filament label), 3% coarse infill. The Lantern frame/pocket material is to be confirmed.
- **The first-contact jump and the snap-back were temporary development measures:** both go.
- The researcher wants to go through C1-C7 and P1-P14 item by item to accept or overrule them.

## 0b. Item-by-item review (researcher, 4 Dec, evening)
- **C1 accepted.**
  - The Lantern frame is PLA. The Lantern plates are not printed yet; they will be TPU, and the TPU grade is still open, since none has been bought.
  - RegoLight bricks: TPU "85" (probably 85A), 3% coarse infill.
- **C2 and C3 accepted:** the snap-back and the first-contact jump were temporary.
- **C4 accepted** (via P1).
- **C5:** the researcher will write the twin-study procedure later. The twin study probably needs only ONE facilitator; the researcher will play both roles (A and B consoles). Possible later simplification: a single facilitator console.
- **C6 accepted:** no rotational errors and no rotation nudges; Retry is gone for good. V18 to be updated.
- **C7 accepted** (handled by P9).
- **P2, P3, P7, P9, P12 and P13 accepted.**
- **P4 extended (researcher):** physics should also cover pickup and carrying, to show the gripper-element interaction, if the complexity is reasonable. Proposed hybrid:
  - physics runs while the fingers close at the pick, so the element can shift and seat in the grip, and the realised grasp offset is kept;
  - once the grip is confirmed, the element rides on a fixed constraint at that realised offset during transport (the carried element and the fingers still collide with the scene);
  - at release the constraint is removed and full physics takes over.

  A fully friction-held carry is avoided: in simulators it tends to slip and jitter, and an unplanned drop in the twin would be an artefact, not a study event.
- **P6:** left to Claude. Adopted as proposed (live physics in sessions; offline for RQ1a, sweeps and pre-keying the freeze).
- **P8:** the bench work cannot happen today. The physics starts with literature parameters for TPU and PLA, clearly marked UNCALIBRATED; outcomes stay provisional until the bench calibration.

## 0c. First build step: offline release of one RegoLight brick (4 Dec, late)
- **Engine: MuJoCo 4.1.0, not PyBullet.** PyBullet has no Windows wheel for Python 3.12, and this machine has no C++ compiler to build it. MuJoCo was the alternative named in P2. It is deterministic (two runs gave identical trajectories) and has a no-slip solver for resting contacts.
- **Installs (twin venv only):** mujoco, trimesh, coacd, scipy, shapely and pillow, plus their dependencies. The before and after package lists were compared; numpy is unchanged.
- **Code:** `digital_twin/Albert/phase2/physics_offline.py` on `albert-phase2-alpha`, committed locally (2820dc4), not pushed. It is not imported by the trial host, so the live twin is unchanged. Outputs go under `Albert/phase2/runs/physics_offline/`, which git ignores.
- **Collision model:**
  - The formwork's side walls are split into convex pieces by CoACD; their hulls are within about 2% of the real volume.
  - The base cannot be split that way: CoACD filled the valleys between the teeth, so the seated bricks started up to 20 mm inside the formwork and the first run blew apart. The base is therefore cut along its own structure into convex parts: the plate, the sloped ridge and one piece per half-brick tooth.
  - With that cut, the worst starting overlap is 0.76 mm. This is the same as the twin manifest's own recorded seat overlaps (up to 0.79 mm).
  - During 0.5 s of settling before the release, the seated bricks move at most 1.2 mm.
- **Case: P05 of schedule entry P01/C/T1** (−20 mm along the rail, +40 mm across, medium band). The brick is let go at rest from the twin's prescribed release pose (the error, lifted until clear).

  | | along (mm) | across (mm) | up (mm) | tilt (°) |
  |---|---|---|---|---|
  | release pose | −20 | 40 | 56.5 | 0 |
  | today's scripted rest (first contact) | −20 | 40 | 55.5 | 0 |
  | **physics rest (Earth)** | 9.5 | 25.3 | 9.1 | 11.3 |
  | physics rest (lunar, 1.62 m/s²) | 3.0 | 20.0 | 8.3 | 16.9 |

  - Earth: the brick slides off its perch into the gap within 0.37 s and comes to rest 27 mm from its seat, tilted 11°. That is 57 mm from where the scripted rule leaves it, and no neighbour moves.
  - At the end of the 1 s observation interval it is still (0.02 mm/s).
  - Lunar gravity: it is still moving at 1 s (22 mm/s) and comes to rest at 1.6 s. This matters for set 6 and the observation interval. (With the earlier estimated 72.6 g it rested at 3.5 s: under lunar gravity the settling time is sensitive to the parameters.)
- **Sensitivity to the uncalibrated friction** (TPU on PLA 0.4/0.6/0.8 × TPU on TPU 0.6/0.8/1.0):
  - for TPU on PLA of 0.4–0.6, the rest pose is stable (along 6–10 mm, across 22–25 mm, tilt 9–11°);
  - at 0.7 it ends tilted 23–65° (at 0.7/0.6 it slides on to 53 mm from its seat), and it nudges P02 by up to 0.7 mm;
  - at 0.8 it ends tilted 47–61°.

  So this case sits near a threshold. This is the knife-edge problem the robustness sweeps (P3/P9) are meant to catch, and it is a strong reason for the bench friction test (P8).
- **Rest rule:** over 0.3 s, the centre moves less than 0.3 mm and the brick turns less than 0.2°. Soft contacts made the brick creep (0.37° over 2.3 s); the no-slip solver (5 iterations) cuts this to 0.01°, at about 40% more run time.
- **Parameters, all UNCALIBRATED:**
  - brick mass: **MEASURED, 59 g** (researcher, 4 Dec; the earlier estimate was 72.6 g). Its inertia is still that of a uniform solid (UNCALIBRATED). Re-running with 59 g left the Earth result unchanged to within 0.2 mm and 0.1°.
  - friction: TPU on PLA 0.6, TPU on TPU 0.8;
  - contact time constant: 4 ms, critically damped (no bounce).
- **Gripper fingers (4 Dec, later; twin commit c2879a4, local):** `physics_gripper.py`, used through `physics_offline.py --fingers`.
  - It is the twin's own tool: the custom-finger 2F-140 GLB and the viewer's parallel four-bar, in the same TCP frame. The custom finger, the stock fingertip and the knuckles are concave, so they are split into convex pieces (cached).
  - One torque-limited motor drives both fingers through a coupling, as on the real gripper. So the fingers close until they touch the brick, centre it, and squeeze with a bounded force. They do not go to the commanded opening regardless.
  - The sequence at the release pose: close from 140 to the taught 90 mm with the brick held by the carry weld → weld off, so finger friction alone holds the brick for 0.3 s → open to 140 mm → retreat 250 mm straight up.
  - **The custom finger is PLA** (researcher, 4 Dec), so finger-on-brick contact uses the same TPU-on-PLA friction as the brick on the formwork.
  - **UNCALIBRATED:** grip force 60 N per finger, finger speed 100 mm/s, retreat speed 0.1 m/s.
  - **Results:**
    - The fingers stop on the brick (knuckle angle 0.21 rad against 0.29 commanded), at about 120 N in total.
    - With the weld off, the brick centres itself between the fingers: it shifts 0.2–0.6 mm and then holds.
    - **Zero-error release at P05:** the brick stays seated (0.4 mm, 0.15°). The centring nudges P02–P04 by up to 1.1 mm.
    - **P01/C/T1 P05:** the brick comes to rest 26 mm from its seat, tilted 10.3°. Without fingers it was 27 mm and 11.3°, so the fingers barely change this case. It is still (0.08 mm/s) 1 s after the fingers finish opening.
- **Pick with physics (4 Dec, later; twin commit after c2879a4, local):** `physics_pick.py`, used through `physics_offline.py --pick`. This is the hybrid grasp of P4.
  - The gripper descends on the tray brick with the fingers open, and the fingers close on a free brick. After 0.3 s the grip is "confirmed", and a stiff weld then carries the brick at the offset it actually has in the fingers (the realised grasp), up to the hover.
  - At the seat, the brick is released where the **taught** release pose puts a brick held at the **realised** grasp. A real robot does not know how the brick sits in its fingers either.
  - The pickup tray is built exactly from its mesh: a slab with a recessed floor and a rim, as five boxes.
  - **Scene discrepancy:** in the twin's scene, the tray bricks sit **4.3 mm into the tray floor**. Physics rests them on the floor, so the fingers take the brick 4.3 mm lower than the twin's grasp assumes.
  - **Results for the P05 brick:**
    - The fingers centre it in the tray (it moves 1.1 mm).
    - The realised grasp is 3.9 mm and 0.15° off the taught one: 3.75 mm along the tool axis (from the tray discrepancy) and about 1 mm sideways.
    - It is carried to the hover without loss.
  - **Weld settling:** the fingers press on sloped brick faces, which pushes the brick against the weld. At the old weld stiffness the weld gave 1.08 mm, which also affected the release runs above. The stiffer weld gives 0.27 mm, and the carried offset is measured after the weld has settled.
  - **Zero-error release with the realised grasp:** the brick is let go 3.7 mm high and drops into its seat. It ends 0.8 mm high and tilted 1.6°; no neighbour moves.
  - **P01/C/T1 P05 with the realised grasp: the outcome flips.** The brick tips over and ends 54 mm from its seat, tilted 63°. With the taught grasp it ended 26 mm away, tilted 10°.

  So this scheduled error sits on a knife edge: millimetre-level grasp differences decide between "slid into the gap" and "tipped over", as friction did in the sweep. **This is a design question for the schedule (P3/P9):** ground truth for an error like this is not robust. Either screen the schedule with sweeps (grasp offset, friction, mass) and replace or flag the knife-edge errors, or accept that the twin decides and report the sensitivity.
- **CORRECTION (4 Dec, evening): the brick's finger sockets were missing, so the gripper and pick results above are superseded.**
  - The researcher noticed that the bricks in the animations had no indents. The twin's brick mesh has 12 **conical finger sockets**, one in the middle of each face: 25.8 mm across at the face, narrowing to 12.2 mm at the 11.8 mm deep bottom. MuJoCo collides a mesh as its convex hull, which filled them.
  - Now the handled brick keeps its sockets (CoACD pieces; about 0.3 mm of each socket wall is filled). The other bricks stay hulls; a socket in the middle of a face barely matters when bricks touch face to face.
  - The 2F-140 is now modelled as **non-backdrivable**: once the fingers stop, a stiff joint stop keeps them from being pushed open.
  - The pick now lifts the brick on the locked fingers for 20 mm before the weld takes over. It reports a **failed pick** if no finger holds the brick. Before this, the weld could "catch" a brick that had been dropped, which was a false success.
  - **Finding: at the taught grasp, the fingertips are 4.6 mm (right) and 6.1 mm (left) off the axes of their sockets.** The right tip is wider than the socket at every depth (14.8 mm against 12.6 mm at the mouth), so as taught it would overlap the brick's solid material. The twin has no collisions, so this never showed.
  - With physics, the tips land on the socket rims and do not seat. When the gripper lifts, they ride out and the brick stays in the tray: **the pick fails**. This happens whether the 4.3 mm tray discrepancy is fixed by lowering the tray (the default) or by raising the bricks; with the bricks raised the fingers slide 19 mm up the faces before gripping by friction.
  - **Decision needed (researcher):**
    1. Was the RegoLight grasp taught on the real robot with real bricks, or only in the twin's Teach tab?
    2. Should the twin's grasp be corrected so the tips are coaxial with the sockets, keeping the taught grasp as the starting point?
    3. Is the tray or the brick placement wrong in the scene (bricks 4.3 mm into the tray floor)?
- **Grasp follow-up (4 Dec, late evening; twin commit after 7ef0bf8, local):**
  - **Researcher's answers:**
    - the grasp was taught only in the twin's Teach tab;
    - the fingers have not been tried at full scale, but small-scale prints worked;
    - the grasp may be shifted in the twin;
    - the researcher does not know whether the tray or the brick placement is off.
  - **The brick is now built exactly:** a sharp rhombic dodecahedron minus the 12 coaxial 32-sided conical sockets, as 396 convex pieces (474.1 cm³ against the mesh's 474.5). The skin CoACD left on the socket walls stalled the tips at 3 mm.
  - **`grasp_align.py`** finds the smallest correction of the TCP (2.7 mm, 1.4°) that seats both tips at the taught grip without overlapping solid material. Physics runs use it, unless `--taught-grasp` is given. The twin's configuration file is unchanged.
  - **The pick still fails.**
    - At the taught 90 mm the tips enter 3.8 mm and barely squeeze. Commanding the grip tighter (85 mm down to fully closed) gives about 114 N of squeeze, but the fingers still slide 19 mm up the brick before it lifts. Friction makes no difference.
    - **Cause: the taught grasp holds two UPPER, back-leaning faces** (normals (0.5, 0.5, −0.71) and (−0.5, 0.5, 0.71) in the brick's frame; not opposite faces). Squeezing them pushes the brick down, and when the gripper lifts, the tips move away from the faces and out of the sockets.
    - A grasp on a pair of opposite, vertical faces (the brick's ±X faces, 90 mm apart, as in the twin's original routine grasp) would put the tips in horizontal sockets, which the lift cannot pull them out of.
  - **Question for the researcher:** which pair of faces are the real custom fingers designed to grip?
  - Close-up: `Albert/phase2/runs/physics_offline/grip_closeup_taught_faces.png`.
- **Pick by touch-and-stop (4 Dec, night; twin commit after 839cd6e, local):**
  - **Researcher:** the small-scale prints were gripped on the two upper sloping faces, as in the taught grasp. The tips and the indents are not meant to align perfectly: close the fingers until they touch the indents and stop there, and the brick is caught.
  - **Now:**
    - The pick uses the **taught grasp**. The socket-aligned grasp is kept as an option, `--aligned-grasp`.
    - The fingers close slowly, then stop and lock at the first moment both tips touch the brick (each tip about 2 mm into its indent).
    - The brick is welded at that realised grasp, which is the P4 hybrid as decided.
  - **Rigid-body limit:** a friction-only lift (now an optional diagnostic, off by default) does not hold the brick. The tips ride out of the 2 mm of indent. The real brick is soft TPU with 3% infill and gets squeezed into the fingertips, which rigid contacts cannot represent. A compliant fingertip contact, calibrated by a simple press test, could model that later.
  - **Final descent:** with the fingers, the last 30 mm of the movel down to the release pose is now simulated. A brick that the realised grasp has tilted meets its seat and neighbours physically, instead of the run being refused (P5: place anyway, contact decides).
  - **Results (P05):**
    - The realised grasp is 1.45 mm and 1.8° off the taught one.
    - **Zero error:** during the descent the brick meets its neighbours with up to 31 N of contact, then seats, ending 1.2 mm high and tilted 1.1°. No neighbour moves.
    - **P01/C/T1:** the brick comes to rest 32 mm from its seat, 13 mm high and tilted 30°.
  - **Summary for this case so far:**
    - weld only, no fingers: 27 mm, 11°;
    - fingers without sockets: 26 mm, 10°;
    - realised grasp without sockets: 54 mm, 63°;
    - now: 32 mm, 30°.

    This confirms the knife edge, and the need to screen the schedule.
- **Researcher decisions (4 Dec, evening):** screen the schedule as recommended (offline sweeps; replace or flag the knife-edge errors). The incline-plane friction test (TPU on PLA) is on the to-do list.
- **Schedule screening (P7), first pass (4 Dec, night):** `screen_schedule.py`. Outputs: `runs/schedule_screen/summary.json` and `summary.csv`.
  - **What was run:**
    - every distinct scheduled RegoLight error: 183 (placement, offset) pairs covering all 144 RegoLight trials, 192 uses in all;
    - each run 15 ways, 2,745 runs in total:
      - base parameters;
      - friction TPU on PLA 0.45 or 0.75, TPU on TPU 0.6 or 1.0;
      - mass 53 or 65 g;
      - release TCP pose ±1.5 mm along the rail and across, ±2° about the two horizontal axes.
    - The full physics pick runs first (taught grasp, touch-and-stop), then the simulated final descent and the release.
  - **Checks:**
    - every pick succeeded;
    - every brick left on the formwork came to rest;
    - the seated bricks drift at most 1.75 mm before the release.
  - **Base outcomes:**

    | Outcome | Errors |
    |---|---|
    | tilted or perched | 97 |
    | overturned (tilt > 45°) | 65 |
    | fell off the formwork | 13 |
    | seated | 7 |
    | flat but shifted | 1 |

    The tilt angles spread continuously from 0° to over 150°, with no natural gap.
  - **Knife-edge counts depend on the categories:**
    - **Fine categories** (seated / flat-shifted / tilted / overturned / fell, plus a "pushed a neighbour" flag at 2 mm): 84 of 183 are knife-edge, touching 77 trials. Most of these flips (43) are tilted ↔ overturned across the arbitrary 45° line.
    - **Coarse categories** (seated / misplaced / fell): **32 of 183 are knife-edge, touching 33 of the 144 trials.** They form two clear groups:
      1. **Small errors that sometimes self-seat (17).** At P05 and P14, 20–30 mm errors that the seat sometimes captures, so the error can disappear physically. Seven small errors seat under the base parameters (P05 −30/0, −20/0, 0/−20, 10/−20; P14 0/20, 20/−10, 20/10), and none of them seats in every run.
      2. **Errors towards lower rail mm that fall off or not (15).** P05 −50/0; P10 −60/−10, −60/0, −50/10, −40/10; P14 −60/−10, −60/0, −50/0, −40/−10, −40/0, −30/−70, −30/−60, −30/−30. The brick either stays on the formwork or falls off its edge.
    - The release-pose variations cause the most flips (23–34 errors each), but friction and mass each flip some too (18–28).
  - **Caveats:**
    - All parameters except the mass are UNCALIBRATED, so the bench friction test could move the boundaries.
    - The model has no table under the formwork, so a brick that falls off never comes to rest ("fell" is decided by height).
    - The neighbours are nominal: earlier errors in the same trial are not carried over.
  - **Needs the researcher:** which outcome distinction counts for scoring and SAGAT keys (fine or coarse). Then: re-draw or flag the knife-edge errors. Re-drawing needs the candidate offsets screened too, about 2 hours per 180 candidates.
- **Not done yet:**
  - acting on the screening (re-draw or flag), after the category decision above;
  - the incline-plane friction test (researcher; bench);
  - the Lantern plate, pocket and frame;
  - playback in the twin's own three.js viewer. For now the playback is MuJoCo's renderer (`release.gif`, `rest.png`) or the interactive viewer (`--view`).

## 0d. Outcome categories and threshold cases (researcher decisions, 7 Dec 2026)
- **Fine vs coarse is superseded.** Screening and keying use V18's own state classes and the RegoLight SAGAT bank (v2) boundaries, not an arbitrary 45° tilt line.
- **Starting tolerances accepted** (proposed from the brick geometry: a rhombic dodecahedron 90 mm across its faces, 55 mm edges; all UNCALIBRATED until the bench work):

  | State | Rule (rest pose vs nominal seat) |
  |---|---|
  | Fully seated | shift ≤ 5 mm, raised ≤ 3 mm, tilt ≤ 3° (symmetry-aware) |
  | Tolerable residual | shift ≤ 10 mm, raised ≤ 8 mm, tilt ≤ 8°, on its intended faces, no neighbour pushed > 2 mm |
  | Consequential | beyond that, still on the formwork |
  | Failed | fell off the formwork |
  | Centred tolerance (RG-L1-02) | 5 mm per axis (along / across the rail) |
  | Gap (RG-L1-04) | "no gap" ≤ 2 mm; "part" if > 2 mm along only part of the designated interface |
  | Stationary (RG-L1-06) | < 1 mm and < 1° over the observation interval |

- **Acceptability is functional, not only a number (accepted).** The researcher noted that a slightly misaligned brick may be fine because the following bricks can push it home. The next planned placement (P06 / P11 / P15) is therefore simulated at its nominal pose on top of the realised state:
  - the next brick seats and the error brick ends within the tolerable range → acceptable (converging if it moved towards its seat);
  - the next brick fails to seat, or the error grows → consequential (propagated).
  This also grounds the L3 keys ("immediately before the next planned placement") and set 5 (downstream relationship). To be built after the symmetry-aware screening rerun.
- **Knife-edge errors become "threshold cases" (researcher, 7 Dec).** They are flagged, not re-drawn: where they lie (placement, offset, which parameter flips them) is itself an RQ1a finding. How their SAGAT items are scored (keyed "The physical outcome remains unresolved", or invalid) is still open.
- **Ground truth (confirmed reading of P1):** keys can be forecast offline, but each participant's key comes from the twin's recorded state at the freeze in that run, since earlier interventions change later states. Needs live physics in sessions (P6, not built).
- **Thesis:** the screening and next-brick series are planned as a simulation study for RQ1a (convergence, persistence, propagation, failure), anchored by the bench checks (incline friction test, spare-brick drops vs simulation).

### Results, 7 Dec (twin commit 134f6fb, local; all UNCALIBRATED)

> **Superseded by section 0i** (rerun after the parameter-leak fix, 8–9 Dec).

- **Screening rerun with symmetry-aware tilt:** complete, 2,745 cases (183 errors × 15 variants), no errors.
  - Under the old fine categories, 110 errors were knife-edge (summary archived as `summary_v2_fine_symtilt`).
  - **Under the 0d states: 32 threshold cases of 183, touching 33 trials.**
  - State after the error brick's own release (base parameters): consequential 160, fell 13, seated 9, tolerable 1.
  - Where the threshold cases lie:
    - **Self-seating boundary (21):** seated / tolerable / consequential; small errors (10–50 mm) at P05, P10 and P14.
    - **Formwork edge (11):** consequential / fell; errors towards lower rail mm (−30 to −70 mm along the rail).
  - The 2 mm neighbour-push rule decides none of them. Friction, mass and release pose each flip 8–15 errors.
  - **In 11 threshold cases the base run is the odd one out** (e.g. P14 +20/0 seats under the base parameters but is consequential in all 14 variants). A key from the base run alone would be wrong under most plausible conditions.
- **Next-brick test, base parameters, all 183 errors:**

  | Verdict | Errors | Meaning |
  |---|---|---|
  | seated | 9 | the error brick had already seated itself; the next brick placed normally |
  | converging | 7 | the next brick pushed the error brick into tolerance (e.g. P05 +10/+20: 15.2 → 0.4 mm) |
  | consequential | 93 | the next brick placed acceptably, but the error brick stayed out of tolerance (it was pushed further out by more than 5 mm in 46 cases) |
  | propagated | 61 | the next brick itself ended consequential or fell |
  | failed | 13 | the error brick fell off the formwork |

  - By placement:
    - **P05:** propagated 24, consequential 15, converging 6, seated 4, failed 3.
    - **P10:** consequential 34, propagated 28, converging 1, failed 4.
    - **P14:** consequential 44, propagated 9, seated 5, failed 6.
  - **Rule refinement (Claude, 7 Dec):** the next brick counts as fine if it ends within the acceptance range (seated or tolerable), not only seated. Requiring "seated" made 13 next bricks tilted 3.1–4.5° count as propagation, against a P05 control already at 2.6°.
  - **Fix:** 8 jammed cases (about 480 contacts) overflowed MuJoCo's default arena; the arena is now 256 MB, and those cases were rerun.
- **Running:** the next-brick test across all 15 variants, to map its threshold cases.
- **Model limits, still true:** the neighbours other than the error brick are nominal; there is no table under the formwork; the error brick's finger sockets are not modelled when it is a neighbour (hull only).

## 1. Where V18 and the twin disagree (must be resolved either way)

| # | V18 says | The twin / reality now | Consequence |
|---|---|---|---|
| C1 | Lantern panel and RegoLight block are **3D-printed PLA** (§2.2.5) | **TPU** (researcher, 4 Dec) | TPU is elastomeric: high and variable friction, strong damping, little rebound, some compliance. The physics parameters, the bench tests and V18 must say TPU. Infill and Shore hardness matter |
| C2 | Earlier deviations "may influence later construction states within the same trial"; no carry-over **between** trials (§2.1.1, 2.3.3) | At the next placement every displaced element **snaps back to nominal**, so nothing carries over even within a trial | Physics must remove the snap-back within a trial. Reset only between trials (matches V18) |
| C3 | Programmed variation lets "geometry and contact" decide the realised state; settling is observed after release (§2.1.1, 2.2.5) | The element **jumps** to the first contact straight below; no motion, sliding or tipping | Physics replaces the jump: release from the realised pose and velocity, and contact decides |
| C4 | "Digital-twin records … will not, by themselves, establish physical ground truth" (§2.2.7, 2.4.3.1) | Main data will be collected **on the twin** | V18 must be rewritten: for the twin study the ground truth is the twin's verified state, and physical correspondence is a separate, reported question (decision P1) |
| C5 | Robot at Roseworthy; Facilitator A restores the physical baseline; reference cameras; lighting rig (§2.2.1, 2.3.3) | Twin: a simulated reset, rendered cameras, rendered lighting | Protocol rewrite for the twin study (not physics, but needed): Facilitator A's role, verification sources, lighting in the renderer |
| C6 | Rotational nudges allowed; Retry available (§2.2.2) | Twin: translation nudges only (10 mm), no rotation; Retry hidden since 23 Nov | Protocol update (not physics) |
| C7 | Observation interval "established through calibration and piloting" | 1 s in the protocol; the renderers deliver about 15 fps, so about 67 ms between frames | Physics settles in tens of milliseconds: decide the interval and the render rate (P9) |

## 2. Decisions

**P1. What "ground truth" means in the twin study.** *Proposed.*
- The scoring ground truth for H1/H2/H3 is the **twin's own verified state** at each reference instant: the freeze, the observation interval, and the first commitment. That is valid by construction for what participants saw.
- Whether the twin behaves like the physical TPU assembly is a **separate, reported question** (external validity), answered by:
  - the bench calibration (P8);
  - the 4–5-participant physical follow-up.
- RQ1 results from the twin are reported as **simulated responses, calibrated against bench releases**, never as physical outcomes.

V18 §2.2.7 and §2.4.3.1 need rewording to match.

**P2. Physics engine and architecture.** *Proposed* (agrees with ChatGPT).
- One authoritative rigid-body model in the **Python backend**, stepped at a fixed rate and deterministic for a given state.
- **PyBullet** in DIRECT mode (no GUI) first. **MuJoCo** only if PyBullet cannot reproduce the two reference cases (P13). Installs are approved.
- Both cameras and both XR eyes draw the same physics tick. No physics in the browser.

**P3. What is dynamic.** *Proposed.*
- **Dynamic:** released elements and their neighbours. Neighbours can be pushed.
- **Static:** the formwork, the pockets and the frame, built as convex pieces from the GLB meshes. Lantern pocket lips and opposing walls must keep their shape when the meshes are split into convex pieces.
- **Kinematic** (moved by the verified robot motion, unchanged): the held element and the gripper fingers. They are colliders, so withdrawal and recovery contacts can push elements.
- Robot and rail motion stays as it is: scripted, verified, one step at a time.

**P4. The release.** *Proposed.* At the confirmed release, the element takes on the pose and velocity it has in the gripper, and physics runs from there. No jump, and no "release 10 mm short then settle" script.

**P5. Errors carry over within a trial.** *Proposed.*
- The snap-back is removed. The realised state persists through the rest of the trial, and the baseline is reset between trials (as V18 says).
- **Open: what the robot does when the next nominal placement is physically blocked.** Today the twin refuses before any motion, which would stall the session. Options:
  - **(a)** place anyway: the element comes down, contact decides, and the outcome is recorded as obstruction or failure;
  - **(b)** pause and raise a facilitator task ("robot cannot continue"), recorded as obstructed or failed;
  - **(c)** skip that placement.

  I lean towards **(a) for "approach clear but seat compromised"** and **(b) for "approach path itself blocked"**. That keeps the robot honest without pretending it can plan around debris.

**P6. Offline and live physics.** *Proposed.*
- **Live physics is authoritative** during sessions. States diverge between participants once errors carry over and participants intervene, so stored trajectories cannot cover everything.
- **Offline runs** (same code, no renderer) are used for:
  1. the RQ1a release series (the "non-participant calibration placements" of V18 §2.2.7, run in the twin);
  2. calibration and robustness sweeps (P7);
  3. pre-keying the SAGAT freeze. The freeze state depends only on the scheduled error and the nominal history before it, so its keys can be fixed before any participant runs. Each live session then checks that its state matches the pre-keyed one, and a mismatch is flagged rather than silently re-keyed.

**P7. Screening scheduled stimuli for robustness.** *Proposed.* Each scheduled (placement, offset) error is swept over the uncertain parameters: friction, release velocity, small pose noise and timestep.
- **Robust** outcome (same category throughout the sweep): usable as a scored stimulus.
- **Knife-edge** outcome (changes category within the sweep): kept in the RQ1a record, but either re-drawn for the participant schedule or flagged so its items are marked invalid.

This needs the schedule generator to accept a screening result. The schedule is regenerated once the physics exists; the "no repetition" and band rules are unchanged.

**P8. Bench calibration with the TPU spares.** *Proposed, minimum credible set:*
1. Measure the elements and the formwork, pocket and frame: clearances, lip geometry, mass, and centre of mass where tipping matters. Note the infill and Shore hardness.
2. Friction:
   - a tilt test for TPU on TPU, TPU on the formwork material, and TPU on the pocket material;
   - filmed slides for the onset and the sustained sliding;
   - a wedging test in a real pocket.
3. Releases: a simple release jig with a ruler and two phones as synchronised views, for one brick-perch case and one plate lip-catch case, about 5 repeats each at 3–4 offsets.
4. Tune on half the releases, then compare predictions with the other half. Set the tolerances before comparing (rest position, rest time or motion class, seat depth, outcome category).

A second coder and full held-out validation would be ideal; whether to add them depends on time (P14).

**P9. Observation interval and render rate.** *Proposed.*
- Record physics at its full rate for verification. The participant views keep their render rate, but log which physics tick each delivered frame showed.
- Pilot 1 s against 2 s of observation on the same releases.
- Set 6 is kept only if the interval shows a sequence that can be interpreted (V18 already says this).

Consider raising the render rate if early motion is lost between frames.

**P10. Physics during the SAGAT mask.** *Proposed.*
- The world keeps running while the view is hidden. A real plate doesn't pause.
- The freeze instant is the reference for "current state" items. The projection keys use a fixed horizon: until the next placement begins, with no intervention.
- The view restored after the mask shows the state at restoration, and that state is logged.

**P11. Gravity.** *Proposed.*
- **Earth gravity for the participant study.** V18 §2.2.6 already lists lunar gravity among the simplifications. The physical follow-up and the bench calibration are on Earth, and lunar gravity would slow every settle by about 2.4×, which would change set-6 observability for a non-interface reason.
- **Lunar gravity (1.62 m/s²) as an exploratory RQ1a sweep** in the offline release series, at almost no cost once the physics exists. It is reported as a simulated prediction, since adhesion and restitution under lunar conditions are not modelled.

**P12. Logging and provenance.** *Proposed.* Every physics run logs:
- the run type: participant, offline, sweep or bench comparison;
- the model and collider versions, the parameter set and the solver settings;
- the release state, the per-tick element poses, and the contact events;
- the reference instants: release, retreat, first unobscured frame, freeze and commitment;
- the counterfactual no-intervention branch, kept separate from the participant's realised branch.

**P13. The first milestone: two end-to-end cases.** *Proposed.*
- One RegoLight brick perching on a neighbour, and one Lantern plate catching on a pocket lip.
- Each goes through release, settling, the next nominal placement, the rendered frames and keyed SAGAT items, in an Allow branch and an Intervene/corrective branch.
- Compared against bench releases of the same cases.
- No schedule regeneration and no participant runs until both cases work.

**P14. Scope and time.** *Open.* What is the time budget before the twin pilots resume? It decides how much of P8 (second coder, held-out validation) happens before or after the pilots.

## 3. The ChatGPT brief: adopt / adapt / defer

- **Adopt:**
  - a single backend model in PyBullet DIRECT, with MuJoCo as fallback;
  - removing the jump and the snap-back;
  - the provenance logging;
  - robustness sweeps, with labels that change with the solver treated as poor ground truth;
  - the two end-to-end cases first;
  - the frame-rate and masking points;
  - keeping architectural response, acceptability and visibility as three separate records;
  - balancing scenario distributions across interfaces.
- **Adapt:**
  - replaying stored trajectories: only for pre-keying and checking the freeze (P6), not as the session mechanism;
  - bench validation: a minimum credible set first (P8), with the full programme depending on time;
  - "is the twin a physical reference?": reframed as P1.
- **Defer:**
  - reconstructing measured physical trajectories from two calibrated views to replay them in the twin;
  - the independent reviewer reconstructing a whole trial (a good audit for later, before the main study).
- **Already resolved:**
  - nominal releases at active CDPs: the schedule has 8 errors and 4 nominal per participant per architecture;
  - the band endpoints do not overlap: the code uses half-open ranges.

## 4. What the researcher needs to decide
1. P1, the ground-truth framing (and agreement to reword V18 §2.2.7 and §2.4.3.1).
2. P5, the policy when the next placement is physically blocked.
3. P10, whether physics keeps running during the SAGAT mask.
4. P11, Earth gravity for the study with a lunar sweep for RQ1a, or something else.
5. P14, the time budget, which sets the depth of P8.
6. The TPU details: infill, Shore hardness, and what the formwork and pockets are made of.

## 0e. Sequence continuation (researcher decisions, 7 Dec 2026)
- **The next-brick test is widened to the whole sequence (accepted).** V18 asks how variation converges, persists, propagates or obstructs "across the construction sequence" and affects "later closure"; any later brick (not only the next one) may settle an off-centre brick. `sequence_continuation.py` (twin commit 8b84cc4, local) places every remaining planned brick in order, carrying every brick's realised pose forward. Per error it records where the error brick converged (if ever), which bricks end unacceptable that are acceptable in a no-error control (propagation, forwards and backwards), and the closure state at the end of the trial.
- **Modes (accepted):** A, one error isolated (cause and effect; the RG-L3-05 note asks for this); B, each full scheduled trial with its errors and no intervention (realistic; forecasts L3 keys). Mode A base first; variant sweeps only for errors near a boundary.
- **Architecture contrast (researcher):** the continuation question is mainly a RegoLight one (assembly-mediated: errors can propagate or be resolved later), whereas Lunar Lantern's bounded slots should keep errors and their resolution contained. Per V18 ("calibration will establish the extent…"), the same test should be run on Lantern once its physics exists, so containment is shown rather than assumed.
- **First checks (base parameters):** the control chains for P05 and P14 end with all 16 bricks seated. P05 +10/+20 converges at P06 and stays seated to the end. P05 +40/+20 never recovers (72–84 mm off); P06 falls off, P07 and P13 end consequential, and the earlier P03 and P04 are pushed out of tolerance.
- **Paused:** the next-brick run across all 15 variants (506 cases saved; it resumes from where it stopped). It will be resumed after mode A.
- **Still open, to be asked later:** how SAGAT projection items (L3, and L2 "expected settling") are scored when their future outcome is a threshold case. Options: key from the run, key "unresolved", mark invalid by a pre-registered rule, or keep SAGAT freezes off threshold CDPs. L1 and L2 items are unaffected, because they are keyed from the realised state at the freeze.

## 0f. Methodology v19: twin-study configuration (researcher answers, 7 Dec 2026)
v19 is made as Word tracked changes (author "Claude", a margin comment per change) on a copy of V18, from an edit list the researcher approves first.
- **Site:** the twin study runs in the same participant room (North Terrace); the twin runs on the participant-station machine for now (possibly a server later).
- **Real-robot follow-up:** a short subsection naming it as exploratory (4–5 participants), with the same 2 × 2 design. V18's two-site Roseworthy/North Terrace description is kept as the follow-up's configuration, not deleted.
- **Robot:** described as a physics-based digital twin of COROL (UR20 on a linear rail, Robotiq 2F-140), developed with the AI for Space group, physics engine MuJoCo named. Physical safety text (emergency stop, CRATER safety arrangements) moves to the follow-up only.
- **Facilitators:** "Facilitator A" and "Facilitator B" kept as role names; one sentence states that a single facilitator performs both roles in the twin study.
- **Recovery:** Facilitator A's console confirms that the brick was returned to the pick-up slot as planned; "verify secure grasp" is no longer a step.
- **Between trials:** automatic twin reset, checked against the twin's state log.
- **State classification:** automatic, from the twin's recorded state using the calibrated rules; V18's second-researcher check on a sample is kept.
- **Lighting:** lunar polar lighting is NOT yet implemented in the twin's renderer.
- **Cameras:** robot-mounted and fixed external views are rendered from the twin; XR's stereoscopic view is a rendered stereo pair. The Roseworthy verification cameras are replaced by the twin's state logs; participant-station audio and video recording stays.
- **Session:** the 2 h 50 min target stays (no edit).

### Sequence continuation, mode A results (7 Dec; twin commits 8b84cc4, 7c69191; base parameters, all UNCALIBRATED)

> **Superseded by section 0i** (rerun after the parameter-leak fix, with the build tray, 8–9 Dec).

- **Controls:** with no error, all 16 bricks end seated for continuations from P05, P10 and P14.
- **183 errors, label at the end of the trial:**

  | Label | P05 | P10 | P14 | All | Meaning |
  |---|---|---|---|---|---|
  | seated | 4 | 0 | 5 | 9 | the error brick seated itself and stayed |
  | converged | 9 | 8 | 1 | 18 | later bricks brought it into tolerance and it stayed |
  | persistent | 9 | 16 | 30 | 55 | it ends out of tolerance; no other brick affected |
  | propagated | 27 | 39 | 22 | 88 | other bricks end unacceptable that are acceptable in the control |
  | failed | 3 | 4 | 6 | 13 | it fell off on its own release |

- **Later bricks do settle errors (researcher's point, confirmed):** of the 18 converged errors, 9 were settled by the next brick and 9 later: by the 2nd (4), 4th, 5th (2), 6th and 8th later brick (e.g. P05 +10/+30 at P13). P10 −10/+20 was pushed out of tolerance by P11 and came back only at P16.
- **The next-brick test was misleading for 48 of 183 errors:**
  - 37 that it called contained ("consequential") propagate later;
  - 11 that it called consequential or propagated converge later.
- **Propagation is often large and goes both ways:**
  - of the 88, 52 affect both earlier and later bricks, 22 only earlier ones, and 14 only later ones;
  - forward reach is typically 4–9 placements;
  - 33 errors affect 5 or more bricks, up to 14;
  - in 52 of them the error brick itself is pushed off the formwork later in the sequence.
- **P14 errors mostly persist (30 of 55 persistent)**, consistent with only two bricks following them.
- **Caveats:**
  - parameters are uncalibrated;
  - the model has no table under the formwork, so fallen bricks are removed;
  - "affected" includes cascades after a brick falls.
- **Variant sweep:** done; results below.

### Mode A variant sweep results (7–8 Dec; 45 boundary errors; all UNCALIBRATED)

> **SUPERSEDED, 8 Dec: parameter-leak bug (twin fix e00a916).**
>
> - **The bug:** `_set_params` set only a variant's overrides and never restored the defaults, so a pool worker kept the previous job's values. "Base" (no overrides) changed nothing.
> - **What it affects:** every multi-variant batch result since the schedule screening, including the screening's threshold counts, the next-brick test and this sweep. The pick cache and the base runs that used it may be affected too.
> - **Evidence:** P12 at 65 g picks with clean parameters but fails with the leaked mix of 65 g and friction 0.75. The "three variants that cannot finish" below were this bug.
> - **What follows:** the numbers in this section and in 0d/0e are to be rerun before use.

### 0g. Plywood build tray and drop check (researcher, 8 Dec 2026)

- **The tray:** the formwork is glued to a plywood build tray, and a brick that falls off stays on the tray until the trial ends.
  - The model now includes the tray (twin commit 142f303), with TPU-plywood friction 0.6, UNCALIBRATED.
  - Fallen bricks stay in the scene in later steps. They are removed only if they leave the tray too, which hasn't happened.
  - They still count as "fell".
  - The twin's tray floor is about 18 mm below the formwork's underside (a scene discrepancy). The floor is raised to meet the formwork, which stays where the robot was taught it.
- **The rerun:** it uses the tray.
- **Drop check:**
  - **The video:** the researcher's 30 fps video of a TPU brick dropped onto wood from about 1, 2 and 4 cm. It shows no visible bounce, the brick still within about 0.1–0.2 s, and rocking. On the 4 cm drop the brick turned onto another face.
  - **The twin** (`drop_test.py`): no bounce, at most a 1.4 mm hop; still within 0.2–0.5 s; rocks back onto the same face even when let go tilted 30°.
  - **Agreement at 1 cm or less:** the researcher expects all drops and placements to be 1 cm or less, and there the two agree. At 4 cm the twin is more stable than the real brick.
  - **Status:** a plausibility check, not a calibration.
- **Bench tests:** deferred.
- **Brick mass:** 59 g, confirmed by the researcher on 8 Dec.

- **What ran:**
  - the 45 boundary errors (the 32 screening threshold cases plus the converged and self-seated ones) × all 15 variants, 696 chains, about 3 h 7 min;
  - no crashes.
- **Three variants could not finish any chain:** mass 65 g, mass 53 g and TPU-PLA friction 0.75.
  - The taught pick of a later brick fails: P12 for 65 g and friction 0.75, P16 for 53 g.
  - It fails in the no-error control chains too, so the cause is the pick itself, not the scheduled error.
  - **Correction (8 Dec):** this is not a smooth mass or friction limit.
    - P12 fails at 65 g but picks at 53 g; P16 fails at 53 g but picks at 65 g.
    - Every failure has the same report: "no finger touches the brick when the grip should carry it".
    - This points to the touch-and-stop step being fragile, more likely a model artefact than real grasp behaviour.
  - **To do:** the researcher wants to watch a failing pick live, using `watch_pick.py` (MuJoCo viewer) on the twin branch.
- **The analysis uses the remaining 12 variants:** base, TPU-PLA 0.45, TPU-TPU 0.6/1.0, and the six release-pose offsets.
- **Sequence outcomes are far more sensitive than single placements:**
  - 44 of 45 errors change label under at least one variant; 1 is robust (P10 +20/0, converged);
  - by placement: P05 18, P10 11, P14 15;
  - these 44 touch 50 schedule entries.
- **Coarser test:** whether the trial ends OK (seated or converged) or not.
  - 37 of 45 still flip.
  - On average only half the variants agree with the base label; in 23 errors the base label is the minority one.
  - Errors by how many of the 12 variants end OK: none 5, 1 of 12 5, 2 of 12 4, 3 of 12 5, 4 of 12 7, 5 of 12 1, 6 of 12 5, 7 of 12 1, 9 of 12 2, 10 of 12 6, 11 of 12 1, all 12 3.
- **Most common flips:**
  - converged → propagated (78);
  - seated → converged (34);
  - seated → propagated (33);
  - converged → persistent (24).
  - Whether later bricks rescue a near-boundary error or spread it depends on friction and millimetre-scale release pose.
- **Interpretation (for discussion):**
  - Near the boundary, the outcome of a sequence is close to chaotic in this model.
  - Ground truth for SAGAT L3 projection items cannot be fixed for these errors from one run. This bears on the parked SAGAT decision (options A–D).
  - The 45 were chosen because they are near a boundary, so this is not the rate across all 183 errors.
- **Files (twin repo, `runs/sequence/`):**
  - `summary_A_variants12.json/.csv`: the 12-variant analysis;
  - `summary_A_variants_all15.json/.csv`: all 15, where the three failed variants make every error "incomplete";
  - `summary_A.json/.csv`: still the 183-error base summary.

## 0h. Physics during trials: live or precomputed (researcher, 8 Dec 2026)

- **The problem:** participants nudge before releasing at CDPs, so the release pose is chosen by the participant. It can't be fully precomputed, so physics has to be available during trials.
- **Nudge rules kept:**
  - a fixed 10 mm step, along the rail or across, no rotation;
  - the held brick stays within a 100 mm circle;
  - at most 30 nudges.

  Releases therefore fall on a 1 cm grid: about 2,750 reachable positions over P05/P10/P14, about 950 of them within 10 cm of the seat. Ways to reduce this (for example a smaller circle) are to be discussed.
- **Hold-before-place at ordinary placements** (manual protocol flag `simulation.hold_before_place`) is **removed as a feature**. Only CDPs have participant-chosen releases.
- **Repeat attempts at a CDP: yes.** The brick goes back to the pick-up slot and the participant tries again, and the first attempt may have disturbed neighbours.
- **Allow on a misplaced brick: yes.** The trial continues with it in place.
- **Proposed approach (open):**
  - precompute every grid release into a clean build, for instant results with the answers known in advance;
  - run live physics, logged and replayable, whenever the build isn't clean (after an Allowed misplacement, a repeat attempt or a disturbed neighbour);
  - speed up live physics (median 90 s per placement today, with 18 runs sharing the machine) to a few seconds.
- **Precompute scope (accepted, option A):**
  - grid releases within 10 cm of the seat, 317 per CDP placement (about 950), into a clean build;
  - releases further out, and every non-clean build, use live physics;
  - the circle and the error bands are unchanged.
- **Intervene at a non-CDP placement (decided, replaces hold-before-place with nudges):**
  - **What it does:** the robot pauses over the target and the participant can inspect (cameras, zoom, pan).
  - **Continue:** the robot completes the nominal placement.
  - **Cancel:** the brick goes back to the pick-up slot (confirmed on Facilitator A's console) and the placement restarts as nominal.
  - **No nudges,** so no participant-chosen release outside CDPs.
  - **What is recorded:** the continue-or-cancel decision, for unnecessary-intervention measures.
  - **Implemented 8 Dec 2026** (both architectures):
    - **Twin** (bf740db): `continue_pNN` completes the prescribed placement from the pause; `cancel_pNN` returns the brick to its tray slot, and `/api/phase2/objects/restore` sets it back to `initial`. Nudges and place_release are refused after a pause.
    - **Unity** (Phase2Client 94aba2f): the request kinds `continue_placement` and `cancel_placement`, and `decision_open.pause_before_place`. Facilitator A confirms the return (`confirm_brick_returned`), then the placement restarts as a new run with a new twin request id. Cancelling again is allowed, and every cancel is logged (`placement_cancelled`). Intervene between placements now waits for the next safe point (the next ordinary placement's pause, or the next CDP), so a released brick is never adjusted outside a CDP.
    - **Checks:** `twin_link/twin_hold_check.py` 9/9 (RegoLight), `twin_link/twin_lantern_check.py` 14/14, Unity EditMode 303/305 (the 2 failures are the known stale clock reference, C09).
    - **Inactive CDP location (researcher, 8 Dec):** Continue or Cancel only, like any ordinary placement (Phase2Client ac427e6). A hold that comes too late for a placement's descent waits for the next placement, so a released brick is never adjusted outside an active CDP. EditMode 304/306.
  - **Methodology:** applied to v19 as tracked changes (author Claude, 8 Dec), not a v20: I1–I10 plus M1–M3, which bring the v19 Inspect text in line with the system (outside CDPs, Inspect opens the view controls without pausing the robot). The previous v19 is kept as `Phase 2 Methodology v19 (before 8 Dec Intervene edits).docx`.

## 0i. Results after the parameter-leak fix (8–9 Dec 2026; all UNCALIBRATED)

These replace the screening (0d), mode A (0e) and variant-sweep numbers above. Everything was run in one batch with the parameter fix (twin e00a916) and the plywood build tray (0g): the rerun from 14:52 to 21:06 on 8 Dec, then the precompute until 07:49 on 9 Dec, on 18 workers. Nothing crashed.

### Schedule screening

- 2,745 cases (183 errors × 15 variants).
- **147 robust, 36 threshold cases** (was 32), touching 36 schedule entries.

### Mode A, base parameters (183 errors)

| Label at the end of the trial | After the fix | Before (0e) |
|---|---|---|
| Propagated | 89 | 88 |
| Persistent | 58 | 55 |
| Converged | 18 | 18 |
| Failed | 14 | 13 |
| Seated | 4 | 9 |

- By placement: P05 33 propagated, 7 persistent, 6 converged, 3 failed, 3 seated; P10 35, 19, 9, 4, 0; P14 21, 32, 3, 7, 1.
- The picture in 0e holds. The main change is fewer self-seated errors.

### Mode A variant sweep (48 boundary errors)

- **Boundary set:** the 36 threshold cases plus the converged and self-seated errors, 48 in all.
- **All 14 variants finish.** The three that "could not finish any chain" (mass 65 g and 53 g, TPU-PLA 0.75) were the leak bug, so the analysis uses all 15 runs (base + 14), not 12.
- **46 of 48 change label** under at least one variant. The two robust ones are P05 0/+20 and P10 +20/0, both converged.
- **Coarser test, ends OK (seated or converged) or not: 36 of 48 still flip.**
- Errors by how many of the 14 variants end OK: none 10, 1 5, 2 4, 3 7, 4 3, 6 3, 7 1, 8 3, 10 1, 11 3, 12 3, 13 3, all 14 2. In 8 errors the base label is the minority one.
- Most common flips: converged → propagated (75), propagated → converged (29), seated → converged (19), propagated → persistent (18), converged → persistent (18).
- Variants that flip most often: gripper rotation about Z +2° (26), about X +2° (25), TPU-TPU friction 0.6 and 1.0 (21 each).
- **The interpretation in the earlier sweep stands:** near the boundary, the sequence outcome is close to chaotic in this model.

### Precompute scope A (0h): grid releases within 100 mm of the seat

- **What ran:** 951 releases (317 each at P05, P10, P14) on the 10 mm nudge grid, into a clean build, with the full model (pick, descent, release, retreat), × base + 14 variants. Twin commit 6ef25fd.
- **805 robust, 146 knife-edge** (P05 50, P10 27, P14 69).
- **Base states:**

  | | Seated | Tolerable | Consequential | Fell |
  |---|---|---|---|---|
  | P05 | 6 | 3 | 222 | 86 |
  | P10 | 3 | 1 | 286 | 27 |
  | P14 | 4 | 2 | 251 | 60 |

- **Seated or tolerable only within about 10 mm of the seat.** One nudge step off the seat already exceeds the tolerable band (≤10 mm), so almost every grid release is consequential or fell.
- **Falls are mostly on the negative-along side** (rows −40 to −100 mm); P10 is the most forgiving. This bears on the open question of a smaller circle.
- **Knife-edge cells sit mostly on the boundary between consequential and fell,** and around the seat. The variants that most often disagree with the base: gripper rotation about X ±2° (61, 57), TPU-TPU friction 0.6 (47), rotation about Z ±2° (45, 38).
- **Per cell** (in `summary.json`): the base state, the state under every variant, the brick's rest pose, which neighbours moved (≥0.5 mm) and their states, the final poses of every body, and a gzipped replay trajectory (`traj/`).
- **Files (twin repo, `Albert/phase2/runs/precompute_A/`):** `maps.txt`, `summary.json`, `summary.csv`, `traj/`, `manifest.json`.

Map of base states (S seated, T tolerable, C consequential, F fell; lower case = knife-edge across the variants; rows along the rail, columns across, in mm):

```

P05   across -100  -90  -80  -70  -60  -50  -40  -30  -20  -10    0   10   20   30   40   50   60   70   80   90  100
   +100                                                            C                                                  
    +90                                        c    C    C    C    C    C    C    C    C                              
    +80                              F    F    C    C    C    C    C    C    C    C    C    C    C                    
    +70                         F    F    c    C    C    C    C    C    C    C    C    C    C    C    C               
    +60                    f    F    f    C    C    C    C    C    C    C    C    C    C    C    C    C    C          
    +50                    F    C    C    C    C    C    C    C    C    C    C    C    C    C    C    C    C          
    +40               F    f    C    C    C    C    C    C    C    C    C    C    C    C    C    C    C    C    C     
    +30               F    f    C    C    C    C    C    C    C    C    c    C    C    C    C    C    C    C    C     
    +20               c    c    C    C    C    C    C    C    C    C    C    c    C    C    C    C    C    C    C     
    +10               C    C    C    C    C    C    C    c    c    c    c    C    C    C    C    C    C    C    C     
     +0          c    C    C    C    C    C    C    C    c    t    S    T    C    C    C    C    C    C    C    C    C
    -10               C    C    C    C    C    C    C    C    c    s    t    C    C    C    C    C    C    C    C     
    -20               C    C    C    f    c    C    C    C    c    s    c    C    C    C    C    C    C    C    C     
    -30               c    f    F    F    F    c    C    C    c    s    C    C    C    C    C    C    C    C    C     
    -40               F    F    F    F    F    f    c    f    f    f    c    c    c    C    c    c    C    C    C     
    -50                    F    F    F    F    F    F    f    c    c    C    C    c    c    s    s    C    C          
    -60                    F    F    F    F    F    F    F    F    f    F    F    F    F    F    F    F    F          
    -70                         F    F    F    F    F    F    F    F    F    F    F    F    F    F    F               
    -80                              F    F    F    F    F    F    F    F    F    F    F    F    F                    
    -90                                        f    F    F    c    C    F    F    F    F                              
   -100                                                            F                                                  

P10   across -100  -90  -80  -70  -60  -50  -40  -30  -20  -10    0   10   20   30   40   50   60   70   80   90  100
   +100                                                            C                                                  
    +90                                        C    C    C    C    C    C    C    C    C                              
    +80                              C    C    C    C    C    C    C    C    C    C    C    C    C                    
    +70                         C    C    C    C    C    C    C    C    C    C    C    C    C    C    C               
    +60                    C    C    C    c    C    C    C    C    C    C    C    C    C    C    C    C    C          
    +50                    C    C    C    C    C    C    C    C    C    C    C    C    C    C    C    C    C          
    +40               C    C    C    C    C    C    C    C    C    C    C    C    C    C    C    C    C    C    C     
    +30               C    C    C    C    C    C    C    C    C    C    C    C    C    C    C    C    C    C    C     
    +20               C    C    C    C    C    C    C    C    C    C    C    C    C    C    c    C    C    C    C     
    +10               C    C    C    C    C    C    C    C    C    s    c    C    C    C    C    C    C    C    C     
     +0          C    C    C    C    C    C    C    C    C    C    s    s    C    C    C    C    C    C    C    C    C
    -10               C    C    C    C    C    C    C    C    C    C    C    t    C    C    C    C    C    C    C     
    -20               C    C    C    C    C    C    C    C    C    C    C    C    C    C    C    C    C    C    c     
    -30               C    C    C    C    C    C    C    C    c    C    C    C    C    C    C    C    C    C    F     
    -40               C    C    C    C    C    C    C    C    f    c    c    C    C    C    C    C    C    C    F     
    -50                    C    C    c    C    C    C    f    f    F    c    C    C    C    C    C    C    c          
    -60                    C    C    C    C    C    C    F    F    f    c    C    C    C    C    c    f    F          
    -70                         C    C    C    C    C    F    F    f    c    C    C    C    C    F    F               
    -80                              C    C    C    C    F    F    F    f    C    C    C    c    F                    
    -90                                        C    f    F    F    F    F    c    C    C                              
   -100                                                            F                                                  

P14   across -100  -90  -80  -70  -60  -50  -40  -30  -20  -10    0   10   20   30   40   50   60   70   80   90  100
   +100                                                            C                                                  
    +90                                        c    C    C    C    C    C    C    C    C                              
    +80                              F    f    C    C    C    C    C    C    C    C    C    C    C                    
    +70                         F    F    c    C    C    C    C    C    C    C    C    C    C    C    C               
    +60                    f    F    f    C    C    C    C    C    C    C    C    C    C    C    C    C    C          
    +50                    F    C    C    C    C    C    C    C    C    C    C    C    C    C    C    C    C          
    +40               F    f    C    C    C    C    C    C    C    C    C    C    C    C    C    C    C    C    C     
    +30               F    f    C    C    C    C    C    C    C    C    c    c    C    C    C    C    C    C    C     
    +20               c    c    C    C    C    C    C    C    c    c    t    c    C    C    C    C    C    C    C     
    +10               C    C    C    C    C    C    C    C    c    c    t    c    C    C    C    C    C    C    C     
     +0          c    C    C    C    C    C    C    C    C    C    S    S    s    C    C    C    C    C    C    C    C
    -10               c    C    c    C    C    f    f    C    C    C    C    c    C    C    C    C    C    C    C     
    -20               c    c    c    f    f    c    s    C    C    C    C    C    C    C    C    C    C    C    c     
    -30               F    f    f    c    f    F    f    C    c    c    C    C    C    C    C    C    C    C    F     
    -40               F    f    f    F    F    F    C    c    f    c    c    C    C    C    C    C    C    C    F     
    -50                    F    F    f    c    C    C    f    f    f    c    C    C    C    C    C    C    c          
    -60                    F    F    C    C    C    C    F    f    f    c    C    C    C    C    c    f    F          
    -70                         c    C    C    C    C    f    F    f    c    C    C    C    C    F    F               
    -80                              C    C    C    C    f    F    F    f    C    C    C    c    F                    
    -90                                        C    f    F    F    F    f    c    C    C                              
   -100                                                            F                                                  
```
