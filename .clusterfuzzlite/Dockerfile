# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved
# The OSS-Fuzz Python builder (Atheris included), pinned by digest.
FROM gcr.io/oss-fuzz-base/base-builder-python@sha256:30ece0bc85d3fb059d89931e509c5e3b367434de2fa69a23d83eed61e44fe6f6
COPY . $SRC/beonux-icons
WORKDIR $SRC/beonux-icons
COPY .clusterfuzzlite/build.sh $SRC/
