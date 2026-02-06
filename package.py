# -*- coding: utf-8 -*-
name = "pybind11"
version = "2.11.1"
authors = ["Wenzel Jakob"]
description = "Seamless operability between C++11 and Python"

build_requires = [
    "cmake-3.26.5",
    "gcc-11.5.0",
]

build_command = "python {root}/rezbuild.py {install}"

def commands():
    env.PYBIND11_ROOT = "{root}"
    env.CMAKE_PREFIX_PATH.append("{root}")
    env.CPATH.append("{root}/include")
    env.PKG_CONFIG_PATH.prepend("{root}/share/pkgconfig")
