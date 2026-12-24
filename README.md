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
- **Subtitles** — 1,882 timed English subtitle cues across the four discs,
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
- The student measurement answers in clips **0854** and **0914**, and the
  corresponding notebook entries for **Mayumi** and **Tsubasa**, follow the
  numbers given in the Japanese original.

## Applying the patches

The four `.xdelta` files in [`patch/`](patch/) are against the Japanese
Redump BIN images. Extract the matching CUE sheets and M3U from the same
folder alongside the patched BIN files.

For a single download, the [Releases](https://github.com/jadekitten/eurasia-express-murder-en/releases/latest)
page includes `Eurasia_Express_Murder_EN_v1.0_Patch.zip` with all four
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
| 1 | `Eurasia Express Murder (English) (Disc 1).bin` | 748,305,264 | `9fce2606a9ce269eecc60eec4d80c138c6821b6c5ff92c5316c44c582673c8a9` |
| 2 | `Eurasia Express Murder (English) (Disc 2).bin` | 694,399,776 | `d70952f49304eaccf7372463bb6fea7ef7362b0b872c8c479604f59855d4bfb5` |
| 3 | `Eurasia Express Murder (English) (Disc 3).bin` | 738,692,640 | `a0f14c14f027a1def21d97d9119407ef007f653a2e77b20b79d72309e2a65d95` |
| 4 | `Eurasia Express Murder (English) (Disc 4).bin` | 718,957,008 | `b15b590866487728b4bbfffc7894e9807c46e69484039030bde402f85d91984a` |

Run `xdelta3` from a terminal in the folder containing the source BIN files:

```sh
xdelta3 -d -s "Eurasia Express Satsujin Jiken (Japan) (Disc 1).bin" \
  "patch/Eurasia Express Murder (English) (Disc 1).xdelta" \
  "Eurasia Express Murder (English) (Disc 1).bin"
```

Repeat for discs 2–4. You can also use [Delta Patcher](https://github.com/marco-calautti/DeltaPatcher)
or another VCDIFF/xdelta3-compatible patcher. The patches were generated and
verified with xdelta3 3.3.0.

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
python work/tools/mkirir.py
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
