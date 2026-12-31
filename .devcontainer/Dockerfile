# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved
FROM ubuntu:26.04@sha256:a8417def3fc37c2d8cf513fe69ef871d415a45a27847779fae461c5047710edd
RUN apt-get update -qq \
    && apt-get install -y --no-install-recommends ca-certificates git make nodejs npm pipx python3
USER ubuntu
ENV PATH=/home/ubuntu/.local/bin:$PATH
RUN pipx install uv==0.13.14
