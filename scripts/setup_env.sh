#!/bin/bash
set -e
python3 -m pip install -q -r requirements.txt
python3 -m pip install -q -e . 2>/dev/null || true
