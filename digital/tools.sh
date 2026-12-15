#!/bin/bash
set -euo pipefail
cd "$(mktemp -d)"
cat > gold.v <<'EOF'
module unit_test(input a,b,output y);
assign y = a ^ b;
endmodule
EOF
sed 's/a \^ b/(a | b) \& ~(a \& b)/' gold.v > gate.v
kepler-formal -sv -v sec gold.v gate.v >formal.log 2>&1 || { tail -12 formal.log; exit 1; }
grep -F 'SEC proved equivalence' formal.log
sby -f -d proof /opt/openic/logic.sby | tail -2
cat > tb.sv <<'EOF'
module tb;
 reg a,b;
 wire y;
 unit_test dut(a,b,y);
 initial begin
   for(int i=0;i<4;i++) begin
      {a,b}=i[1:0]; #1;
      if (y !== (a!=b)) $fatal(1);
   end
   $display("PASS_VERILATOR");
   $finish;
 end
endmodule
EOF
verilator --binary --timing --top-module tb gold.v tb.sv -j 2 >compile.log 2>&1 || { tail -8 compile.log; exit 1; }
echo 'import subprocess
def test_model():
    assert "PASS_VERILATOR" in subprocess.check_output(["./obj_dir/Vtb"], text=True)' > test_model.py
pytest -q test_model.py
