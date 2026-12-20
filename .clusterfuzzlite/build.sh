#!/bin/bash -eu
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved
# Build each fuzz/fuzz_*.py target with its seed corpus. The targets use the
# standard library only; scripts/ holds the code they test.
for fuzzer in fuzz/fuzz_*.py; do
  name=$(basename "$fuzzer" .py)
  compile_python_fuzzer "$fuzzer" --paths scripts
  corpus="fuzz/corpus/${name#fuzz_}"
  if [ -d "$corpus" ]; then
    zip -q -j "$OUT/${name}_seed_corpus.zip" "$corpus"/*
  fi
done
