#!/bin/bash
# Usage: ./run.sh            checks YOUR drills/Drills.java
#        ./run.sh solutions  checks the reference answers
cd "$(dirname "$0")"
SRC=drills; [ "$1" = "solutions" ] && SRC=solutions/drills
rm -rf out && mkdir -p out
javac -d out $SRC/Drills.java drills/DrillCheck.java && java -cp out drills.DrillCheck
