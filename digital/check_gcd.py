import math
import os
from pathlib import Path

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import FallingEdge


@cocotb.test(timeout_time=100, timeout_unit="us")
async def gcd_check(d):
    d.reset.value = 1
    d.req_val.value = 0
    d.resp_rdy.value = 1
    d.req_msg.value = 0
    cocotb.start_soon(Clock(d.clk, 10, unit="ns").start())
    await FallingEdge(d.clk)
    await FallingEdge(d.clk)
    d.reset.value = 0
    for a, b in [(12, 18), (10, 10), (15, 4), (128, 48), (7, 0), (255, 17)]:
        while not d.req_rdy.value:
            await FallingEdge(d.clk)
        d.req_msg.value = (a << 16) | b
        d.req_val.value = 1
        await FallingEdge(d.clk)
        d.req_val.value = 0
        while not d.resp_val.value:
            await FallingEdge(d.clk)
        assert int(d.resp_msg.value) == math.gcd(a, b)
        await FallingEdge(d.clk)


if __name__ == "__main__":
    import xml.etree.ElementTree as ET

    from cocotb_tools.runner import get_runner

    r = get_runner("icarus")
    r.build(
        sources=[Path(os.environ["FLOW_HOME"]) / "designs/src/gcd/gcd.v"],
        hdl_toplevel="gcd",
        timescale=("1ns", "1ps"),
        always=True,
    )
    xml = r.test(hdl_toplevel="gcd", test_module="check_gcd")
    results = ET.parse(xml)
    assert (
        results.findall(".//testcase")
        and not results.findall(".//failure")
        and not results.findall(".//error")
    )
