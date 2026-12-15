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

| 工艺 | 节点 | Analog 模拟 | Digital 数字 · GCD 到 GDS | 线宽报告 / 信号连通性 |
| --- | --- | --- | --- | --- |
| GF180MCU | 180 nm | ✅ GF180MCU-D · 58 项器件测试、2 个电路示例 | ✅ `gf180` | ✅ 已生成 / 匹配 |
| Nangate45 | 45 nm 学术库 | — | ✅ `nangate45`（默认） | ✅ 已生成 / 匹配 |
| ASAP7 | 7 nm 预测工艺 | — | ✅ `asap7` | ✅ 已生成 / 匹配 |
| SKY130 HD | 130 nm 高密度库 | — | ✅ `sky130hd` | ✅ 已生成 / 匹配 |
| SKY130 HS | 130 nm 高速库 | — | ✅ `sky130hs` | ✅ 已生成 / 匹配 |
| IHP SG13G2 | 130 nm BiCMOS | — | ✅ `ihp-sg13g2` | ✅ 已生成 / 匹配 |
| GT2N | 2 nm GAAFET 研究平台 | — | ✅ `gt2n` · 仅估算寄生参数 | ✅ 已生成 / 匹配 |

7 个数字平台均跑通 GCD 示例，生成 GDS、时序和布线检查报告。信号连通性检查覆盖顶层布线，不含标准单元内部和电源网络。ORFS 已配置规则的 4 个平台均生成可读 DRC 报告，2 个平台的 LVS 均匹配。[查看报告项数、时序违例和测试范围](RESULTS.md)

模拟版包含 GF180MCU-D 器件模型和部分版图文件。数字版的 `sky130io`、`sky130ram` 和 `common` 是配套资源。

## 工具与用途

✅ 表示镜像已提供该程序或集成功能，— 表示未提供。打勾只说明工具可用，实测范围见工艺表。

| 类别 | 工具 | Analog 模拟 | Digital 数字 | 能做什么 |
| --- | --- | :---: | :---: | --- |
| 原理图 | Xschem | ✅ | — | 绘制电路、连接器件，导出 SPICE 网表 |
| 电路仿真 | ngspice 42 | ✅ | — | 计算直流工作点、交流频响和瞬态波形 |
| 版图编辑 | Magic | ✅ | — | 绘制器件和连线，按工艺规则检查版图几何尺寸 |
| 版图查看 | KLayout GUI | ✅ | — | 打开 GDS，浏览图层、单元层次，测量尺寸 |
| 版图与原理图比对 | Netgen | — | — | 比对版图提取网表与原理图网表。模拟版只有 GF180 配置，需另装程序 |
| 脚本自动化 | Python 3 | ✅ | ✅ | 编写测试脚本，批量运行实验并解析报告 |
| 数据分析 | NumPy | ✅ | ✅ | 处理波形、计算误差、核对参考值 |
| RTL 编译 | Icarus Verilog | — | ✅ | 用 `iverilog` 编译 Verilog 设计和测试平台 |
| RTL 仿真 | vvp | — | ✅ | 运行 Icarus 编译的仿真，观察信号随时间的变化 |
| RTL 检查与仿真 | Verilator | — | ✅ | 检查位宽和语法，也可生成 C++ 仿真模型。GCD 做静态检查，异或门测试运行编译模型 |
| 功能验证 | cocotb | — | ✅ | 用 Python 施加激励，将 RTL 输出与参考模型比对 |
| 回归测试 | pytest | — | ✅ | 批量运行测试用例，汇总通过和失败项 |
| 形式化验证 | SymbiYosys (SBY) | — | ✅ | 调度证明任务，检查设计断言是否成立 |
| 约束求解 | Z3 | — | ✅ | 求解形式化验证中的逻辑约束，寻找违反断言的输入 |
| 等价性检查 | Kepler Formal | — | ✅ | 比较两份设计的组合逻辑或时序行为 |
| 逻辑综合 | Yosys | — | ✅ | 将可综合 RTL 转换为门级网表 |
| 逻辑优化 | ABC | — | ✅ | 优化逻辑并映射到工艺标准单元，由 Yosys 调用 |
| 流程自动化 | ORFS | — | ✅ | 串联综合、物理设计、报告生成和 GDS 导出 |
| 物理设计 | OpenROAD | — | ✅ | 规划芯片与电源网络，执行布局、时钟树综合和布线 |
| 寄生提取 | OpenRCX | — | ✅ | 在 OpenROAD 内提取布线电阻和电容，生成 SPEF |
| 静态时序分析 | OpenSTA | — | ✅ | 在 OpenROAD 内检查建立和保持时间，定位关键路径 |
| 版图脚本 | KLayout Python | — | ✅ | 用 Python 读取 GDS，检查顶层单元和版图边界 |

图形工具需要外部显示环境。SBY 示例只证明一条布尔恒等式，内置实验不覆盖完整 DRC、LVS 或流片签核。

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
