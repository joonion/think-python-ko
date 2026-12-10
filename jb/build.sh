#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"

cp ../../think-python-3e-ko/soln/chap{00..19}.ipynb .
python prep_notebooks.py
jb build --all .
python finish_publication.py
