# Methodology v19: edits for non-CDP Intervene (pause, Continue or Cancel), 8 Dec 2026

These edits go into v19 itself; no v20 for now. Paragraph numbers are the `[n]` indices of the v19 text dump. Search for the quoted text in Word, then make the change as a tracked change. **Bold** marks inserted text.

**I1 · §2.1 programmed deviations [130], last sentence**
- Now: "Participants continue to supervise between CDPs and may independently request inspection or intervention."
- Change to: "Participants continue to supervise between CDPs and may independently request inspection or intervention**; outside formal CDPs an intervention pauses the placement but does not permit adjustment (see the trial procedure)**."

**I2 · Intervene control definition [197]**
- Now: "Intervene: request recovery of the released element and, following facilitator confirmation of the recovery and authorisation, access bounded adjustment. Controlled placement, release, and retreat are followed by reassessment."
- Change to: "Intervene: **at a formal CDP,** request recovery of the released element and, following facilitator confirmation of the recovery and authorisation, access bounded adjustment. Controlled placement, release, and retreat are followed by reassessment. **Outside formal CDPs, Intervene pauses the robot above the target before the element is placed; the participant may then select Continue or Cancel (see the trial procedure).**"

**I3 · Unscheduled requests [198]**
- (a) Now: "…the robot will transition to an approved observation or intervention state before the requested procedure proceeds."
  - Change to: "…the robot will transition to an approved observation or **pause** state before the requested procedure proceeds**. An Intervene request made between placements takes effect at the next placement**."
- (b) Now: "…confirming the recovery request will record an Intervene commitment."
  - Change to: "…confirming the recovery request **at a formal CDP, or Continue or Cancel at an unscheduled pause,** will record an Intervene commitment."

**I4 · Interface summary table row [227]**
- Now: "Allow, Inspect and Intervene; facilitator-assisted recovery, bounded adjustment, controlled placement and release, and reassessment"
- Change to: "Allow, Inspect and Intervene; facilitator-assisted recovery, bounded adjustment, controlled placement and release, and reassessment **at formal CDPs; pause with Continue or Cancel outside formal CDPs**"

**I5 · Training [286]**
- Now: "…individual translational nudges; controlled placement and release; and reassessment."
- Change to: "…individual translational nudges; controlled placement and release; reassessment**; and the unscheduled pause with Continue and Cancel**."

**I6 · Supervision between formal CDPs [299]: the main change**
- Where: insert after "…before the requested procedure proceeds."
- Insert: "**An unscheduled Intervene during an ordinary placement stops the robot above the target before the element is placed. The participant may inspect the scene and then select Continue, after which the robot completes the prescribed placement and construction proceeds, or Cancel, after which the robot returns the element to its pick-up tray, Facilitator A confirms the return, and the placement restarts from the beginning. Cancel may be selected again at the restarted placement, and every cancellation is recorded. No adjustment is available outside formal CDPs, so every participant-adjusted placement occurs at a formal CDP. A request made between placements takes effect at the next placement; if that placement is a formal CDP, the request is merged into it (below).**"

**I7 · Timing components [328]**
- Now: "Request acknowledgement, waiting for an approved observation or adjustment state, facilitator recovery, individual robot execution, reassessment, and technical interruptions will be recorded separately."
- Change to: "Request acknowledgement, waiting for an approved observation or adjustment state, facilitator recovery, individual robot execution, reassessment, **unscheduled pauses, cancelled placements and their return confirmation,** and technical interruptions will be recorded separately."

**I8 · Supporting coordination measures [330]**
- Now: "…and participant-initiated Inspect or Intervene actions outside formal CDPs."
- Change to: "…and participant-initiated Inspect or Intervene actions outside formal CDPs**, including Continue and Cancel choices and the number of cancelled placements**."

**I9 · Nested dataset [389]**
- Now: "Recovery and corrective placement attempts are linked to their supervisory episodes."
- Change to: "Recovery and corrective placement attempts**, and cancelled and restarted placements,** are linked to their supervisory episodes."

**I10 · Interpretation of unscheduled actions [393], add at the end**
- Insert: "**Because an unscheduled intervention cannot adjust a placement, it does not introduce participant-chosen placement variation outside formal CDPs; a cancelled placement restarts with its prescribed pose.**"

## Points to check (not edits)

- **Inactive CDP location:** an Intervene during the inactive CDP placement still lets that placement complete first, and then opens on the released brick with recovery and adjustment available, as at an active CDP. The robot treats active and inactive locations alike so that its motion does not reveal which is which. This is now the only place outside a formal CDP where adjustment is possible. Should it stay, or should the inactive location also offer only Continue or Cancel?
- **Inspect outside CDPs:** v19 [196], [198] and [299] say Inspect pauses construction. Since 24 Nov the client opens the view controls without holding the robot (`inspect_without_hold`). This is older than today's change, but the text and the system still disagree.
