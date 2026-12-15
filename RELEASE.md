# OpenIC EDA release checklist

Suggested project OpenIC-Lab/openic-eda. Both local image tags use a placeholder Docker Hub namespace. No push is performed by the build or test commands.

1. Confirm the organization, repository visibility and license for original scripts. Confirm the right to distribute the three local circuit inputs. Exclude original papers, project metadata, personal mounts, ICS55 and original experiment directories.
2. Review [GF180MCU](https://github.com/google/gf180mcu-pdk), [open_pdks](https://github.com/RTimothyEdwards/open_pdks), [ORFS](https://github.com/The-OpenROAD-Project/OpenROAD-flow-scripts), each bundled platform, cell library, example, package, and [SBY](https://github.com/YosysHQ/sby). Retain required notices, licenses and corresponding source or applicable offers. The FD_PR license alone does not cover every file. The digital base is pinned in digital/Dockerfile. The bundled SBY source snapshot identifies itself as v0.71-7-gb21f7783.
3. Review package inventory, security updates and source checksums. Confirm that CI uses Linux AMD64. Test on a clean machine, re-run both analog checks and all three digital targets. Preserve timing failures in default configurations. Check that no local workspaces are copied.
4. Verify Docker Hub ownership and tag both tested images under the approved namespace. Publish only after review. Record registry digests separately from offline archive hashes. Keep immutable release tags and avoid replacing prior versions.

## Bundled source snapshots

- [Magic](https://github.com/RTimothyEdwards/magic) 8.3.715, analog/magic.tar.gz, SHA-256 d58c50bda19cb39ec8bfd699e56a33da8221f61a3a14444eee0a4a8955f7c8b3. The source license is also installed at /opt/magic/LICENSE.
- [SBY](https://github.com/YosysHQ/sby) digital/sby.tgz, SHA-256 48f29487e9399c02b1523697bfc68d27caf603f0ea4b419fb1c5cfa4a361ba92.
