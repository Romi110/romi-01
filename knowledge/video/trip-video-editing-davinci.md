# Trip Video Editing in DaVinci Resolve
*A six-step workflow for cutting a beat-synced travel montage in DaVinci Resolve — from clip dump to export*

---

## What Is It

A practical, start-to-finish recipe for turning a folder of trip clips into a 3-minute music montage in DaVinci Resolve (free). The core idea: **the song comes first** and every cut lands on its beat. General editing principles live in [video-editing-basics.md](video-editing-basics.md); this file is the specific procedure.

```mermaid
graph LR
    A[Sort clips] --> B[Song + markers]
    B --> C[Rough cut]
    C --> D[Polish]
    D --> E[Color]
    E --> F[Export]
```

## Core Concepts

### 1. Dump and Sort Clips

- Copy every clip into one folder (e.g. `trip_raw`). Keep originals untouched.
- DaVinci → New Project. Drag the whole folder into the **Media Pool** (top-left of the Edit page).
- Right-click clips to add **flags** — one color for great shots, another for backups.
- Pre-watch and note keepers. A 3-minute song needs roughly **20–40 clips at 4–8 seconds each**.
- **Bin by day or location**: right-click the Media Pool → Add Bin ("Day 1 – beach", "Day 2 – city").

### 2. Drop In the Song First

- Drag the audio onto the timeline's **A1** track. Everything gets cut around it.
- Zoom into the waveform (Ctrl + scroll) until individual beat spikes are visible — those are the cut points.
- Play the song and press **M** to drop markers on beats, drops, and moments that deserve a cut. Do this before placing any video; it maps the whole edit.

| Action | Key |
|--------|-----|
| Drop marker | M |
| Play / pause | Space |
| Zoom | Ctrl + scroll |

### 3. Build the Rough Cut

- Drag clips onto the video track above the audio, one by one. Place everything first; trim later.
- Trim by dragging clip edges. From a 3–45 second clip you usually want 3–8 seconds — the action, the reaction, the best pan.
- Align cuts to markers: a new clip starts when a beat hits. This is what makes the video feel intentional.
- Order by **story**, not strict chronology: open with the best shot, group by location, end on something emotional. The music should arc with the trip.
- The **Cut page** is faster for this — its dual viewer lets you scrub sources and drop them to the timeline without switching tools.

| Action | Key |
|--------|-----|
| Blade (cut clip) | B |
| Select | A |
| Ripple delete | Backspace |
| Undo | Ctrl/⌘+Z |

### 4. Polish — Transitions, Speed, Titles, Audio

- **Transitions**: right-click between clips → Add Transition → Cross Dissolve. Only on slow, emotional moments. On upbeat music, hard cuts on the beat beat dissolves every time.
- **Speed**: right-click a clip → Change Clip Speed. ~150% for energy; ~50% for a cinematic moment at the drop.
- **Titles**: Effects → Titles → Text+, drag above the clip. Thin white font, lower third.
- **Mute clip audio**: select all video clips → right-click → Clip Attributes → Audio, and disable/mute it. Only the music should play.

### 5. Quick Color Grade (Optional)

Full treatment is a planned topic (color-grading). The minimum:
- Color page → select a clip. Small moves: a touch more **contrast**, **saturation** to ~55–60 (default 50), a slight lift in the shadows, a slight warm push.
- Grade one clip, then copy that grade and apply it to similar clips for consistency.
- **LUTs** shortcut the whole step: download a free travel LUT and apply it in the Color page.

### 6. Export

- **Deliver page** (last icon on the bottom toolbar). The **YouTube 1080p** preset covers most cases (H.264).
- For Reels/TikTok: 1080 × 1920 vertical — set the project vertical from the start, not at export.
- Set output folder and filename (`trip_final_v1`) → **Add to Render Queue** → **Render All**.
- Back up the project: File → Export Project Archive, saved alongside the raw clips.

## Common Mistakes

- **Placing video before the music.** Without markers, cuts drift off the beat and the edit feels random.
- **Dissolves everywhere.** A well-timed hard cut is far more satisfying; save transitions for sunsets and closers.
- **Leaving clip audio on.** Wind and chatter under the song makes the montage feel unfinished.
- **Over-grading.** Travel footage needs a nudge, not a look.

## Connections

- [video-editing-basics.md](video-editing-basics.md) — NLE fundamentals, pacing, and cutting principles this recipe applies
- [music-and-editing.md](music-and-editing.md) — cutting on the beat, music choice, and licensing
- [video-workflow.md](video-workflow.md) — ingest, backup, and storage before the edit starts
- [lmms-beginner-guide.md](lmms-beginner-guide.md) — make your own track instead of licensing one
- [../travel/trip-planning.md](../travel/trip-planning.md) — the trip that generates the footage

## Status
- [x] Initial file written
- [ ] Could explain this to someone else
- [ ] Actively practicing or applying
- [x] Connected to other knowledge files

*Converted from `html/trip-video-editing-davinci.html` — 2026-12-22*
