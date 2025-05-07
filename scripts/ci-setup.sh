#!/bin/bash
# CI Setup Script v4.0

# Install dependencies
apt-get update && apt-get install -y \
    python3.10 \
    python3-pip \
    jq

# Configure MechanicalMind
pip install mechanicalmind-ai==4.0.0
mmai config set CI_MODE=true --global
mmai config set API_KEY=$MMAI_API_KEY --global

# Validate setup
mmai doctor --ci-check || exit 1

# Prepare cache
mkdir -p ~/.mmai/cache
