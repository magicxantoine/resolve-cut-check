# Resolve Cut Check

Review long shots in a podcast or interview edit. This small Python CLI reads a CMX 3600 EDL and prints the timeline in/out points of video events longer than your chosen threshold. It never edits your project or uploads footage.

## Quick start

Use Python 3.9+ with no extra packages. From this folder, run

    python3 cutcheck.py demo.edl

Expected output

    002  01:00:08:00 -> 01:00:17:12  9.48s
    1 of 2 cuts exceed 8s

## Check your edit

Export a single video track as a CMX 3600 EDL from DaVinci Resolve. Use the timeline frame rate. For example, to review shots longer than six seconds at 25 fps, run

    python3 cutcheck.py "Interview.edl" --fps 25 --limit 6

Jump to each reported record timecode in Resolve and decide whether the moment deserves a cut. Exactly six seconds passes this check.

## Scope

Supports simple V cuts at integer 24, 25, 30, 50 or 60 fps. Other track codes are ignored. Use a flattened edit. Stacked angles, transitions, fractional rates, drop-frame and midnight rollover are outside scope. Each event is counted separately, including adjacent cuts to the same camera.

Tested on synthetic data only. Run tests with `python3 -m unittest`. Contributions with anonymized EDL examples are welcome. Remove client names, clip names and paths before sharing.
