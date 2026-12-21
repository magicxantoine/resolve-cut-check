"""Report long video events in a single-track CMX 3600 cut list."""
import argparse
import re
from pathlib import Path


def frames(tc, fps):
    if not re.fullmatch(r'\d\d:\d\d:\d\d:\d\d', tc):
        raise ValueError(f'Unsupported timecode: {tc}')
    h, m, s, f = map(int, tc.split(':'))
    if h >= 24 or max(m, s) >= 60 or f >= fps:
        raise ValueError(f'Invalid timecode: {tc}')
    return ((h * 60 + m) * 60 + s) * fps + f


def report(lines, fps=25, limit=8):
    count = 0
    hits = []
    for line in lines:
        fields = line.split()
        if line.strip().upper() == 'FCM: DROP FRAME':
            raise ValueError('Drop-frame EDL is unsupported')
        if not fields or not fields[0].isdigit():
            continue
        if len(fields) < 3:
            raise ValueError(f'Incomplete event: {line}')
        if fields[2] != 'V':
            continue
        if len(fields) != 8 or fields[3] != 'C':
            raise ValueError(f'Expected a simple cut: {line}')
        start, end = fields[-2:]
        duration = frames(end, fps) - frames(start, fps)
        if duration <= 0:
            raise ValueError(f'Invalid record interval: {line}')
        count += 1
        if duration > limit * fps:
            hits.append(f'{fields[0]}  {start} -> {end}  {duration / fps:.2f}s')
    if not count:
        raise ValueError('No V events found')
    return [*hits, f'{len(hits)} of {count} cuts exceed {limit:g}s']


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('edl', type=Path)
    parser.add_argument('--fps', type=int, choices=[24, 25, 30, 50, 60], default=25)
    parser.add_argument('--limit', type=float, default=8)
    args = parser.parse_args()
    if not 0 < args.limit < float('inf'):
        parser.error('Limit must be positive and finite')
    try:
        print(*report(args.edl.read_text(encoding='utf-8-sig').splitlines(),
                      args.fps, args.limit), sep='\n')
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
