#!/usr/bin/env python3
"""
Snake Game Setup Script
A feature-rich Snake game with achievements, records, and multi-language support.
"""

from setuptools import setup, find_packages
import os

# Read the README file
def read_readme():
    with open("README.md", "r", encoding="utf-8") as fh:
        return fh.read()

# Read requirements
def read_requirements():
    with open("requirements.txt", "r", encoding="utf-8") as fh:
        return [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="snake-game",
    version="2.0.0",
    author="Snake Game Contributors",
    author_email="contributors@snakegame.dev",
    description="A feature-rich Snake game with achievements, records, and multi-language support",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/snake-game",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Games/Entertainment :: Arcade",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Operating System :: OS Independent",
        "Operating System :: Microsoft :: Windows",
        "Operating System :: POSIX :: Linux",
        "Operating System :: MacOS",
    ],
    python_requires=">=3.8",
    install_requires=read_requirements(),
    extras_require={
        "dev": [
            "pytest>=6.0",
            "black>=21.0",
            "flake8>=3.8",
            "mypy>=0.800",
        ],
    },
    entry_points={
        "console_scripts": [
            "snake-game=snake_game:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
    keywords="game, snake, pygame, arcade, achievements, records, localization",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/snake-game/issues",
        "Source": "https://github.com/yourusername/snake-game",
        "Documentation": "https://github.com/yourusername/snake-game#readme",
    },
)
