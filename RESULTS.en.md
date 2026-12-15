# Regression tests and results

[English home](README.en.md) · [简体中文](RESULTS.md)

These are local results from the first release candidate. See the [GitHub Actions workflow](.github/workflows/test.yml) for current checks. It defines separate analog and digital jobs with no publishing step.

## Analog

[The analog checks](analog/smoke.py) load the GF180MCU-D technology in headless Magic and run two ngspice cases. The reference values come from the local reproductions.

| Check | Observed | Pass condition |
| --- | --- | --- |
| Technology | Magic 8.3.715 loaded GF180MCU-D | Correct technology name and no reported technology section errors |
| TCAS-I-2022-599 LDO | 6.74312 nA and 500.383 mV | Both within 0.2% of 6.743 nA and 500.383 mV |
| JSSC-2026-3181 power stage | 27,827 samples and 3.30005069 V at 300 µs | At least 10,000 finite rows. Final time and voltage within 0.1% of the reference values |

The transient test checks the endpoint and data validity. It does not compare the full waveform or run all process corners.

## Digital

- **Formal tool check.** During the build, [SBY and Z3](digital/logic.sby) prove a Boolean identity on two 8-bit inputs. This does not prove the GCD implementation.
- **RTL.** [Icarus and cocotb](digital/check_gcd.py) compare six input pairs against Python's `math.gcd`, including equal inputs and a zero operand. Verilator checks a temporary copy with legacy tool directives removed.
- **Physical design.** [The default test](digital/smoke) requires nonempty GDS, DEF, SPEF and Verilog files. KLayout reads the GDS and checks the top cell name and bounding box. Timing violations are reported separately.
- **Timing.** [The relaxed test](digital/relaxed.sh) requires nonnegative worst setup and hold slack in the final report.

| Platform | Default period | Setup slack | Hold slack | Relaxed period | Setup slack | Hold slack |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Nangate45 (ns) | 0.25 | -0.177261 | 0.0867275 | 1.0 | 0.443244 | 0.110917 |
| ASAP7 (ps) | 310 | -34.43 | 41.7652 | 600 | 166.795 | 40.9725 |
| SKY130 HD (ns) | 1.1 | -1.26522 | 0.42857 | 5.0 | 1.20445 | 0.559005 |

Units apply to every time value in each row. Changing the clock period also changes the relative I/O delays. The relaxed runs demonstrate feasibility at a lower clock frequency. They do not measure an algorithmic improvement.

Run the relaxed test from the repository root in Bash or PowerShell. Use a disposable container because the script edits its internal constraint file.

```bash
docker run --rm --network none -e NUM_CORES=3 -v "${PWD}/digital/relaxed.sh:/relaxed.sh:ro" ghcr.io/openic-lab/digital:0.1.0 bash /relaxed.sh nangate45
```

Replace `nangate45` with `asap7` or `sky130hd`. The original Nangate45 default run used four cores. All other results used three. These tests do not cover full DRC, LVS or foundry signoff.
