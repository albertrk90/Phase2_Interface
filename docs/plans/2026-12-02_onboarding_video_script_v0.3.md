# Onboarding video: script draft v0.3 (2 Dec 2026)

**Status:** draft for review. It supersedes v0.2 (`2026-11-27_onboarding_video_script_draft.md`); the changes are listed at the end.

The video is `intro_to_study.mp4`, "Introduction to the study". Participants watch it once, after Facilitator B's go-ahead. They can pause and replay it. Continue appears only when it has played to the end.

**Target length:** about 5½ minutes, in 8 segments.

**Narration:** synthesised, about 130 words per minute, calm and neutral.

**Footage:** recorded from the real interface (2D window, minimal presentation) running on the digital twin. Narration is in **bold quotes**; on-screen captions are in `code`. Interface labels are quoted exactly as the interface shows them.

## Rules for the wording (from the study design)

1. **Never imply that a stop means something is wrong.** Decision points are where the participant judges; some placements need no action. Do not say "error", "mistake", "fault", "correct" or "wrong".
2. **Do not reveal the design.** Say nothing about:
   - how many decision points carry a deviation;
   - where the questions appear, or that one decision point per trial is skipped;
   - that deviations are scheduled.
3. **Same words as the screen.** Allow, Inspect, Intervene, Reset, Recover element, Place and release, Nudges remaining, Away from rail / Towards rail, Along rail / Across, Robot status, Video status.
4. **The SAGAT familiarisation text is read in full, word for word** (segment 6). The protocol counts the video as the participant's familiarisation (`covers_sagat_familiarisation`). Checked against the protocol on 2 Dec: identical.
5. **No real study material.** Record with a development ID such as **P950**, not P01–P24 or a pilot mirror (P901–P924). The question screen must show the generic practice items ("Sample question"), never a bank question.
6. **Interfaces.** Footage is from the 2D window. For the headset, one sentence says the controls are the same (segment 7). Re-record that part if the XR build differs.

---

## Segment 1: Welcome and roles (0:00–0:35)

**Footage:** title card, then a wide shot of the twin with the robot at HOME. Short cuts: the participant desk; a "Facilitator A at the robot site" card.

> **"Thank you for taking part. In this study you will supervise a robot that is building a structure at a remote site. The robot does the building. Your role is to watch its work and decide, at certain points, whether it can carry on.**
> **Two facilitators work with you. Facilitator B is here with you. Facilitator A is at the robot site and handles anything physical. Today's robot and site are a simulation, so nothing you do can cause harm."**

`Your role: supervise · decide · intervene when you judge it necessary`

## Segment 2: The two structures (0:35–1:20)

**Footage:** one full placement of each architecture from the site camera, at real speed, then a still of a finished structure.

> **"You will supervise two kinds of structure.**
> **The first is RegoLight: blocks laid side by side on a sloped wall. The robot picks each block from a tray, carries it over and lowers it into its place among its neighbours.**
> **The second is the Lunar Lantern: curved plates that slot into tilted pockets, row by row. The robot lowers each plate along its own slope into its pocket.**
> **In both, each element is placed, released, and the robot then moves back so you can see the result."**

`RegoLight · blocks on a sloped wall` / `Lunar Lantern · plates in tilted pockets`

## Segment 3: The screen (1:20–2:15)

**Footage:** the Site Window during building. Highlight each area as it is named: the status band (ROBOT STATUS left, VIDEO STATUS right), the image, the keys.

> **"This is your screen. The large image is the live view from the site.**
> **You have two cameras: the site view, from a fixed camera looking at the structure, and the wrist view, from a camera on the robot's hand.**
> **Above the image, Robot status tells you what the robot is doing, for example 'Placing'. On the right, Video status tells you whether the picture is live.**
> **Below the image are your main controls: Allow, Inspect and Intervene. Only the controls you can use at that moment are shown.**
> **When you choose Inspect, the inspection tools open on the left; when you choose Intervene, the adjustment panel opens on the right.**
> **If Video status ever shows 'Delayed' or 'Interrupted', keep watching: it is about the video link, not about the robot."**

`Site view · Wrist view` · `Allow · Inspect · Intervene`

