#!/usr/bin/bash

python main.py | tee "logs/$(date +'%Y-%m-%d_%H-%M-%S').txt"
