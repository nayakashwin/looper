"""Live checks: run the real app against the real microphone through a pty.

These need a working audio device and are slower than test_engine.py, but they
are the only thing that exercises the terminal handling, the device selection
and the startup warnings together.
"""
import subprocess
import sys
import time

from drive import Session, check

results = []


def amixer(value):
    # unmute included: the capture switch can be off on its own, and a level
    # change alone would leave the mic dead while looking configured
    subprocess.run(["amixer", "-q", "-c", "0", "sset", "Capture",
                    f"{value},{value}", "unmute"], check=False)


def capture_level():
    out = subprocess.run(["amixer", "-c", "0", "sget", "Capture"],
                         capture_output=True, text=True).stdout
    import re
    for line in out.splitlines():
        m = re.search(r"Front Left:\s*Capture\s+(\d+)", line)
        if m:
            return int(m.group(1))
    return None


original = capture_level()
# This control has been seen to drift back to 63 by itself after capture
# experiments (the HDA driver reacting to level changes, most likely). Restoring
# whatever we found would then leave the machine in a state the app itself warns
# about, and the later "sane level" check would fail for reasons that have
# nothing to do with the app.
restore_to = 24 if original is None or original > 40 else original

print("1. the whole key map, against the live microphone")
s = Session("--blocksize", "128", "--click", settle=3.5)
try:
    results.append(check("app started and drew a frame", "LOOPER" in s.screen()))
    results.append(check("no stream errors at startup", "Stream error" not in s.screen()))
    results.append(check("audio device opened", "tracks" in s.last_frame()))

    s.keys(" ")                       # start recording on A
    time.sleep(1.2)
    s.pump(time.time() + 0.5)
    results.append(check("A is recording", "REC" in s.last_frame()))
    s.keys(" ")
    results.append(check("A is looping", "PLAY" in s.last_frame()))
    s.keys("r")
    results.append(check("A is overdubbing", "OVERDUB" in s.last_frame()))
    s.keys("r")
    results.append(check("overdub committed", "PLAY" in s.last_frame()))

    s.keys("2", " ")
    time.sleep(0.9)
    s.pump(time.time() + 0.4)
    s.keys(" ")
    results.append(check("B looping on its own length",
                         "▶ 2  B   PLAY" in s.last_frame()))
    s.keys("m")
    results.append(check("B muted", "MUTED" in s.last_frame()))
    s.keys("s")
    results.append(check("B stopped", "stopped" in s.last_frame()))
    s.keys("c")
    results.append(check("B cleared", "cleared" in s.last_frame()))

    # A silences the whole mix and puts it back; U unmutes everything.
    # C is muted by hand first, so restoring has to leave C muted and A back on.
    s.keys("3", " ")
    time.sleep(0.9)
    s.pump(time.time() + 0.4)
    s.keys(" ")
    results.append(check("C looping on its own length",
                         "▶ 3  C   PLAY" in s.last_frame()))
    results.append(check("A and C both playing, neither muted",
                         "MUTED" not in s.last_frame()))
    s.keys("M")
    results.append(check("shift+letter works (M mutes one track)",
                         "MUTED" in s.last_frame()))
    s.keys("M")
    results.append(check("that track comes back", "MUTED" not in s.last_frame()))
    s.keys("M")
    results.append(check("C muted by hand", "MUTED" in s.last_frame()))
    s.keys("A")
    results.append(check("A mutes every track",
                         s.last_frame().count("MUTED") >= 2))
    results.append(check("A says the mix is silenced",
                         "MIX SILENCED" in s.last_frame()))
    s.keys("A")
    results.append(check("A again restores the old mix",
                         "MIX SILENCED" not in s.last_frame()
                         and "MUTED" in s.last_frame()))
    results.append(check("A again leaves only the hand-muted track muted",
                         s.last_frame().count("MUTED") == 1))
    s.keys("u")
    results.append(check("U unmutes every track", "MUTED" not in s.last_frame()))
    s.keys("M")
    results.append(check("shift+letter works (M mutes one track)",
                         "MUTED" in s.last_frame()))
    s.keys("M")
    results.append(check("that track comes back", "MUTED" not in s.last_frame()))

    # Grid sync: every take is placed on the bar grid, so takes started at
    # different moments still land together. 90 BPM gives a 2.667 s bar, which
    # is longer than these takes — so a take that is not a whole bar gets rounded
    # up into silence, and the screen has to say how many bars it holds.
    results.append(check("the grid is on", "grid" in s.last_frame()))
    results.append(check("A was snapped to whole bars", "1 bar" in s.last_frame()))
    # A bar at 90 BPM is 2.67 s, and a take is rounded up to one bar, so a take
    # stopped mid-bar waits up to that long before its first sample is heard.
    # The keys below use short gaps so the wait has not already run out by the
    # time the screen is read.
    s.keys("4", " ", gap=0.15, settle=0.1)
    time.sleep(0.3)
    s.keys(" ", gap=0.15, settle=0.1)    # stopped mid-bar, like every real take
    s.pump(time.time() + 0.2)
    results.append(check("a take stopped mid-bar waits for the next bar line",
                         "enters in" in s.last_frame(),
                         "the indicator is only up while the take waits"))
    time.sleep(3.0)                      # longer than one bar, so the wait ends
    s.pump(time.time() + 0.5)
    results.append(check("the waiting take starts on the bar line",
                         "enters in" not in s.last_frame()))
    d = s.last_frame()
    results.append(check("and it is playing", "▶ 4  D   PLAY" in d))
    results.append(check("D snapped to whole bars too", "1 bar" in d))
    playing = [ln for ln in d.splitlines() if ln.startswith("▶")]
    barred = [ln for ln in playing if "bar" in ln]
    results.append(check("every playing take reports a whole bar count",
                         len(playing) >= 3 and len(barred) == len(playing),
                         f"{len(barred)}/{len(playing)} playing rows show a bar count"))
    off = [ln.strip() for ln in d.splitlines() if "off-grid" in ln]
    results.append(check("no track is flagged off-grid", not off,
                         " | ".join(ln for ln in d.splitlines()
                                    if ln.startswith("▶") or "BPM" in ln)
                         if off else "every playing loop is a whole bar"))

    s.keys("k")
    results.append(check("metronome off", "click off" in s.last_frame()))
    s.keys("k")
    results.append(check("metronome on", "click on" in s.last_frame()))
    # A tempo change cannot re-cut loops that are already playing — that would
    # glitch them mid-cycle. They keep their sample length, so they stay locked
    # to each other but fall out of step with the new bar, and the screen says so
    # rather than pretending they are still on the grid.
    # Tapped at 0.5 s, which gives ~120 BPM: a 2.000 s bar against the 2.667 s
    # bars these takes were cut to. Deliberately far from 90/180/270 BPM, where
    # the new bar would happen to divide the old one and the flag would be off.
    s.keys("t", "t", "t", "t", gap=0.5)
    s.pump(time.time() + 0.6)
    results.append(check("tap tempo took", "BPM" in s.last_frame()))
    results.append(check("loops already playing are flagged off the new grid",
                         "off-grid" in s.last_frame(),
                         "honest about a tempo change mid-build"))
    s.keys("]", "]")
    results.append(check("input gain raised", "gain 2.50x" in s.last_frame()))
    s.keys("n")
    results.append(check("monitor on", "monitor on" in s.last_frame()))
    s.keys("b")
    results.append(check("beat view toggles off", "beat view off" in s.last_frame()))
    s.keys("b")
    results.append(check("beat view toggles back on", "beat view on" in s.last_frame()))
    s.keys("?")
    results.append(check("help appears", "SPACE rec/play/overdub" in s.last_frame()))
    s.keys("x")
    results.append(check("all tracks cleared", "cleared" in s.last_frame()))
    results.append(check("no xruns during the session",
                         "xruns 0" in s.last_frame()))
    code = s.quit()
    results.append(check(f"clean quit (exit {code})", code == 0))
