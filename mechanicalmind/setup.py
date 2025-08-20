from setuptools import setup, find_packages

setup(
    name="mechanicalmind-ai",
    version="4.0.0",
    packages=find_packages(),
    install_requires=[
        "requests>=2.25.1",
        "PyYAML>=5.4.1",
        "click>=7.1.2",
    ],
    entry_points={
        "console_scripts": [
            "mmai=mechanicalmind.cli.main:cli",
        ],
    },
)
