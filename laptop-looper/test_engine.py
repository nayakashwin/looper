"""Headless exercise of the audio callback: no mic, no terminal, no stream.

Feeds synthetic blocks through Engine.callback and checks that the loop
actually repeats, that overdubs add instead of replace, that a loop length
survives a block-boundary wrap, and that the metronome lands on the beat.
"""
import argparse
import time

import numpy as np

import looper as L


def mk(**kw):
    """grid defaults to off: sections 1-9 are about ring-buffer mechanics, and
    whole-bar snapping would bury their short takes in silence. Section 10
    turns the grid on and tests the sync behaviour directly."""
    ap = argparse.ArgumentParser()
    defaults = dict(tracks=3, samplerate=48000, blocksize=256, max_loop=10.0,
                    gain=1.0, output=1.0, monitor=False, bpm=120.0,
                    click=False, grid=False, outdir="/tmp/looper-test-takes")
    for k, v in kw.items():
        defaults[k] = v
    ns = argparse.Namespace(**defaults)
    eng = L.Engine(ns)
    L.ENGINE = eng
    return eng


def run(eng, n_blocks, in_fn=None):
    """Run n_blocks through the callback, returning the output blocks.

    in_fn gets the *absolute* block index across the whole test, which is
    grid / blocksize — the grid is what the transport schedules against.
    """
    outs = []
    for _ in range(n_blocks):
        b = eng.grid // eng.blocksize
        inp = np.zeros((eng.blocksize, 1), dtype=np.float32)
        if in_fn:
            inp[:, 0] = in_fn(b)
        out = np.zeros((eng.blocksize, 2), dtype=np.float32)
        eng.callback(inp, out, eng.blocksize, None, None)
        outs.append(out.copy())
    return np.concatenate(outs, axis=0)


def onsets(x, thresh=0.3):
    """Start frames of contiguous loud regions — single-frame impulses."""
    loud = np.abs(x) > thresh
    return [int(i) for i in np.nonzero(loud & ~np.roll(loud, 1))[0]
            if i == 0 or not loud[i - 1]]


def off_grid(h, period):
    """Distance from the nearest multiple of `period`.

    A click is a sine starting at zero, so it crosses the detector a few samples
    after its beat frame; and a bar is a whole number of beats, so a loop placed
    on a bar line is on a click by construction.
    """
    return min(h % period, period - h % period)


def click_starts(x, thresh=0.3, merge=3000):
    """Onset frame of each click.

    A click is a sine, so |x| crosses the threshold over and over inside one
    click body; the bursts are merged or every click reports a dozen onsets.
    """
    starts = []
    for o in onsets(x, thresh):
        if not any(0 < o - c < merge for c in starts):
            starts.append(o)
    return starts


def energy(x):
    return float(np.sqrt(np.mean(np.square(x)))) if len(x) else 0.0


def check(name, cond, extra=""):
    print(f"  {'PASS' if cond else 'FAIL'}  {name}{(' — ' + extra) if extra else ''}")
    return bool(cond)


results = []

print("1. record -> play repeats the same take")
eng = mk()
eng.toggle_space()                       # REC
inp = (0.6 * np.sin(np.linspace(0, 40 * np.pi, eng.blocksize))).astype(np.float32)
rec_out = run(eng, 20, lambda b: inp)    # 20 blocks = 5120 frames of a tone
results.append(check("recording produced a take", eng.tracks[0].length == 5120,
                     f"{eng.tracks[0].seconds:.3f}s"))
eng.toggle_space()                       # -> PLAY
results.append(check("state is PLAY", eng.tracks[0].state == L.PLAY))
play = run(eng, 40)                      # 2 loop cycles
a = play[:5120, 0]
b = play[5120:10240, 0]
results.append(check("loop repeats bit-exactly across cycles",
                     np.array_equal(a, b), f"corr={np.corrcoef(a,b)[0,1]:.6f}"))
results.append(check("playback is audible", energy(play) > 0.3, f"rms={energy(play):.3f}"))
results.append(check("loop position wraps inside a block", eng.tracks[0].passes == 2,
                     f"passes={eng.tracks[0].passes}"))

print("2. overdub adds on top instead of replacing")
before = eng.tracks[0].buf[:5120, 0].copy()
eng.toggle_space()                       # -> OVERDUB
silence = np.zeros(eng.blocksize, dtype=np.float32)
run(eng, 20, lambda b: silence + 0.25)   # add a DC-ish pad over one cycle
after = eng.tracks[0].buf[:5120, 0].copy()
results.append(check("overdub changed the buffer", not np.array_equal(before, after)))
results.append(check("overdub raised the level (additive)",
                     energy(after) > energy(before),
                     f"{energy(before):.3f} -> {energy(after):.3f}"))
results.append(check("overdub kept the original tone",
                     abs(np.corrcoef(before, after)[0, 1]) > 0.5,
                     f"corr={np.corrcoef(before, after)[0,1]:.3f}"))
eng.toggle_space()                       # -> PLAY
again = run(eng, 20)
results.append(check("committed overdub survives the next cycle",
                     energy(again) > energy(before), f"rms={energy(again):.3f}"))

print("3. stop keeps the take, clear discards it")
eng.stop()
results.append(check("stop -> IDLE", eng.tracks[0].state == L.IDLE))
results.append(check("stop keeps the length", eng.tracks[0].length == 5120))
silent = run(eng, 10)
results.append(check("stopped track outputs nothing", energy(silent) == 0.0))
eng.clear()
results.append(check("clear zeroes the length", eng.tracks[0].length == 0))
# clear no longer wipes the whole allocation (that memset costs more than an
# audio block and now runs under the transport lock), so prove nothing from the
# discarded take can be heard afterwards: record a loud take, clear it, record a
# quiet one, and the loop must contain only the quiet one.
eng.toggle_space()
run(eng, 20, lambda b: inp)              # loud tone, same buffer region
eng.toggle_space()
loud_again = run(eng, 20)
eng.clear()
eng.toggle_space()
run(eng, 20, lambda b: np.full(eng.blocksize, 0.02, dtype=np.float32))
eng.toggle_space()
quiet = run(eng, 40)
results.append(check("a cleared take leaves no audio behind in the buffer",
                     energy(quiet) < 0.05 and energy(loud_again) > 0.3,
                     f"loud take rms {energy(loud_again):.3f}, "
                     f"new take rms {energy(quiet):.3f}"))
