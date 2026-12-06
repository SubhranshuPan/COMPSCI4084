<style>body{font-size:9.6pt} pre{font-size:7.3pt} .highlight{page-break-inside:avoid} pre{page-break-inside:avoid} h2{margin:10pt 0 4pt} td,th{padding:1.5pt 4pt}</style>

# P5 - JAVA PAST PAPERS: solutions explained (2021 Trading, 2024 Pet Care)

*Both Java parts of the past papers, solved and **tested** (23 + 40 checks, all pass). Source files: `Practice/Solutions_java/` (`./run.sh` compiles and tests both). Read the task, cover the code, write your own, then compare.*

| | **2021 - Trading** | **2024 - Pet care** |
|---|---|---|
| Marks | 24 + 1 style | 40 (style and OOP design also marked) |
| Package | `trading` | `petcare` |
| Files | `Goods`, `Trade`, `Citizen`, `Trader` | `Animal`, `Enclosure`, `PetService` (+ provided `AnimalSize`) |
| Tests | enum, `equals`/`hashCode`/`toString`, check-then-change, random, throw | validation in setters, `equals` on 2 fields, compatibility rule, best-of-many scan, throw |
| Shape | 4 small classes, one calls the other two | 3 classes stacked: Animal -> Enclosure -> PetService |

**Same exam shape both years:** an enum or data class, validation, `equals`/`hashCode`/`toString`, a rule that must be checked *before* changing anything, and `IllegalArgumentException`. Learn the pattern once (section C).

# PART A - 2021: Trading (Goods, Trade, Citizen, Trader)

## A1. What the paper asked

| Task | Class | Marks | Core requirement |
|---|---|---|---|
| 1 | `Goods` | 3 | enum: BREAD, COAL, FISH, HELMET, IRON, PAPER, SHIELD, SWORD, WOOD, WOOL |
| 2 | `Trade` | 7 | fields `gems`, `amount`, `goods`; constructor; getters only; `equals`+`hashCode` on all 3; `toString` "1 gem for 3 BREAD" |
| 3 | `Citizen` | 6 | `Citizen(int gems)`; `getGems`, `getAmount(Goods)` (0 if none), `executeTrade(Trade)` |
| 4 | `Trader` | 4 | no-arg constructor with ONE random trade; `getTrades`, `addRandomTrade` (gems 1-5, amount 1-5, random Goods) |
| 5 | `Trade.execute` | 4 | trade not in trader's list -> `IllegalArgumentException`; else `citizen.executeTrade(this)`, and if true `trader.addRandomTrade()` |

**Analogy:** a market stall. The **Trader** has a price board (list of Trades). The **Citizen** has a purse (gems) and a bag (goods). **Trade.execute** is the shopkeeper's rule: "is it on my board? can you pay? then swap, and I put a new offer on the board."

**Order to write (compile after each):** Goods -> Trade -> Citizen -> Trader -> `Trade.execute`. Each class only needs the ones before it.

## A2. Goods and Trade (tasks 1-2)

```java
package trading;

public enum Goods {
    BREAD, COAL, FISH, HELMET, IRON, PAPER, SHIELD, SWORD, WOOD, WOOL
}
```

```java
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
```

**What to notice**

- `private final` fields and **no setters**: the paper says "getters only". `final` is what makes it truly unchangeable.
- `equals` and `hashCode` use the **same three fields** (the paper says "all three"). Two equal trades must give the same hash code.
- `toString`: `gems == 1 ? " gem" : " gems"` is the plural trap. "1 gem for 3 BREAD" but "2 gems for 1 HELMET". The amount is **not** pluralised, and the goods print in capitals because that is what an enum prints.
- `execute` order: **validate** (throw) -> **act** (`executeTrade`) -> **react only on success** (`addRandomTrade`). `contains` calls `equals`, so Task 2 is what makes Task 5 work.

## A3. Citizen (task 3)

```java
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
```

**What to notice**

- Inventory = `Map<Goods, Integer>`. `getOrDefault(goods, 0)` gives the required "0 if none" in one line.
- **Check first, change nothing on failure:** the `if (gems < price) return false;` comes **before** any `-=`. Never subtract and then discover you could not afford it.
- `merge(key, amount, Integer::sum)` means "add to what is there, or start at amount".

