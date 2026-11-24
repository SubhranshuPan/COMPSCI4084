#!/bin/bash
# Run from this folder after writing Goods.java, Trade.java, Citizen.java, Trader.java inside trading/
rm -rf out && mkdir out
javac -d out trading/*.java && java -cp out trading.TradingTest
