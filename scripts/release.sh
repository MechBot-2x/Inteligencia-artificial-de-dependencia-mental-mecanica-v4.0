#!/bin/bash
bumpversion patch --tag --commit && git push origin main --follow-tags
