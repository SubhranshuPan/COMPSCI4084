package solutions.drills;

import java.util.*;

/** Reference answers. Try the drills first. */
public class Drills {

    public static class Pet {
        private final String name;
        private int age;
        public Pet(String name, int age) { this.name = name; setAge(age); }       // reuse the setter
        public int getAge() { return age; }
        public void setAge(int age) {
            if (age < 0) throw new IllegalArgumentException("age < 0: " + age);
            this.age = age;
        }
        @Override public String toString() { return name + " is " + age + (age == 1 ? " year old" : " years old"); }
    }

    public enum Size { S, M, L }
    public static Size next(Size s) {
        Size[] all = Size.values();
        return all[(s.ordinal() + 1) % all.length];                               // % wraps L back to S
    }

    public static class Point {
        private final int x, y;
        public Point(int x, int y) { this.x = x; this.y = y; }
        @Override public boolean equals(Object o) {
            if (this == o) return true;
            if (o == null || getClass() != o.getClass()) return false;
            Point p = (Point) o;
            return x == p.x && y == p.y;
        }
        @Override public int hashCode() { return Objects.hash(x, y); }            // SAME fields as equals
    }

    public static Map<String, Integer> countWords(String text) {
        Map<String, Integer> m = new HashMap<>();
        for (String w : text.toLowerCase().split(" ")) m.merge(w, 1, Integer::sum);
        return m;
    }

    public static String mostCommon(Map<String, Integer> m) {
        String best = null;
        for (Map.Entry<String, Integer> e : m.entrySet())
            if (best == null || e.getValue() > m.get(best)) best = e.getKey();
        return best;
    }

    public static class InsufficientFundsException extends Exception {
        public InsufficientFundsException(String message) { super(message); }
    }
    public static class Account {
        private int balance;
        public Account(int balance) { this.balance = balance; }
        public int getBalance() { return balance; }
        public void withdraw(int amount) throws InsufficientFundsException {
            if (amount > balance) throw new InsufficientFundsException("need " + amount + " but have " + balance);
            balance -= amount;                                                    // only AFTER the check
        }
    }

    public static int randomBetween(Random r, int lo, int hi) { return r.nextInt(hi - lo + 1) + lo; }

    public static class Wallet {
        private int gems;
        private final Map<String, Integer> items = new HashMap<>();
        public Wallet(int gems) { this.gems = gems; }
        public int getGems() { return gems; }
        public int count(String item) { return items.getOrDefault(item, 0); }
        public boolean buy(String item, int price) {
            if (gems < price) return false;                                       // check FIRST, change nothing
            gems -= price;
            items.merge(item, 1, Integer::sum);
            return true;
        }
    }

    public static List<String> sortByLength(List<String> words) {
        List<String> copy = new ArrayList<>(words);                               // copy, so the input is untouched
        copy.sort(Comparator.comparingInt(String::length).thenComparing(Comparator.naturalOrder()));
        return copy;
    }

    public static double average(List<Integer> nums) {
        if (nums.isEmpty()) return 0.0;
        int sum = 0;
        for (int n : nums) sum += n;
        return (double) sum / nums.size();                                        // cast, or 7/3 becomes 2
    }
}
