# Timed Java task (from the Jan 2021 lab exam): 60 minutes, no notes, no AI

Rules (same as the real exam): VS Code with AI features OFF. Put all 4 files in the `trading` package (inside the `trading/` folder).
Files to write: Goods.java, Trade.java, Citizen.java, Trader.java
Check yourself any time with:  ./run.sh   (it compiles and runs TradingTest, which prints PASS/FAIL)

World: Citizens swap gems for Goods. Traders offer Trades.

Task 1 Goods (3 marks): enum with BREAD, COAL, FISH, HELMET, IRON, PAPER, SHIELD, SWORD, WOOD, WOOL

Task 2 Trade (7 marks): fields gems (int), amount (int), goods (Goods).
 - public constructor setting all three; getters only, no setters
 - equals() and hashCode() based on all three fields
 - toString(): "1 gem for 3 BREAD" (note: "2 gems for 1 HELMET" with plural gems)

Task 3 Citizen (6 marks): constructor Citizen(int gems), empty inventory.
 - public int getGems()
 - public int getAmount(Goods goods): 0 if none
 - public boolean executeTrade(Trade trade): not enough gems -> false and change nothing; else subtract gems, add goods, return true

Task 4 Trader (4 marks): constructor with no parameters, starts with ONE random Trade.
 - public List<Trade> getTrades()
 - public void addRandomTrade(): gems 1..5, amount 1..5, random Goods (use java.util.Random: rand.nextInt(n) gives 0..n-1)

Task 5 Trade.execute (4 marks): public void execute(Trader trader, Citizen citizen)
 - if this trade is not in trader.getTrades(): throw IllegalArgumentException
 - otherwise call citizen.executeTrade(this); if it returns true, call trader.addRandomTrade()

Marking: total 24. Aim for ALL tests passing, then re-read the spec once for anything the tests do not check.
