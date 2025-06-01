#!/bin/bash
bandit -r mechanicalmind/ && safety check -r requirements.txt
