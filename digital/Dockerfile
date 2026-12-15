ARG BASE=openroad/orfs@sha256:b4e9e4fcc2a7a995c4d69d8264de2ca6234aa369ccc97a56df55c30d7b8d001f
FROM ${BASE}
ENV FLOW_HOME=/OpenROAD-flow-scripts/flow PATH=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin:/OpenROAD-flow-scripts/tools/install/yosys/bin:/OpenROAD-flow-scripts/tools/install/kepler-formal/bin:${PATH}
RUN sed -i -e 's|http://archive.ubuntu.com|https://archive.ubuntu.com|g' -e 's|http://security.ubuntu.com|https://archive.ubuntu.com|g' /etc/apt/sources.list.d/ubuntu.sources && apt-get -o Acquire::Retries=1 update --error-on=any && apt-get install -y --no-install-recommends verilator iverilog z3 && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir cocotb==2.1.0 pytest==9.2.0
WORKDIR /work
COPY check_gcd.py /opt/openic/
COPY --chmod=755 smoke /usr/local/bin/openic-test
CMD ["openic-test"]
LABEL org.opencontainers.image.title="OpenIC Digital" org.opencontainers.image.version="0.1.0-rc1"
RUN --mount=type=bind,source=sby.tgz,target=/tmp/sby.tgz cd /tmp && tar xzf sby.tgz && make -C sby-main install && install -D sby-main/COPYING /usr/local/share/licenses/sby/COPYING && rm -rf /tmp/sby-main
COPY logic.sby /opt/openic/
RUN cd /tmp && sby -f -d /tmp/logic /opt/openic/logic.sby && rm -rf /tmp/logic
