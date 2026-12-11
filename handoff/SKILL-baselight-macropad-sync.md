---
name: baselight-macropad-sync
description: Update Nat's Baselight ErgoDox macropad layout: edit master.yaml in natjencks/baselight-macropads, then push the change to Oryx firmware and the Yuzu keycap set and commit.
---

# Baselight macropad sync

Use this whenever Nat asks to change a key, label, layer or keycap style on the ErgoDox macropads, or to
sync Oryx / Yuzu. Nat is not a developer: do the git and script work for him, explain in plain words, and
spell out any click he must do himself (sign-in, Save in Yuzu, flashing firmware).

## 0. Set up
1. Attach and clone `natjencks/baselight-macropads` (push access). Read its `CLAUDE.md` FIRST — it holds every
   Oryx/Yuzu mechanic and pitfall learned so far — then `README.md` and `handoff/HANDOFF.md`.
2. `master.yaml` is the single source of truth. Never edit Oryx or Yuzu by hand without changing it first.

## 1. Edit the master
- Keys are named 1A..7E / R1A..R7E / T1..T6 / RT1..RT6; layers 0–3 (L1 hold T3 red, L2 hold T4 green, L3 = T3+T4 chord blue).
- Per layer: `fn` (what it does), `key` (keystroke, e.g. `Ctrl+Shift+Enter`, `LWin`, `MO(1)`, `macro: Win+Alt+Shift+C, Tab`),
  `oryx` (≤10 chars), `cap` (ALL CAPS legend; must fit FULL SIZE — 3.2 mm L0 / 2.25 mm L1-L2 — Nat accepts no shrinking
  unless he says so), optional `diagram:` label for icon legends. Omit a layer = transparent. Layer 3 `cap` is a single
  corner letter or '' (unlabelled).
- A key that holds→Layer N cannot have anything on Layer N (firmware rule).

## 2. Render and diff
`python3 scripts/render_diagram.py && python3 scripts/render_yuzu.py && python3 scripts/yuzu_variant.py B1i Ci Fi Gi Wi Ki && python3 scripts/oryx_diff.py`
(`scripts/sync.py` runs the first three). render_yuzu prints a WARNING for every legend that had to shrink — fix or get Nat's OK.
After EVERY layout change, even master-only, send `diagram.html` to Nat (file delivery, rendered) — he expects it.

## 3. Yuzu (keycaps) — only the six icon designs exist now
In the built-in browser pane, signed in to yuzukeycaps.com/playground as Nat: paste `scripts/yuzu_browser.js`, set
`window.__sha` to the pushed commit, then per design: `__openDlg()` → click the entry at `__entryPos(name)` →
`__loadFromRepo(name, 'yuzu/variants/<Tag>.json')` → click Save (allowed when Nat's message asks for the save; otherwise his click).
Verify by reloading the page, re-opening a design and probing its JSON. Never Add to cart / purchase.

## 4. Oryx (firmware)
In the pane: open configure.zsa.io layout Y6DDQ, click "Modify layout" if read-only (this mints the next revision id at once),
paste `scripts/oryx_browser.js`. For each pending edit: `__goLayer(L)`, `__fc(idx)` → screenshot → click the key → confirm the
URL ends in `/<L>/<idx>` → `__setKey(L, idx, {tap:{search,code,mods}|null, label})`. Then `__compile(notes)`, wait ~30 s,
`__pull()` and compare EVERY key against the expected snapshot (the revision id does not change on compile), save it as
`oryx/snapshot_<rev>.json`, set `layout.oryx_revision` in `master.yaml`; `oryx_diff.py` must report in sync. Nat flashes.

## 5. Commit
`git add -A && git commit` with a plain-language message and the Claude co-author trailer, `git push`.
Tell Nat what changed in one or two sentences, and which clicks are his (flash firmware, anything in Yuzu he must approve).
