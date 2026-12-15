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

## Choose an image

| Image | What you can do | Included examples |
| --- | --- | --- |
| [Analog](analog/) | Run transistor-level simulations with ngspice and GF180 models. Measure quiescent current, output voltage and transient response. | LDO operating point and power stage transient |
| [Digital](digital/) | Verify RTL with cocotb, then synthesize, place, route and analyze timing with Yosys and OpenROAD. | A greatest common divisor (GCD) circuit on Nangate45, ASAP7 and SKY130 HD |

## Quick start

Run either command from the repository root on Linux/amd64 or Docker Desktop with Linux containers. The first build needs internet access. Simulations and the physical design flow run offline.

```bash
docker compose run --build --rm analog    # Run both analog examples
docker compose run --build --rm digital   # Run RTL to GDS on Nangate45
```

Once the image is built, omit `--build`. Digital outputs go to `runs/digital/`. All three default clock constraints produced setup violations. See the [timing comparison](RESULTS.en.md) for the relaxed runs.

## License and contributions

Original OpenIC contributions are licensed under [Apache-2.0](LICENSE). Tools, PDKs and models retain their own terms. See [third-party notices](THIRD_PARTY_NOTICES.md) and the [contributing guide](CONTRIBUTING.md).