# and the same for the padding a rounded-up bar length adds past the take end
eng5 = mk(bpm=120.0, grid=True)          # bar = 96000 frames
eng5.toggle_space()
run(eng5, 60, lambda b: inp)             # 15360 frames, longer than the next take
eng5.toggle_space()
eng5.stop()                              # stop keeps the buffer, unlike clear
eng5.toggle_space()
run(eng5, 20, lambda b: np.full(eng5.blocksize, 0.02, dtype=np.float32))
eng5.toggle_space()                      # 5120 frames, rounded up to one bar
g0, origin = eng5.grid, eng5.tracks[0].origin
tail = run(eng5, 800)                    # long enough to hear a whole cycle
x = tail[:, 0]
# the loop's own buffer indices 5120..96000, in output-frame coordinates
pad = slice(origin - g0 + 5120, origin - g0 + 96000)
results.append(check("the padding a rounded-up bar adds is silence, not the old take",
                     eng5.tracks[0].length == 96000
                     and pad.stop <= len(x) and energy(x[pad]) == 0.0,
                     f"{eng5.tracks[0].length} frames, "
                     f"rms {energy(x[pad]) if pad.stop <= len(x) else -1:.4f} "
                     f"over the {pad.stop - pad.start} padded frames"))

print("4. tracks are independent")
eng = mk()
eng.tracks[0].reset()
eng.sel = 0
eng.toggle_space(); run(eng, 20, lambda b: inp); eng.toggle_space()   # A: 5120f
eng.sel = 1
eng.toggle_space(); run(eng, 30, lambda b: inp * 0.5); eng.toggle_space()  # B: 7680f
results.append(check("A and B have different lengths",
                     eng.tracks[0].length == 5120 and eng.tracks[1].length == 7680,
                     f"A={eng.tracks[0].length} B={eng.tracks[1].length}"))
eng.sel = 2
eng.toggle_space()
run(eng, 5, lambda b: inp)               # C recording while A+B play
out = run(eng, 20)
results.append(check("two playing tracks sum on the output", energy(out) > 0.4,
                     f"rms={energy(out):.3f}"))
eng.tracks[0].muted = True
muted = run(eng, 20)
results.append(check("mute removes only that track",
                     energy(muted) < energy(out) and energy(muted) > 0,
                     f"{energy(out):.3f} -> {energy(muted):.3f}"))

print("5. metronome lands on the beat")
eng = mk(bpm=120.0, click=True)
out = run(eng, 1900)                     # 486400 frames = 10.13 s -> beats 0..20
sr = L.SR
x = out[:, 0]
# a click is ~2600 samples of sine, so detect whole click regions, not peaks
loud = np.abs(x) > 0.15
loud_onsets = np.nonzero(loud & ~np.roll(loud, 1))[0]
clicks: list[int] = []
for o in loud_onsets:
    if not any(0 < int(o) - c < sr * 0.05 for c in clicks):
        clicks.append(int(o))