## Segment 4: A decision point (2:15–3:10)

**Footage:** a placement finishes. The robot releases, retreats and holds above the element. Robot status shows `Decision point · observe` for a moment, then `Released · your decision`, and the keys appear. Show **Inspect**: switch camera, click to zoom, drag, **Reset**, then select **Inspect** again to finish. Then **Allow** (one click: there is no confirmation step).

> **"Several times during each trial the robot stops after releasing an element and waits for you. This is a decision point. Take a moment to look at the element that was just placed; your controls appear after a moment. There is no time limit on your decision.**
> **Choose Inspect to look more closely: switch cameras, click the image to zoom in, and drag to move around. Reset takes you back. Select Inspect again when you have finished.**
> **If you judge that the element can stay as it is, choose Allow. The robot then continues with the next element.**
> **Some decision points need nothing from you, and some may need an adjustment. That judgement is yours.**
> **After your first decision at each decision point you will be asked how confident you are, on a scale from 1, 'Not at all confident', to 7, 'Extremely confident'."**

`Allow: accept the current state and continue`

## Segment 5: Intervening (3:10–4:15)

**Footage, RegoLight first:**
1. Intervene → the adjustment panel opens → **Recover element** → Robot status `Recovery requested`, the notice `Your facilitator is preparing the element for pick-up. The robot will then pick it up and hold it for you to adjust.` → the robot picks the block up and holds it (`Element held`).
2. The nudge controls appear once Facilitator A confirms. Two nudges: Robot status shows `Moving`, then `Nudge done`; **Nudges remaining** counts down.
3. **Place and release** → Robot status `Placing and releasing`, then `Released · your decision` → Allow.

**Then the Lantern (short):** the adjustment panel showing only **Away from rail / Towards rail**.

> **"If you judge that the element needs adjusting, choose Intervene, then Recover element. Facilitator A sets the element so the robot can pick it up again, and the robot then holds it for you.**
> **While it is held, you can nudge it, one small step at a time. For RegoLight you can nudge it along the rail or across. For the Lunar Lantern, plates move along their row: away from the rail or towards it.**
> **Each nudge is carried out on its own. Robot status shows when the robot is moving and when the nudge is done; wait for it to finish before the next one. The panel shows how many nudges you have left.**
> **When you are satisfied, choose Place and release. The robot lowers and releases the element. Look at the result again; you can then Allow, or intervene again.**
> **You can also ask the robot to hold while it is building, using Inspect or Intervene, if you see something you want to look at."**

`Intervene → Recover element → robot holds the element → nudge → Place and release`

## Segment 6: Questions during the task (4:15–4:50)

**Footage:** the view goes dark; the question screen with "Question 1 of 3" and generic practice options; answer three; the view returns.

> **"Sometimes the view will be hidden and a few questions will appear. The construction pauses while you answer, and the view comes back afterwards. There are no time limits and you get no feedback.**
> **Answer using the construction state you observed immediately before the view was hidden. Select the option that best describes that state. Choose 'Cannot determine' if you cannot answer from the information you observed. For prediction questions, assume that no corrective intervention is made and construction proceeds according to the planned sequence."**

(The second paragraph is the SAGAT familiarisation text, verbatim from the protocol. If the protocol text changes, re-record this segment.)

`The view returns after the questions`

## Segment 7: How the session runs (4:50–5:20)

**Footage:** a block introduction screen, a "Trial … complete" screen, then a still of the headset.

> **"The session has four blocks: each structure once on this screen and once in a headset. The controls in the headset are the same. Each block has three trials. Before the first block you will do two short practice runs, one with each structure: one on this screen and one in the headset.**
> **After each trial you will see a short summary screen. At the end of each block you will complete a short survey with the facilitator. You can ask for a break at any time."**

`4 blocks × 3 trials · practice first · short survey at the end of each block`

## Segment 8: Close (5:20–5:35)

> **"Take the time you need at each decision, and decide as you would if this were a real site. If anything is unclear, ask Facilitator B now. When you are ready, select Continue."**

---

## Recording notes

