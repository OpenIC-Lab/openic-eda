FROM ubuntu:24.04@sha256:168a88cc61bdd95c8f871e3903d4e0a525e340c2b28a70dadd6d1503ecc7c391 AS runtime
ARG MIRROR=archive.ubuntu.com
RUN --mount=type=cache,target=/var/cache/apt,sharing=locked set -eu; \
    export DEBIAN_FRONTEND=noninteractive; \
    rm -f /etc/apt/apt.conf.d/docker-clean; \
    echo 'Acquire::Retries "4";' >/etc/apt/apt.conf.d/80retries; \
    apt-get update --error-on=any; \
    apt-get install -y --no-install-recommends ca-certificates; \
    sed -i "s|http://archive.ubuntu.com|https://$MIRROR|g; s|http://security.ubuntu.com|https://$MIRROR|g" /etc/apt/sources.list.d/ubuntu.sources; \
    apt-get update --error-on=any; \
    apt-get install -y --no-install-recommends python3 python3-numpy ngspice klayout magic xschem make; \
    rm -rf /var/lib/apt/lists/*
FROM runtime AS downloads
RUN --mount=type=cache,target=/var/cache/apt,sharing=locked apt-get update --error-on=any && apt-get install -y --no-install-recommends curl zstd
FROM downloads AS pdk
WORKDIR /tmp
RUN set -eu; \
    url=https://github.com/chipfoundry/volare/releases/download/gf180mcu-c6d73a35f524070e85faff4a6a9eef49553ebc2b; \
    curl -fsSL --retry 4 "$url/common.tar.zst" -o common.tar.zst; \
    curl -fsSL --retry 4 "$url/gf180mcu_fd_pr.tar.zst" -o devices.tar.zst; \
    echo "94b61a86fe0280fb9db568d853e3f2830f344579187cccc1af728ca24044a125  common.tar.zst" | sha256sum -c -; \
    echo "b930662ec308bf3e66507e8abcdd66a6fb54d399b42da3f6603ef9e994f46af2  devices.tar.zst" | sha256sum -c -; \
    tar --zstd -xf common.tar.zst --exclude=testing --exclude=__pycache__ \
        gf180mcuD/libs.tech/ngspice gf180mcuD/libs.tech/magic gf180mcuD/libs.tech/klayout \
        gf180mcuD/libs.tech/netgen gf180mcuD/libs.tech/xschem; \
    tar --zstd -xf devices.tar.zst gf180mcuD/libs.ref/gf180mcu_fd_pr; \
    echo 'open_pdks c6d73a35f524070e85faff4a6a9eef49553ebc2b' > gf180mcuD/SOURCES; rm common.tar.zst devices.tar.zst

FROM downloads AS compiler
RUN --mount=type=cache,target=/var/cache/apt,sharing=locked apt-get update --error-on=any && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends gcc libc6-dev m4 tcl-dev tk-dev libx11-dev libxt-dev libxft-dev libxrender-dev zlib1g-dev libpng-dev csh
RUN set -eu; \
    curl -fsSL --retry 4 https://codeload.github.com/RTimothyEdwards/magic/tar.gz/2d29aa6a8c54efd5b146f0a47826a9c10341e43c -o /tmp/magic.tar.gz; \
    echo "0cbec0726a2c119b8e092fcd95481d04769543e6b84528f499f44e693c5fc02f  /tmp/magic.tar.gz" | sha256sum -c -; \
    mkdir /tmp/magic; cd /tmp/magic; \
    tar xzf /tmp/magic.tar.gz --strip-components=1; \
    ./configure --prefix=/opt/magic --disable-opengl; make -j4; make install
FROM runtime
RUN apt-get purge -y magic
COPY --from=compiler /opt/magic /opt/magic
COPY --from=compiler /tmp/magic/LICENSE /opt/magic/LICENSE
LABEL org.opencontainers.image.source="https://github.com/OpenIC-Lab/openic-eda"
LABEL org.opencontainers.image.title="OpenIC Analog" org.opencontainers.image.version="0.1.0"
ENV PATH=/opt/magic/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin LANG=C.UTF-8
RUN python3 -c "import numpy"
ENV PDK_ROOT=/pdks PDK=gf180mcuD DISPLAY=""
COPY --from=pdk /tmp/gf180mcuD /pdks/gf180mcuD
COPY analog/LICENSE.fd_pr /pdks/gf180mcuD/
COPY analog/cases/ /opt/cases/
COPY analog/spiceinit /root/.spiceinit
COPY analog/smoke.py /opt/smoke.py
WORKDIR /work
CMD ["python3","/opt/smoke.py"]
COPY LICENSE NOTICE THIRD_PARTY_NOTICES.md /usr/local/share/licenses/openic-eda/
