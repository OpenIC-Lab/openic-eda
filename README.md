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

## 选择镜像

| 镜像 | 适合做什么 | 内置示例 |
| --- | --- | --- |
| [Analog](analog/) | 用 ngspice 做 GF180 晶体管级仿真，测量静态电流、输出电压和瞬态响应。 | LDO 工作点、功率级瞬态波形 |
| [Digital](digital/) | 用 cocotb 验证 RTL，用 Yosys 和 OpenROAD 完成综合、布局布线和时序分析，生成 GDS。 | 在 Nangate45、ASAP7 和 SKY130 HD 上实现最大公约数电路（GCD） |

## 快速开始

在仓库根目录选择一条命令。首次运行需要联网构建镜像，实验可离线运行。支持 Linux/amd64 和 Docker Desktop 的 Linux 容器。

```bash
docker compose run --build --rm analog    # 运行两项模拟仿真
docker compose run --build --rm digital   # 从 RTL 到 GDS，默认使用 Nangate45
```

已有镜像时可省略 `--build`。数字实验结果保存在 `runs/digital/`。默认时钟下的时序违例和对照实验见[实测结果](RESULTS.md)。

## 许可与贡献

OpenIC 原创部分采用 [Apache-2.0](LICENSE)。第三方工具、工艺库和模型保留各自许可。参见[第三方声明](THIRD_PARTY_NOTICES.md)和[贡献指南](CONTRIBUTING.md)。
