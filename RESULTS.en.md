# Platform and tool tests for 0.1.0

[Home](README.en.md) · [简体中文](RESULTS.md)

These offline tests used the local Linux/amd64 images and two threads per digital run. The scripts were mounted read-only from this repository. The original image command accepts three platforms. The extended checks below cover seven without replacing the released images.

## Analog · GF180MCU-D

- Xschem exported 58 device test schematics. All 58 ngspice runs produced data rows and nonempty raw files. These tests check the simulation path for capacitors, resistors, diodes, bipolar transistors and other devices. They do not establish model accuracy.
- The TCAS-I-2022-599 LDO measured 6.74312 nA and 500.383 mV. The JSSC-2026-3181 power stage produced 27,827 samples and reached 3.30005069 V at 300 µs. NumPy checked operating points, sample count, finiteness and the transient endpoint.
- Magic loaded the technology and generated extraction, SPICE and GDS files for a 2 µm square metal shape with zero local DRC errors. A separate 0.05 µm × 2 µm shape triggered the expected M1.3 area rule. KLayout read back the valid GDS in batch mode. Desktop interaction, analog LVS and full paper layout signoff were outside this test.

## Digital

Icarus and cocotb checked six GCD vectors. Verilator reported nonfatal latch warnings for `do_swap` and `do_sub`. A separate Verilator simulation covered all four XOR input pairs under pytest. Kepler proved two XOR implementations equivalent using SystemVerilog SEC. SBY and Z3 proved a Boolean identity. Neither proof covers the full GCD design.

All seven platforms completed synthesis, placement, clock tree synthesis, routing, timing reports and GDS readback. Six produced SPEF with net data. GT2N used estimated parasitics. Negative worst slack indicates a violation. The comparison changed the clock period and therefore also scaled relative I/O delays.

| Platform | Default period | Setup slack | Hold slack | Relaxed period | Setup slack | Hold slack |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Nangate45 (ns) | 0.25 | −0.177261 | 0.0867275 | 1 | 0.443244 | 0.110917 |
| ASAP7 (ps) | 310 | −34.43 | 41.7652 | 600 | 166.795 | 40.9725 |
| SKY130 HD (ns) | 1.1 | −1.26522 | 0.42857 | 5 | 1.20445 | 0.559005 |
| SKY130 HS (ns) | 1.4 | −0.226552 | 0.267652 | 5 | 2.64551 | 0.275322 |
| GF180 (ns) | 3 | −0.652168 | 0.345425 | 10 | 5.01422 | 0.462726 |
| IHP SG13G2 (ns) | 1.5 | −0.185625 | 0.298839 | 5 | 2.21449 | 0.282585 |
| GT2N (ps) | 170 | −42.2106 | 0.764395 | 500 | 157.535 | 42.3935 |

## Independent layout checks

The router's DRC reports were empty on all seven default runs. Independent KLayout checks on the final GDS gave the following counts using the available ORFS decks.

| Platform | DRC report items | LVS |
| --- | --- | --- |
| Nangate45 | 0 | No deck |
| SKY130 HD | 0 | Netlists match |
| ASAP7 | 44, including GATE.S.1 and M4.S.5 | No deck |
| IHP SG13G2 | 9 on the minimal deck, including metal and fill density checks | Netlists match |
| GF180, SKY130 HS, GT2N | No deck | No deck |

Checks without configured decks were skipped. Zero items apply only to the layouts and rules tested. Relaxed runs checked timing without repeating independent DRC or LVS.

## Reproduce

Run from the current repository root. Append one or more platform names to `audit.sh` to restrict the run. The last command shows the relaxed test for GF180. Use fresh containers for each platform. Digital outputs go under `runs/digital/`. Review nonzero DRC counts separately.

```bash
docker compose run --rm -v "${PWD}/analog:/audit:ro" analog bash /audit/devices.sh
docker compose run --rm -v "${PWD}/analog:/audit:ro" analog bash /audit/layout.sh
docker compose run --rm -v "${PWD}/digital:/audit:ro" digital bash /audit/tools.sh
docker compose run --rm -e NUM_CORES=2 -v "${PWD}/digital:/audit:ro" digital bash /audit/audit.sh
docker compose run --rm -e NUM_CORES=2 -v "${PWD}/digital:/audit:ro" digital bash /audit/relaxed.sh gf180
```
