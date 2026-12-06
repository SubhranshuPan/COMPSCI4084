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
