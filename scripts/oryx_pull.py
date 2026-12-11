#!/usr/bin/env python3
"""Pull the latest Oryx revision of a layout from the shell and save it as a snapshot
(same shape as __pull in scripts/oryx_browser.js and oryx/snapshot_<rev>.json).
Needs no sign-in: the GraphQL read-back of a public layout works without a token,
once oryx.zsa.io is allowed in the environment's network settings.

Usage: oryx_pull.py [out.json] [hashId] [geometry]
  defaults: oryx/snapshot_<rev>.json, Y6DDQ, ergodox-ez-st
Then run scripts/oryx_diff.py on the new snapshot to compare it key for key with master.yaml."""
import json, sys, urllib.request
from common import ROOT

out = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] else None
hash_id = sys.argv[2] if len(sys.argv) > 2 else "Y6DDQ"
geometry = sys.argv[3] if len(sys.argv) > 3 else "ergodox-ez-st"

query = ('{ layout(hashId:"%s", revisionId:"latest", geometry:"%s") '
         '{ title revision { hashId createdAt layers { title keys } } } }' % (hash_id, geometry))
req = urllib.request.Request("https://oryx.zsa.io/graphql", method="POST",
                             data=json.dumps({"query": query}).encode(),
                             headers={"content-type": "application/json"})
with urllib.request.urlopen(req, timeout=60) as r:
    resp = json.load(r)
if resp.get("errors") or not (resp.get("data") or {}).get("layout"):
    sys.exit("Oryx returned no layout: " + json.dumps(resp.get("errors"))[:500])

layout = resp["data"]["layout"]
rev = layout["revision"]

def action(v):
    """Keep an action only when it does something (a code, a layer or a macro), like __pull."""
    if not v or not (v.get("code") or v.get("layer") is not None or v.get("macro")):
        return None
    a = {"code": v.get("code")}
    mods = [name for name, on in (v.get("modifiers") or {}).items() if on]
    if mods: a["mods"] = mods
    if v.get("layer") is not None: a["layer"] = v["layer"]
    if v.get("macro"): a["macro"] = v["macro"]
    return a

layers = []
for l in rev["layers"]:
    keys = []
    for k in l["keys"]:
        o = {}
        for f in ("tap", "hold"):
            a = action(k.get(f))
            if a: o[f] = a
        if k.get("customLabel"): o["label"] = k["customLabel"]
        keys.append(o)
    layers.append({"title": l["title"], "keys": keys})

snap = {"layout": layout["title"], "rev": rev["hashId"], "layers": layers}
path = out or f"{ROOT}/oryx/snapshot_{rev['hashId']}.json"
with open(path, "w", encoding="utf-8") as f:
    json.dump(snap, f, indent=1, ensure_ascii=False)
    f.write("\n")
print(f"revision {rev['hashId']}  created {rev.get('createdAt')}  -> {path}")