## A4. Trader (task 4)

```java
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
```

**What to notice**

- `rand.nextInt(5) + 1` gives **1..5**. `nextInt(n)` is 0..n-1, so the `+ 1` is what the paper's "between 1 and 5 inclusive" needs.
- Random goods: `Goods.values()` is an array of all constants; pick `all[rand.nextInt(all.length)]`. Using `values().length` means it still works if the enum grows.
- The constructor calls `addRandomTrade()`, so the "starts with ONE trade" rule lives in one place.
- `getTrades()` returns a **copy** (`new ArrayList<>(trades)`), so outsiders cannot edit the trader's list. Returning the list itself would also be accepted by the tests; the copy is the cleaner-design answer.

## A5. Where marks are lost (2021)

| Slip | Fix |
|---|---|
| Wrong package or file name | `package trading;` first line of every file; file name = class name |
| `equals` on 2 of the 3 fields | all three; `hashCode` on the same three |
| "1 gems", or the goods in lower case | the `gems == 1` check; print the enum as is |
| `executeTrade` subtracts, then fails | check `gems < price` first, return `false`, change nothing |
| `nextInt(5)` gives 0..4 | `+ 1` for the 1..5 ranges |
| `addRandomTrade()` called even when the trade failed | only inside `if (citizen.executeTrade(this))` |
| Exception type spelled wrongly (the paper has a typo) | `IllegalArgumentException` |

<div class="pb"></div>

# PART B - 2024: Pet care (Animal, Enclosure, PetService)

*In the real exam `AnimalSize` and a skeleton `Animal` were **provided** (package `petcare`, do not rename). They are not in the paper file, so the version below assumes the constants are in the order SMALL, MEDIUM, LARGE. **Look at the order in the provided file**: the size comparison below relies on it.*

## B1. What the paper asked

| Task | Class | Marks | Core requirement |
|---|---|---|---|
| 1a | `Animal` | 4 | name, size, comfortable temperature range (low, high); constructor sets all |
| 1b | `Animal` | 2 | getters and setters, `toString`, `equals`/`hashCode` (**same name and same size**) |
| 1c | `Animal` | 4 | name >= 3 chars; temperatures 0..50; bad value -> `IllegalArgumentException` and **no change** |
| 2a | `Enclosure` | 4 | size, temperature, running costs, occupant (null if empty); constructor (no occupant); getters, **no setters** |
| 2b | `Enclosure` | 5 | `checkCompatibility(Animal)`: animal size <= enclosure size AND enclosure temperature inside the animal's range |
| 2c | `Enclosure` | 6 | `addAnimal` (throw if incompatible or occupied), `removeAnimal` (nothing if empty) |
| 3a-b | `PetService` | 7 | list of enclosures (starts empty); `addEnclosure`; `printAllEnclosures` |
| 3c | `PetService` | 4 | `allocateAnimal`: **cheapest** free compatible enclosure; return true; else change nothing, return false |
| 3d | `PetService` | 4 | `removeAnimal(Animal)`: find the matching animal and remove it, else `IllegalArgumentException` |

**Analogy:** a **kennel**. The animal has a name tag and a comfort range on its collar. Each pen has a size label, a thermostat and a daily price. The manager walks along the pens, ignores full or unsuitable ones, and puts the animal in the cheapest pen that fits.

**Order to write:** `AnimalSize` (given) -> `Animal` -> `Enclosure` -> `PetService`. "The tasks build on each other": each stage uses the one before, so finish and compile each before moving on.

## B2. Animal (tasks 1a-1c)

```java
package petcare;

// Provided by the exam. The ORDER matters: ordinal() is 0, 1, 2, so "same size or smaller" is just <=.
public enum AnimalSize {
    SMALL, MEDIUM, LARGE
}
```

