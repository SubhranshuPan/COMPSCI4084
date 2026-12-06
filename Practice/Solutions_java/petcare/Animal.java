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
