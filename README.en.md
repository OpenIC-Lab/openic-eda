<p align="center">
  <a href="https://openic.tech">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/OpenIC-Lab/.github/main/profile/assets/logo-horizontal-dark.png?v=2" />
      <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/OpenIC-Lab/.github/main/profile/assets/logo-horizontal-light.png?v=2" />
      <img src="https://raw.githubusercontent.com/OpenIC-Lab/.github/main/profile/assets/logo-horizontal-light.png?v=2" width="360" alt="OpenIC" />
    </picture>
  </a>
</p>

<h1 align="center">OpenIC EDA</h1>

<p align="center">
  <strong>Reproduce circuit experiments from chip design papers with Docker.</strong><br>
  Analog simulation · RTL verification · Place and route · Timing analysis
</p>

<p align="center">
  <a href="#quick-start"><strong>Quick start →</strong></a> &nbsp; · &nbsp;
  <a href="GUIDE.en.md"><strong>User guide →</strong></a> &nbsp; · &nbsp;
  <a href="RESULTS.en.md"><strong>Test results →</strong></a>
</p>

<p align="center"><a href="README.md">简体中文</a> · <strong>English</strong></p>

Use **Analog** for schematics, transistor-level simulation and layout editing. Use **Digital** for RTL verification, synthesis and physical design through GDS generation.

## Process platforms and test coverage

| Process | Node | Analog | Digital · GCD to GDS | Width report / signal connectivity |
| --- | --- | --- | --- | --- |
| GF180MCU | 180 nm | ✅ GF180MCU-D · 58 device tests and 2 circuit examples | ✅ `gf180` | ✅ Generated / Match |
| Nangate45 | 45 nm academic | — | ✅ `nangate45` (default) | ✅ Generated / Match |
| ASAP7 | 7 nm predictive | — | ✅ `asap7` | ✅ Generated / Match |
| SKY130 HD | 130 nm high density | — | ✅ `sky130hd` | ✅ Generated / Match |
| SKY130 HS | 130 nm high speed | — | ✅ `sky130hs` | ✅ Generated / Match |
| IHP SG13G2 | 130 nm BiCMOS | — | ✅ `ihp-sg13g2` | ✅ Generated / Match |
| GT2N | 2 nm GAAFET research | — | ✅ `gt2n` · estimated RC only | ✅ Generated / Match |

All seven GCD runs produced GDS, timing and routing reports. The signal connectivity check compares top-level routes with the gate netlist. It excludes cell internals and power rails. Where ORFS supplies rule decks, 4/4 DRC reports were readable and 2/2 LVS comparisons matched. [See counts, timing violations and test limits](RESULTS.en.md).

Analog includes selected GF180MCU-D models and layout files. Digital includes `sky130io`, `sky130ram` and `common` as supporting resources.

## Tools by task

✅ Included in the image, either standalone or integrated. A dash means the named tool or interface is absent. The checks indicate availability, not full validation.

| Task | Tool | Analog | Digital | What it does |
| --- | --- | :---: | :---: | --- |
| Schematic capture | Xschem | ✅ | — | Draw schematics, connect devices and export SPICE netlists |
| Circuit simulation | ngspice 42 | ✅ | — | Compute DC operating points, AC response and transient waveforms |
| Layout editing | Magic | ✅ | — | Draw devices and interconnects and check geometry against process rules |
| Layout viewer | KLayout GUI | ✅ | — | Open GDS files, inspect layers and hierarchy, and measure distances |
| Layout vs. schematic | Netgen | — | — | Compare extracted and schematic netlists. Analog ships GF180 setup files only |
| Automation | Python 3 | ✅ | ✅ | Automate experiments and parse reports |
| Data analysis | NumPy | ✅ | ✅ | Analyze waveforms and compare measurements with reference values |
| RTL compilation | Icarus Verilog | — | ✅ | Compile Verilog designs and testbenches with `iverilog` |
| RTL simulation | vvp | — | ✅ | Run Icarus simulations and trace signal changes over time |
| Lint and simulation | Verilator | — | ✅ | Check widths and syntax or generate a C++ simulation model. GCD uses lint. The XOR test runs a compiled model |
| Functional verification | cocotb | — | ✅ | Drive signals from Python and compare RTL outputs with a reference model |
| Regression testing | pytest | — | ✅ | Run test suites and report failures |
| Formal verification | SymbiYosys (SBY) | — | ✅ | Run proof tasks to check design assertions |
| Constraint solving | Z3 | — | ✅ | Solve logic constraints and search for counterexamples |
| Equivalence checking | Kepler Formal | — | ✅ | Compare combinational or sequential behavior across two designs |
| Logic synthesis | Yosys | — | ✅ | Synthesize RTL into a gate-level netlist |
| Logic optimization | ABC | — | ✅ | Optimize logic and map it to standard cells through Yosys |
| Flow automation | ORFS | — | ✅ | Run synthesis, physical design, reporting and GDS export |
| Physical design | OpenROAD | — | ✅ | Plan the floorplan and power grid, place cells, build clock trees and route nets |
| Parasitic extraction | OpenRCX | — | ✅ | Extract routing resistance and capacitance in OpenROAD and write SPEF |
| Static timing analysis | OpenSTA | — | ✅ | Check setup and hold times and identify critical paths in OpenROAD |
| Layout scripting | KLayout Python | — | ✅ | Read GDS in Python and check top cells and layout bounds |

GUI tools require an external display. The SBY example proves one Boolean identity. The examples do not cover full DRC, LVS or tapeout signoff.

## Quick start

Run either example on Linux/amd64 or Docker Desktop with Linux containers.

```bash
docker run --rm --network none ghcr.io/openic-lab/analog:0.1.0
docker run --rm --network none ghcr.io/openic-lab/digital:0.1.0
```

If a pull fails, build and run from the repository root with `docker compose run --build --rm analog` or `docker compose run --build --rm digital`. Compose keeps digital outputs in `runs/digital/`.

## License and contributions

Original OpenIC contributions are licensed under [Apache-2.0](LICENSE). Tools, PDKs and models retain their own terms. See [third-party notices](THIRD_PARTY_NOTICES.md) and the [contributing guide](CONTRIBUTING.md).
