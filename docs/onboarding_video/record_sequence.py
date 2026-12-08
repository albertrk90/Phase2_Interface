"""Onboarding video, scene 2: drive a NOMINAL construction sequence on the digital twin for screen recording (SIMULATION ONLY).

Runs on the trial host (twin_link/record_scene2.ps1 starts it): trial_baseline with no participant identity, so no scheduled
errors and no decision points, then place_pNN one after another. Nothing else is needed (no participant app, no facilitators).
Every placement's start and end time is written to a CSV next to this file (in media/raw/), counted from the moment you press
Enter, so if OBS is started at that moment the times are the cut points in the recording.

    python record_sequence.py --arch regolight [--first 1] [--last 16] [--gap 0] [--host http://127.0.0.1:8095]
    python record_sequence.py --arch lunar_lantern --first 1 --last 6
Standard library only.
"""
import argparse
import csv
import datetime
import json
import pathlib
import time
import urllib.error
import urllib.request

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent.parent / "media" / "raw"
DONE = {"COMPLETED", "FAILED", "UNKNOWN_OUTCOME", "REJECTED"}


def call(url, body=None, timeout=10):
    req = urllib.request.Request(url, data=None if body is None else json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"}, method="GET" if body is None else "POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        return json.loads(e.read() or b"{}")


def run(host, rid, step, params=None):
    rec = call(host + "/api/requests", {"request_id": rid, "step": step, **({"params": params} if params else {})})
    while rec.get("state") not in DONE:
        time.sleep(0.25)
        rec = call(host + "/api/requests/" + rid)
    return rec


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--arch", choices=["regolight", "lunar_lantern"], required=True)
    ap.add_argument("--first", type=int, default=1)
    ap.add_argument("--last", type=int, default=16)
    ap.add_argument("--gap", type=float, default=0.0, help="seconds between placements (default 0: straight on)")
    ap.add_argument("--host", default="http://127.0.0.1:8095")
    a = ap.parse_args(argv)
    st = call(a.host + "/api/status")
    if not st.get("ready"):
        raise SystemExit("the trial host is not ready: {}".format(json.dumps({k: st.get(k) for k in ("ready", "running", "unresolved")})))
    tag = "rec-" + datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    print("baseline ({}): resetting the site to its starting state ...".format(a.arch), flush=True)
    rec = run(a.host, tag + "-baseline", "trial_baseline", {"architecture": "lunar_lantern"} if a.arch == "lunar_lantern" else None)
    if rec["state"] != "COMPLETED":
        raise SystemExit("baseline {}: {}".format(rec["state"], rec.get("reason")))
    input("Ready. Start the OBS recording, then press Enter here to start the placements ... ")
    t0 = time.time()
    OUT.mkdir(parents=True, exist_ok=True)
    f = OUT / "{}_{}_placements.csv".format(tag, a.arch)
    with open(f, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["placement", "state", "start_s", "end_s", "duration_s"])
        for n in range(a.first, a.last + 1):
            s = time.time() - t0
            rec = run(a.host, "{}-p{:02d}".format(tag, n), "place_p{:02d}".format(n))
            e = time.time() - t0
            w.writerow(["P{:02d}".format(n), rec["state"], round(s, 1), round(e, 1), round(e - s, 1)]); fh.flush()
            print("P{:02d} {}  {:6.1f} -> {:6.1f} s ({:.1f} s)".format(n, rec["state"], s, e, e - s), flush=True)
            if rec["state"] != "COMPLETED":
                print("stopped: {}".format(rec.get("reason")))
                break
            if a.gap:
                time.sleep(a.gap)
    print("cut points:", f)


if __name__ == "__main__":
    main()