finally:
    s.kill()

print("1b. --no-grid keeps free lengths")
s = Session("--blocksize", "128", "--no-grid", settle=3.5)
try:
    s.keys(" ")
    time.sleep(1.0)
    s.keys(" ")
    s.pump(time.time() + 0.6)
    d = s.last_frame()
    results.append(check("--no-grid shows free instead of grid", "free" in d))
    results.append(check("--no-grid reports passes, not bar counts",
                         "pass" in d and "bar" not in d,
                         "the take keeps whatever length was played"))
    code = s.quit()
    results.append(check(f"clean quit (exit {code})", code == 0))
finally:
    s.kill()

print("2. startup warns when the ADC is pinned")
amixer(63)
try:
    s = Session("--blocksize", "128", settle=5.0)
    try:
        txt = s.screen()
        results.append(check("clipping warning shown",
                             "drives the ADC to full scale" in txt))
        results.append(check("warning names the fix", "--set-capture" in txt))
        results.append(check("warning still lets the app start", "LOOPER" in txt))
    finally:
        s.kill()
finally:
    amixer(restore_to)

print("3. a sane capture level stays quiet")
s = Session("--blocksize", "128", settle=5.0)
try:
    results.append(check("no warning at a sane level",
                         "drives the ADC to full scale" not in s.screen()))
    results.append(check("still running", s.alive()))
