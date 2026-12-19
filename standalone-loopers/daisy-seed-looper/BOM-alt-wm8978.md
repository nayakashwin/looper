# Alternative BOM — WM8978 single-chip audio chain

> **Corrected against the datasheet.** The premise of this file was wrong: the WM8978 has **no
> Class D stage**. Its speaker output is an *analogue* BTL driver after an analogue mixer.
> Everything below is verified against the local datasheet — see [Verification](#verification).

Companion to [BOM.md](BOM.md) (the 3 W MAX98357A version). Read that first.

## Verification

All specs below read from `../WM8978_v4.5-1141768.pdf` — **Wolfson Microelectronics, Production
Data, October 2011, Rev 4.5, 119 pp.** ✅ = read directly from that document.

## What I got wrong before, and what it changes

| Earlier claim | Datasheet says | Impact |
|---|---|---|
| "integrated **Class D** speaker driver" | ❌ **No Class D anywhere.** The DAC is sigma-delta → **analogue** mixers → **analogue** output drivers. "Sigma-Delta Modulation" appears only inside the DAC filter block, never in the output stage. | The whole reason for preferring an I2S-input amp — keeping the signal digital to the output stage — **argues against this chip.** |
| "≈1 W into 8 Ω" | ⚠️ Headline figure. Measured: **500 mW @ 0.02 % THD**, 860 mW @ 1 % THD, clean full scale ≈646 mW (calculated from SPKVDD/3.3 × 1.5 into 8 Ω) | Real clean output is **~0.5 W**, not 1 W |
| "internal charge pump" | ❌ **No charge pump.** `grep` finds none. `SPKBOOST` is a **DC level shift** (AVDD/2 → 1.5×AVDD/2) via a `BUFDCOP` buffer, and requires **SPKVDD ≥ 1.5 × AVDD** supplied externally | Boost mode needs a **second, higher rail**, not a pump |
| "does not scale at 4 Ω" | ❌ Worse: outputs are specified for an **8 Ω BTL load only** | The 4 Ω option from BOM.md is **off the table entirely** |
| "input preamp ~+34 dB, keep the discrete front end" | Gain is actually ample: **35.25 dB PGA + 20 dB boost = ~55 dB**. But input impedance is **1.6 kΩ at 35.25 dB gain** (47 kΩ at 0 dB; AUX path 3–39 kΩ) | Conclusion right, **reason was wrong** — it's the impedance, not the gain |
| "24-bit" | ✅ Confirmed — 24-bit sigma-delta ADC and DAC | — |
| "48 kHz max" | ✅ Confirmed — 8/11.025/12/16/22.05/24/32/44.1/48 kHz | — |
| "needs MCLK" | ✅ Confirmed — MCLK is a required pin; internal PLL accepts 12/13/19.2 MHz | — |
| "needs I2C init" | ✅ Confirmed — 2-wire (or 3-wire) control interface, full register map | — |

## The corrected level comparison

Into **8 Ω**, with a 100 dB/W/m guitar speaker at 1 m:

| Stage | Clean power | SPL | vs MAX98357A @ 8 Ω |
|---|---|---|---|
| MAX98357A @ 5 V, 8 Ω | ~1.4 W 🔎 | ~101 dB | — |
| **WM8978 @ SPKVDD 5 V, 8 Ω BTL** | **~0.5 W** ✅ | **~97 dB** | **−4.5 dB** |
| MAX98357A @ 5 V, 4 Ω | ~3 W 🔎 | ~105 dB | +4.8 dB |

−4.5 dB is clearly audible — roughly "noticeably quieter," not "half as loud." And unlike the
earlier version of this file, **there is no 4 Ω escape hatch**: the WM8978's speaker outputs are
specified for 8 Ω BTL only.

## What you gain (still true)

**24-bit converters, genuinely.** ✅ 24-bit sigma-delta ADC (SNR 95 dB) and DAC (SNR 98 dB into
line out). This still fixes the 16-bit AK4551's overdub noise accumulation. Speaker-path SNR is
90 dB ✅ — still well above the AK4551's 16-bit ceiling.

**On-chip DSP you get for free:** ✅ 5-band equaliser (record or playback), digital peak limiter,
ALC/noise gate in the ADC path, ADC high-pass and notch filters, 3-D stereo widening. The 5-band
EQ and the limiter are directly useful in a looper — the limiter especially, for taming an
overdub stack that has crept toward clipping.

**The analogue bypass path — the one feature that is genuinely interesting for a looper.** ✅
There is an analogue path from the input boost/mix stage straight into the output mixers
(`BYPL2LMIX` / `BYPR2RMIX`), bypassing the ADC and DAC entirely. That is a **zero-latency dry
monitoring path**, and the datasheet notes you can use the mixing and amplification with the DACs
disabled. For a practice box this is a real answer to the "monitoring through the loop causes
feedback" problem: dry guitar straight to the speaker with no conversion at all, loop playback
mixed in digitally. Worth designing around even if you never use the WM8978 as the output stage.

**Headphone + line out on the same chip.** ✅ Capless headphone option, 40 mW/ch into 16 Ω at
3.3 V SPKVDD; OUT3/OUT4 line outputs with selectable boost.

**Very low quiescent current.** ✅ ADC 2.6 mA/ch, DAC 1.8 mA/ch, speaker outputs 1 mA each from
SPKVDD. Battery-friendly — though output dissipation is not (see below).

## What you pay

**It's a linear driver, so it runs hot.** An analogue BTL stage producing 0.5 W from a 5 V rail
dissipates a meaningful fraction of that in the die. The datasheet includes a **thermal shutdown
at ~125 °C** (`TSDEN`) with the explicit note that "the speaker outputs can drive very large
currents." A Class D part at the same output is ~80–90 % efficient; this is not. In an enclosed
practice box with no heatsinking, that is a design constraint the MAX98357A variant does not have.

**Two supply rails, deliberately sequenced.** ✅ AVDD is **2.5–3.6 V** — so a 3.3 V rail is
unavoidable. Full speaker power wants **SPKVDD = 5 V** (range 2.5–5.5 V), and boost mode requires
**SPKVDD ≥ 1.5 × AVDD**. The datasheet also warns SPKVDD "requires separate layout and decoupling
capacitors to curb harmonic distortion." Manageable, but it is more power-tree work than a
single-rail 5 V module.

**MCLK is mandatory and non-negotiable.** ✅ MCLK is a required input pin. At 44.1 kHz with
256fs that is **11.2896 MHz** — and note SYSCLK must not exceed 12.288 MHz, and DCVDD ≥ 1.9 V if
you use the PLL. The MAX98357A needs no master clock at all. An 11.3 MHz clock next to a +40 dB
guitar preamp is a real EMI problem, and now the *same chip* also contains the analogue output
stage — so the aggressor and the victim are on one die.

**32-lead 5×5 mm QFN.** ✅ This is a fine-pitch SMD package needing a stencil and reflow (or
skilled hot-air). The MAX98357A comparison is not fair here: it ships as a ~$10 through-hole-
friendly breakout module. ❓ WM8978 breakouts exist on auction sites but I could not verify
stock or quality — and a 2011 Wolfson-branded part is a lifecycle risk (Wolfson was absorbed into
Cirrus in 2012, and this datasheet is still Wolfson-branded).

**Software init at every boot.** ✅ Full register map, 2-wire control. A codec silent because an
init write failed is harder to diagnose than a dead amp module.

**24-bit still costs loop memory if carried through the buffers.**

| Loop path | Data rate | 8 MB SDRAM | 64 MB QSPI |
|---|---|---|---|
| 16-bit stereo | 176,400 B/s | ~48 s | ~6.3 min |
| **24-bit stereo** | 264,600 B/s | **~32 s** | **~4.2 min** |

Same advice as before: use the 24-bit converters for their analog performance, keep loop buffers
at 16-bit with dither.

## The I2S port problem is unchanged

The Seed's onboard **AK4551 is hardwired to SAI1** 🔎, so an external WM8978 still needs a
**second SAI** — the same unverified assumption the MAX98357A variant rests on.

| | Discrete parts | I2S ports on a Seed |
|---|---|---|
| AK4551 (onboard) + MAX98357A | 1 | **2** |
| WM8978 (external) | 1 | **2** — SAI1 already occupied |

## Verdict — stronger than before

**Do not use the WM8978 as the output stage.** It is not a Class D amplifier, it delivers ~0.5 W
clean into 8 Ω (−4.5 dB vs the MAX98357A), it cannot take a 4 Ω load, it dissipates real heat in
a 5×5 QFN, and it needs MCLK plus a two-rail supply. The "single-chip audio chain" idea that
motivated this file rested on a misreading of the part. **BOM.md (AK4551 + MAX98357A) remains
the recommendation, more firmly than when this file was first written.**

**The one legitimate reason to care about this chip** is the **analogue bypass path** — a
zero-latency dry guitar-to-speaker route that sidesteps the monitoring-feedback problem. If you
want that, get it from the front end or a discrete summing stage rather than by replacing the
output amplifier.

**Where it could still make sense:** a bare STM32H743 custom PCB where you want 24-bit converters,
on-chip EQ/limiter, and headphone out in one package, and where ~0.5 W into 8 Ω is acceptable —
i.e. a headphone-first or desk-practice product, not a box that has to compete with an amp.

## Related

- [README.md](README.md) — main design, signal chain, buffer math
- [BOM.md](BOM.md) — the 3 W MAX98357A version (**the recommendation**)
- [wiring.md](wiring.md) — I2S wiring, grounding, buffer budget
- `../WM8978_v4.5-1141768.pdf` — the datasheet this file was corrected against
