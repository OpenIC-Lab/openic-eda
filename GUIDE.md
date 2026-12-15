# OpenIC EDA 使用指南

[English](GUIDE.en.md)

[返回首页](README.md)

可通过 `docker compose pull` 从 GHCR 获取镜像，也可以[从源码构建](#从源码构建)，或[导入离线包](#从离线包安装)。

## 在本机使用

在项目根目录运行。两个服务默认断网、无监听端口、无需后台运行。

~~~powershell
docker compose run --rm analog
docker compose run --rm digital
docker compose run --rm digital openic-test asap7
docker compose run --rm digital openic-test sky130hd
~~~

数字输出在 runs/digital 下，每次使用独立目录。Windows 挂载大目录时速度会降低。快速验证可用 docker run --rm --network none ghcr.io/openic-lab/digital:0.1.0，退出即丢弃结果。

~~~powershell
docker compose run --rm analog bash
docker compose run --rm digital bash
~~~

把自己的输入放进 runs/analog 或 runs/digital。进入相应容器后从 /work 读取。模拟示例在 /opt/cases，测试程序在临时目录重写输出路径并在结束后清除波形。自定义网表可以用 ngspice -b -o /work/run.log /work/test.cir。图形工具需外部显示环境。没有内置 VNC。

数字自定义设计在 /work 下放 designs/<platform>/<design>/config.mk 和 designs/src/<design>，参考内置 gcd 示例。容器内执行以下命令并替换工程名。

~~~bash
make -C "$FLOW_HOME" DESIGN_HOME=/work/designs DESIGN_CONFIG=/work/designs/nangate45/my_design/config.mk WORK_HOME=/work/my_run NUM_CORES=4
~~~

## 从离线包安装

把两个 tar 及同名 .sha256 放在同一个目录。以下示例假定它和本项目相邻。校验脚本检查文件 SHA-256、标签、配置及各层摘要。请从可信渠道获取摘要。

~~~powershell
python scripts/verify.py ../openic-dist
docker load -i ../openic-dist/openic-analog-0.1.0.tar
docker load -i ../openic-dist/openic-digital-0.1.0.tar
~~~

早期离线包使用本地标签。如果导入后显示为 `openiclab/`，请补充 Compose 使用的标签。

~~~powershell
docker tag openiclab/analog:0.1.0 ghcr.io/openic-lab/analog:0.1.0
docker tag openiclab/digital:0.1.0 ghcr.io/openic-lab/digital:0.1.0
~~~

## 从源码构建

~~~bash
docker compose build
python scripts/inventory.py ../openic-dist/inventory
~~~

构建时核对 Magic、GF180MCU-D 下载包的 SHA-256，并验证 SBY 的 Git 提交和源码树。模拟镜像只保留所需工艺文件。系统包和间接依赖仍可能更新，论文复现请保存镜像归档、工具清单和实验约束。

## 覆盖范围

- 模拟包含 ngspice 42、NumPy、KLayout、Magic、Xschem 和 GF180MCU-D 的 ngspice、器件、Magic、KLayout、Xschem、Netgen 配置子集。未包含 Netgen 可执行程序、完整标准单元库或全部 PDK 视图。
- 数字继承 ORFS 镜像中全部平台目录。7 个平台均已完成 GCD 实测，复测命令见 [RESULTS.md](RESULTS.md)。sky130io、sky130ram、common 为配套资源。ORFS 工艺文件按物理实现用途提供。
- 数字侧包含 Yosys/ABC、OpenROAD、内置 STA/RC 提取、KLayout Python、Icarus、cocotb、pytest、Verilator、SBY、Z3 和上游 Kepler。仿真使用 Icarus，Verilator 在 GCD 流程只做 lint，额外测试编译运行异或门模型，过滤了临时 RTL 副本中的旧 verilator- 注释。SBY 只验证一个组合逻辑恒等式。未集成独立 EQY、完整 UVM、GPU 训练或体系结构仿真环境。
- 见 RESULTS.md 和 RELEASE.md。通过示例不代表论文全流程复现、完整 DRC/LVS 或商业签核。

## 持续集成

提交到 main 或发起拉取请求时，GitHub Actions 会构建两套镜像并断网测试。每周扫描镜像漏洞。容器镜像由 GitHub Actions 发布到 GHCR，详见[发布说明](RELEASE.md)。