```java
package petcare;

import java.util.Objects;

public class Animal {
    private String name;
    private AnimalSize size;
    private int lowTemp;    // lowest comfortable temperature, 0..50
    private int highTemp;   // highest comfortable temperature, 0..50

    // Task 1a + 1c: the constructor sets every property, and it goes through the
    // same checks as the setters, so a bad animal can never be created.
    public Animal(String name, AnimalSize size, int lowTemp, int highTemp) {
        checkName(name);
        checkSize(size);
        checkRange(lowTemp, highTemp);
        this.name = name;
        this.size = size;
        this.lowTemp = lowTemp;
        this.highTemp = highTemp;
    }

    // ---- validation helpers: they only CHECK and throw; they never change a field ----
    private static void checkName(String name) {
        if (name == null || name.length() < 3) {
            throw new IllegalArgumentException("Name must be at least 3 characters: " + name);
        }
    }
    private static void checkSize(AnimalSize size) {
        if (size == null) {
            throw new IllegalArgumentException("Size must not be null");
        }
    }

    private static void checkRange(int low, int high) {
        if (low < 0 || low > 50 || high < 0 || high > 50) {
            throw new IllegalArgumentException("Temperatures must be 0 to 50: " + low + ", " + high);
        }
        if (low > high) {
            throw new IllegalArgumentException("Lower bound " + low + " is above upper bound " + high);
        }
    }

    // ---- Task 1b: getters and setters (setters check FIRST, then assign) ----
    public String getName() { return name; }
    public AnimalSize getSize() { return size; }
    public int getLowTemp() { return lowTemp; }
    public int getHighTemp() { return highTemp; }

    public void setName(String name) { checkName(name); this.name = name; }
    public void setSize(AnimalSize size) { checkSize(size); this.size = size; }
    public void setLowTemp(int lowTemp) {
        checkRange(lowTemp, this.highTemp);   // check against the CURRENT upper bound
        this.lowTemp = lowTemp;
    }
    public void setHighTemp(int highTemp) {
        checkRange(this.lowTemp, highTemp);
        this.highTemp = highTemp;
    }

    // equals and hashCode use the SAME two fields: name and size (not the temperatures)
    @Override
    public boolean equals(Object o) {
        if (this == o) { return true; }
        if (o == null || getClass() != o.getClass()) { return false; }
        Animal other = (Animal) o;
        return name.equals(other.name) && size == other.size;
    }

    @Override
    public int hashCode() { return Objects.hash(name, size); }

    @Override
    public String toString() {
        return name + " (" + size + ", comfortable " + lowTemp + "-" + highTemp + " C)";
    }
}
```

**What to notice**

- **Validate in one place.** The three `check...` methods only test and throw. The constructor **and** the setters both call them, so there is no way to build or update an invalid animal.
- **Check first, assign after.** In every setter the `check` is the first line, so when it throws, the old value is still there. That is exactly "the change should not take effect" (the 4 marks of 1c).
- `setLowTemp` checks against the **current** `highTemp` (and the reverse), so `low <= high` stays true. The paper does not say this explicitly; it is a sensible extra and costs nothing.
- `equals`/`hashCode`: **name and size only**, as the paper says. The temperatures are deliberately left out, so `new Animal("Rex", MEDIUM, 0, 50)` equals `new Animal("Rex", MEDIUM, 10, 25)`.
- `name.length() < 3` rejects a 2-letter name; exactly 3 is allowed. Check the boundary words ("at least", "0 to 50") and test the boundary values.

## B3. Enclosure (tasks 2a-2c)

```java
package petcare;

public class Enclosure {
    private final AnimalSize size;      // the biggest animal this enclosure is rated for
    private final int temperature;
    private final int runningCosts;     // per day
    private Animal occupant;            // null = empty

    // Task 2a: constructor + getters, no setters
    public Enclosure(AnimalSize size, int temperature, int runningCosts) {
        this.size = size;
        this.temperature = temperature;
        this.runningCosts = runningCosts;
        this.occupant = null;
    }

    public AnimalSize getSize() { return size; }
    public int getTemperature() { return temperature; }
    public int getRunningCosts() { return runningCosts; }
    public Animal getOccupant() { return occupant; }

    // Task 2b: size check (same or smaller) AND temperature check (inside the comfort range)
    public boolean checkCompatibility(Animal animal) {
        boolean sizeOk = animal.getSize().ordinal() <= size.ordinal();
        boolean tempOk = temperature >= animal.getLowTemp() && temperature <= animal.getHighTemp();
        return sizeOk && tempOk;
    }

    // Task 2c: check everything first, throw if it fails, only then change the field
    public void addAnimal(Animal animal) {
        if (occupant != null) {
            throw new IllegalArgumentException("Enclosure is already occupied by " + occupant.getName());
        }
        if (!checkCompatibility(animal)) {
            throw new IllegalArgumentException(animal.getName() + " is not compatible with this enclosure");
        }
        occupant = animal;
    }

    public void removeAnimal() {
        occupant = null;        // on an empty enclosure this is harmless: nothing happens
    }

    @Override
    public String toString() {
        return "Enclosure[" + size + ", " + temperature + " C, cost " + runningCosts
                + ", occupant: " + (occupant == null ? "empty" : occupant) + "]";
    }
}
```

