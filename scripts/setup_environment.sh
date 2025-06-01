#!/bin/bash
# Configura entorno de desarrollo con versión específica de Python y dependencias
pyenv install 3.11.6
pyenv virtualenv 3.11.6 mmai-4.0
pip install -r requirements-dev.txt
