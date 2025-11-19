#!/bin/bash

docker run \
    -itd \
    -v $(pwd)/..:/home/workspace \
    --detach-keys "ctrl-x" \
    --name rdn_generation \
    rdn_generation:latest