**What to notice**

- Size, temperature and cost are `final`, with no setters (the paper says so). Only `occupant` changes, through `addAnimal`/`removeAnimal`.
- **"Same size or smaller" is `ordinal() <=`.** `SMALL=0, MEDIUM=1, LARGE=2`, so a LARGE pen takes everything and a SMALL pen takes only small animals.
- **The temperature check** is the enclosure's number inside the animal's range: `low <= temp && temp <= high` (both ends allowed: "between those two values").
- `addAnimal` has **two** reasons to refuse: already occupied, or not compatible. Both throw `IllegalArgumentException`, and the field is assigned only on the last line.
- `removeAnimal` just sets `occupant = null`. On an empty pen that is harmless, which is "nothing should happen" with no `if` needed.
- `checkCompatibility` does **not** look at the occupant. "Is it a good fit?" and "is it free?" are separate questions, and `allocateAnimal` needs to ask them separately.

## B4. PetService (tasks 3a-3d)

```java
package petcare;

import java.util.ArrayList;
import java.util.List;

public class PetService {
    // Task 3a: the one piece of information, empty at the start
    private final List<Enclosure> enclosures = new ArrayList<>();

    // Task 3b
    public void addEnclosure(Enclosure enclosure) {
        enclosures.add(enclosure);
    }

    public void printAllEnclosures() {
        for (Enclosure e : enclosures) {
            System.out.println(e);
        }
    }

    // Task 3c: scan everything, remember the cheapest enclosure that fits, change ONE thing at the end
    public boolean allocateAnimal(Animal animal) {
        Enclosure best = null;
        for (Enclosure e : enclosures) {
            boolean free = e.getOccupant() == null;
            if (free && e.checkCompatibility(animal)) {
                if (best == null || e.getRunningCosts() < best.getRunningCosts()) {
                    best = e;
                }
            }
        }
        if (best == null) {
            return false;               // nothing changed
        }
        best.addAnimal(animal);
        return true;
    }

    // Task 3d: find the matching animal (equals = same name + size), remove it, or throw
    public void removeAnimal(Animal animal) {
        for (Enclosure e : enclosures) {
            if (animal.equals(e.getOccupant())) {   // animal.equals(null) is false, so empty ones are skipped
                e.removeAnimal();
                return;
            }
        }
        throw new IllegalArgumentException(animal.getName() + " is not in the service");
    }
}
```

**What to notice**

- **Find-the-best pattern** (3c): `best = null`; loop; for each pen that is free **and** compatible, keep it if `best == null` or it is cheaper; change **one** thing after the loop. If `best` is still `null`, return `false` and nothing has been touched.
- Calling `best.addAnimal(animal)` is safe because we already checked compatibility and emptiness. Reuse the `Enclosure` methods instead of repeating the rules.
- 3d: `animal.equals(e.getOccupant())` is safe with an empty pen, because `equals(null)` is `false`. If you wrote `e.getOccupant().equals(animal)` an empty pen would give a **NullPointerException**.
- The `throw` comes **after** the loop. Throw only when you have looked at every pen and found nothing.
- `printAllEnclosures` works because `Enclosure` has a `toString`. Write the `toString` early and printing is one line.

## B5. Where marks are lost (2024)

