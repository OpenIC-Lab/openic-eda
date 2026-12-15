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
| GF180MCU | 180 nm | **Tested** · GF180MCU-D subset, LDO operating point, power stage transient and Magic technology loading | Included, untested · `gf180` |
| Nangate45 | 45 nm academic library | — | **Tested** · `nangate45` (default) |
| ASAP7 | 7 nm predictive process | — | **Tested** · `asap7` |
| SKY130 HD | 130 nm high-density library | — | **Tested** · `sky130hd` |
| SKY130 HS | 130 nm high-speed library | — | Included, untested · `sky130hs` |
| IHP SG13G2 | 130 nm BiCMOS | — | Included, untested · `ihp-sg13g2` |
| GT2N | 2 nm GAAFET research platform | — | Included, untested · `gt2n` |
| **GF 22FDX** | **22 nm FD-SOI** | Not included | Not included. Requires a licensed PDK, standard cells and flow integration |

A dash means the image does not include the platform. Digital tests ran a greatest common divisor (GCD) circuit from RTL simulation to GDS. All three default clock settings produced setup violations. Setup and hold checks passed with relaxed clocks. [See the measurements](RESULTS.en.md)

Analog includes GF180MCU-D devices, simulation models and selected layout configuration files. Digital includes `sky130io`, `sky130ram` and `common` as supporting resources.

## Tools by task

| Image | Task | Tool | What it does |
| --- | --- | --- | --- |
| Analog | Schematic capture | Xschem | Draw circuits and generate SPICE netlists |
| Analog | Circuit simulation | ngspice 42 | Compute DC operating points and run AC and transient analyses |
| Analog | Layout editing | Magic | Draw layouts and check geometry against process rules |
| Analog | Layout inspection | KLayout desktop | Inspect GDS layers, cell hierarchy and dimensions |
| Analog | Layout versus schematic | Netgen configuration | GF180 setup files only. Install Netgen separately to run LVS |
| Both | Data analysis | Python, NumPy | Process waveforms, calculate errors and summarize metrics |
| Digital | RTL simulation | Icarus Verilog, vvp | Compile and run Verilog testbenches |
| Digital | RTL lint | Verilator | Check syntax and bit widths. The example uses Verilator only for lint |
| Digital | Verification | cocotb | Drive RTL from Python and compare outputs with a reference model |
| Digital | Regression testing | pytest | Organize test cases, run suites and report failures |
| Digital | Formal verification | SymbiYosys (SBY), Z3 | SBY runs proofs and Z3 solves constraints. The example proves one Boolean identity |
| Digital | Equivalence checking | Kepler Formal | Compare combinational or sequential behavior across two designs |
| Digital | Logic synthesis | Yosys, ABC | Yosys synthesizes RTL into a netlist. ABC optimizes logic and maps it to standard cells |
| Digital | Flow automation | OpenROAD Flow Scripts (ORFS) | Run synthesis, physical design and GDS generation in sequence |
| Digital | Physical design | OpenROAD | Plan the floorplan and power grid, place cells, synthesize clock trees and route nets |
| Digital | Parasitic extraction | OpenRCX (integrated) | Extract routing resistance and capacitance and write SPEF |
| Digital | Static timing analysis | OpenSTA (integrated) | Check setup and hold times and report critical paths and slack |
| Digital | Layout scripting | KLayout Python | Read GDS and check the top cell and layout bounds |

GUI tools need an external display. The images omit standalone EQY and a full UVM environment. The examples do not cover full DRC, LVS or tapeout signoff.

## Quick start

Run either example on Linux/amd64 or Docker Desktop with Linux containers.

```bash
docker run --rm --network none ghcr.io/openic-lab/analog:0.1.0
docker run --rm --network none ghcr.io/openic-lab/digital:0.1.0
```

If a pull fails, build and run from the repository root with `docker compose run --build --rm analog` or `docker compose run --build --rm digital`. Compose keeps digital outputs in `runs/digital/`.

## License and contributions

Original OpenIC contributions are licensed under [Apache-2.0](LICENSE). Tools, PDKs and models retain their own terms. See [third-party notices](THIRD_PARTY_NOTICES.md) and the [contributing guide](CONTRIBUTING.md).
