<p align="center">
  <a href="https://openic.tech">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/OpenIC-Lab/.github/main/profile/assets/logo-horizontal-dark.png?v=2" />
      <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/OpenIC-Lab/.github/main/profile/assets/logo-horizontal-light.png?v=2" />
      <img src="https://raw.githubusercontent.com/OpenIC-Lab/.github/main/profile/assets/logo-horizontal-light.png?v=2" width="360" alt="OpenIC · 芯火燎原" />
    </picture>
  </a>
</p>

<h1 align="center">OpenIC EDA</h1>

<p align="center">
  <strong>用 Docker 复现芯片论文中的电路实验。</strong><br>
  模拟电路仿真 · 数字逻辑验证 · 布局布线 · 时序分析
</p>

<p align="center">
  <a href="#快速开始"><strong>快速开始 →</strong></a> &nbsp; · &nbsp;
  <a href="GUIDE.md"><strong>使用指南 →</strong></a> &nbsp; · &nbsp;
  <a href="RESULTS.md"><strong>实测结果 →</strong></a>
</p>

<p align="center"><strong>简体中文</strong> · <a href="README.en.md">English</a></p>

**Analog** 用于原理图设计、晶体管级仿真和版图编辑。**Digital** 用于 RTL 验证、逻辑综合和从布局布线到 GDS 的物理设计。

## 工艺与验证范围

| 工艺 / 平台 | 节点 | Analog 模拟 | Digital 数字 |
| --- | --- | --- | --- |
| GF180MCU | 180 nm | **已实测** · GF180MCU-D 子集，LDO 工作点、功率级瞬态、Magic 加载工艺 | 内置未测 · `gf180` |
| Nangate45 | 45 nm 学术库 | — | **已实测** · `nangate45`，默认平台 |
| ASAP7 | 7 nm 预测工艺 | — | **已实测** · `asap7` |
| SKY130 HD | 130 nm 高密度库 | — | **已实测** · `sky130hd` |
| SKY130 HS | 130 nm 高速库 | — | 内置未测 · `sky130hs` |
| IHP SG13G2 | 130 nm BiCMOS | — | 内置未测 · `ihp-sg13g2` |
| GT2N | 2 nm GAAFET 研究平台 | — | 内置未测 · `gt2n` |
| **GF 22FDX** | **22 nm FD-SOI** | 未内置 | 未内置，需授权 PDK、标准单元库及流程适配 |

“—”表示镜像未提供该工艺。数字版实测使用最大公约数电路（GCD），覆盖 RTL 仿真到 GDS 生成。三个平台的默认时钟均有建立时间违例，放宽时钟后建立和保持时间检查均通过。[查看实测数据](RESULTS.md)

模拟版只提供 GF180MCU-D 的器件、仿真模型和部分版图配置。数字版的 `sky130io`、`sky130ram` 和 `common` 是配套资源。

## 工具与用途

| 镜像 | 类别 | 工具 | 可以做什么 |
| --- | --- | --- | --- |
| Analog | 原理图 | Xschem | 绘制电路，生成 SPICE 网表 |
| Analog | 电路仿真 | ngspice 42 | 计算直流工作点，运行交流和瞬态分析 |
| Analog | 版图编辑 | Magic | 绘制版图，按工艺规则检查几何图形 |
| Analog | 版图查看 | KLayout 桌面版 | 打开 GDS，查看图层、单元层次和尺寸 |
| Analog | 版图与原理图比对 | Netgen 配置 | 仅含 GF180 配置，需另装 Netgen 才能运行 LVS |
| 两者 | 数据分析 | Python、NumPy | 处理波形、计算误差、汇总实验指标 |
| Digital | RTL 仿真 | Icarus Verilog、vvp | 编译并运行 Verilog 测试平台 |
| Digital | RTL 静态检查 | Verilator | 检查语法和位宽等问题，内置示例仅用它做 lint |
| Digital | 自动化验证 | cocotb | 用 Python 驱动 RTL，对照参考模型检查输出 |
| Digital | 回归测试 | pytest | 组织测试用例，批量运行并报告失败 |
| Digital | 形式化验证 | SymbiYosys（SBY）、Z3 | SBY 调度证明任务，Z3 求解约束。内置测试只证明一条布尔恒等式 |
| Digital | 等价性检查 | Kepler Formal | 比较两份设计的组合逻辑或时序行为 |
| Digital | 逻辑综合 | Yosys、ABC | Yosys 将 RTL 综合成网表，ABC 优化逻辑并映射到标准单元 |
| Digital | 流程自动化 | OpenROAD Flow Scripts（ORFS） | 串联综合、物理设计和 GDS 生成步骤 |
| Digital | 物理设计 | OpenROAD | 规划芯片和电源网络，完成布局、时钟树综合和布线 |
| Digital | 寄生参数提取 | OpenRCX（内置） | 提取布线电阻、电容，输出 SPEF |
| Digital | 静态时序分析 | OpenSTA（内置） | 检查建立和保持时间，报告关键路径与时序裕量 |
| Digital | 版图脚本 | KLayout Python | 用脚本读取 GDS，检查顶层单元和版图边界 |

图形工具需要外部显示环境。镜像未集成独立 EQY 或完整 UVM 环境，示例也不覆盖完整 DRC、LVS 或流片签核。

## 快速开始

使用 Linux/amd64 或 Docker Desktop 的 Linux 容器。任选一条命令运行内置实验。

```bash
docker run --rm --network none ghcr.io/openic-lab/analog:0.1.0
docker run --rm --network none ghcr.io/openic-lab/digital:0.1.0
```

如无法拉取镜像，在仓库根目录运行 `docker compose run --build --rm analog` 或 `docker compose run --build --rm digital`，从源码构建并运行。
数字实验结果保存在 `runs/digital/`。

## 许可与贡献

OpenIC 原创部分采用 [Apache-2.0](LICENSE)。第三方工具、工艺库和模型保留各自许可。参见[第三方声明](THIRD_PARTY_NOTICES.md)和[贡献指南](CONTRIBUTING.md)。
