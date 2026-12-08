# Methodology v19: proposed edits to V18 (7 Dec 2026, DRAFT for the researcher)

**How to use this list:** mark each edit ✔ (apply), ✘ (drop) or ✎ (change the wording). Only approved edits go into `Phase 2 Methodology v19.docx`, as Word tracked changes by "Claude", each with a margin comment giving its reason. V18 stays untouched.

**How the edits stay surgical:** E1 adds one paragraph to §2.1.2 that defines the two studies and a **terminology rule**: in the main (twin) study, "physical state", "realised state", "verified" and "ground truth" mean the twin's recorded state classified under the calibrated rules; in the follow-up they keep their V18 meaning. This means some 20 paragraphs that say "verified physical state" or "ground truth" (e.g. ¶163, 294, 316, 319, 323, 333, 352, 374, 378, 454, 459) need **no edit**. Only sentences that contradict the pivot are changed. Physical-site text is kept and scoped to the follow-up ("in the follow-up, …") rather than deleted.

¶ numbers are paragraph positions in V18, for reference only.

Sources: decisions doc sections 0–0f (`2026-12-04_twin_physics_decisions.md`): C1 (TPU), C4/P1 (ground truth), C5 (sites and facilitators, answered 7 Dec), C6 (no rotation, no Retry), P10, P11, and 0d/0e (threshold cases, sequence continuation).

---

## Front matter
- **E0 (¶3, version line).** "Last edited by: Albert on 27-11-26. V18" → "Last edited by: Albert on 07-12-26. V19". *Why: version.* ✔

## 2. Data Collection: the two studies
- **E1 (§2.1.2, new paragraph after ¶152).** Insert:
  > "Phase 2 comprises a main study and an exploratory follow-up, both using this 2 × 2 design. The main study, with up to 24 participants, is conducted on a digital twin of the Cloud-based Orbital Robotics Laboratory (COROL), developed with the AI for Space group, in which the released elements, their contacts and the gripper's grasp and release are simulated with the MuJoCo physics engine. The follow-up, with four to five participants, uses the physical COROL robot and the two-site configuration described in Section 2.2.1; it is exploratory and examines correspondence between the twin and the physical assemblies. In the main study, the terms realised state, physical state, verified state and ground truth refer to the twin's recorded state at the relevant reference point, classified under the calibrated criteria; in the follow-up, they refer to the physically verified state." ✔

  *Why: the pivot (24 participants on the twin, 4–5 on the robot, same 2 × 2); P1/C4; the terminology rule keeps the other edits small.*
- **E2 (¶158).** "Before protocol lock, physical and usability piloting will inform…" → "Before protocol lock, technical and usability piloting will inform…". *Why: the main study has no physical piloting.* ✔
- **E3 (¶165).** "Facilitator A will remain at Roseworthy and Facilitator B at North Terrace, with communication during formal trials limited to procedural and safety matters." → "In the main study, a single facilitator performs both facilitator roles; in the follow-up, Facilitator A will remain at Roseworthy and Facilitator B at North Terrace, with communication during formal trials limited to procedural and safety matters." *Why: C5, one facilitator.* ✔
- **E4 (¶166).** "…will be maintained at the robot site across all…" → "…will be maintained in the rendered twin workspace (at the robot site in the follow-up) across all…". *Why: C5. ⚠ The comment will note that the polar lighting is not yet implemented in the twin's renderer (7 Dec); this sentence commits to implementing it before protocol lock. Strike E4 if that is not the plan.* ✔

