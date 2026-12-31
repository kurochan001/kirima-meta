# Phase 2a の中核を検証する Linux 環境。ソースや認証情報はイメージに含めない。
FROM ubuntu:24.04@sha256:541f4bc68ba6724c7bbf055e3f8e9fd1be134f690a5521a22e7904249ed82f09 AS core

RUN apt-get update \
    && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
       autoconf bison build-essential ca-certificates clang cmake flex git gperf \
       libbz2-dev libsuitesparse-dev ninja-build pkg-config python3 python3-venv zlib1g-dev \
    && rm -rf /var/lib/apt/lists/*

# kirimasim-ams の build-test.yml と同じ Icarus Verilog 13.0 を使う。
RUN git clone --depth 1 --branch v13_0 https://github.com/steveicarus/iverilog.git /tmp/iverilog \
    && cd /tmp/iverilog \
    && test "$(git rev-parse HEAD)" = dfeee909ed9f20b4870dd93423156c0170c0e1ff \
    && sh autoconf.sh \
    && ./configure --prefix=/usr/local \
    && make -j4 \
    && make install \
    && cd / && rm -rf /tmp/iverilog

USER ubuntu
WORKDIR /home/ubuntu
RUN python3 -c 'import sys, tomllib; sys.exit(0 if sys.version_info >= (3, 12) else "Python 3.12+ required")' && cmake --version && g++ --version && clang++ --version \
    && printf '%s\n' 'module smoke; initial $display("PASS"); endmodule' > smoke.sv \
    && iverilog -g2012 -o smoke.vvp smoke.sv \
    && test "$(vvp smoke.vvp)" = PASS \
    && rm smoke.sv smoke.vvp

# kirimasim-regress の Excel 出力を使う検証専用。ホストの Python 環境は使わない。
FROM core AS regress
RUN python3 -m venv .venv \
    && printf '%s\n' \
       'openpyxl==3.1.5 --hash=sha256:5282c12b107bffeef825f4617dc029afaf41d0ea60823bbb665ef3079dc79de2' \
       'et-xmlfile==2.0.0 --hash=sha256:7a91720bc756843502c3b7504c77b8fe44217c85c537d85037f0f536151b2caa' > wheels.txt \
    && .venv/bin/python -m pip install --disable-pip-version-check --only-binary=:all: --require-hashes -r wheels.txt
ENV PATH="/home/ubuntu/.venv/bin:${PATH}"

# ハンドブックの PROVENANCE.md が記録する開発版。AMS 用の標準環境と分ける。
FROM regress AS handbook
RUN git init -q build && cd build \
    && git fetch -q --depth 1 https://github.com/steveicarus/iverilog.git ca6b8d376ab60758d1affce3188ec4dcaf485d16 \
    && git checkout -q --detach FETCH_HEAD \
    && test "$(git rev-parse HEAD)" = ca6b8d376ab60758d1affce3188ec4dcaf485d16 \
    && sh autoconf.sh && ./configure --prefix=/home/ubuntu/icarus14 \
    && make -j3 CXXFLAGS="-O1" CFLAGS="-O1" && make install \
    && cd .. && rm -rf build
ENV PATH="/home/ubuntu/icarus14/bin:${PATH}"
RUN iverilog -V

FROM core AS phase2a
