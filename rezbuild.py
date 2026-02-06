# -*- coding: utf-8 -*-
"""
pybind11 rezbuild.py - C++ header-only 라이브러리
"""
import os
import sys
import shutil
import subprocess


def run_cmd(cmd, cwd=None):
    """명령 실행"""
    print(f"[RUN] {cmd}  (cwd={cwd})")
    subprocess.run(
        ["bash", "-lc", cmd],
        cwd=cwd,
        check=True,
    )


def clean_build_dir(path):
    """빌드 디렉토리 클린업 (*.rxt, variant.json 보존)"""
    if os.path.isdir(path):
        print(f"Cleaning build directory (preserving .rxt/.json): {path}")
        for item in os.listdir(path):
            if item.endswith(".rxt") or item == "variant.json":
                continue
            full = os.path.join(path, item)
            if os.path.isdir(full):
                shutil.rmtree(full)
            else:
                os.remove(full)


def clean_install_dir(path):
    """설치 디렉토리 제거"""
    if os.path.isdir(path):
        print(f"Removing install directory: {path}")
        shutil.rmtree(path)


def build(source_path, build_path, install_path_env, targets):
    version = os.environ.get("REZ_BUILD_PROJECT_VERSION")
    if not version:
        sys.exit("REZ_BUILD_PROJECT_VERSION not set")

    # ── 소스 디렉토리 ──
    src_dir = os.path.join(source_path, f"source/pybind11-{version}")
    if not os.path.isdir(src_dir):
        raise FileNotFoundError(f"Source not found: {src_dir}")

    # ── 빌드/설치 디렉토리 준비 ──
    clean_build_dir(build_path)
    os.makedirs(build_path, exist_ok=True)

    install_root = install_path_env
    if "install" in targets:
        install_root = f"/core/Linux/APPZ/packages/pybind11/{version}"
        clean_install_dir(install_root)
        os.makedirs(install_root, exist_ok=True)

    # ── CMake 구성 ──
    cmake_args = [
        f"cmake {src_dir}",
        f"-DCMAKE_INSTALL_PREFIX={install_root}",
        "-DCMAKE_BUILD_TYPE=Release",
        "-DPYBIND11_TEST=OFF",
    ]

    # ── Configure → Build → Install ──
    run_cmd(" ".join(cmake_args), cwd=build_path)
    run_cmd("cmake --build . --parallel", cwd=build_path)

    if "install" in targets:
        run_cmd("cmake --install .", cwd=build_path)

        # package.py 복사
        dst_pkg = os.path.join(install_root, "package.py")
        print(f"Copying package.py -> {dst_pkg}")
        shutil.copy(os.path.join(source_path, "package.py"), dst_pkg)

        # 빌드 마커
        marker = os.path.join(build_path, "build.rxt")
        print(f"Touching build marker: {marker}")
        open(marker, "a").close()

    print(f"pybind11-{version} build/install complete: {install_root}")


if __name__ == "__main__":
    build(
        source_path      = os.environ["REZ_BUILD_SOURCE_PATH"],
        build_path       = os.environ["REZ_BUILD_PATH"],
        install_path_env = os.environ["REZ_BUILD_INSTALL_PATH"],
        targets          = sys.argv[1:],
    )
