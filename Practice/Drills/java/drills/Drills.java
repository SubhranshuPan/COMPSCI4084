package drills;

import java.util.*;

/** Fill in each TODO. Target time is in brackets. Run ./run.sh to see PASS/FAIL. */
public class Drills {

    // D1 [4 min] Pet: age must be >= 0 (IllegalArgumentException in constructor AND setter).
    //    toString: "Rex is 1 year old" / "Rex is 3 years old"
    public static class Pet {
        private final String name;
        private int age;
        
        public Pet(String name, int age) {
            this.name = name;
            this.age = age;
        }
        public int getAge() { return age; }                   
        public void setAge(int age) {
            if (age < 0) throw new IllegalArgumentException("age < 0: " + age);
            this.age = age;
        }                      
        @Override public String toString() { return name + " is " + age + (age == 1 ? " year old" : " years old"); }
    }

    // D2 [3 min] Enum Size: next(S)=M, next(M)=L, next(L)=S (wraps around). Use values() and ordinal().
    public enum Size { S, M, L }
    public static Size next(Size s) {
        Size[] all = Size.values();
        return all[(s.ordinal() + 1) % all.length];
    }        

    // D3 [4 min] Point: equals and hashCode on x and y, so a HashSet keeps only one of two equal points.
    public static class Point {
        private final int x, y;
        public Point(int x, int y) { this.x = x; this.y = y; }
        @Override 
        public boolean equals(Object o) {
            if (this == o) return true;
            if (o == null || getClass() != o.getClass()) return false;
            Point p = (Point) o;
            return x == p.x && y == p.y;
        }
        @Override
        public int hashCode() { return Objects.hash(x, y); } 
    }

    // D4 [3 min] Count words, lower-cased, split on spaces: "a B a" -> {a=2, b=1}
    public static Map<String, Integer> countWords(String text) {
        Map<String, Integer> m = new HashMap<>();
        for (String w : text.toLowerCase().split(" ")) {
            m.merge(w, 1, Integer::sum);
        }
        return m;
    }  

    // D5 [3 min] Key with the highest value (map is never empty). {a=2, b=5, c=1} -> "b"
    public static String mostCommon(Map<String, Integer> m) {
        String best = null;
        for (Map.Entry<String, Integer> e : m.entrySet()) {
            if (best == null || e.getValue() > m.get(best)) best = e.getKey();
        }
        return best;
    }   

    // D6 [5 min] Checked exception + method that throws it. Message: "need 50 but have 20".
    public static class InsufficientFundsException extends Exception {
        public InsufficientFundsException(String message) {
            super(message);
        }
    }
    public static class Account {
        private int balance;
        public Account(int balance) { this.balance = balance; }
        public int getBalance() { return balance; }
        public void withdraw(int amount) throws InsufficientFundsException {
            if (amount > balance) throw new InsufficientFundsException("need " + amount + " but have " + balance);
            balance -= amount;
        }                
    }

    // D7 [2 min] Random int from lo to hi INCLUSIVE.
    public static int randomBetween(Random r, int lo, int hi) { return r.nextInt(hi - lo + 1) + lo; }     

    // D8 [6 min] The Citizen pattern. buy: not enough gems -> false and change NOTHING;
    //    else subtract the price, count one more of the item, return true.
    public static class Wallet {
        private int gems;
        private final Map<String, Integer> items = new HashMap<>();
        public Wallet(int gems) { this.gems = gems; }                          // TODO
        public int getGems() { return gems; }                  // TODO
        public int count(String item) { return items.getOrDefault(item, 0); }         // TODO 0 if never bought
        public boolean buy(String item, int price) {
            if (gems < price) return false;
            gems -= price;
            items.merge(item, 1, Integer::sum);
            return true;
        }     
    }

    // D9 [4 min] New list sorted by length, then alphabetically. The input list must NOT change.
    public static List<String> sortByLength(List<String> words) {
        List<String> copy = new ArrayList<>(words);
        copy.sort(Comparator.comparingInt(String::length).thenComparing(Comparator.naturalOrder()));
        return copy;
    }  

    // D10 [2 min] Average of the list, 0.0 for an empty list.
    public static double average(List<Integer> nums) {
        if (nums.isEmpty()) return 0.0;
        int sum = 0;
        for (int n : nums) sum += n;
        return (double) sum / nums.size();

    }
}
