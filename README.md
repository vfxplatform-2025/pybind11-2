# pybind11 2.11.1 (Major v2)

VFX Platform 2025 compatible build package for pybind11.

## Package Information

- **Package Name**: pybind11
- **Version**: 2.11.1
- **Major Version**: 2
- **Repository**: vfxplatform-2025/pybind11-2
- **Description**: Seamless operability between C++11 and Python

## Build Instructions

```bash
rez-build -i
```

## Package Structure

```
pybind11/
├── 2.11.1/
│   ├── package.py      # Rez package configuration
│   ├── rezbuild.py     # Build script
│   ├── get_source.sh   # Source download script (if applicable)
│   └── README.md       # This file
```

## Installation

When built with `install` target, installs to: `/core/Linux/APPZ/packages/pybind11/2.11.1`

## Version Strategy

This repository contains **Major Version 2** of pybind11. Different major versions are maintained in separate repositories:

- Major v2: `vfxplatform-2025/pybind11-2`

## VFX Platform 2025

This package is part of the VFX Platform 2025 initiative, ensuring compatibility across the VFX industry standard software stack.