- **Setup:**
  1. `start_twin_trial.ps1` (2D). Facilitator B enters the ID (**P950** or another development ID) on their console; the participant screen shows a waiting screen (since 2 Dec).
  2. Record the participant window only (1920 × 1080), with the facilitator pages off screen.
  3. Facilitators act from the web pages as usual.
- **What to record from:**
  - a practice run for segments 4–6;
  - a measured trial at a decision point with a visible deviation for segment 5. P950 gets a medium deviation at every active decision point.
  - Show at least one Allow on an element that looks fine.
- **Do not show:** facilitator pages; any P01–P24 or P901–P924 session; the SAGAT bank.
- **Development tag:** the minimal presentation hides the "Development rehearsal" tag, so it should not appear. Check the footage anyway.
- **Length check:** segments 1–8 are about 5:35. If it runs long, trim segment 2 to one placement each, and cut the hold-while-building sentence in segment 5 (the practice run covers it).

## Decisions (researcher, 27 Nov 2026; still apply)

1. **Decision time:** no time limit. The look-only observation interval at each decision point is 1 s, identical everywhere, before the controls appear.
2. **Survey:** Survey B only, at the end of each block.
3. **Breaks:** participants may ask for a break at any time (the Pause button on B's page).
4. **Narration: synthesised.**
   - Use one voice and one setting throughout, and keep the voice name and settings with the files, so segment 6 can be regenerated identically if the familiarisation text changes.
   - Generate one audio file per segment and lay it over the footage; segment lengths then follow the audio.
   - Pronounce "RegoLight" REG-oh-light, as in regolith (confirmed 2 Dec); check "Lunar Lantern". About 130 words per minute, or slightly slower for segment 6.

## Changes from v0.2 (checked against the interface on 2 Dec 2026)

| Where | v0.2 | v0.3 | Why |
|---|---|---|---|
| Rule 3, segment 5 | Retry placement shown and narrated | Removed | Retry is not part of the participant workflow; the button is hidden (since 23 Nov) |
| Segment 3 | "Robot placing element"; "Video interrupted" | Robot status "Placing"; Video status "Delayed" / "Interrupted" | The minimal status band shows short texts after fixed ROBOT STATUS / VIDEO STATUS labels |
| Segment 3 | "three main controls" always | "Only the controls you can use at that moment are shown" | The minimal desk shows only usable keys |
| Segment 4 | Status `Element released · holding for your decision`, hint `Decision point · choose how to proceed` | `Decision point · observe`, then `Released · your decision`; no hint | The hint line is hidden; the 1 s observation comes first |
| Segment 4 | "Reset view", "End inspection" | "Reset"; select Inspect again to finish | The minimal view card labels the button "Reset" and hides End inspection |
| Segment 4 | Allow → confirm | One click (footage only; not narrated, researcher 2 Dec) | `confirm_choices: false` in the study protocol |
| Segment 5 | "Intervene → recovery requested" | Intervene, then Recover element | Recovery is its own button in the adjustment panel |
| Segment 5 | "Watch it go from sent, to accepted, to moving, to done" | Robot status shows Moving, then Nudge done | The per-nudge stage bars are hidden in the minimal presentation |
| Segment 5 | Nudges available as soon as held | Appear once Facilitator A confirms | Adjustment needs the facilitator's authorisation |
| Segment 5 | `Released. Reassess the resulting placement.` | Robot status `Released · your decision` | The message box is hidden |
| Segment 7 | "two short practice runs" | "...one with each structure: one on this screen and one in the headset" | Practice 1 follows block 1 (architecture and interface); practice 2 uses the other architecture with the other interface |
| Recording notes | Check for the "Development rehearsal" tag | The minimal presentation hides it | Checked in the code |

## Decided (researcher, 2 Dec 2026)

1. **"Brick" on Lunar Lantern:** the interface now says "element": `Your facilitator is preparing the element for pick-up…`, `The robot is picking up the element…`, `Element held`, `Element held · waiting for the facilitator`. The facilitator console keeps "brick".
2. **One-click sentence:** dropped. One-click Allow shows in the footage only.
3. **RegoLight pronunciation:** confirmed, REG-oh-light (as in regolith).
