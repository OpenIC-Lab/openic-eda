# 0.1.0 工艺与工具实测

[首页](README.md) · [English](RESULTS.en.md)

在本地 Linux/amd64 镜像上断网运行，数字流程每次使用 2 个线程。测试脚本从仓库只读挂载。发布版自带的 `openic-test` 仅接受最初的 3 个平台，下面的扩展脚本覆盖 7 个。未重新发布镜像。

## GF180MCU-D 模拟测试

- Xschem 无界面导出 58 份器件原理图网表，ngspice 全部生成非空波形和数据行。覆盖电容、电阻、二极管、双极晶体管等。此项只检查链路，不验证所有器件的模型精度。
- TCAS-I-2022-599 的 LDO 工作点为 6.74312 nA、500.383 mV。JSSC-2026-3181 功率级在 300 µs 时输出 3.30005069 V，共 27,827 个样点。NumPy 校验了工作点、采样点数、有限性和瞬态终点。
- Magic 加载工艺并绘制 2 µm × 2 µm 的金属块，局部 DRC 为零，生成提取文件、SPICE 和 GDS。另画一块 0.05 µm × 2 µm 的金属，按预期触发 M1.3 最小面积规则。KLayout 批处理读回正常样本的 GDS。未测试桌面交互，未进行模拟 LVS 或论文电路全版图签核。

## 数字验证

Icarus 与 cocotb 核对 6 组 GCD 向量。Verilator 对上游 GCD 报告 `do_swap`、`do_sub` 锁存器警告，未作为致命错误。另用 Verilator 编译异或门，pytest 校验全部 4 组输入。Kepler 的 SystemVerilog SEC 模式证明两个异或实现等价，SBY + Z3 完成布尔恒等式证明，两者都不是完整 GCD 形式化证明。

7 个平台均完成综合、布局、时钟树、布线、时序报告及 GDS 回读。GT2N 使用估算寄生参数，其余 6 个平台生成含网络数据的 SPEF。下表是最终报告中的最差裕量，负数表示违例。对照运行只改时钟周期，按周期计算的 I/O 延迟同步变化。

| 平台 | 原周期 | 建立裕量 | 保持裕量 | 放宽周期 | 建立裕量 | 保持裕量 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Nangate45 (ns) | 0.25 | −0.177261 | 0.0867275 | 1 | 0.443244 | 0.110917 |
| ASAP7 (ps) | 310 | −34.43 | 41.7652 | 600 | 166.795 | 40.9725 |
| SKY130 HD (ns) | 1.1 | −1.26522 | 0.42857 | 5 | 1.20445 | 0.559005 |
| SKY130 HS (ns) | 1.4 | −0.226552 | 0.267652 | 5 | 2.64551 | 0.275322 |
| GF180 (ns) | 3 | −0.652168 | 0.345425 | 10 | 5.01422 | 0.462726 |
| IHP SG13G2 (ns) | 1.5 | −0.185625 | 0.298839 | 5 | 2.21449 | 0.282585 |
| GT2N (ps) | 170 | −42.2106 | 0.764395 | 500 | 157.535 | 42.3935 |

## 独立版图检查

默认时钟下，7 份布线器 DRC 报告均为空。另用 ORFS 配置的 KLayout 规则检查最终 GDS，按报告中的 item 计数。

| 平台 | DRC 报告项 | LVS |
| --- | --- | --- |
| Nangate45 | 0 | 未配置 |
| SKY130 HD | 0 | 网表匹配 |
| ASAP7 | 44，涉及 GATE.S.1、M4.S.5 等 | 未配置 |
| IHP SG13G2 | 9，使用 minimal 规则，涉及金属及填充密度等 | 网表匹配 |
| GF180、SKY130 HS、GT2N | 未配置 | 未配置 |

未配置的检查没有执行。零报告项只适用于本次规则集和版图。放宽时钟的运行只复核时序，没有重复独立 DRC/LVS。

## 复测

在当前仓库根目录运行。可在 `audit.sh` 后追加平台名只测一个平台。最后一行以 GF180 为例，各平台需用独立容器。脚本在 `runs/digital/` 保存设计结果，DRC 输出计数，非零项须单独审查。

```bash
docker compose run --rm -v "${PWD}/analog:/audit:ro" analog bash /audit/devices.sh
docker compose run --rm -v "${PWD}/analog:/audit:ro" analog bash /audit/layout.sh
docker compose run --rm -v "${PWD}/digital:/audit:ro" digital bash /audit/tools.sh
docker compose run --rm -e NUM_CORES=2 -v "${PWD}/digital:/audit:ro" digital bash /audit/audit.sh
docker compose run --rm -e NUM_CORES=2 -v "${PWD}/digital:/audit:ro" digital bash /audit/relaxed.sh gf180
```
