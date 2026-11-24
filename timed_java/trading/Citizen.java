package trading;

import java.util.Map;
import java.util.HashMap;

public class Citizen {
    private int gems;
    private final Map<Goods, Integer> inventory = new HashMap<>();
    public Citizen(int gems) {
        this.gems = gems;
    }
    
    public int getGems() { return this.gems; }

    public int getAmount(Goods goods) {
        return inventory.getOrDefault(goods, 0);
    }

    public boolean executeTrade(Trade trade) {
        if (gems < trade.getGems()) {
            return false;
        }

        gems -= trade.getGems();
        inventory.merge(trade.getGoods(), trade.getAmount(), Integer::sum);
        return true;
    }
}