## 2.2.1 Site
- **E5 (¶169).** "The experiment will operate across two sites." → "The main study will operate at a single site: participants, the facilitator and the digital twin, which runs on the participant-station computer, will be located in a controlled participant room at North Terrace, City West Campus of Adelaide University. The follow-up will operate across two sites." *(The rest of ¶169 stays as the follow-up's description.)* *Why: answers 7 Dec: same room, same machine.* ✔
- **E6 (¶170).** Insert "In the follow-up, " before "The physical construction workspace at Roseworthy…". *Why: scopes it to the follow-up.* ✔
- **E7 (¶172, Figure 2.2 caption).** Append " (follow-up)". *Why: the figure shows the two-site configuration.*

## 2.2.2 Robot
- **E8 (¶175).** "The physical construction sequences will be performed using the Cloud-based Orbital Robotics Laboratory (COROL)…" → "The construction sequences will be performed on a digital twin of the Cloud-based Orbital Robotics Laboratory (COROL) in the main study and on the physical COROL in the follow-up. COROL was developed…". Then insert after the configuration sentence: "In the twin, contact, friction and settling are simulated with the MuJoCo physics engine, using parameters that remain provisional until bench calibration (Section 2.2.7)." *Why: answers 7 Dec (credit, MuJoCo); P1.*
- **E9 (¶179).** "…Facilitator A will review or assist recovery of the released element, verify secure grasp, and authorise…" → "…Facilitator A will review or assist recovery of the released element, confirm that it has been returned to the pick-up slot as planned (verifying secure grasp in the follow-up), and authorise…". And "individual bounded translational or rotational nudges" → "individual bounded translational nudges". *Why: answer 7 Dec (recovery); C6 (no rotation nudges).*
- **E10 (¶181).** Delete the whole Retry paragraph. *Why: C6, Retry removed for good.*
- **E11 (¶182).** "Recovery feasibility, secure-grasp verification…" → "For the follow-up, recovery feasibility, secure-grasp verification…". *Why: physical commissioning and safety apply to the follow-up only (answer 7 Dec).*

## 2.2.3 Cameras
- **E12 (¶185).** "The two camera feeds will be transmitted from Roseworthy to the participant workstation at North Terrace." → "In the main study, the two camera views are rendered from the twin, with the XR view rendered as a stereo pair; in the follow-up, the two camera feeds will be transmitted from Roseworthy to the participant workstation at North Terrace." *Why: answer 7 Dec.*
- **E13 (¶186).** "Additional cameras will record the physical workspace at Roseworthy and the participant station at North Terrace for verification…" → "Additional cameras will record the participant station at North Terrace and, in the follow-up, the physical workspace at Roseworthy for verification; in the main study, the twin's state logs replace the workspace recording…". *Why: answer 7 Dec.*

## 2.2.4 Interfaces
- **E14 (¶196, Intervene).** "…following secure-grasp verification and facilitator authorisation, access bounded adjustment or Retry." → "…following facilitator confirmation of the recovery and authorisation, access bounded adjustment." *Why: C6; answer 7 Dec.*
- **E15 (¶226, Table 2.2).** "…bounded adjustment, Retry, controlled placement…" → "…bounded adjustment, controlled placement…". *Why: C6.*
- **E16 (¶244–245, Table 2.2, "Physical scene and lighting" row).** "Camera feeds from the controlled Roseworthy workspace" → "Rendered views of the twin workspace (camera feeds from the controlled Roseworthy workspace in the follow-up)"; "Camera feeds from the same workspace under the same lighting configuration" → "Same views under the same lighting configuration". *Why: C5.*

## 2.2.5 Architectural conditions
- **E17 (¶250).** "A thin rhomboid 3D-printed PLA panel is placed into a receiving slot within a reduced curved frame. Final panel and frame dimensions, frame material, …" → "A thin rhomboid 3D-printed TPU panel is placed into a receiving slot within a reduced curved PLA frame. Final panel and frame dimensions, …". *Why: C1 (frame PLA; panels TPU, grade still open).*
- **E18 (¶254).** "…uniform rhombic-dodecahedral 3D-printed PLA blocks supported by rigid faceted formwork… Final block dimensions, formwork dimensions and material, …" → "…uniform rhombic-dodecahedral 3D-printed TPU blocks supported by rigid faceted PLA formwork… Final block dimensions, formwork dimensions, …". *Why: C1. The comment will note the grade, probably Shore 85A with 3% infill, still to be confirmed from the filament label.*

## 2.2.6 Translation and fidelity
- **E19 (¶258).** Append: "The main study uses Earth gravity, matching the bench calibration and the follow-up; lunar gravity is examined only as an exploratory simulated variation under RQ1a." *Why: P11.*
- **E20 (new paragraph after ¶260).** Insert:
  > "In the main study, the architectural response is produced by the twin's physics simulation. Its contact, friction and material parameters approximate the TPU elements and PLA support and are calibrated against bench tests of the fabricated artefacts; the follow-up examines correspondence with the physical system. Deviations whose outcome changes across plausible parameter values are identified as threshold cases (Section 2.2.7)."

  *Why: P1, P8, 0d.*
- **E21 (¶261).** "…while Facilitator A assists or oversees recovery and verifies secure grasp before bounded robotic adjustment." → "…while Facilitator A assists or oversees recovery (verifying secure grasp in the follow-up) before bounded robotic adjustment." *Why: answer 7 Dec.*

## 2.2.7 Calibration
- **E22 (heading ¶263).** "Physical Calibration and Validation" → "Calibration and Validation". *Why: calibration is now mostly simulated, anchored by bench tests.*
- **E23 (¶264).** "…non-participant calibration will establish the physical parameters and functional acceptance criteria…" → "…non-participant calibration will establish the simulation parameters, from bench tests of the fabricated artefacts, and the functional acceptance criteria…". And "These outcomes will be established through physical testing rather than…" → "These outcomes will be established through simulated placement (and physical testing in the follow-up) rather than…". *Why: P1, P8.*
- **E24 (¶265, insert after its first sentence).**
  > "In the twin, each scheduled deviation is continued through every remaining planned placement, recording whether and where the element converges, whether earlier or later elements are affected, and the state at closure. Each deviation is repeated under small variations of the uncertain parameters (friction, mass and release pose). Deviations whose outcome category changes across these variations are retained and flagged as threshold cases, and where they occur is reported under RQ1a."

  *Why: 0d, 0e.*
- **E25 (¶266).** Insert before "At each formal CDP, Facilitator A will record…": "In the main study, states are classified automatically from the twin's recorded state using these criteria. In the follow-up, " and lower-case the following "At". *Why: answer 7 Dec (automatic classification; the second-researcher check in ¶508 stays).*
- **E26 (¶269).** "Physical commissioning will validate…" → "For the follow-up, physical commissioning will validate…". Delete "Retry with the original prescribed variation, ". *Why: C5, C6.*
- **E27 (¶270).** "…reviewed against the physically observed states…" → "…reviewed against the realised states…". *Why: wording that reads correctly for both studies.*
- **E28 (¶271).** "Digital-twin records may support software testing and scoring development but will not, by themselves, establish physical ground truth." → "In the main study, answer keys are established from the twin's recorded state; projection keys whose outcome changes across the calibration variations (threshold cases) will be handled under a rule prespecified before protocol lock. In the follow-up, digital-twin records may support scoring development but will not, by themselves, establish physical ground truth." *Why: P1. The comment will note that the threshold-case scoring rule is still the researcher's decision (key from the run, "unresolved", invalid, or keep SAGAT off threshold CDPs).*
- **E29 (¶272).** "Inter-site checks will verify…" → "Technical checks (inter-site in the follow-up) will verify…". *Why: C5.*
- **E30 (¶273).** "Piloting using the full Roseworthy–North Terrace configuration…" → "Piloting using the twin configuration (and the full Roseworthy–North Terrace configuration for the follow-up)…". *Why: C5.*

## 2.3 Procedure
- **E31 (¶277).** "…at North Terrace, while the robotic construction task is conducted at Roseworthy." → "…at North Terrace; in the follow-up, the robotic construction task is conducted at Roseworthy." And "Physical baselines will be restored and verified between trials" → "Baselines will be restored and verified between trials". *Why: C5; automatic reset (answer 7 Dec).*
- **E32 (¶283).** "…while Facilitator A confirms robot and system readiness at Roseworthy. Once the inter-site connection and timing synchronisation checks are complete…" → "…while Facilitator A confirms robot and system readiness (at Roseworthy in the follow-up). Once the connection (inter-site in the follow-up) and timing synchronisation checks are complete…". *Why: C5.*
- **E33 (¶289).** "Physical reset periods" → "Reset periods"; "established through physical piloting" → "established through piloting". *Why: automatic twin reset.*
- **E34 (¶290).** "…established through physical validation." → "…established through calibration." *Why: P1.*
- **E35 (¶291).** "…the robot will withdraw and Facilitator A will restore and verify the prescribed physical baseline at Roseworthy." → "…the robot will withdraw and the prescribed baseline will be restored: automatically in the twin, checked against its state log, and by Facilitator A at Roseworthy in the follow-up." *Why: answer 7 Dec.*
- **E36 (¶298).** After "Robot construction execution will remain paused." insert: "In the twin, the physics simulation continues while imagery is hidden." *Why: P10.*
- **E37 (¶301).** "Programmed deviations and digital-twin records alone will not establish physical answer keys." → "Programmed deviations alone will not establish answer keys; in the follow-up, digital-twin records alone will not establish physical answer keys." *Why: P1.*

## 2.3.5 Facilitators
- **E38 (¶303).** "There will be two facilitators. Facilitator A, located at Roseworthy, will manage robot and physical-workspace readiness, restore and verify trial baselines, assist or oversee element recovery, verify secure grasp, authorise adjustment episodes, oversee physical execution, and record provisional physical-state classifications. Facilitator A will supervise robot safety…" → "There will be two facilitator roles. In the main study, a single facilitator, the researcher, performs both roles in the participant room; in the follow-up, two facilitators hold them at the two sites. Facilitator A (located at Roseworthy in the follow-up) will manage robot and workspace readiness, restore and verify trial baselines, assist or oversee element recovery, confirm the recovered element (verifying secure grasp in the follow-up), authorise adjustment episodes, and oversee execution; in the follow-up, Facilitator A will also record provisional physical-state classifications. In the follow-up, Facilitator A will supervise robot safety…". *Facilitator B's sentence: "located with the participant at North Terrace" stays.* *Why: C5, answers 7 Dec.*
- **E39 (¶304).** "Once recovery and secure grasp have been verified…" → "Once recovery has been confirmed (and, in the follow-up, secure grasp verified)…". *Why: answer 7 Dec.*
- **E40 (¶305).** "Inter-site communication during formal trials…" → "In the follow-up, inter-site communication during formal trials…". *Why: C5.*

## 2.4 Data recorded
- **E41 (¶314).** Insert before "Facilitator A will record provisional…": "In the main study, states are classified automatically from the twin's recorded state and logs. In the follow-up, ". Last sentence "Digital-twin records may support verification but will not, by themselves, establish the realised physical state." → "In the follow-up, digital-twin records may support verification but will not, by themselves, establish the realised physical state." *Why: P1, answer 7 Dec.*
- **E42 (¶329).** "…facilitator assistance, secure-grasp verification, adjustment-episode authorisation and revocation, individual translational and rotational nudge requests, Retry, controlled placement…" → "…facilitator assistance, recovery confirmation, adjustment-episode authorisation and revocation, individual translational nudge requests, controlled placement…". *Why: C6, answer 7 Dec.*
- **E43 (¶330).** "Physical reset duration will be recorded separately." → "Reset duration will be recorded separately." *Why: automatic twin reset.*
- **E44 (¶344).** "…Audio and video from the North Terrace participant station, camera and robot records from Roseworthy, interface and network-status logs…" → "…Audio and video from the North Terrace participant station, the twin's state and robot logs (camera and robot records from Roseworthy in the follow-up), interface and network-status logs…". *Why: answer 7 Dec.*
- **E45 (¶345).** "…rejected or cancelled requests, Retry, and technical interruptions…" → "…rejected or cancelled requests and technical interruptions…". *Why: C6.*

## 3. Analysis
- **E46 (¶443).** "…a recording, interface, inter-site connection, or time-synchronisation failure…" → "…a recording, interface, simulation, connection, or time-synchronisation failure…". *Why: a twin failure is the main study's equivalent.*

## 4. Quality and limitations
- **E47 (¶498).** "Both interface conditions will use the same inter-site transmission infrastructure, and network variation will be recorded." → "Both interface conditions will use the same rendering and transmission infrastructure (inter-site in the follow-up), and rendering or network variation will be recorded." *Why: C5.*
- **E48 (¶499).** Append: "In the main study, the facilitator console and the twin's own displays will not be visible to the participant." *Why: the facilitator shares the room; this replaces the separation that two sites gave.*
- **E49 (¶500).** "Ground truth will therefore be established through calibrated criteria and independent physical verification at the reference point…" → "Ground truth will therefore be established through calibrated criteria applied to the twin's recorded state (independent physical verification in the follow-up) at the reference point…". *Why: P1.*
- **E50 (¶504).** "Physical calibration will establish the extent to which these behaviours occur in the experimental artefacts." → "Calibration will establish the extent to which these behaviours occur in the simulated and fabricated artefacts." And "…present live camera views of the same physical workspace." → "…present views of the same workspace." *Why: P1.*
- **E51 (¶505).** "…but recovery and secure-grasp verification depend on a facilitator at the robot site." → "…but recovery depends on facilitator confirmation (and, in the follow-up, secure-grasp verification at the robot site)." *Why: answer 7 Dec.*
- **E52 (¶516).** "The two-site configuration depends on network stability…" → "The main study depends on the stability of the twin and its rendering on a single computer; the follow-up's two-site configuration depends on network stability…". *Why: C5.*
- **E53 (¶518).** "Reduced-scale PLA artefacts…" → "Reduced-scale TPU and PLA artefacts…". *Why: C1.*
- **E54 (new paragraph after ¶518).** Insert:
  > "In the main study, architectural responses are produced by a physics simulation whose contact, friction and material parameters approximate the TPU and PLA artefacts and remain provisional until bench calibration. Rigid-body contact cannot fully represent the compliance of the TPU elements. Architectural findings therefore concern the simulated assemblies; their correspondence with physical behaviour is examined through bench calibration and the exploratory physical follow-up, which is not powered for confirmatory comparison."

  *Why: P1, P8. This is a limitation the examiners will look for.*

## 5. Summary
- **E55 (¶521).** "Participants and Facilitator B attend North Terrace, with the robot and Facilitator A at Roseworthy." → "The main study runs on a physics-based digital twin of COROL in a single participant room at North Terrace, with one facilitator performing both facilitator roles; an exploratory follow-up with four to five participants uses the physical robot at Roseworthy, with participants and Facilitator B at North Terrace." *Why: the pivot.*
- **E56 (¶522).** "Verified physical records establish ground truth…" → "Verified state records (the twin's recorded state in the main study) establish ground truth…". *Why: P1.*

---

## Not changed (checked)
- **Already consistent:** the RQs, hypotheses, power analysis and sample size; the CDP and SAGAT structure; ¶267 and ¶511 ("no rotational variation deliberately introduced"); the screening and consent paragraphs (Facilitator B's tasks are unchanged as a role); session length (2 h 50 min, answer 7 Dec).
- **Left for later:**
  - the follow-up's own procedure details beyond E1 and E55;
  - the threshold-case SAGAT scoring rule (E28 only reserves it);
  - Appendix D wording.
- **Table of contents:** it is a field, so Word updates it on refresh (E22 changes one heading).
