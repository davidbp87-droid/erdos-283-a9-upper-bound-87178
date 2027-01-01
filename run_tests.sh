#!/bin/sh
# Clean-copy test: compile the C++ DP, run it, then run the independent
# Python verification (translations, controls, full DP, hash comparison).
set -e
cd "$(dirname "$0")"
g++ -O2 -std=c++17 -o dp_coverage dp_coverage.cpp
./dp_coverage 378367
python3 verify.py
echo "ALL TESTS PASS"
