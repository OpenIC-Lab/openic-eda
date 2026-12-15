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

| Process / platform | Node | Analog | Digital |
| --- | --- | --- | --- |
| GF180MCU | 180 nm | ✅ **Tested** · GF180MCU-D subset, LDO operating point, power stage transient and Magic technology loading | Included, untested · `gf180` |
| Nangate45 | 45 nm academic library | — | ✅ **Tested** · `nangate45` (default) |
| ASAP7 | 7 nm predictive process | — | ✅ **Tested** · `asap7` |
| SKY130 HD | 130 nm high-density library | — | ✅ **Tested** · `sky130hd` |
| SKY130 HS | 130 nm high-speed library | — | Included, untested · `sky130hs` |
| IHP SG13G2 | 130 nm BiCMOS | — | Included, untested · `ihp-sg13g2` |
| GT2N | 2 nm GAAFET research platform | — | Included, untested · `gt2n` |
| **GF 22FDX** | **22 nm FD-SOI** | Not included | Not included. Requires a licensed PDK, standard cells and flow integration |

A dash means the image does not include the platform. Digital tests ran a greatest common divisor (GCD) circuit from RTL simulation to GDS. All three default clock settings produced setup violations. Setup and hold checks passed with relaxed clocks. [See the measurements](RESULTS.en.md)

Analog includes GF180MCU-D devices, simulation models and selected layout configuration files. Digital includes `sky130io`, `sky130ram` and `common` as supporting resources.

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
| Lint and simulation | Verilator | — | ✅ | Check widths and syntax or generate a C++ simulation model. The example uses lint only |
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
