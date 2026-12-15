# OpenIC EDA user guide

[English home](README.en.md) · [简体中文](GUIDE.md)

## Build or import the images

The release registry is `ghcr.io/openic-lab`. Use `docker compose pull` for prebuilt images. To build locally, follow the steps below. From the repository root, run `docker compose build` to build both images, or append `analog` or `digital` to build just one. The Dockerfiles verify SHA-256 digests for Magic and GF180 archives and check the pinned Git commit and tree for SBY. System packages may change between builds.

If you received a locally exported 0.1.0 offline bundle, put both tar files and their SHA-256 sidecars in a sibling directory named `openic-dist`. Check the hashes against a trusted source before loading.

```bash
python scripts/verify.py ../openic-dist
docker load -i ../openic-dist/openic-analog-0.1.0.tar
docker load -i ../openic-dist/openic-digital-0.1.0.tar
```

If the original bundle loaded images under the old local names, add the Compose tags before running offline.

```bash
docker tag openiclab/analog:0.1.0 ghcr.io/openic-lab/analog:0.1.0
docker tag openiclab/digital:0.1.0 ghcr.io/openic-lab/digital:0.1.0
```

## Run the examples

```bash
docker compose run --rm analog
docker compose run --rm digital
docker compose run --rm digital openic-test asap7
docker compose run --rm digital openic-test sky130hd
```

Compose disables networking and exposes no ports. The analog test runs copies of the netlists in a temporary directory and removes the waveforms on exit. Each digital run creates a separate directory under `runs/digital/`. Look for `6_final.gds` under `results/` and `6_report.json` under `logs/`.

## Bring your own design

Put analog inputs in `runs/analog/` and digital inputs in `runs/digital/`. Each service mounts its directory at `/work`.

```bash
docker compose run --rm analog ngspice -b -o /work/run.log /work/test.cir
docker compose run --rm digital bash
```

For a custom digital design, use the bundled GCD example under `$FLOW_HOME/designs` as a reference. From the digital shell, run the following after preparing your design configuration and RTL.

```bash
make -C "$FLOW_HOME" DESIGN_HOME=/work/designs \
  DESIGN_CONFIG=/work/designs/nangate45/my_design/config.mk \
  WORK_HOME=/work/my_run NUM_CORES=4
```

The analog image carries a GF180MCU-D subset, including simulator models and layout technology files. GUI tools need an external display. The Netgen executable is not included. The digital image inherits ORFS platforms, with seven covered by the [extended tests](RESULTS.en.md).

For reproducibility, save the image archives, inputs, constraints, core count and reports. Run `python scripts/inventory.py ../openic-dist/inventory` to record the local package and tool versions.
