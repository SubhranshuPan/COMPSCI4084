package trading;

import java.util.HashSet;
import java.util.Set;

public class TradingTest {
    static int passed = 0, failed = 0;

    static void check(String name, boolean ok) {
        if (ok) { passed++; System.out.println("PASS  " + name); }
        else    { failed++; System.out.println("FAIL  " + name); }
    }

    public static void main(String[] args) {
        check("Goods has 10 values", Goods.values().length == 10);

        Trade t = new Trade(1, 3, Goods.BREAD);
        check("getters", t.getGems() == 1 && t.getAmount() == 3 && t.getGoods() == Goods.BREAD);
        check("toString singular", t.toString().equals("1 gem for 3 BREAD"));
        check("toString plural", new Trade(2, 1, Goods.HELMET).toString().equals("2 gems for 1 HELMET"));
        check("equals same values", t.equals(new Trade(1, 3, Goods.BREAD)));
        check("equals differs on goods", !t.equals(new Trade(1, 3, Goods.WOOL)));
        check("equals differs on gems", !t.equals(new Trade(2, 3, Goods.BREAD)));
        check("hashCode matches equals", t.hashCode() == new Trade(1, 3, Goods.BREAD).hashCode());
        Set<Trade> set = new HashSet<>();
        set.add(t); set.add(new Trade(1, 3, Goods.BREAD));
        check("HashSet treats equal trades as one", set.size() == 1);

        Citizen c = new Citizen(5);
        check("starts with 5 gems", c.getGems() == 5);
        check("empty inventory gives 0", c.getAmount(Goods.BREAD) == 0);
        check("trade succeeds", c.executeTrade(t));
        check("gems 5 -> 4", c.getGems() == 4);
        check("3 bread added", c.getAmount(Goods.BREAD) == 3);
        c.executeTrade(t);
        check("amounts stack to 6", c.getAmount(Goods.BREAD) == 6);
        Citizen poor = new Citizen(0);
        check("not enough gems returns false", !poor.executeTrade(t));
        check("failed trade changes nothing", poor.getGems() == 0 && poor.getAmount(Goods.BREAD) == 0);

        Trader tr = new Trader();
        check("new trader has exactly 1 trade", tr.getTrades().size() == 1);
        boolean inRange = true;
        for (int i = 0; i < 2000; i++) {
            tr.addRandomTrade();
        }
        for (Trade x : tr.getTrades()) {
            if (x.getGems() < 1 || x.getGems() > 5 || x.getAmount() < 1 || x.getAmount() > 5 || x.getGoods() == null) inRange = false;
        }
        check("2001 trades all in range 1..5", inRange && tr.getTrades().size() == 2001);

        Trader t2 = new Trader();
        Trade offered = t2.getTrades().get(0);
        Citizen rich = new Citizen(100);
        offered.execute(t2, rich);
        check("execute adds a new trade to trader", t2.getTrades().size() == 2);
        check("execute charged the citizen", rich.getGems() == 100 - offered.getGems());

        Trader t3 = new Trader();
        Trade off3 = t3.getTrades().get(0);
        off3.execute(t3, new Citizen(0));
        check("failed execute does NOT add trade", t3.getTrades().size() == 1);

        boolean threw = false;
        try {
            new Trade(5, 5, Goods.COAL).execute(new Trader() {
                @Override public java.util.List<Trade> getTrades() { return new java.util.ArrayList<>(); }
            }, new Citizen(10));
        } catch (IllegalArgumentException e) {
            threw = true;
        }
        check("execute throws IllegalArgumentException if trader lacks the trade", threw);

        System.out.println("\n" + passed + " passed, " + failed + " failed");
        System.exit(failed == 0 ? 0 : 1);
    }
}
