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
FROM runtime AS compiler
RUN --mount=type=cache,target=/var/cache/apt,sharing=locked apt-get update --error-on=any && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends gcc libc6-dev m4 tcl-dev tk-dev libx11-dev libxt-dev libxft-dev libxrender-dev zlib1g-dev libpng-dev csh
RUN --mount=type=bind,source=magic.tar.gz,target=/tmp/magic.tar.gz cd /tmp && tar xzf magic.tar.gz && cd magic-master && ./configure --prefix=/opt/magic --disable-opengl && make -j4 && make install
FROM runtime
RUN apt-get purge -y magic
COPY --from=compiler /opt/magic /opt/magic
COPY --from=compiler /tmp/magic-master/LICENSE /opt/magic/LICENSE
LABEL org.opencontainers.image.title="OpenIC Analog" org.opencontainers.image.version="0.1.0-rc1"
ENV PATH=/opt/magic/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin LANG=C.UTF-8
RUN python3 -c "import numpy"
ENV PDK_ROOT=/pdks PDK=gf180mcuD DISPLAY=""
COPY pdks/ /pdks/
COPY cases/ /opt/cases/
COPY spiceinit /root/.spiceinit
COPY smoke.py /opt/smoke.py
WORKDIR /work
CMD ["python3","/opt/smoke.py"]
