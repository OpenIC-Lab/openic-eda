"""Independent, top-level signal routing check for ORFS GCD. No transistor extraction."""

import json
import os
import shutil
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

import klayout.db as k

# Metal, cut, metal, ... for the shipped ORFS stream maps, signal layers only.
STACK = {
    "nangate45": (
        "metal1 metal2 metal3 metal4 metal5 metal6 metal7 metal8",
        list(range(11, 26)),
    ),
    "asap7": (
        "M1 M2 M3 M4 M5 M6 M7",
        [19, 21, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70],
    ),
    "gt2n": ("M1 M2 M3 M4 M5", [25, 27, 30, 32, 35, 37, 40, 42, 45]),
    "gf180": (
        "Metal1 Metal2 Metal3 Metal4 Metal5",
        [34, 35, 36, 38, 42, 40, 46, 41, 81],
    ),
    "ihp-sg13g2": (
        "Metal1 Metal2 Metal3 Metal4 Metal5 TopMetal1 TopMetal2",
        [8, 19, 10, 29, 30, 49, 50, 66, 67, 125, 126, 133, 134],
    ),
    "sky130hs": ("li1 met1 met2 met3 met4 met5", list(range(1, 12))),
    "sky130hd": (
        "li1 met1 met2 met3 met4 met5",
        [67, 67, 68, 68, 69, 69, 70, 70, 71, 71, 72],
    ),
}
p = sys.argv[1]
base = Path(sys.argv[2]).resolve()
output = Path(sys.argv[3]).resolve()
output.mkdir(parents=True, exist_ok=True)
os.chdir(output)
subprocess.run(
    ["openroad", "-exit", "-no_init", str(Path(__file__).with_name("pins.tcl"))],
    check=True,
    env={**os.environ, "OPENIC_ODB": str(base / "6_final.odb")},
)
names, nums = STACK[p]
names = names.split()
l = k.Layout()
l.read(str(base / "6_final.gds"))
t = l.top_cell()
steps = [
    l.find_layer(n, (44 if i % 2 else 20) if p == "sky130hd" else 0)
    for i, n in enumerate(nums)
]
assert None not in steps, steps
regions = [k.Region(t.shapes(j)) for j in steps]
for inst in t.each_inst():
    if inst.cell.name.startswith("VIA_"):
        for r, j in zip(regions, steps):
            r += k.Region(inst.cell.shapes(j)).transformed(inst.trans)
regions = [r.merged() for r in regions]
assert all(not r.is_empty() for r in regions)
width = {}
pins = defaultdict(list)
for row in Path("pins.tsv").read_text().splitlines():
    a = row.split()
    if a[0] == "U":
        scale = 1 / (int(a[1]) * l.dbu)
    if a[0] == "L":
        width[a[1]] = round(int(a[3]) * scale)
    if a[0] == "P" and a[3] in names:
        pins[a[2].replace(chr(92), "")].append(
            (2 * names.index(a[3]), k.Box(*[round(int(x) * scale) for x in a[4:]]))
        )
# Measure routing geometry without standard cell internals or pin overlays.
drc = {n: regions[2 * i].width_check(width[n]).size() for i, n in enumerate(names)}
if os.environ.get("OPENIC_NEGATIVE_TEST") == "1":
    # Introduce a broken routing layer only in memory to exercise split detection.
    regions[2] = k.Region()
for boxes in pins.values():
    for j, b in boxes:
        regions[j].insert(b)
ex = k.LayoutToNetlist("gcd", l.dbu)
for i, r in enumerate(regions):
    r.merge()
    ex.register(r, str(i))
    ex.connect(r)
    if i:
        ex.connect(regions[i - 1], r)
ex.extract_netlist()
parent = {}


def root(x):
    parent.setdefault(x, x)
    if x != parent[x]:
        parent[x] = root(parent[x])
    return parent[x]


found = {}
for pin, boxes in pins.items():
    ids = [ex.probe_net(regions[j], b.center()).cluster_id for j, b in boxes]
    found[pin] = ids[0]
    for a in ids[1:]:
        parent[root(a)] = root(ids[0])
shutil.copyfile(base / "6_final.v", "reference.v")
subprocess.run(
    [
        "yosys",
        "-q",
        "-p",
        "read_verilog reference.v; hierarchy -top gcd; flatten -separator /; write_json ref.json",
    ],
    check=True,
)
m = json.loads(Path("ref.json").read_text())["modules"]["gcd"]
ref = {}
for name, cell in m["cells"].items():
    for pin, bits in cell["connections"].items():
        if bits:
            assert len(bits) == 1
            ref[name + "/" + pin] = bits[0]
for name, port in m["ports"].items():
    for i, b in enumerate(port["bits"]):
        ref["PORT/" + name + (f"[{i}]" if len(port["bits"]) > 1 else "")] = b
nets = defaultdict(set)
clusters = defaultdict(set)
for name in ref.keys() & found.keys():
    net = ref[name]
    c = root(found[name])
    nets[net].add(c)
    clusters[c].add(net)
assert ref and found and nets
report = {
    "platform": p,
    "width_markers": drc,
    "reference_pins": len(ref),
    "layout_pins": len(found),
    "nets": len(nets),
    "missing": sorted(ref.keys() - found.keys()),
    "extra": sorted(found.keys() - ref.keys()),
    "split": sum(len(v) > 1 for v in nets.values()),
    "joined": sum(len(v) > 1 for v in clusters.values()),
}
Path("route_check.json").write_text(json.dumps(report, indent=2))
print(json.dumps(report))
if report["missing"] or report["extra"] or report["split"] or report["joined"]:
    sys.exit(1)
