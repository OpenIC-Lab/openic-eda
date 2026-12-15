# RC1 实验记录

[English](RESULTS.en.md)

模拟最小回归使用 open_pdks c6d73a35f524070e85faff4a6a9eef49553ebc2b 的 GF180MCU-D。TCAS-I-2022-599 的 iter_14_final_real_pdk 标称工作点得到 6.74312 nA 和 500.383 mV。JSSC-2026-3181 的 p5_p10mW_3v3 得到 27,827 个样点，300 µs 时输出 3.30005069 V。只检查所列指标、瞬态样点数和有限性，未回放其他角、全部波形或版图。

数字使用 ORFS 自带 gcd。六组 Python math.gcd 参考向量经 Icarus 与 cocotb 比对。检查非空 GDS、DEF、SPEF、门级网表及 KLayout 读取的顶层。openic-test 返回 PASS 只代表这些检查通过。

| 平台与时间单位 | 原周期 | 原 setup WS | 原 hold WS | 对照周期 | 对照 setup WS | 对照 hold WS |
|---|---:|---:|---:|---:|---:|---:|
| Nangate45 (ns) | 0.25 | -0.177261 | 0.0867275 | 1.0 | 0.443244 | 0.110917 |
| ASAP7 (ps) | 310 | -34.43 | 41.7652 | 600 | 166.795 | 40.9725 |
| SKY130 HD (ns) | 1.1 | -1.26522 | 0.42857 | 5.0 | 1.20445 | 0.559005 |

默认配置的建立时间均有违例。对照实验只改 SDC 的 clk_period，按周期计算的 I/O 延迟也随之改变。两组结果不可用来宣称算法性能改善。默认 Nangate45 用 4 线程，其他各次用 3 线程。对照用一次性容器，不要挂载自有 FLOW_HOME。脚本读取 6_report.json，对 setup、hold 最差裕量均要求非负。

~~~powershell
docker run --rm --network none -e NUM_CORES=3 -v "${PWD}/digital/relaxed.sh:/relaxed.sh:ro" ghcr.io/openic-lab/digital:0.1.0 bash /relaxed.sh nangate45
~~~

最后一个参数可替换为 asap7 或 sky130hd。原始报告位于离线包旁的 reports 目录。
