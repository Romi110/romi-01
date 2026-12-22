# LMMS Beginner Guide
*Making a first beat in LMMS, the free open-source DAW — the five windows that matter, a five-step first-song workflow, and the shortcuts worth memorizing*

---

## What Is It

LMMS (Let's Make Music Software) is a free, open-source digital audio workstation for Windows, macOS, and Linux, downloadable at lmms.io. It runs on decade-old hardware.

It is built for **MIDI- and loop-based** music: electronic, hip-hop beats, EDM, synthwave, chiptune. It is not a multitrack recorder — if the goal is recording live instruments or vocals, use a different DAW.

What ships free: built-in synths (ZynAddSubFX, BitInvader, TripleOscillator), a Beat+Bassline editor, piano roll, song editor, sample browser, VST plugin support, and an effects rack.

## Why It Matters

Original music removes the licensing problem from video entirely — no Content ID claims, no subscription libraries (see [music-and-editing.md](music-and-editing.md)). LMMS costs nothing, so the only investment is skill.

## Core Concepts

### The Five Windows

| Window | Opens with | What it does |
|--------|-----------|--------------|
| **Song Editor** | F5 | The main canvas. Every track is a row; you arrange segments (patterns) left to right to build the song timeline |
| **Beat+Bassline Editor** | F6, or double-click a BB track | A 16-step sequencer. Each row is one instrument, each column one 16th note. Best for drums and loops |
| **Piano Roll** | F7, or double-click a pattern | Draw melodies and chords. Horizontal = time, vertical = pitch. Supports velocity, pitch bend, automation |
| **FX Mixer** | F9 | Route tracks to mixer channels and add effects (reverb, compression, EQ). Assign a channel via the track's FX setting |
| **Instrument Browser** | Left sidebar | Built-in synths, samples, presets. Drag any sound into the Song Editor to create a track |

The interface overwhelms at first. Use only the Beat+Bassline Editor and Song Editor until you need something else.

### First Song Workflow

```mermaid
graph LR
    A[Open & set BPM] --> B[Beat]
    B --> C[Melody]
    C --> D[Arrange]
    D --> E[Export]
```

**1. Open and set up**
- Launch LMMS; the Song Editor is in the center.
- Set tempo with the BPM counter at the top (click and drag). 90–95 BPM suits hip-hop; 128 BPM suits house.
- Save immediately (Ctrl+S). Projects save as `.mmp` files.

**2. Build a beat (Beat+Bassline Editor)**
- In the Song Editor, click **Add Beat/Bassline** (drum icon). A new row appears.
- Double-click the segment in that row to open the 16-step grid.
- Click an instrument name → load a drum sample. Start with kick on steps 1 and 9, snare on 5 and 13 (beats 1/3 and 2/4).
- Press play inside the BB editor to loop just the beat while you tweak it.
- Each row of 16 buttons is one bar. Lit = sound plays. Click to toggle.

**3. Write a melody (Piano Roll)**
- Drag an instrument (e.g. TripleOscillator) from the sidebar into the Song Editor to create an instrument track.
- Draw a segment in that track's row, then double-click it to open the Piano Roll.
- In draw mode (pencil), click the grid to place notes; drag right to lengthen. Start with a 4-note loop.
- If notes drift off-grid: Ctrl+A to select all, then quantize.
- Use a pentatonic scale (the black keys) — nearly anything sounds good.

**4. Arrange (Song Editor)**
- Each row is a track. Drag segments to move them; Ctrl+drag to copy.
- Give it structure even at one minute: intro (drums only) → verse (drums + melody) → chorus (everything).
- Set levels with each track's volume knob (right-click a knob to type an exact value). Kick and bass should be loudest.

**5. Export**
- File → Export. WAV for maximum quality or further editing; MP3 for small files.
- Make sure the song's full length is covered — LMMS exports the song from start to end of the last segment, or between loop markers if export-loop is selected.

### Essential Shortcuts

| Action | Key |
|--------|-----|
| Play / stop | Space |
| Save | Ctrl+S |
| Undo | Ctrl+Z |
| Open project | Ctrl+O |
| Export | Ctrl+E |
| Select all notes (Piano Roll) | Ctrl+A |
| Delete note | Del |
| Shift selected notes up / down | Shift+↑ / Shift+↓ |
| Deselect | Esc |
| Zoom | Ctrl + scroll |

Shortcuts shift between LMMS versions — confirm in the menus of your installed version.

## Key Considerations

- **Presets before sound design.** Load presets in ZynAddSubFX or TripleOscillator rather than designing synths from scratch. Free LMMS preset packs are widely available.
- **Free VSTs extend it.** Vital and Surge XT (synths), Valhalla Supermassive and OrilRiver (reverb). Point LMMS to the plugin folder in Settings.

## Getting Started

Install from lmms.io, follow the five-step workflow once, and export an 8-bar loop the same day.

## Common Mistakes

- **Filling every second.** Space makes music breathe. Get kick, bass, and one melody working before adding anything.
- **Starting with a full song.** A finished 30-second loop teaches more than an abandoned 3-minute project.
- **Mixing without a reference.** Play a song you love alongside LMMS and A/B constantly — your ears will tell you what's missing.

## Resources

- **LMMS documentation** (docs.lmms.io) — reference for every window and plugin
- **YouTube: "LMMS tutorial"** — search recent tutorials for the current version's interface

## Connections

- [music-and-editing.md](music-and-editing.md) — how a track gets cut against footage; original music sidesteps licensing
- [audio-for-video.md](audio-for-video.md) — levels and mixing principles carry over from video audio
- [trip-video-editing-davinci.md](trip-video-editing-davinci.md) — the beat-synced edit a self-made track can drive

## Status
- [x] Initial file written
- [ ] Could explain this to someone else
- [ ] Actively practicing or applying
- [x] Connected to other knowledge files

*Converted from `html/lmms-beginner-guide.html` — 2026-12-22*
