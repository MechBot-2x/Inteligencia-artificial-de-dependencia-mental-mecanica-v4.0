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
    extras_require={
        "dev": [
            "pytest>=6.2.2",
            "pytest-cov>=2.11.1",
            "black>=21.5b1",
            "flake8>=3.9.2",
        ],
    },
    entry_points={
        "console_scripts": [
            "mmai=mechanicalmind.cli.main:cli",
        ],
    },
)
