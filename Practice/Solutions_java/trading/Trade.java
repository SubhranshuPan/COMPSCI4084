package trading;

import java.util.Objects;

public class Trade {
    private final int gems;
    private final int amount;
    private final Goods goods;

    public Trade(int gems, int amount, Goods goods) {
        this.gems = gems;
        this.amount = amount;
        this.goods = goods;
    }

    public int getGems() { return gems; }
    public int getAmount() { return amount; }
    public Goods getGoods() { return goods; }

    @Override 
    public boolean equals(Object o) {
        if (this == o) { return true; }
        if (o == null || getClass() != o.getClass()) { return false; }
        Trade other = (Trade) o;
        return gems == other.gems && amount == other.amount && goods == other.goods;
    }

    @Override 
    public int hashCode() {
        return Objects.hash(gems, amount, goods);
    }

    @Override 
    public String toString() {
        return gems + (gems == 1 ? " gem" : " gems") + " for " + amount + " " + goods;
    }

    public void execute(Trader trader, Citizen citizen) {
        if (!trader.getTrades().contains(this)) {
            throw new IllegalArgumentException("Trade does not offer: "+ this);
        }
        if (citizen.executeTrade(this)) {
            trader.addRandomTrade();
        }
    }

}
