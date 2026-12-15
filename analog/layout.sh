#!/bin/bash
set -euo pipefail
cd "$(mktemp -d)"
magic -dnull -noconsole -rcfile /pdks/gf180mcuD/libs.tech/magic/gf180mcuD.magicrc <<'TCL' | tee magic.log
load wirecheck
box values 0 0 2um 2um
paint metal1
drc check
drc catchup
puts "WIDE=[drc listall why]"
save wirecheck
gds write wirecheck.gds
extract all
ext2spice
box values 4um 0 4.05um 2um
paint metal1
drc check
drc catchup
puts "NARROW=[drc listall why]"
quit -noprompt
TCL
grep -q '^WIDE=$' magic.log
grep -q '^NARROW=.*Metal1' magic.log
test -s wirecheck.ext && test -s wirecheck.spice || exit 1
cat > check.rb <<'RUBY'
layout = RBA::Layout::new
layout.read("wirecheck.gds")
top=layout.top_cell
raise "Invalid top" unless top.name == "wirecheck" && !top.bbox.empty?
puts "KLayout GDS readback: #{top.name} #{top.bbox}"
RUBY
klayout -b -r check.rb
