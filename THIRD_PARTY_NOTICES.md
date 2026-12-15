# Third-party notices

Apache-2.0 applies to the original OpenIC EDA contributions. Third-party licenses remain in force. The project license does not relicense a container as a whole.

## Repository and examples

- The two simulation decks and the LDO subcircuit under analog/cases are generated inputs from the local TCAS-I-2022-599 and JSSC-2026-3181 reproductions. The repository does not distribute the source papers. Measured values are specific to these experiments.
- [GF180MCU](https://github.com/google/gf180mcu-pdk) models and rules include copyright notices from the GlobalFoundries PDK Authors and Efabless. The device library license is in analog/LICENSE.fd_pr. The selected [open_pdks](https://github.com/RTimothyEdwards/open_pdks) build comes from [Volare](https://github.com/chipfoundry/volare/releases/tag/gf180mcu-c6d73a35f524070e85faff4a6a9eef49553ebc2b). The build extracts selected GF180MCU-D directories and records their source revision. Historical snapshots of those files retain their original terms.
- Earlier commits contain Magic and SymbiYosys source archives. The archives include their own LICENSE or COPYING files.

## Components downloaded during builds

- [Magic](https://github.com/RTimothyEdwards/magic/blob/2d29aa6a8c54efd5b146f0a47826a9c10341e43c/LICENSE) carries the Regents of the University of California copyright notice. See /opt/magic/LICENSE in the analog image.
- [SymbiYosys](https://github.com/YosysHQ/sby/blob/b21f778333efc1e7c33fe22b56d43f87e4f759d4/COPYING) installs its license at /usr/local/share/licenses/sby/COPYING.
- [ORFS](https://github.com/The-OpenROAD-Project/OpenROAD-flow-scripts) supplies OpenROAD, Yosys, examples, platform data and other dependencies. Check the individual platform, cell and tool terms. See /OpenROAD-flow-scripts/tools/install/licenses and the platform directories.
- Ubuntu package notices are under /usr/share/doc/<package>/copyright. KLayout in the tested Ubuntu 24.04 image is GPL-2.0-or-later. Python packages carry their respective metadata and licenses.

This is a source release inventory. Before redistributing built images, check the exact package versions, preserve applicable notices and provide corresponding source for covered binaries under their applicable licenses. The Dockerfiles alone do not supply all corresponding source.
