#!/bin/sh
cd "$(dirname "$0")/../.."
.tools/bin/micromamba run -p .conda/ak-conservation python scripts/sensitivity_grid_extended.py
