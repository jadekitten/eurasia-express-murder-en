# Eurasia Express Murder — English Translation

English fan translation of **Eurasia Express Satsujin Jiken**
(ユーラシアエクスプレス殺人事件, *Eurasia Express Murder*), developed by
System Sacom and published by Enix for the PlayStation in 1998
(SLPM-86135–86138).

This repository contains the translation source, the build tools, and
pre-built xdelta patches for all four discs. It contains no game data; you
must supply your own legally obtained Japanese discs.

## What is translated

- **In-game executable text** — menus, prompts, investigation questions,
  system messages, and other strings, compiled with the custom timed-subtitle
  engine in `work/src/eng.c`.
- **Subtitles** — 1,883 timed English subtitle cues across the four discs,
  covering dialogue and spoken responses. The original Japanese video and
  audio are untouched.
- **Notebook** — all 40 notebook pages redrawn in English from
  `work/pic/sm.py`.
- **Yearbook and character pages** — redrawn profiles in `work/pic/jinm.py`
  and yearbook name captions.
- **Travel guide and story pages** — the four school-trip guide books, the
  chronology pages, the school brochure, the medical report, the letter, the
  ending letters, and the opening disclaimer.
- **Menus, buttons and item/help graphics** — the redrawn TMS assets.
- **Staff roll** — translated staff credits in `work/text/roll.txt`.

### Translation notes

- The original Japanese video and audio are unchanged.
- Subtitles were produced from a computer transcription of the speech; other
  lines may contain unintended mistakes.
- Some staff-credit names are best guesses at the reading.

## Changes in v1.1

The Japanese was re-checked against the English for all 947 clips and the
on-screen text. Corrected: the subtitles in clips 0059, 0408, 0460, 0514,
0635, 0720, 1099, 1266 and 3_OFF03_02, one investigation question, Ms.
Yoshikawa's résumé, and a few other small wording changes. The wording of
0059, 0408 and 3_OFF03_02 is a best reading of unclear speech.

## Applying the patches

The four `.xdelta` files in [`patch/`](patch/) are against the Japanese
Redump BIN images. Extract the matching CUE sheets and M3U from the same
folder alongside the patched BIN files.

For a single download, the [Releases](https://github.com/jadekitten/eurasia-express-murder-en/releases/latest)
page includes `Eurasia_Express_Murder_EN_v1.1_Patch.zip` with all four
patches, CUE sheets, the M3U and this README. (GitHub replaces spaces and
parentheses in individually uploaded release asset names with dots.)

### Required source images

| Disc | Source file | Size (bytes) | SHA-256 |
|---|---|---|---:|
| 1 | `Eurasia Express Satsujin Jiken (Japan) (Disc 1).bin` | 748,305,264 | `bb79aa2008d1c67731ab615ba21aa3af9aae1ee2a8283cbdae82c015c3ae7752` |
| 2 | `Eurasia Express Satsujin Jiken (Japan) (Disc 2).bin` | 694,399,776 | `23ed96301313a5c5e4c1c3da3b94a64c029aac828b4fc7b036db0192e64b519f` |
| 3 | `Eurasia Express Satsujin Jiken (Japan) (Disc 3).bin` | 738,692,640 | `1a09e0c8213af8f25f8dde72ea692b07d5c6f92f1cc57f8546d4711f7db1e7c7` |
| 4 | `Eurasia Express Satsujin Jiken (Japan) (Disc 4).bin` | 718,957,008 | `d86f1e2b309209c921ca75305eef8e19674265040043efd8f2ef221c1043664b` |

### Patched output

| Disc | Output file | Size (bytes) | SHA-256 |
|---|---|---|---:|
| 1 | `Eurasia Express Murder (English) (Disc 1).bin` | 748,305,264 | `2a65b28bf4924a075e19c340f2bb8c9939c659aeac19419f54a3fa7c0507246b` |
| 2 | `Eurasia Express Murder (English) (Disc 2).bin` | 694,399,776 | `dc99e30d2b544894f61574194bcb80bc1f82d3214da3d65d902770f21befbd85` |
| 3 | `Eurasia Express Murder (English) (Disc 3).bin` | 738,692,640 | `f73c588f78b28a3fe8883ee0c7d6294b007845997da6398beb36de2eefca77b8` |
| 4 | `Eurasia Express Murder (English) (Disc 4).bin` | 718,957,008 | `0514916dbf3c95054a9ecf38e6438095cf9a2a6c8ba1fdef4fe56ccfd9ef0ce1` |

Run `xdelta3` from a terminal in the folder containing the source BIN files:

```sh
xdelta3 -d -s "Eurasia Express Satsujin Jiken (Japan) (Disc 1).bin" \
  "patch/Eurasia Express Murder (English) (Disc 1).xdelta" \
  "Eurasia Express Murder (English) (Disc 1).bin"
```

Repeat for discs 2–4. You can also use [Delta Patcher](https://github.com/marco-calautti/DeltaPatcher)
or another VCDIFF/xdelta3-compatible patcher. The patches were generated and
verified with xdelta3 3.1.0. Always apply them to the original Japanese
discs, not to discs already patched with an earlier version.

Copy the matching `.cue` files and `Eurasia Express Murder (English).m3u` from
`patch/` next to the patched BIN files, then load the M3U in a multi-disc-aware
PS1 emulator such as DuckStation.

## Building from source

The scripts are run from the repository root and expect original extracted
game files under `work/orig/`. The `.bin` names above must be placed in the
repository root as well.

### Requirements

- Python 3.10+ with `numpy`, `Pillow`, `opencv-python`, `llvmlite`, and
  `capstone`
- LLVM Clang (the default path is
  `C:\Program Files\LLVM\bin\clang.exe`; set the `CLANG` environment variable
  to override)
- `ffmpeg` on `PATH` (used to decode PS1 BS images)
- Windows fonts used by the original build (Tahoma, Comic Sans MS, Arial,
  Arial Black, Georgia, Segoe Script)

### Build steps

On Windows PowerShell, set UTF-8 output first:

```powershell
$env:PYTHONUTF8 = "1"
$env:PYTHONIOENCODING = "utf-8"
```

Then run the builders from the repository root:

```sh
python work/tools/extract.py
python work/tools/mkjinm.py
python work/tools/mkrir.py
python work/tools/mksiori.py
python work/tools/mkmisc.py
python work/tools/mksm.py
python work/tools/build.py
python work/tools/mktim.py
python work/tools/mkcap.py
python work/tools/mkroll.py
python work/tools/mkdisc.py
```

`mkdisc.py` writes the four rebuilt English discs to `English/`. Building
from the checked-in source reproduces the released discs byte-for-byte.
The `mksm.py` warning about five arrows not fitting, and `build.py`'s
`ERR label Yoshikawa 52`, are pre-existing harmless diagnostics.

## Repository layout

- `patch/` — xdelta patches, CUE sheets and M3U for the patched discs
- `work/text/` — translated executable strings, subtitles and staff roll
- `work/pic/` — English notebook and yearbook/profile page sources
- `work/src/eng.c` — custom subtitle/engine code injected into the game
- `work/tools/` — asset builders and ISO9660/MODE2 disc writer
- `work/clips/` — timing and bank metadata used by the subtitle builder
- `docs/TRANSLATOR_NOTES.txt` — translation caveats

This repository contains no copyrighted game images, audio, video, fonts, or
other game assets. You must provide your own legal discs and system fonts.
