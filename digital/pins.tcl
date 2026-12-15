read_db $::env(OPENIC_ODB)
set b [ord::get_db_block]
set f [open "pins.tsv" w]
puts $f "U [$b getDbUnitsPerMicron]"
foreach l [[ord::get_db_tech] getLayers] {
 if {[$l getType] eq "ROUTING"} {puts $f "L [$l getName] [$l getWidth] [$l getMinWidth]"}
}
foreach net [$b getNets] {
 if {[$net getSigType] ni {SIGNAL CLOCK}} {continue}
 foreach pin [$net getITerms] {
  foreach geo [$pin getGeometries] {
   lassign $geo l r
   puts $f "P [$net getName] [$pin getName] [$l getName] [$r xMin] [$r yMin] [$r xMax] [$r yMax]"
  }
 }
 foreach pin [$net getBTerms] {
  foreach bp [$pin getBPins] {
   foreach r [$bp getBoxes] {
    puts $f "P [$net getName] PORT/[$pin getName] [[$r getTechLayer] getName] [$r xMin] [$r yMin] [$r xMax] [$r yMax]"
   }
  }
 }
}
close $f
