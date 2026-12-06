package trading;

import java.util.*;

public class Trader {
    private final List<Trade> trades = new ArrayList<>();
    private final Random random = new Random();

    public Trader() {
        addRandomTrade();
    }

    public List<Trade> getTrades() {
        return new ArrayList<>(trades);
    }

    public void addRandomTrade() {
        int gems = random.nextInt(5) + 1;
        int amount = random.nextInt(5) + 1;
        Goods[] all = Goods.values();
        Goods goods = all[random.nextInt(all.length)];
        trades.add(new Trade(gems, amount, goods));
    }
}
