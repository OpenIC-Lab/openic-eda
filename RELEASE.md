# OpenIC EDA release checklist

OpenIC-Lab/openic-eda uses openiclab as a local tag prefix. Public source releases and Docker Hub publication are independent.

1. Check the release tag, repository visibility and Apache-2.0 notices. Confirm the right to distribute the three local circuit inputs. Exclude original papers, project metadata, personal mounts, ICS55 and original experiment directories.
2. Review [GF180MCU](https://github.com/google/gf180mcu-pdk), [open_pdks](https://github.com/RTimothyEdwards/open_pdks), [ORFS](https://github.com/The-OpenROAD-Project/OpenROAD-flow-scripts), each bundled platform, cell library, example, package, and [SBY](https://github.com/YosysHQ/sby). Retain required notices, licenses and corresponding source or applicable offers. The FD_PR license alone does not cover every file. The digital base is pinned in digital/Dockerfile. The pinned SBY source identifies itself as v0.71-7-gb21f7783.
3. Review package inventory, security updates and source checksums. Confirm that CI uses Linux AMD64. Test on a clean machine, re-run both analog checks and all three digital targets. Preserve timing failures in default configurations. Check that no local workspaces are copied.
4. Verify Docker Hub ownership and tag both tested images under the approved namespace. Publish only after review. Record registry digests separately from offline archive hashes. Keep immutable release tags and avoid replacing prior versions.

## Build inputs

The Dockerfiles verify SHA-256 before extracting downloads. When updating a dependency, review its upstream changes and corresponding license, update the URL and digest together, and rerun the regression tests.

- [Magic](https://github.com/RTimothyEdwards/magic/commit/2d29aa6a8c54efd5b146f0a47826a9c10341e43c)
- [GF180MCU-D via Volare](https://github.com/chipfoundry/volare/releases/tag/gf180mcu-c6d73a35f524070e85faff4a6a9eef49553ebc2b)
- [SBY](https://github.com/YosysHQ/sby/commit/b21f778333efc1e7c33fe22b56d43f87e4f759d4)

## License review before publishing

This checklist does not grant a license. Record the decision and evidence for each release.

| Scope | Evidence to collect |
| --- | --- |
| Original Dockerfiles, scripts and documentation | Apache-2.0 covers original OpenIC EDA contributions. State which files it covers and identify exceptions. |
| Three inputs in analog/cases | Record authorship and redistribution permission for the two netlists and the included subcircuit. Replace any input with unclear rights before publication and review Git history. |
| PDKs and cell libraries | Keep required notices for each library, model, rule deck and example. Check the platforms inherited from ORFS individually. |
| System packages and EDA binaries | Capture versions with scripts/inventory.py. Preserve package notices and arrange access to complete corresponding source where required. For example, the tested Ubuntu KLayout package lists GPL-2+ in /usr/share/doc/klayout/copyright. |
| Source and image releases | Check the actual artifacts against the inventory. Verify source access and notices before enabling registry pushes. |

## Maintainer workflow

- Pushes to main and pull requests run [both regression jobs](.github/workflows/test.yml). Each digital platform runs with default and relaxed constraints.
- The [weekly scan](.github/workflows/security.yml) reports high and critical vulnerabilities and uploads package lists. Review findings before distribution. A completed scan can still contain findings.
- Publish a GitHub source release using a vMAJOR.MINOR.PATCH tag. Keep the image labels, Compose tags and offline tools consistent with the release.
- After binary redistribution review, create analog and digital repositories under the intended Docker Hub namespace. Set repository secrets DOCKERHUB_USERNAME and DOCKERHUB_TOKEN with write access to both repositories. Set the Actions variable DOCKERHUB_NAMESPACE last. Never commit tokens.
- The [image workflow](.github/workflows/release.yml) skips registry uploads while the namespace is unset. It can run on release publication or by manual dispatch against a version tag. Both images must build and pass regression before login. It pushes version tags only. Verify both registry digests after upload.
