# Handoff: moving this project to a new Claude account

Everything Claude needs to keep working on Nat's Baselight macropads is in this repository plus one private
Dropbox folder. This file tells a fresh Claude (any account, any surface) how to pick it up.

## What is where

| Thing | Where | Notes |
|---|---|---|
| The layout (single source of truth) | `master.yaml` | every key × layer: function, keystroke, Oryx label, keycap legend |
| Working notes / all the Oryx + Yuzu mechanics and pitfalls | `CLAUDE.md` | READ FIRST. Written for Claude, by Claude, over the whole project |
| How the loop works | `README.md` | master → scripts → Oryx edits / Yuzu imports → commit |
| The skill (procedure) | `handoff/SKILL-baselight-macropad-sync.md` | re-create it as a skill in the new account (see below) |
| Memory notes (Nat's preferences/decisions) | `handoff/memory-grading-control-setup.md` | ask the new Claude to save these to its memory |
| Scripts | `scripts/` | Python 3 (PyYAML, Pillow, fontTools) + two paste-in browser helper files |
| Oryx read-backs | `oryx/snapshot_<rev>.json` | latest = XbpMoW (compiled 2026-10-22) |
| Yuzu import files | `yuzu/set.json` (text reference), `yuzu/variants/*i.json` (the six icon designs) | |
| Icons | `icons/*.svg`, `icons/icons.json` | Nat's Illustrator exports + three redrawn by Claude (Backspace, Key, AudioMute) |
| Fonts (subsets, safe to publish) | `fonts/HelvNowCn575BL.ttf`, `fonts/HelvNowCn300BL.ttf` | already uploaded to Yuzu as ids 26345 / 26415 |
| Diagram | `diagram.html` | regenerate with `python3 scripts/render_diagram.py` |
| Private reference files (NOT in the repo — licensed) | Dropbox: `/Baselight Macropads/reference/` | FilmLight v7 User Guide PDF, both v7.0 shortcut sheets, the full Helvetica Now variable font, SF Pro, TeX Gyre Heros |

## External accounts the new Claude will need (Nat signs in; Claude works in the browser pane)

- **GitHub** `natjencks/baselight-macropads` — push access (connect GitHub in the new account, or give the repo URL).
- **ZSA Oryx** configure.zsa.io — layout "Ergodox Baselight V16", id **Y6DDQ**, geometry `ergodox-ez-st`. No write API: edits
  are made through the UI with `scripts/oryx_browser.js`; read-back via GraphQL (`__pull`). First time on a new browser profile,
  Oryx asks to "Detect my keyboard" (STM32) before it allows editing.
- **Yuzu Keycaps** yuzukeycaps.com/playground — Nat's account holds the six saved designs (Audition Black icons, White icons,
  F icons, C icons, B1 icons, G icons) and the two uploaded fonts. Import via Settings → Advanced → Export/Import JSON with
  `scripts/yuzu_browser.js`. Save is Nat's click unless his message asks for it. Never Add to cart / purchase.
- **Baselight** itself: the keyboard sends plain shortcuts; the only open software task is the FLAPI script for F13–F19.

## Setting up the new account (Nat does these, ~10 minutes)

1. Connect GitHub (or just paste the repo URL) in the new account.
2. Create a skill named `baselight-macropad-sync` from `handoff/SKILL-baselight-macropad-sync.md` (copy the file's contents
   into the new account's skill editor, or ask the new Claude to propose it as a skill from the file).
3. Upload `handoff/memory-grading-control-setup.md` in the first chat and ask Claude to remember what's in it.
4. Keep the Dropbox reference folder; attach the shortcut sheet / user guide / full font when a task needs them.
5. Sign in to Oryx and Yuzu in the browser pane the new Claude uses, on first use.

## First message to paste into the new channel

> This is my Baselight ErgoDox macropad project. The GitHub repo natjencks/baselight-macropads is the single source of truth.
> Clone it, read CLAUDE.md, README.md and handoff/HANDOFF.md before doing anything. Save handoff/memory-grading-control-setup.md
> to your memory about me. Use the baselight-macropad-sync skill for layout changes. Rules: master.yaml first, never hand-edit
> Oryx or Yuzu; run git and scripts for me (I'm a colorist, not a developer); send me diagram.html after every layout change;
> flag any click I must do myself; never Add to cart or purchase on Yuzu. Reference PDFs and the full Helvetica Now font are in
> my Dropbox under /Baselight Macropads/reference. Start by showing me the current diagram so I know you're set up.

## State at handoff (2026-12-11)

- Oryx: revision **XbpMoW** compiled and verified against `master.yaml` (`scripts/oryx_diff.py` reports in sync).
  Nat should have flashed it; if the board behaves like an older layout, flash again from Oryx.
- Yuzu: six icon designs saved at repo commit 7f96610/0162e55 (same layout as XbpMoW). Caps were ordered and arrived Nov 2026.
- Open items: FLAPI script for F13–F19 (Layer-3 jumps, ALL SHOTS, CUR TAPE); unplaced icons in `icons/` (Dot, Grid, Boundry*,
  Expand*, Trash*, Carrot*Thin) — ask Nat what they're for; possible eye icon for UI/IMG or LOUPE later.
- Labels Nat has accepted below full size: V-MAT 3.06 mm, SHT>TOP 2.09, ‹MARK/MARK› 2.89, ‹SHOT/SHOT› ~3.18, APPLY/PREFS 3.05,
  CYCLE 3.08, PASTE 3.09, ALIGN 3.20. Everything else prints full size.
