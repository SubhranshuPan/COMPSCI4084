#!/bin/bash
# Compiles and tests both reference solutions.   ./run.sh
cd "$(dirname "$0")"
rm -rf out && mkdir out
echo "=== 2021 Trading ===";   javac -d out trading/*.java && java -cp out trading.TradingTest | tail -3
echo "=== 2024 Pet care ==="; javac -d out petcare/*.java && java -cp out petcare.PetCareTest | grep -v "^PASS"
