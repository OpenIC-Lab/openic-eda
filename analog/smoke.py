import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

with tempfile.TemporaryDirectory() as tmp:
    rc = "/pdks/gf180mcuD/libs.tech/magic/gf180mcuD.magicrc"
    magic = subprocess.run(
        ["magic", "-dnull", "-noconsole", "-rcfile", rc],
        input='puts "OPENIC_TECH=[tech name]"\nquit -noprompt\n',
        check=False,
        cwd=tmp,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        timeout=30,
    )
    if (
        magic.returncode
        or "OPENIC_TECH=gf180mcuD" not in magic.stdout
        or "contained errors" in magic.stdout
    ):
        sys.exit(magic.stdout[-2000:] or "Magic load failed")
    print("Magic GF180MCU-D PASS", flush=True)
    shutil.copytree("/opt/cases", tmp + "/cases")
    for case in sorted(Path(tmp).rglob("*.cir"), reverse=True):
        case.write_text(case.read_text().replace("/designs/", tmp + "/cases/"))
        r = subprocess.run(
            ["ngspice", "-b", case.name],
            check=False,
            cwd=case.parent,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
        )
        if r.returncode or "Error:" in r.stdout:
            sys.exit(r.stdout[-1800:])
        if case.name == "tb1_nom.cir":
            line = next(l for l in r.stdout.splitlines() if l.startswith("RESULT_TB1"))
            x = list(map(float, line.split()[1:]))
            np.testing.assert_allclose([x[0], x[2]], [6.743, 500.383], rtol=0.002)
            print("TCAS-I LDO PASS (nA, mV)", x[0], x[2], flush=True)
        else:
            a = np.loadtxt(case.with_suffix(".txt"), skiprows=1)
            np.testing.assert_allclose(a[-1, [0, 3]], [3e-4, 3.30005069], rtol=0.001)
            if not np.isfinite(a).all() or len(a) < 10000:
                raise ValueError("invalid transient")
            print("JSSC power stage PASS", len(a), a[-1, :4])
