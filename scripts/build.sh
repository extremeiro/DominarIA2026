#!/usr/bin/env bash
# Wrapper: la lógica canónica de build vive en tools/build_book.py
exec python3 "$(dirname "$0")/../tools/build_book.py" "${1:-all}"
