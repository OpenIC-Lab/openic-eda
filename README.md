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

## 选择镜像

| 镜像 | 可以做什么 | 已跑通的示例 |
| --- | --- | --- |
| [Analog](analog/) | 用 ngspice 仿真 GF180MCU-D 电路，测量静态电流、输出电压和瞬态响应。用 Magic、KLayout 查看版图。 | LDO 工作点分析、功率级瞬态仿真 |
| [Digital](digital/) | 用 cocotb 和 Icarus 验证 RTL，用 Yosys 和 OpenROAD 完成综合、布局布线、寄生参数提取和时序分析，生成 GDS。 | 在 Nangate45、ASAP7 和 SKY130 HD 上实现最大公约数电路（GCD） |

## 快速开始

当前版本为 `0.1.0-rc1`（Linux/amd64），尚未发布到 Docker Hub。请先按[使用指南](GUIDE.md)构建镜像或导入离线包，再在仓库根目录运行以下命令。

```bash
docker compose run --rm analog    # 运行两个模拟电路示例
docker compose run --rm digital   # 在 Nangate45 上运行 GCD 全流程
```

数字实验结果保存在 `runs/digital/`。三个平台在默认时钟下均有建立时间违例，放宽时钟后均通过建立和保持时间检查。详见[时序对照表](RESULTS.md)。
