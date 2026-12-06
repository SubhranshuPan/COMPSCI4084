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