| Slip | Fix |
|---|---|
| Constructor assigns the fields directly, so an invalid animal can be built | call the same `check...` code in the constructor (1c says "create or update") |
| Setter assigns, then validates | validate first, assign last |
| `equals` includes the temperatures | name and size only; `hashCode` on the same two |
| `<` instead of `<=` for the size or the range ends | "same or smaller", "between those two values" both include the equal case |
| Comparing enums with `<` | does not compile; use `ordinal()` |
| `allocateAnimal` takes the first fit, not the cheapest | the `best` variable and the cost comparison |
| `allocateAnimal` ignores that a pen is occupied | `getOccupant() == null` as part of the condition |
| `e.getOccupant().equals(animal)` | NullPointerException on an empty pen; put the animal on the left |
| `removeAnimal` on an empty pen throws | the paper says nothing should happen |
| Exception class mis-spelled (the paper has "IllegalArgumentExcepion") | `IllegalArgumentException` |

<div class="pb"></div>

# PART C - the patterns behind both papers

## C1. Words in the task -> code

| The paper says | You write |
|---|---|
| "getters but no setters", "cannot change" | `private final` fields, getters only |
| "equality based on ..." | `equals` and `hashCode` on **exactly those fields** |
| "toString like the example" | copy the example character by character; check singular and plural |
| "if invalid, throw ... and the change should not take effect" | private `check` method, called **first** in constructor and setter |
| "do not change anything if ..." | test and `return`/`throw` **before** any assignment |
| "the cheapest / best / highest" | `best = null`, loop, compare, act once after the loop |
| "if X is not in the list, throw" | `if (!list.contains(x)) throw new IllegalArgumentException(...)`, which uses your `equals` |
| "random number between 1 and 5 inclusive" | `rand.nextInt(5) + 1` |
| "random value of an enum" | `values()[rand.nextInt(values().length)]` |
| "count of each type", "0 if none" | `Map<Key, Integer>` with `getOrDefault(key, 0)` and `merge` |
| "same size or smaller" (an enum with an order) | `a.ordinal() <= b.ordinal()` |

## C2. The check-first rule (marks in 4 of the 8 tasks above)

```java
// WRONG: changes first, finds the problem later
gems -= price;
if (gems < 0) { gems += price; return false; }

// RIGHT: test, then change
if (gems < price) { return false; }
gems -= price;
```
Every method that can fail follows: **(1) test, (2) refuse (return false or throw), (3) change, (4) return true.**

## C3. "What if the question changes?" (practise these, 3 minutes each)

| Twist | The change |
|---|---|
| Trading: a Citizen also has a `maxGems` cap | extra `if` in `executeTrade` before adding, return `false` |
| Trading: `Trader` must not offer a trade twice | in `addRandomTrade`, loop until `!trades.contains(t)` |
| Trading: print the inventory | loop `for (Map.Entry<Goods,Integer> e : inventory.entrySet())` |
| Pet care: allocate the **most expensive** fit | flip `<` to `>` in the comparison |
| Pet care: only animals of the **same** size | `animal.getSize() == size` instead of `ordinal() <=` |
| Pet care: total running cost of the occupied pens | loop, `if (e.getOccupant() != null) total += e.getRunningCosts();` |
| Pet care: `findByName(String)` returning the enclosure or `null` | loop, `e.getOccupant() != null && e.getOccupant().getName().equals(name)` |
| Either: `compareTo` / sort by cost | `enclosures.sort(Comparator.comparingInt(Enclosure::getRunningCosts))` |

## C4. How to practise this document

1. **Run it once:** `cd Practice/Solutions_java && ./run.sh`. You should see 23 and 40 passes.
2. Pick a paper. Read **only** the task text (section A1/B1 tables), and write the classes from a blank file. Aim for 40 minutes for Trading and 60 for Pet care.
3. Compile after every class. Then write your own `main` with one good and one bad case per method.
4. Compare with the code here. For every difference ask: **is mine wrong, or only different?** Wrong = a case from the "where marks are lost" table. Different = fine.
5. Next day, redo only the part you got wrong, from a blank file.

## C5. Compile and run (for the exam, packages matter)

```
javac -d out trading/*.java            # compiles into out/trading/...
java  -cp out trading.TradingTest      # package.ClassName, run from the folder that contains out/
```
The `package` line, the folder name and the `-d out` folder must agree. If the compiler says "package does not exist", one of the three is wrong.
