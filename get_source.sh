#!/bin/bash
set -e

VERSION=2.11.1
ARCHIVE=v${VERSION}.tar.gz
URL="https://github.com/pybind/pybind11/archive/refs/tags/${ARCHIVE}"
SRC_DIR="source"
TARGET_DIR="${SRC_DIR}/pybind11-${VERSION}"

echo "🔽 Downloading pybind11 ${VERSION} from ${URL}..."

mkdir -p ${SRC_DIR}
cd ${SRC_DIR}

# 기존 디렉토리 존재 시 삭제
if [ -d "pybind11-${VERSION}" ]; then
    echo "🧹 Removing existing source directory: pybind11-${VERSION}"
    rm -rf "pybind11-${VERSION}"
fi

# 기존 아카이브도 있으면 삭제
if [ -f "${ARCHIVE}" ]; then
    echo "🧹 Removing existing archive: ${ARCHIVE}"
    rm -f "${ARCHIVE}"
fi

# 다운로드 및 압축 해제
curl -L -o ${ARCHIVE} ${URL}
tar -xzf ${ARCHIVE}
rm -f ${ARCHIVE}

echo "✅ pybind11 ${VERSION} source ready at ${TARGET_DIR}"

