<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# Verifying a release

Each release attaches the themes archive, `SHA256SUMS`, a CycloneDX SBOM
and a build provenance attestation.

## The archive

```sh
sha256sum --check --ignore-missing SHA256SUMS
gh attestation verify beonux-icons-0.0.1.tar.gz --repo sebastienrousseau/beonux-icons
```

The archive is reproducible: `make reproducible` builds it twice from the
tagged commit and compares the bytes.

## Tags and commits

Tags and commits are signed with the SSH keys in [KEYS.asc](../KEYS.asc):

```sh
git -c gpg.ssh.allowedSignersFile=KEYS.asc verify-tag v0.0.1
git -c gpg.ssh.allowedSignersFile=KEYS.asc verify-commit HEAD
```
