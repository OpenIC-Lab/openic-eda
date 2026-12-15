ARG BASE=openroad/orfs@sha256:b4e9e4fcc2a7a995c4d69d8264de2ca6234aa369ccc97a56df55c30d7b8d001f
FROM ${BASE}
ENV FLOW_HOME=/OpenROAD-flow-scripts/flow PATH=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin:/OpenROAD-flow-scripts/tools/install/yosys/bin:/OpenROAD-flow-scripts/tools/install/kepler-formal/bin:${PATH}
RUN sed -i -e 's|http://archive.ubuntu.com|https://archive.ubuntu.com|g' -e 's|http://security.ubuntu.com|https://archive.ubuntu.com|g' /etc/apt/sources.list.d/ubuntu.sources && apt-get -o Acquire::Retries=1 update --error-on=any && apt-get install -y --no-install-recommends verilator iverilog z3 && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir cocotb==2.1.0 pytest==9.2.0
WORKDIR /work
COPY digital/check_gcd.py /opt/openic/
COPY --chmod=755 digital/smoke /usr/local/bin/openic-test
CMD ["openic-test"]
LABEL org.opencontainers.image.source="https://github.com/OpenIC-Lab/openic-eda"
LABEL org.opencontainers.image.title="OpenIC Digital" org.opencontainers.image.version="0.1.0"
# SymbiYosys, upstream commit b21f778
RUN set -eu; \
    curl -fsSL --retry 4 https://codeload.github.com/YosysHQ/sby/tar.gz/b21f778333efc1e7c33fe22b56d43f87e4f759d4 -o /tmp/sby.tgz; \
    echo "0d9d9b8329b913a5bf82bac12b2e9f40df0dc7d5d77360bc7dae5783757e9c17  /tmp/sby.tgz" | sha256sum -c -; \
    mkdir /tmp/sby; \
    tar xzf /tmp/sby.tgz -C /tmp/sby --strip-components=1; \
    make -C /tmp/sby install; \
    install -D /tmp/sby/COPYING /usr/local/share/licenses/sby/COPYING; \
    rm -rf /tmp/sby /tmp/sby.tgz
COPY digital/logic.sby /opt/openic/
RUN cd /tmp && sby -f -d /tmp/logic /opt/openic/logic.sby && rm -rf /tmp/logic
COPY LICENSE NOTICE THIRD_PARTY_NOTICES.md /usr/local/share/licenses/openic-eda/
