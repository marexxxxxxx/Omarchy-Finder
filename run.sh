#!/bin/bash
export PYTHONPATH="/usr/lib/python3/dist-packages:$PYTHONPATH"
export PYTHONPATH="$(pwd)/src:$PYTHONPATH"
/usr/bin/python3 src/omarchy_finder/main.py