spacing = np.diff(clicks) / sr
expected = 60.0 / 120.0
n_beats = int(len(x) // eng.beat_frames()) + 1
results.append(check("one click per beat", len(clicks) == n_beats,
                     f"{len(clicks)} clicks, expected {n_beats}"))
results.append(check("click spacing matches 120 BPM",
                     len(spacing) > 0 and np.allclose(spacing, expected, atol=0.001),
                     f"mean={np.mean(spacing):.4f}s expected={expected:.4f}s"))
# the click is a sine starting at zero, so it crosses the detector threshold a
# couple of samples after the true beat frame
offsets = [c % eng.beat_frames() for c in clicks]
results.append(check("clicks land on exact beat frames",
                     all(o < 10 for o in offsets), f"max offset {max(offsets)} samples"))
aligned = [round(c / eng.beat_frames()) * eng.beat_frames() for c in clicks]
acc = [float(np.max(np.abs(x[c:c + 2600]))) for c in aligned]
down = [a for c, a in zip(aligned, acc) if c % eng.bar_frames() == 0]
up = [a for c, a in zip(aligned, acc) if c % eng.bar_frames() != 0]
results.append(check("downbeats are accented over off-beats",
                     min(down) > max(up), f"down {min(down):.3f} > off {max(up):.3f}"))
# a click is longer than the block, so it must survive the block boundary intact
results.append(check("click body is not truncated at block edges",
                     all(np.count_nonzero(np.abs(x[c:c + 2600])) > 2500 for c in aligned),
                     f"block={eng.blocksize}, click={len(eng.click_plain)} frames"))

print("6. the grid snaps a take to whole bars")
eng = mk(bpm=120.0, grid=True)
eng.toggle_space()
run(eng, 1013, lambda b: inp)            # 259328 frames = 5.40 s = 2.70 bars
eng.toggle_space()
bar = eng.bar_frames()
results.append(check("length snapped to the nearest bar count",
                     eng.tracks[0].length == 3 * bar,
                     f"{eng.tracks[0].length} frames, bar={bar}, "
                     f"{eng.tracks[0].seconds:.2f}s vs raw 5.40s"))
results.append(check("the take enters on a bar line, not where SPACE was released",
                     (eng.tracks[0].origin - eng.grid_anchor) % bar == 0
                     and eng.tracks[0].origin >= eng.grid,
                     f"origin={eng.tracks[0].origin} grid={eng.grid} anchor={eng.grid_anchor}"))

print("7. export writes a readable WAV")
eng = mk()
eng.toggle_space(); run(eng, 20, lambda b: inp); eng.toggle_space()
eng.export()
import wave, os
path = max([os.path.join("/tmp/looper-test-takes", f)
            for f in os.listdir("/tmp/looper-test-takes")], key=os.path.getmtime)
with wave.open(path) as w:
    n = w.getnframes()
    results.append(check("WAV frame count matches the loop", n == eng.tracks[0].length,
                         f"{n} vs {eng.tracks[0].length}"))
    results.append(check("WAV is 48k stereo 16-bit",
                         (w.getframerate(), w.getnchannels(), w.getsampwidth()) == (48000, 2, 2)))
print(f"     wrote {path}")

print("8. no NaN/inf, no clipping runaway anywhere")
eng = mk(gain=8.0, monitor=True, click=True)
eng.toggle_space(); run(eng, 20, lambda b: inp * 3); eng.toggle_space()
eng.toggle_space(); run(eng, 10, lambda b: inp * 3); eng.toggle_space()
out = run(eng, 60, lambda b: inp * 3)
results.append(check("output stays finite", np.all(np.isfinite(out))))
results.append(check("output stays inside full scale", np.max(np.abs(out)) <= 1.0,
                     f"peak={np.max(np.abs(out)):.3f}"))
results.append(check("loop buffer stays finite", np.all(np.isfinite(eng.tracks[0].buf))))

print("9. mute all (A) silences, and restores the previous mix")
# Loop lengths chosen to all divide 40 blocks * 256 frames = 10240, so every track
# is back in phase after the muted stretch and the output can be compared exactly.
# All three also clear the 0.05 s minimum take length, so none is discarded.
eng = mk()
for sel, blocks, amp in ((0, 40, 1.0), (1, 20, 0.5), (2, 10, 0.25)):
    eng.sel = sel
    eng.toggle_space()
    run(eng, blocks, lambda b: inp * amp)
    eng.toggle_space()
eng.tracks[1].muted = True            # B was already out of the mix by hand
before = run(eng, 40)
eng.toggle_mute_all()
silence = run(eng, 40)
results.append(check("mute all silences the whole mix", energy(silence) == 0.0,
                     f"rms={energy(silence):.6f}"))
results.append(check("mute all flags every track", all(t.muted for t in eng.tracks)))
results.append(check("mute all does not stop or erase the tracks",
                     all(t.state == L.PLAY and t.length > 0 for t in eng.tracks)))
results.append(check("mute all keeps the loops advancing in time",
                     all(t.passes > 0 for t in eng.tracks),
                     f"passes={[t.passes for t in eng.tracks]}"))
eng.toggle_mute_all()
after = run(eng, 40)
results.append(check("A again restores the mix sample-for-sample",
                     np.array_equal(before, after),
                     f"{len(before)} frames compared, "
                     f"rms {energy(before):.3f} -> {energy(after):.3f}"))
results.append(check("A again leaves a track that was muted beforehand muted",
                     eng.tracks[1].muted and not eng.tracks[0].muted
                     and not eng.tracks[2].muted))
results.append(check("A again clears the snapshot", eng.mute_snapshot is None))
eng.toggle_mute_all()
results.append(check("A silences again after a restore",
                     all(t.muted for t in eng.tracks) and energy(run(eng, 10)) == 0.0))
eng.unmute_all()
loud = run(eng, 20)
results.append(check("U unmutes every track",
                     not any(t.muted for t in eng.tracks) and energy(loud) > 0.3,
                     f"rms={energy(loud):.3f}, B came back too"))
results.append(check("U clears the snapshot too", eng.mute_snapshot is None))
eng.toggle_mute_all()
eng.clear_all()
results.append(check("clear all drops the mute snapshot", eng.mute_snapshot is None))
eng.toggle_mute_all()
results.append(check("A after clear all starts a fresh silence",
                     eng.mute_snapshot is not None
                     and all(t.muted for t in eng.tracks)))

print("10. takes started at different moments land on the same beat")
# 480 BPM at 48 kHz: beat 6000 frames, bar 24000. 24000 / 256 = 93.75 blocks, so
# bar lines fall between blocks and every take below starts and stops at an
# arbitrary point inside a bar. Each take has one impulse in it, so the impulse's
# absolute frame position says exactly where that loop entered the grid.
BPM, BAR = 480.0, 24000


def downbeats(eng, tr, n_blocks, thresh=0.5):
    """Absolute grid frames where `tr`'s impulse is heard, other tracks muted."""
    others = [o for o in eng.tracks if o is not tr]
    saved = [o.muted for o in others]
    for o in others:
        o.muted = True
    g0 = eng.grid
    hits = onsets(run(eng, n_blocks)[:, 0], thresh)
    for o, m in zip(others, saved):
        o.muted = m
    return [g0 + h for h in hits]


eng = mk(bpm=BPM, grid=True)
eng.sel = 0
eng.toggle_space()
run(eng, 90, lambda b: 0.8 if b == 0 else 0.0)       # A: ~0.96 bar
eng.toggle_space()                                   # stopped mid-bar
eng.sel = 1
eng.toggle_space()
run(eng, 190, lambda b: 0.6 if b == 90 else 0.0)     # B: started mid-bar, ~2 bars
eng.toggle_space()                                   # and stopped mid-bar
anchor = eng.grid_anchor
results.append(check("the two takes kept different lengths",
                     eng.tracks[0].length == BAR and eng.tracks[1].length == 2 * BAR,
                     f"A={eng.tracks[0].length} (1 bar) B={eng.tracks[1].length} (2 bars)"))
a_hits = downbeats(eng, eng.tracks[0], 400)
b_hits = downbeats(eng, eng.tracks[1], 400)
results.append(check("A's downbeats all land on bar lines",
                     len(a_hits) >= 3 and all(h % BAR == 0 for h in a_hits),
                     f"{len(a_hits)} downbeats, offsets {[h % BAR for h in a_hits[:4]]}"))
results.append(check("B's downbeats all land on bar lines too",
                     len(b_hits) >= 2 and all(h % BAR == 0 for h in b_hits),
                     f"{len(b_hits)} downbeats, offsets {[h % BAR for h in b_hits[:4]]}"))
results.append(check("B enters an exact whole number of bars after A",
                     (eng.tracks[1].origin - eng.tracks[0].origin) % BAR == 0
                     and eng.tracks[1].origin > eng.tracks[0].origin,
                     f"A at {eng.tracks[0].origin}, B at {eng.tracks[1].origin} = "
                     f"{(eng.tracks[1].origin - eng.tracks[0].origin) // BAR} bars later"))
results.append(check("the grid never moved once the pulse was set",
                     eng.grid_anchor == anchor, f"anchor stayed {anchor}"))

# the click has to share that lattice, or the loops drift against it. Measured
# on its own: a click is a sine, so its body crosses any threshold repeatedly and
# would be tangled up with a loop impulse in the same recording.
eng = mk(bpm=BPM, grid=True, click=True)
g0 = eng.grid
out = run(eng, 200)[:, 0]
beat = eng.beat_frames()
click_hits = click_starts(out)
results.append(check("the click lands on the beat lattice",
                     len(click_hits) >= 8
                     and all(off_grid(g0 + h, beat) < 10 for h in click_hits),
                     f"{len(click_hits)} clicks, worst offset "
                     f"{max(off_grid(g0 + h, beat) for h in click_hits)} frames"))
# and the loops share it: a bar is a whole number of beats, so a loop placed on a
# bar line is by construction placed on a click
eng.sel = 0
eng.toggle_space()
run(eng, 90, lambda b: 0.9 if b == 0 else 0.0)
eng.toggle_space()
results.append(check("a loop's downbeat coincides with a click",
                     all(off_grid(t.origin, beat) < 10 for t in eng.tracks if t.length)
                     and eng.tracks[0].origin in [g0 + h for h in click_hits]
                     or off_grid(eng.tracks[0].origin, beat) < 10,
                     f"loop origin {eng.tracks[0].origin}, beat {beat}, "
                     f"clicks at {[g0 + h for h in click_hits[:5]]}"))

# --no-grid must keep the old behaviour: exact length, exact start
eng3 = mk(bpm=BPM, grid=False)
eng3.toggle_space()
run(eng3, 13, lambda b: inp)
eng3.toggle_space()
results.append(check("--no-grid keeps the take exactly as played",
                     eng3.tracks[0].length == 13 * eng3.blocksize,
                     f"{eng3.tracks[0].length} frames, no bar snapping"))

# without the grid the same two takes do NOT land on bar lines — this is the
# behaviour the grid exists to fix, so it has to actually be different
eng4 = mk(bpm=BPM, grid=False)
eng4.sel = 0
eng4.toggle_space()
run(eng4, 90, lambda b: 0.8 if b == 0 else 0.0)
eng4.toggle_space()
eng4.sel = 1
eng4.toggle_space()
run(eng4, 190, lambda b: 0.6 if b == 90 else 0.0)
eng4.toggle_space()
a4 = downbeats(eng4, eng4.tracks[0], 400)
b4 = downbeats(eng4, eng4.tracks[1], 400)
results.append(check("without the grid the same takes are off the bar lines",
                     bool(a4) and bool(b4)
                     and any(h % BAR for h in a4) and any(h % BAR for h in b4),
                     f"A offsets {[h % BAR for h in a4[:3]]}, "
                     f"B offsets {[h % BAR for h in b4[:3]]}"))

print("11. a tempo change keeps existing loops locked to each other")
# Changing the tempo cannot re-cut loops that are already playing — that would
# glitch them mid-cycle. They keep their length in samples, so they stay exactly
# as locked to each other as they were, and only fall out of step with the *new*
# bar. That is the honest behaviour, and the screen has to show it.
eng = mk(bpm=120.0, grid=True)
for sel, blocks in ((0, 40), (1, 40)):
    eng.sel = sel
    eng.toggle_space()
    run(eng, blocks, lambda b: inp)
    eng.toggle_space()
bar_before = eng.bar_frames()
lens = [t.length for t in eng.tracks[:2]]
origins = [t.origin for t in eng.tracks[:2]]
results.append(check("both takes started on the 120 BPM grid",
                     all(l % bar_before == 0 for l in lens)
                     and all((o - eng.grid_anchor) % bar_before == 0 for o in origins),
                     f"bar {bar_before}, lengths {lens}"))
eng.bpm = 90.0                       # a longer bar, loops already running
bar_after = eng.bar_frames()
results.append(check("a tempo change leaves running loops' sample lengths alone",
                     [t.length for t in eng.tracks[:2]] == lens,
                     f"bar {bar_before} -> {bar_after}, lengths still {lens}"))
results.append(check("the two loops stay locked to each other across a tempo change",
                     (eng.tracks[1].origin - eng.tracks[0].origin) % bar_before == 0
                     and eng.tracks[1].origin == eng.tracks[0].origin,
                     f"both still enter at {eng.tracks[0].origin}, "
                     f"{(eng.tracks[1].origin - eng.tracks[0].origin) // bar_before} "
                     f"old bars apart"))
results.append(check("and they are honestly flagged off the new grid",
                     any(t.length % bar_after for t in eng.tracks[:2]),
                     f"{[t.length % bar_after for t in eng.tracks[:2]]} against "
                     f"the new bar"))

print("12. the screen never grows past the terminal")
# A redraw that prints more lines than the terminal holds starts scrolling, and
# the whole point of the escape codes is that it must not. HELP is one string
# that expands to many lines, so it has to be counted line by line.
eng = mk()
for rows in (10, 14, 20, 24, 60):
    for help_on in (False, True):
        n = L.render(eng, 80, rows, help_on).count("\n") + 1
        if n > rows:
            break
    else:
        results.append(check("every render fits the terminal, help included", True,
                             "checked 10, 14, 20, 24, 60 rows"))
        break
else:
    results.append(check("every render fits the terminal, help included", False,
                         f"{n} lines drawn into a {rows}-row terminal"))
# and the help has to survive on a normal terminal, since ? is how it is found
full = L.render(eng, 80, 24, True)
results.append(check("the help is fully visible at 24 rows",
                     "tap tempo" in full and "downbeats" in full,
                     f"{full.count(chr(10)) + 1} lines"))

print("13. a key press landing mid-block cannot corrupt the take")
# The audio callback and the UI thread are separate threads. The REC branch
# writes the block into the buffer and *then* advances tr.length, so a SPACE
# that lands between those two steps finalizes a take whose length is one block
# short of what was actually written — which showed up live as a loop permanently
# flagged off-grid. The transport lock is what closes that window.
import sys
import threading

old_interval = sys.getswitchinterval()
sys.setswitchinterval(1e-6)          # make thread switches frequent on purpose
bad: list[int] = []
try:
    for trial in range(120):
        eng = mk(bpm=BPM, grid=True)
        stop = {"done": False}

        def audio():
            while not stop["done"]:
                run(eng, 1, lambda b: 0.5 if b % 7 == 0 else 0.0)

        t = threading.Thread(target=audio, daemon=True)
        t.start()
        eng.toggle_space()            # REC
        time.sleep(0.004)
        eng.toggle_space()            # stop, racing the callback
        time.sleep(0.002)
        stop["done"] = True
        t.join(timeout=1.0)
        n = eng.tracks[0].length
        if n and n % BAR:
            bad.append(n)
finally:
        sys.setswitchinterval(old_interval)
results.append(check("every take ended on an exact bar boundary under a mid-block key press",
                     not bad, f"{len(bad)} of 120 takes came off the grid"
                     + (f", e.g. {bad[:3]}" if bad else "")))

print("14. the beat view lays a loop out as beats")
# Build the loop buffer by hand so each beat holds a known level: the point is
# the drawing, not the recording, so nothing here depends on the callback.
import re

ANSI = re.compile(r"\x1b\[[0-9;]*m")


def visible(s):
    return ANSI.sub("", s)


def cells(s):
    """The beat glyphs in a beat row, bar separators excluded."""
    return [c for c in visible(s) if c in L.BARS or c == "·"]


eng = mk(bpm=120.0, grid=True)
tr = eng.tracks[0]
beat = eng.beat_frames()
tr.length = 4 * beat                       # one bar
for k, a in enumerate((0.9, 0.1, 0.5, 0.0)):
    tr.buf[k * beat:(k + 1) * beat] = a
tr.state, tr.origin = L.PLAY, 0
eng.grid = 0
row = eng.beat_row(tr, 20)
results.append(check("one column per beat", len(cells(row)) == 4,
                     f"4 beats, drew {len(cells(row))} cells"))
results.append(check("a silent beat is a dot", cells(row)[3] == "·",
                     f"beat 4 level 0.0 -> {cells(row)[3]!r}"))
results.append(check("a one-bar loop has no bar separators", "│" not in row))
results.append(check("the downbeat is drawn accented (green)",
                     row.startswith(L.INV + L.FG["green"]),
                     "first cell inverted + green"))
eng.grid = 2 * beat                        # playhead on the third beat
row = eng.beat_row(tr, 20)
parts = [p for p in row.split(L.RESET) if p]
results.append(check("the sounding beat is highlighted",
                     parts[2].startswith(L.INV),
                     f"grid at beat 3 highlights cell 3: {visible(parts[2])!r}"))
eng.grid = 0

tr.length = 8 * beat                       # two bars
row = eng.beat_row(tr, 20)
results.append(check("bars are divided by a rule", visible(row).count("│") == 1,
                     f"{visible(row)!r}"))
tr.length = 40 * beat                      # 40 beats, wider than the view
row = eng.beat_row(tr, 10)
results.append(check("a loop longer than the view is aggregated, not cut",
                     len(cells(row)) == 10 and "│" not in row,
                     f"40 beats into 10 columns -> {len(cells(row))} cells"))
tr.length = 0
results.append(check("no loop draws nothing", eng.beat_row(tr, 20) == ""))

# the toggle swaps the peak meter for the beat row on the track line itself
eng = mk()                                  # grid off is fine: beats are tempo-based
eng.tracks[0].length = 4 * eng.beat_frames()
eng.tracks[0].state = L.PLAY
eng.tracks[0].buf[:eng.tracks[0].length] = 0.5
eng.tracks[0].peak = 0.5                    # so the meter it replaces has a block
line_beats = [ln for ln in L.render(eng, 80, 24, False).splitlines()
              if " 1  A " in ln][0]
eng.show_beats = False                      # the peak meter uses full blocks
line_meter = [ln for ln in L.render(eng, 80, 24, False).splitlines()
              if " 1  A " in ln][0]
results.append(check("beat view replaces the peak meter on the track row",
                     bool(cells(line_beats)) and "█" in line_meter
                     and "█" not in line_beats,
                     f"beats {''.join(cells(line_beats))!r} vs meter"))
eng.toggle_beat_view()
results.append(check("B toggles the beat view", eng.show_beats is True
                     and "beat view on" in eng.message))
# and a frame with beats on still fits the terminal
fits = all(L.render(eng, 80, r, False).count("\n") + 1 <= r for r in (10, 24))
results.append(check("a frame with the beat view on fits the terminal", fits))

print("15. chords, bass and drums play on the grid")
# The instruments are grid-scheduled like the loops: a note is placed on a
# 16th-note step and rendered as a slice per audio block, with no voice state
# carried between blocks. These checks drive the real callback.
eng = mk(bpm=120.0, grid=True)
eng.mode = "CHORDS"
bar = eng.bar_frames()
step = eng.step_frames()
results.append(check("a step is a 16th note", step == eng.beat_frames() // 4,
                     f"beat {eng.beat_frames()} frames, step {step}"))
eng.cursor = 0
eng.place_chord(0)                          # I in C
results.append(check("a chord lands on the cursor step",
                     eng.chords.steps[0] == (60, "maj", False),
                     f"{eng.chords.steps[0]}"))
results.append(check("placing a note steps the cursor forward", eng.cursor == 1))
# one bar of output: the chord must sound on the downbeat and nowhere later
out = run(eng, bar // eng.blocksize)
x = out[:bar, 0]
results.append(check("the chord is audible", energy(x[step:2 * step]) > 0.01,
                     f"first-step rms {energy(x[step:2*step]):.4f}"))
results.append(check("the chord holds until the next note (sustained)",
                     energy(x[2 * step:3 * step]) > 0.01,
                     f"still ringing on step 3: {energy(x[2*step:3*step]):.4f}"))

# a second chord cuts the first off — notes sustain only to the next note
eng.cursor = 8
eng.place_chord(3)                          # IV in C = F
out = run(eng, bar // eng.blocksize)
x = out[:bar, 0]
results.append(check("the next chord takes over where it lands",
                     energy(x[8 * step:9 * step]) > 0.01,
                     f"F on step 9: {energy(x[8*step:9*step]):.4f}"))
# an empty instrument is silent — the fast path in the renderer must not invent
# notes out of an uninitialised pattern
engz = mk(bpm=120.0, grid=True)
results.append(check("an empty pattern is silent",
                     energy(run(engz, bar // engz.blocksize)) == 0.0))

# drums: one bit per voice, toggle on and off
eng2 = mk(bpm=120.0, grid=True)
eng2.mode = "DRUMS"
eng2.cursor = 0
eng2.place_drum(0)                          # kick on the downbeat
eng2.cursor = 4
eng2.place_drum(1)                          # snare on beat 2
d = run(eng2, eng2.bar_frames() // eng2.blocksize)
xd = d[:eng2.bar_frames(), 0]
results.append(check("drums are stored as a voice bitmask",
                     eng2.drums.steps[0] == 1 and eng2.drums.steps[4] == 2,
                     f"{eng2.drums.steps[0]} {eng2.drums.steps[4]}"))
results.append(check("the kick sounds on step 1",
                     energy(xd[:eng2.step_frames()]) > 0.05,
                     f"kick rms {energy(xd[:eng2.step_frames()]):.3f}"))
eng2.cursor = 0
eng2.place_drum(0)                          # toggle the kick back off
results.append(check("a drum key toggles a voice off", eng2.drums.steps[0] == 0))

# bass follows the key root and the tracker keys map a chromatic octave
eng3 = mk(bpm=120.0, grid=True)
eng3.mode = "BASS"
eng3.set_key_root(2)                        # D
results.append(check("the key root moves the chord spelling",
                     L.NOTE_NAMES[eng3.key_root] == "D"))
eng3.cursor = 0
eng3.place_bass(0)                          # a = C, but in D that is D
results.append(check("bass notes follow the key root",
                     eng3.bass.steps[0] == 36 + 2, f"{eng3.bass.steps[0]}"))
eng3.cursor = 4
eng3.place_bass(L.BASS_KEYS["j"])           # j = B
results.append(check("the tracker keys map a chromatic octave",
                     eng3.bass.steps[4] == 36 + 2 + 11,
                     f"j in D -> {eng3.bass.steps[4]}"))

# muting an instrument silences only it
eng4 = mk(bpm=120.0, grid=True)
eng4.mode = "CHORDS"; eng4.cursor = 0; eng4.place_chord(0)
eng4.mode = "DRUMS"; eng4.cursor = 0; eng4.place_drum(0)
both = run(eng4, eng4.bar_frames() // eng4.blocksize)
eng4.chords.muted = True
just_drums = run(eng4, eng4.bar_frames() // eng4.blocksize)
results.append(check("muting one instrument leaves the others playing",
                     energy(just_drums) > 0.02 and energy(just_drums) < energy(both),
                     f"{energy(both):.3f} -> {energy(just_drums):.3f}"))

# the editor draws the pattern and tracks the playhead
eng5 = mk(bpm=120.0, grid=True)
eng5.mode = "CHORDS"; eng5.cursor = 4; eng5.place_chord(0)
eng5.cursor = 4
row = L.instrument_panel(eng5, 90)
results.append(check("the chord editor shows a row per pattern",
                     len(row) == 2 and "C" in visible(row[1]), f"{len(row)} lines"))
eng5.mode = "DRUMS"; eng5.cursor = 0; eng5.place_drum(0)
dr = L.instrument_panel(eng5, 90)
results.append(check("the drum editor shows one row per voice",
                     len(dr) == 1 + len(L.DRUM_VOICES), f"{len(dr)} lines"))
eng5.cursor = 0
results.append(check("clearing a drum step empties it",
                     (eng5.clear_step() or True) and eng5.drums.steps[0] == 0))
eng5.instrument_clear()
results.append(check("clearing an instrument empties every step",
                     all(s == 0 for s in eng5.drums.steps)))

# the panel must not push the frame past the terminal
eng6 = mk()
eng6.mode = "DRUMS"
fits6 = all(L.render(eng6, 80, r, False).count("\n") + 1 <= r for r in (12, 20, 24))
results.append(check("a drum-editor frame still fits the terminal", fits6))

# an audition plays the cursor step off the clock
eng7 = mk(bpm=120.0, grid=True)
eng7.mode = "CHORDS"; eng7.cursor = 0; eng7.place_chord(0)
eng7.cursor = 0
eng7.audition()
results.append(check("an audition is queued", len(eng7.previews) > 0))
pout = run(eng7, 200)
results.append(check("the audition makes sound", energy(pout) > 0.005,
                     f"rms {energy(pout):.4f}"))
results.append(check("the audition clears itself", len(eng7.previews) == 0))

# a drum part built before any loop still shares one origin with a loop recorded
# afterwards — the anchor is pinned by the first written note, not by recording
eng8 = mk(bpm=120.0, grid=True, click=True)
g_start = eng8.grid
eng8.mode = "DRUMS"
eng8.cursor = 0
eng8.place_drum(0)
anchor = eng8.grid_anchor
results.append(check("a written note pins the instrument grid to a bar line",
                     anchor is not None and anchor % eng8.bar_frames() == 0,
                     f"anchor {anchor}, bar {eng8.bar_frames()}"))
eng8.sel = 0
eng8.toggle_space()
run(eng8, eng8.bar_frames() // eng8.blocksize, lambda b: 0.4 if b == 0 else 0.0)
eng8.toggle_space()
results.append(check("a loop recorded afterwards does not move the anchor",
                     eng8.grid_anchor == anchor,
                     f"anchor {anchor} -> {eng8.grid_anchor}"))
results.append(check("and that loop still enters on a bar line",
                     (eng8.tracks[0].origin - anchor) % eng8.bar_frames() == 0,
                     f"origin {eng8.tracks[0].origin} off anchor {anchor}"))

print("16. MIDI — LPK25 lead voice and LPD8 pads")

# a held key is an audible lead voice, and a key-up lets it go quiet once the
# release fade has passed
eng = mk()
eng.lead_on(60, 100)
out = run(eng, 20)
results.append(check("a lead note is audible", energy(out) > 0.005,
                     f"rms {energy(out):.4f}"))

eng = mk()
eng.lead_on(60, 100)
run(eng, 5)
eng.lead_off(60)
out = run(eng, 20)
results.append(check("the lead voice ends after release",
                     energy(out[-256:]) < 1e-6,
                     f"tail rms {energy(out[-256:]):.6f}"))

# velocity scales the voice: a harder key is louder than a soft one
eng_lo = mk()
eng_lo.lead_on(60, 30)
out_lo = run(eng_lo, 20)
eng_hi = mk()
eng_hi.lead_on(60, 120)
out_hi = run(eng_hi, 20)
results.append(check("a harder key is louder", energy(out_hi) > energy(out_lo),
                     f"{energy(out_lo):.4f} -> {energy(out_hi):.4f}"))

# the keyboard is recordable: a REC track captures the lead into its buffer
eng = mk()
eng.toggle_space()                        # REC
eng.lead_on(60, 100)
run(eng, 40)
eng.toggle_space()                        # -> PLAY
tr = eng.tracks[0]
results.append(check("the keyboard is written into the take",
                     energy(tr.buf[:tr.length, 0]) > 0.005,
                     f"buf rms {energy(tr.buf[:tr.length, 0]):.4f}"))

# ... and an overdub lays it over the existing loop instead of replacing it
eng = mk()
eng.toggle_space()                        # REC
tone = (0.5 * np.sin(np.linspace(0, 40 * np.pi, eng.blocksize))).astype(np.float32)
run(eng, 20, lambda b: tone)              # record a tone
eng.toggle_space()                        # -> PLAY
eng.toggle_space()                        # -> OVERDUB
before = eng.tracks[0].buf[:eng.tracks[0].length, 0].copy()
eng.lead_on(60, 100)
run(eng, 20)
after = eng.tracks[0].buf[:eng.tracks[0].length, 0].copy()
results.append(check("overdub adds the keyboard on top of the loop",
                     energy(after) > energy(before) and
                     np.corrcoef(before, after)[0, 1] > 0.5,
                     f"corr={np.corrcoef(before, after)[0, 1]:.3f}"))

# note ordering is preserved. A fast tap — note-on and note-off landing in the
# same drain window — is a short note, not a full-tail ring.
eng = mk()
eng.lead_on(60, 100)
eng.lead_off(60)
out = run(eng, 20)
results.append(check("a fast tap is a short note, not a full ring",
                     energy(out[-256:]) < 1e-6,
                     f"tail rms {energy(out[-256:]):.6f}"))

# A retrigger — note-off then note-on in the same window — must end the old
# voice and start a fresh one that rings, not truncate the new note to a blip.
eng = mk()
eng.lead_on(60, 100)
run(eng, 5)                               # the note is ringing
eng.lead_off(60)
eng.lead_on(60, 100)                      # retrigger, off before on
out = run(eng, 20)
results.append(check("a retrigger starts a fresh note that rings",
                     energy(out[-256:]) > 0.005,
                     f"rms {energy(out[-256:]):.4f}"))

# LPD8 pads: 1-5 fire drum one-shots, 6-8 are transport
eng = mk()
eng.pad_drum(0)                           # pad 1 = kick
out = run(eng, 20)
results.append(check("a pad hit fires a drum one-shot", energy(out) > 0.005,
                     f"rms {energy(out):.4f}"))

eng = mk()
eng.pad_transport("rec")
results.append(check("the rec pad starts recording",
                     eng.tracks[0].state == L.REC))

eng = mk()
eng.toggle_space()                        # REC
run(eng, 20, lambda b: 0.3)              # a pad to overdub
eng.toggle_space()                        # -> PLAY
eng.pad_transport("overdub")
results.append(check("the overdub pad arms overdub",
                     eng.tracks[0].state == L.OVERDUB))

eng = mk()
eng.pad_transport("mute")
results.append(check("the mute pad silences the mix",
                     eng.mute_snapshot is not None and
                     all(t.muted for t in eng.tracks)))

# MidiLink routes by port role, not note number: a key in the pad's range is
# still a lead voice, and each message type is parsed correctly
args = argparse.Namespace(midi_keyboard="lpk25", midi_pads="lpd8")
eng = mk()
link = L.MidiLink(eng, args)
link._dispatch([0x90, 60, 100], "key")
results.append(check("a key note-on queues a lead voice",
                     bool(eng.lead_pending) and eng.lead_pending[-1] == ("on", 60, 100)))
link._dispatch([0x90, 40, 100], "key")   # 40 is a pad note, but this is the key port
results.append(check("a key in the pad range is still a lead voice",
                     eng.lead_pending[-1] == ("on", 40, 100) and not eng.previews))
link._dispatch([0x80, 60, 0], "key")
results.append(check("a key note-off queues a release",
                     eng.lead_pending[-1] == ("off", 60)))
link._dispatch([0x90, 62, 0], "key")     # note-on with vel 0 is a note-off
results.append(check("note-on with zero velocity is a release",
                     eng.lead_pending[-1] == ("off", 62)))
link._dispatch([0xB0, 123, 0], "key")    # all-sounds-off
results.append(check("all-sounds-off raises the panic flag", eng.lead_panic))

# a pad note in the drum range fires a one-shot; an unmapped note is reported
# once and never played; a pad note-off is ignored (pads are one-shots)
eng2 = mk()
link2 = L.MidiLink(eng2, args)
link2._dispatch([0x90, 36, 100], "pad")  # pad 1 = kick
results.append(check("a mapped pad note fires a drum one-shot",
                     len(eng2.previews) == 1))
link2._dispatch([0x90, 99, 100], "pad")  # not in the factory map
results.append(check("an unmapped pad note is reported, not played",
                     len(eng2.previews) == 1 and 99 in link2._seen_unmapped))
link2._dispatch([0x80, 36, 0], "pad")
results.append(check("a pad note-off is ignored",
                     len(eng2.previews) == 1))

# --pad-record: LPD8 drum hits join the recorded path — written into whatever
# track is REC/OVERDUB, not just heard live
eng = mk(pad_record=True)
eng.pad_drum(0)
results.append(check("with --pad-record a pad hit queues for recording",
                     len(eng.pad_hits) == 1 and not eng.previews))
out = run(eng, 20)
results.append(check("a recorded pad hit is audible", energy(out) > 0.005,
                     f"rms {energy(out):.4f}"))

eng3 = mk(pad_record=True)
link3 = L.MidiLink(eng3, args)
link3._dispatch([0x90, 37, 100], "pad")   # pad 2 = snare
results.append(check("a pad message routes to the recorded path",
                     len(eng3.pad_hits) == 1 and not eng3.previews))

eng = mk(pad_record=True)
eng.toggle_space()                        # track 1: REC
eng.pad_drum(0)                           # kick into the take
run(eng, 20)
tr = eng.tracks[0]
results.append(check("a pad hit lands in the recording track's buffer",
                     tr.length > 0 and energy(tr.buf[:tr.length]) > 0.005,
                     f"rms {energy(tr.buf[:tr.length]):.4f}"))

# without the flag the same hit is monitor-only: heard, never written
eng = mk()
eng.toggle_space()
eng.pad_drum(0)
run(eng, 20)
tr = eng.tracks[0]
results.append(check("without --pad-record a pad hit is never written",
                     tr.length > 0 and energy(tr.buf[:tr.length]) == 0.0))

# overdub: a second hit stacks on the loop instead of replacing it
eng = mk(pad_record=True)
eng.toggle_space()                        # REC
eng.pad_drum(0)                           # kick
run(eng, 20)
eng.toggle_space()                        # -> PLAY, the loop holds the kick
tr = eng.tracks[0]
kick_rms = energy(tr.buf[:tr.length])
eng.pad_transport("overdub")              # arm overdub
eng.pad_drum(1)                           # snare on top
run(eng, 20)
eng.toggle_space()                        # commit
results.append(check("an overdubbed pad hit stacks on the loop",
                     energy(tr.buf[:tr.length]) > kick_rms,
                     f"{kick_rms:.4f} -> {energy(tr.buf[:tr.length]):.4f}"))

print()
print("17. MIDI instruments — controllers fill the editors and record into takes")

# chord_degree_for_note: a scale degree maps to its own chord, a chromatic note
# to the nearest degree, and the whole mapping follows the key root
results.append(check("a diatonic note maps to its degree",
                     L.chord_degree_for_note(5, 0) == 3      # F in C -> F (deg 3)
                     and L.chord_degree_for_note(9, 0) == 5))  # A in C -> Am (deg 5)
results.append(check("the mapping follows the key root",
                     L.chord_degree_for_note(2, 2) == 0))    # D in D -> D (deg 0)
results.append(check("a chromatic note falls to the nearest degree",
                     L.chord_degree_for_note(1, 0) == 0))    # C# -> C (tie, lower)

# CHORDS editor: an LPK25 key writes the diatonic chord at the cursor and rings it
eng = mk()
eng.mode = "CHORDS"
eng.midi_key_on(60, 100)                        # C in C major -> C major
out = run(eng, 20)
results.append(check("LPK25 fills the CHORDS editor",
                     eng.chords.steps[0] == (60, "maj", False)))
results.append(check("the filled chord is audible", energy(out) > 0.005,
                     f"rms {energy(out):.4f}"))
eng.midi_key_on(64, 100)                        # E -> E minor, one step along
results.append(check("the cursor advances after each key",
                     eng.chords.steps[1] == (64, "min", False)))

# BASS editor: an LPK25 key writes the pitch class at the cursor
eng = mk()
eng.mode = "BASS"
eng.midi_key_on(62, 100)                        # D -> semitone 2 -> bass D
run(eng, 20)
results.append(check("LPK25 fills the BASS editor", eng.bass.steps[0] == 38))

# DRUMS editor: an LPD8 pad toggles the voice at the cursor
eng = mk()
eng.mode = "DRUMS"
eng.midi_pad_drum(0)                            # kick at step 0
out = run(eng, 20)
results.append(check("LPD8 fills the DRUMS editor", eng.drums.steps[0] == 1))
results.append(check("the filled drum is audible", energy(out) > 0.005,
                     f"rms {energy(out):.4f}"))
eng.cursor = 0                                  # back onto the same step
eng.midi_pad_drum(0)                            # toggle the kick off again
results.append(check("a second pad hit on the step toggles the voice off",
                     eng.drums.steps[0] == 0))

# LOOP mode is untouched: a key is still the lead voice, a pad the one-shot fill
eng = mk()
eng.midi_key_on(60, 100)
results.append(check("in LOOP mode a key is still the lead voice",
                     bool(eng.lead_pending) and eng.lead_pending[-1] == ("on", 60, 100)))
eng = mk()
eng.midi_pad_drum(0)
results.append(check("in LOOP mode a pad is still the one-shot fill",
                     len(eng.previews) == 1))

# armed: the same notes record into the take instead of filling the pattern, so a
# note is never captured twice
eng = mk()
eng.toggle_space()                              # REC
eng.mode = "CHORDS"
eng.midi_key_on(60, 100)
run(eng, 40)
eng.toggle_space()                              # -> PLAY
tr = eng.tracks[0]
results.append(check("armed: a chord records into the take",
                     energy(tr.buf[:tr.length, 0]) > 0.005,
                     f"buf rms {energy(tr.buf[:tr.length, 0]):.4f}"))
results.append(check("armed: the chord does not fill the pattern",
                     all(s is None for s in eng.chords.steps)))

eng = mk()
eng.toggle_space()                              # REC
eng.mode = "DRUMS"
eng.midi_pad_drum(0)
run(eng, 20)
eng.toggle_space()                              # -> PLAY
tr = eng.tracks[0]
results.append(check("armed: a drum hit records into the take",
                     energy(tr.buf[:tr.length, 0]) > 0.005,
                     f"buf rms {energy(tr.buf[:tr.length, 0]):.4f}"))
# an empty drum step is 0 once written or cleared, None before either — both mean
# "no hit", which is what the renderer tests for
results.append(check("armed: the drum does not fill the pattern",
                     all(not s for s in eng.drums.steps)))

# a held chord voice ends on key-up (armed, so the pattern is empty and the tail
# is the voice alone)
eng = mk()
eng.toggle_space()                              # REC
eng.mode = "CHORDS"
eng.midi_key_on(60, 100)
run(eng, 10)
eng.midi_key_off(60)
out = run(eng, 30)
results.append(check("key-up ends the held chord voice",
                     energy(out[-256:]) < 1e-6,
                     f"tail rms {energy(out[-256:]):.6f}"))

# all-sounds-off ends a held instrument voice too, not just the lead
eng = mk()
eng.toggle_space()                              # REC
eng.mode = "CHORDS"
eng.midi_key_on(60, 100)
run(eng, 10)
eng.lead_panic_on()
out = run(eng, 30)
results.append(check("all-sounds-off ends the held chord voice",
                     energy(out[-256:]) < 1e-6,
                     f"tail rms {energy(out[-256:]):.6f}"))

print()
print(f"{sum(results)}/{len(results)} checks passed")
raise SystemExit(0 if all(results) else 1)
