import json
import subprocess
import sys
from pathlib import Path

root = Path(sys.argv[1])
root.mkdir(exist_ok=True)


def inventory(kind):
    tag = f"ghcr.io/openic-lab/{kind}:0.1.0"
    meta = json.loads(subprocess.check_output(["docker", "image", "inspect", tag]))[0]
    info = {k: meta[k] for k in ["Id", "Architecture", "Os", "Size", "RootFS"]}
    info["tag"] = tag

    def capture(name, *cmd):
        (root / (kind + "-" + name + ".txt")).write_bytes(
            subprocess.check_output(
                ["docker", "run", "--rm", "--network", "none", tag, *cmd]
            )
        )

    capture(
        "packages",
        "dpkg-query",
        "-W",
        "-f",
        "${Package}\t${Version}\t${Architecture}\\n",
    )
    if kind == "digital":
        capture("python", "pip", "freeze")
        capture(
            "tools",
            "bash",
            "-c",
            'openroad -version && yosys -V && verilator --version && sby --version && ls "$FLOW_HOME/platforms"',
        )
    (root / (kind + ".json")).write_text(json.dumps(info, indent=2))


for kind in ("analog", "digital"):
    inventory(kind)
