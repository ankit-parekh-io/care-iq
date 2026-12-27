# CareIQ

ContextCon · Challenge 6 · Patient Context, Governed

Three role-specific agents use separate clinical, pharmacy and billing datapacks.

Open CareIQ.html from the extracted ZIP. Choose Accounts and clinical, then switch to billing. Inspect F01 in pharmacy and F02 in clinical.

[Live Meko verification](https://github.com/ankit-parekh-io/care-iq/actions/runs/52143646288) · [Pitch](./CareIQ-Pitch.pdf) · [Video](./CareIQ.mp4)

## Design and limits

CareIQ uses three fictional cases, three roles and three scopes. The full cross-product produces 27 requests. Accounts can read billing only, Reconcile can read pharmacy only, and Summary can read clinical only. The gateway denies every other pairing, including unknown roles, before calling the Meko adapter. Each allowed output is saved to the same scope. The log contains 9 seed writes, 9 reads, 9 result writes and 18 denials. Each request lists its event IDs.

The dashboard is a reviewer simulation with all synthetic results in the page. Role checks are in the Python application under one Meko identity. They do not provide server-level identity isolation. No real health data, diagnoses, dosing or treatment suggestions are involved. The code intersection is a fictional data consistency check only. Do not use this prototype for clinical work.

## Reproduce

Use Python 3.10+ from the extracted directory. The interactive viewer replays the supplied live results locally. No live credentials are bundled.

    python3 -m unittest
    python3 main.py
    python3 dashboard.py

Offline mode writes fixture.json. The viewer reads only live.json at build time. For a fresh run start [Meko](https://docs.mekodata.ai/quick-start/) with meko-cli on PATH and use a copy of this folder. Each invocation creates new synthetic datapacks and leaves them for inspection. Live mode never silently switches to fixtures.

    python3 main.py --live
    python3 dashboard.py

The recorded run used the official Meko 1.20261215.0 Linux x64 release. The temporary verification workflow was removed. The slides and video document that run. All records are synthetic.