finally:
    s.kill()

print("4. refuses to run without a terminal")
r = subprocess.run([sys.executable, "looper.py"], capture_output=True, text=True,
                   stdin=subprocess.DEVNULL)
results.append(check("clean refusal, exit 2", r.returncode == 2))
results.append(check("explains why", "real terminal" in r.stderr))
r = subprocess.run([sys.executable, "looper.py", "--list"],
                   capture_output=True, text=True, stdin=subprocess.DEVNULL)
results.append(check("--list works without a terminal",
                     r.returncode == 0 and "ALSA" in r.stdout))

print("5. acoustic end-to-end: speakers -> mic -> loop -> WAV -> FFT")
import glob
import os
import shutil
import wave

import numpy as np

tone = "/tmp/looper-test-tone.wav"
if shutil.which("ffmpeg"):
    # Boosted well above the room noise floor: this laptop's mic path picks up a
    # loud ~245 Hz rumble (fan/mechanical), and a quiet tone disappears under it.
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi",
                    "-i", "sine=frequency=880:duration=1.5:sample_rate=48000",
                    "-af", "volume=12dB,alimiter=limit=0.95",
                    "-ar", "48000", "-ac", "2", tone], check=False)
    outdir = "/tmp/looper-test-takes"
    shutil.rmtree(outdir, ignore_errors=True)

    def sink_volume():
        out = subprocess.run(["pactl", "get-sink-volume", "@DEFAULT_SINK@"],
                             capture_output=True, text=True).stdout
        import re
        m = re.search(r"(\d+)\s*/", out)
        return m.group(1) if m else None

    saved_sink = sink_volume()
    subprocess.run(["pactl", "set-sink-volume", "@DEFAULT_SINK@", "80%"], check=False)

    # Preflight: if the mic cannot hear the speakers, every check below would
    # "pass" against silence or report a nonsense spectrum. There are two mute
    # switches on this path (the ALSA capture switch and PipeWire's source mute),
    # so say which one is at fault rather than failing obscurely.
    def mic_hears_tone():
        p = "/tmp/looper-preflight.raw"
        rec = subprocess.Popen(["arecord", "-D", "pipewire", "-f", "S16_LE",
                                "-r", "48000", "-c", "2", "-t", "raw", p],
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(0.3)
        subprocess.run(["paplay", tone], stdout=subprocess.DEVNULL,
                       stderr=subprocess.DEVNULL)
        time.sleep(0.3)
        rec.send_signal(2)
        rec.wait()
        d = np.fromfile(p, dtype="<i2").astype(np.float32).reshape(-1, 2)[:, 0] / 32767.0
        d = d - d.mean()
        spec = np.abs(np.fft.rfft(d * np.hanning(len(d))))
        hz = float(np.fft.rfftfreq(len(d), 1 / 48000)[int(np.argmax(spec))])
        return float(np.abs(d).max()), hz

    pf_peak, pf_hz = mic_hears_tone()
    if pf_peak < 0.002:
        results.append(check("the mic can hear the speakers", False,
                             f"mic peak {pf_peak:.4f} — muted or unplugged "
                             f"(amixer -c 0 sset Capture 24,24 unmute; "
                             f"pactl set-source-mute @DEFAULT_SOURCE@ 0)"))
        print("  SKIP  the acoustic checks need a live mic")
        s = None
    else:
        results.append(check("the mic can hear the speakers", True,
                             f"peak {pf_peak:.4f}, {pf_hz:.0f} Hz"))
        # 120 BPM gives a 2.000 s bar. Two 1.5 s tones with a gap span ~3.35 s,
        # so the take is deliberately neither a whole bar nor started on one:
        # the grid has to round it to exactly 2 bars and place it on a bar line.
        s = Session("--blocksize", "128", "--gain", "6.0", "--bpm", "120",
                    "--outdir", outdir, settle=3.5)
    try:
        if s is not None:
            s.keys(" ")
            subprocess.run(["paplay", tone], check=False,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            time.sleep(0.35)
            subprocess.run(["paplay", tone], check=False,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            s.keys(" ")                       # stopped mid-bar, ~3.35 s in
            time.sleep(1.5)                   # let the original tone be long gone
            s.keys("e")                       # export
            time.sleep(1.0)
            s.pump(time.time() + 0.5)
            files = glob.glob(os.path.join(outdir, "*.wav"))
            results.append(check("a WAV was written", bool(files)))
            if files:
                with wave.open(max(files, key=os.path.getmtime)) as w:
                    sr = w.getframerate()
                    n = w.getnframes()
                    data = np.frombuffer(w.readframes(n), dtype="<i2").reshape(-1, 2)
                    data = data.astype(np.float32) / 32767.0
                d = data[:, 0] - data[:, 0].mean()
                spec = np.abs(np.fft.rfft(d * np.hanning(len(d))))
                freqs = np.fft.rfftfreq(len(d), 1 / sr)
                peak_hz = float(freqs[int(np.argmax(spec))])
                results.append(check("the exported loop is the 880 Hz tone",
                                     abs(peak_hz - 880) < 25, f"peak at {peak_hz:.0f} Hz"))
                results.append(check("the WAV length matches the loop the app reported",
                                     any(f"({n / sr:.2f}s" in ln for ln in s.screen().splitlines()),
                                     f"{n / sr:.2f}s"))
                # Grid sync, proven on real hardware: the take was started and
                # stopped at arbitrary moments, so its raw length was ~3.35 s —
                # not a bar, not a multiple of one. Exported at exactly 2 bars it
                # is 4.000 s, and a whole-bar length is what keeps two takes that
                # started at different times locked to each other and to the click.
                bar = int(round(sr * 60.0 / 120.0 * 4))
                results.append(check("a take started and stopped mid-bar exported as whole bars",
                                     n == 2 * bar,
                                     f"{n} frames = {n / sr:.3f}s, "
                                     f"bar at 120 BPM = {bar} frames, "
                                     f"so {n / bar:.3f} bars"))

                # Now prove the loop is actually audible. `arecord -D pipewire` records
                # whatever is the *default source*, which is the microphone — so point
                # the default source at the output monitor node for the duration of the
                # capture, then put it back.
                import signal as _sig
                sources = subprocess.run(["pactl", "list", "short", "sources"],
                                         capture_output=True, text=True).stdout.splitlines()
                monitor = next((ln.split()[0] for ln in sources
                                if ".monitor" in ln and "analog" in ln), None)
                default_src = subprocess.run(
                    ["pactl", "info"], capture_output=True, text=True).stdout
                import re
                default_src = re.search(r"Default Source:\s*(\S+)", default_src)
                default_src = default_src.group(1) if default_src else None

                if not monitor:
                    results.append(check("the loop is audible from the speakers", False,
                                         "no output monitor node found"))
                else:
                    subprocess.run(["pactl", "set-default-source", monitor], check=False)
                    mon_path = "/tmp/looper-monitor.raw"
                    try:
                        mon = subprocess.Popen(
                            ["arecord", "-D", "pipewire", "-f", "S16_LE", "-r", "48000",
                             "-c", "2", "-t", "raw", mon_path],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                        # keep draining the pty: a full buffer would block the app's
                        # UI thread (the audio callback runs on its own thread)
                        end = time.time() + 2.0
                        while time.time() < end:
                            s.pump(time.time() + 0.25)
                        mon.send_signal(_sig.SIGINT)
                        mon.wait()
                    finally:
                        if default_src:
                            subprocess.run(["pactl", "set-default-source", default_src],
                                           check=False)
                    m = np.fromfile(mon_path, dtype="<i2").astype(np.float32) / 32767.0
                    if len(m) > 4800:
                        md = m.reshape(-1, 2)[:, 0]
                        md = md - md.mean()
                        mspec = np.abs(np.fft.rfft(md * np.hanning(len(md))))
                        mfreqs = np.fft.rfftfreq(len(md), 1 / 48000)
                        mpeak = float(mfreqs[int(np.argmax(mspec))])
                        top = np.argsort(mspec)[-4:][::-1]
                        results.append(check("the loop is audible from the speakers",
                                             abs(mpeak - 880) < 25,
                                             "speakers: " + ", ".join(
                                                 f"{mfreqs[i]:.0f}Hz"
                                                 f"({20 * np.log10(mspec[i] / mspec.max() + 1e-12):.0f}dB)"
                                                 for i in top)))
                    else:
                        results.append(check("the loop is audible from the speakers", False,
                                             "monitor capture empty"))
    finally:
        if s is not None:
            s.kill()
        if saved_sink:
            subprocess.run(["pactl", "set-sink-volume", "@DEFAULT_SINK@",
                            saved_sink], check=False)
else:
    print("  SKIP  ffmpeg not available")

print()
print(f"{sum(results)}/{len(results)} live checks passed")
sys.exit(0 if all(results) else 1)
