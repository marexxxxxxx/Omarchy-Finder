#!/bin/bash
export PYTHONPATH="$(pwd)/src:$PYTHONPATH"
xvfb-run -a /usr/bin/python3 src/omarchy_finder/main.py
