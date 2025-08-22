#!/usr/bin/bash

script -q -c "python main.py" logs/$(date +'%Y-%m-%d_%H-%M-%S').txt
