# LPK25 keyboard guide — for people who don't know note names

Every tutorial in this folder has a **"What to play — LPK25 & LPD8"** section that
lists notes like `E4`, `C#4`, `Bb3`. This guide teaches you how to turn those
letters into physical keys, with pictures. Read this once, then use it while you
play.

---

## 1 · Find C — the two-black-key trick

Look at the black keys. They come in **groups of two** and **groups of three**,
alternating, all the way across the keyboard:

```
  _   _       _   _   _       _   _
 | | | |     | | | | | |     | | | |
```

**The white key just to the left of the two-black-key group is always C.**
That's the only rule you need to find your way around a piano.

- Two black keys → the white key on their **left** is **C**
- Three black keys → the white key on their **left** is **F**
- From there: C–D–E–F–G–A–B, the white keys in order left to right.

## 2 · What the letters mean

| Symbol | Meaning | Example |
|---|---|---|
| `C D E F G A B` | white keys | `E4` = the white key E |
| `#` | black key **to the right** of the white key | `C#4` = black key right of C4 |
| `b` | black key **to the left** of the white key | `Bb3` = black key left of B3 |
| number | which octave | `C4` = middle C, `C3` = one below it |

`Bb` and `A#` are the **same physical key** (the black key between B and C).
`Eb` = `D#`, `Ab` = `G#`, `Db` = `C#`, `Gb` = `F#`. Don't let the spelling
confuse you — one key, two names.

**Middle C (C4)** is the key near the middle of the LPK25, marked with a red
tick in every picture below. Everything to its left is octave 3 (low),
everything to its right is octave 4 (higher), and the top key is C5.

## 3 · The full LPK25 map

The LPK25 has **25 keys: C3 on the far left to C5 on the far right.**
Every key is labelled in the picture — this is your reference for everything:

![LPK25 full key map](keys/lpk25-map.png)

Terminal-only version (no image viewer?):

```
  C#3  D#3       F#3  G#3  A#3       C#4  D#4       F#4  G#4  A#4
C3   D3   E3   F3   G3   A3   B3   C4   D4   E4   F4   G4   A4   B4   C5
```

## 4 · How to read the per-song maps

Each song folder has a picture in `song-tutorials/keys/` showing **exactly which
keys to press for that song**:

- **Amber / orange keys = right hand** (the melody or riff)
- **Blue keys = left hand** (bass or chords)
- **Unlit keys = don't press**

Example — Sandstorm (the whole song is two notes in the right hand plus a bass
note in the left):

![Sandstorm keys](keys/07-sandstorm.png)

The picture shows every key of the LPK25, so you can also see *where* the notes
sit relative to the ones you're not playing — that's how you build hand
position.

## 5 · The per-song picture index

| Song | Picture |
|---|---|
| 01 In Da Club | [keys/01-in-da-club.png](keys/01-in-da-club.png) |
| 02 The Real Slim Shady | [keys/02-the-real-slim-shady.png](keys/02-the-real-slim-shady.png) |
| 03 Still D.R.E. | [keys/03-still-dre.png](keys/03-still-dre.png) |
| 04 Take On Me | [keys/04-take-on-me.png](keys/04-take-on-me.png) |
| 05 Axel F | [keys/05-axel-f.png](keys/05-axel-f.png) |
| 06 Jump | [keys/06-jump.png](keys/06-jump.png) |
| 07 Sandstorm | [keys/07-sandstorm.png](keys/07-sandstorm.png) |
| 08 Better Off Alone | [keys/08-better-off-alone.png](keys/08-better-off-alone.png) |
| 09 Every Time We Touch | [keys/09-everytime-we-touch.png](keys/09-everytime-we-touch.png) |
| 10 Heaven | [keys/10-heaven.png](keys/10-heaven.png) |
| 11 Yeah! | [keys/11-yeah.png](keys/11-yeah.png) |
| 12 Blinding Lights | [keys/12-blinding-lights.png](keys/12-blinding-lights.png) |
| 13 HUMBLE. | [keys/13-humble.png](keys/13-humble.png) |
| 14 Blue (Da Ba Dee) | [keys/14-blue-da-ba-dee.png](keys/14-blue-da-ba-dee.png) |
| 15 Cyran's Original | [keys/15-cyran-original.png](keys/15-cyran-original.png) |
| 16 Tarantella Napoletana | [keys/16-tarantella-napoletana.png](keys/16-tarantella-napoletana.png) |
| 17 The Entertainer | [keys/17-the-entertainer.png](keys/17-the-entertainer.png) |
| 18 Organ Donor | [keys/18-organ-donor.png](keys/18-organ-donor.png) |

Every picture also has a plain-text twin (`keys/<song>.txt`) with the same
information — `^` marks right-hand keys, `o` marks left-hand keys — if you'd
rather read text than look at an image.

## 6 · How to use this while playing

1. Open the song's tutorial (`NN-song/TUTORIAL.md`) and read the
   **"What to play"** section — it gives the notes *and* the rhythm.
2. Open the song's picture (`keys/NN-song.png`) and find the coloured keys.
3. Put your right hand on the amber keys, left hand on the blue ones. The
   picture shows the whole keyboard, so you can see the gaps — that's your
   hand position.
4. Play. If a note sounds wrong, check the picture: you're probably one white
   key off.
5. **The pictures show which keys, not when.** The rhythm (which note lands on
   which beat) comes from the tutorial text and your ear against the record.

## 7 · Two shortcuts for total beginners

- **You don't have to play every note.** The tutorials mark blocks as
  **exact** (sourced) or **approximate** (by ear). If a figure is too hard,
  play just the root note of each bar — it still works as a looper part.
- **Octaves are free.** If a note is above C5 (the LPK25's top key) or the
  figure feels cramped, drop the whole figure one octave — same shape, lower
  sound. Several tutorials say exactly this.

## 8 · Regenerating the pictures

The maps are generated by [`tools/make_key_maps.py`](tools/make_key_maps.py)
(Pillow, no other dependencies). If you change a song's notes, edit the `SONGS`
list in that script and run:

```sh
python3 song-tutorials/tools/make_key_maps.py
```

It rewrites `song-tutorials/keys/*.png` and `*.txt` for all 18 songs plus the
master map.