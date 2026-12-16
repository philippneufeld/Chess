# Copyright Philipp Neufeld, 2021

from setuptools import setup

required_packages = [
    "numpy",
    "pygame-ce",
    "tqdm",
]

setup(
    name="Chess",
    version=1.0,
    description="Basic chess app",
    author="Philipp Neufeld",
    install_requires=required_packages,
)
