# OpenIC EDA · 0.1.0-rc1

Two Linux/amd64 research images for offline analog and digital IC experiments.
本地候选版。openiclab 是本地标签，暂未发布到 Docker Hub。使用 Docker Desktop Linux 容器或 Linux Docker Engine。

## 在本机使用

在项目根目录运行。两个服务默认断网、无监听端口、无需后台运行。

~~~powershell
docker compose run --rm analog
docker compose run --rm digital
docker compose run --rm digital openic-test asap7
docker compose run --rm digital openic-test sky130hd
~~~

数字输出在 runs/digital 下，每次使用独立目录。Windows 挂载大目录时速度会降低。快速验证可用 docker run --rm --network none openiclab/digital:0.1.0-rc1，退出即丢弃结果。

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
python verify.py ../openic-dist
docker load -i ../openic-dist/openic-analog-0.1.0-rc1.tar
docker load -i ../openic-dist/openic-digital-0.1.0-rc1.tar
~~~

## 从源码构建

~~~bash
docker build -t openiclab/analog:0.1.0-rc1 analog
docker build -t openiclab/digital:0.1.0-rc1 digital
python inventory.py ../openic-dist/inventory
~~~

需要联网构建。数字基础镜像以摘要固定。Ubuntu 包和间接依赖可能变化，论文实验请保存 tar、清单、RTL、脚本、约束、线程数与报告。仓库只包含两个模拟回归用例所需的三份输入，常规构建无需运行 prepare.py。该脚本仅供维护者从相同结构的本地数据目录重新提取。

## 覆盖范围

- 模拟包含 ngspice 42、NumPy、KLayout、Magic、Xschem 和 GF180MCU-D 的 ngspice、器件、Magic、KLayout、Xschem、Netgen 配置子集。未包含 Netgen 可执行程序、完整标准单元库或全部 PDK 视图。
- 数字继承 ORFS 镜像中全部平台目录。asap7、nangate45 和 sky130hd 做过 GCD 实测。gf180、gt2n、ihp-sg13g2、sky130hs 未实测。sky130io、sky130ram、common 为配套资源。ORFS 工艺文件按物理实现用途提供。
- 数字侧包含 Yosys/ABC、OpenROAD、内置 STA/RC 提取、KLayout Python、Icarus、cocotb、pytest、Verilator、SBY、Z3 和上游 Kepler。仿真使用 Icarus，Verilator 只做 lint，过滤了临时 RTL 副本中的旧 verilator- 注释。SBY 只验证一个组合逻辑恒等式。未集成独立 EQY、完整 UVM、GPU 训练或体系结构仿真环境。
- 见 RESULTS.md 和 RELEASE.md。通过示例不代表论文全流程复现、完整 DRC/LVS 或商业签核。

## 持续集成

ci/check.yml 是 GitHub Actions 模板。具备工作流写入权限的维护者可将它移至 .github/workflows/check.yml 启用。模板只构建并测试镜像，不推送镜像。
