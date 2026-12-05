package drills;

import java.util.*;
import java.util.function.BooleanSupplier;

public class DrillCheck {
    static int pass = 0, fail = 0;

    static void check(String name, BooleanSupplier test) {
        boolean ok;
        try { ok = test.getAsBoolean(); }
        catch (Throwable t) { ok = false; name += "  (threw " + t.getClass().getSimpleName() + ")"; }
        if (ok) pass++; else fail++;
        System.out.println((ok ? "PASS  " : "FAIL  ") + name);
    }

    static boolean throwsIAE(Runnable r) {
        try { r.run(); return false; } catch (IllegalArgumentException e) { return true; }
    }

    public static void main(String[] args) {
        // D1
        check("D1 toString plural", () -> new Drills.Pet("Rex", 3).toString().equals("Rex is 3 years old"));
        check("D1 toString singular", () -> new Drills.Pet("Rex", 1).toString().equals("Rex is 1 year old"));
        check("D1 ctor rejects negative", () -> throwsIAE(() -> new Drills.Pet("Rex", -1)));
        check("D1 setter rejects negative", () -> throwsIAE(() -> new Drills.Pet("Rex", 2).setAge(-5)));
        check("D1 setter works", () -> { Drills.Pet p = new Drills.Pet("Rex", 2); p.setAge(7); return p.getAge() == 7; });
        // D2
        check("D2 S->M, M->L", () -> Drills.next(Drills.Size.S) == Drills.Size.M && Drills.next(Drills.Size.M) == Drills.Size.L);
        check("D2 L wraps to S", () -> Drills.next(Drills.Size.L) == Drills.Size.S);
        // D3
        check("D3 equal points equal", () -> new Drills.Point(1, 2).equals(new Drills.Point(1, 2)));
        check("D3 different points differ", () -> !new Drills.Point(1, 2).equals(new Drills.Point(2, 1)));
        check("D3 hashCode matches", () -> new Drills.Point(1, 2).hashCode() == new Drills.Point(1, 2).hashCode());
        check("D3 HashSet dedupes", () -> { Set<Drills.Point> s = new HashSet<>(); s.add(new Drills.Point(3, 4)); s.add(new Drills.Point(3, 4)); return s.size() == 1; });
        // D4
        check("D4 countWords", () -> { Map<String, Integer> m = Drills.countWords("a B a"); return m.size() == 2 && m.get("a") == 2 && m.get("b") == 1; });
        // D5
        check("D5 mostCommon", () -> Drills.mostCommon(Map.of("a", 2, "b", 5, "c", 1)).equals("b"));
        // D6
        check("D6 withdraw ok", () -> {
            Drills.Account a = new Drills.Account(100);
            try { a.withdraw(30); } catch (Exception e) { return false; }
            return a.getBalance() == 70;
        });
        check("D6 throws with message", () -> {
            Drills.Account a = new Drills.Account(20);
            try { a.withdraw(50); return false; }
            catch (Exception e) { return e instanceof Drills.InsufficientFundsException && e.getMessage().equals("need 50 but have 20"); }
        });
        check("D6 failed withdraw changes nothing", () -> {
            Drills.Account a = new Drills.Account(20);
            try { a.withdraw(50); } catch (Exception e) { }
            return a.getBalance() == 20;
        });
        // D7
        check("D7 stays in 3..6 and hits both ends", () -> {
            Random r = new Random(1); boolean lo = false, hi = false;
            for (int i = 0; i < 2000; i++) { int v = Drills.randomBetween(r, 3, 6); if (v < 3 || v > 6) return false; lo |= v == 3; hi |= v == 6; }
            return lo && hi;
        });
        // D8
        check("D8 buy succeeds", () -> { Drills.Wallet w = new Drills.Wallet(10); return w.buy("sword", 4) && w.getGems() == 6 && w.count("sword") == 1; });
        check("D8 counts stack", () -> { Drills.Wallet w = new Drills.Wallet(10); w.buy("sword", 4); w.buy("sword", 4); return w.count("sword") == 2 && w.getGems() == 2; });
        check("D8 too poor: false, nothing changes", () -> { Drills.Wallet w = new Drills.Wallet(3); return !w.buy("sword", 4) && w.getGems() == 3 && w.count("sword") == 0; });
        check("D8 never bought = 0", () -> new Drills.Wallet(1).count("x") == 0);
        // D9
        check("D9 sorted by length then alpha", () -> Drills.sortByLength(List.of("ccc", "b", "aa", "a", "bb")).equals(List.of("a", "b", "aa", "bb", "ccc")));
        check("D9 input unchanged", () -> { List<String> in = new ArrayList<>(List.of("bb", "a")); Drills.sortByLength(in); return in.equals(List.of("bb", "a")); });
        // D10
        check("D10 average", () -> Drills.average(List.of(1, 2, 4)) > 2.33 && Drills.average(List.of(1, 2, 4)) < 2.34);
        check("D10 empty is 0.0", () -> Drills.average(new ArrayList<>()) == 0.0);

        System.out.println("\n" + pass + " passed, " + fail + " failed");
    }
}
