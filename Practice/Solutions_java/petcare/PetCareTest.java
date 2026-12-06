package petcare;

public class PetCareTest {
    static int passed = 0, failed = 0;

    static void check(String name, boolean ok) {
        if (ok) { passed++; System.out.println("PASS  " + name); }
        else    { failed++; System.out.println("FAIL  " + name); }
    }

    static boolean throwsIAE(Runnable r) {
        try { r.run(); return false; }
        catch (IllegalArgumentException e) { return true; }
    }

    public static void main(String[] args) {
        // ---- Task 1: Animal ----
        Animal rex = new Animal("Rex", AnimalSize.MEDIUM, 10, 25);
        check("1a getters", rex.getName().equals("Rex") && rex.getSize() == AnimalSize.MEDIUM
                && rex.getLowTemp() == 10 && rex.getHighTemp() == 25);
        check("1b equals: same name + size, different temps",
                rex.equals(new Animal("Rex", AnimalSize.MEDIUM, 0, 50)));
        check("1b equals: different size", !rex.equals(new Animal("Rex", AnimalSize.LARGE, 10, 25)));
        check("1b equals: different name", !rex.equals(new Animal("Max", AnimalSize.MEDIUM, 10, 25)));
        check("1b hashCode matches equals", rex.hashCode() == new Animal("Rex", AnimalSize.MEDIUM, 0, 50).hashCode());
        check("1b toString has the name", rex.toString().contains("Rex"));
        check("1c short name rejected", throwsIAE(() -> new Animal("Al", AnimalSize.SMALL, 10, 20)));
        check("1c temp below 0 rejected", throwsIAE(() -> new Animal("Rex", AnimalSize.SMALL, -1, 20)));
        check("1c temp above 50 rejected", throwsIAE(() -> new Animal("Rex", AnimalSize.SMALL, 10, 51)));
        check("1c low above high rejected", throwsIAE(() -> new Animal("Rex", AnimalSize.SMALL, 30, 20)));
        check("1c boundary 0 and 50 accepted", new Animal("Rex", AnimalSize.SMALL, 0, 50).getHighTemp() == 50);
        check("1c bad setName throws", throwsIAE(() -> rex.setName("Bo")));
        check("1c bad setName does NOT change the value", rex.getName().equals("Rex"));
        check("1c bad setHighTemp throws and keeps value",
                throwsIAE(() -> rex.setHighTemp(80)) && rex.getHighTemp() == 25);
        rex.setName("Rexy");
        check("1b valid setName works", rex.getName().equals("Rexy"));
        rex.setName("Rex");

        // ---- Task 2: Enclosure ----
        Enclosure med20 = new Enclosure(AnimalSize.MEDIUM, 20, 8);
        check("2a getters", med20.getSize() == AnimalSize.MEDIUM && med20.getTemperature() == 20
                && med20.getRunningCosts() == 8 && med20.getOccupant() == null);
        check("2b same size, temp in range", med20.checkCompatibility(rex));
        check("2b smaller animal fits", med20.checkCompatibility(new Animal("Tiny", AnimalSize.SMALL, 15, 30)));
        check("2b bigger animal does not fit", !med20.checkCompatibility(new Animal("Hulk", AnimalSize.LARGE, 15, 30)));
        check("2b temp too high for animal", !med20.checkCompatibility(new Animal("Frosty", AnimalSize.SMALL, 0, 10)));
        check("2b temp too low for animal", !med20.checkCompatibility(new Animal("Sunny", AnimalSize.SMALL, 30, 40)));
        check("2b temp exactly on the bound", med20.checkCompatibility(new Animal("Edge", AnimalSize.SMALL, 20, 30)));
        med20.addAnimal(rex);
        check("2c addAnimal stores it", med20.getOccupant() == rex);
        check("2c second animal rejected (occupied)",
                throwsIAE(() -> med20.addAnimal(new Animal("Tiny", AnimalSize.SMALL, 15, 30))));
        check("2c occupant unchanged after the failed add", med20.getOccupant() == rex);
        med20.removeAnimal();
        check("2c removeAnimal empties it", med20.getOccupant() == null);
        med20.removeAnimal();
        check("2c remove on empty: nothing happens", med20.getOccupant() == null);
        check("2c incompatible animal rejected",
                throwsIAE(() -> med20.addAnimal(new Animal("Hulk", AnimalSize.LARGE, 15, 30))));

        // ---- Task 3: PetService ----
        PetService ps = new PetService();
        Enclosure small30 = new Enclosure(AnimalSize.SMALL, 20, 5);
        Enclosure cheapMed = new Enclosure(AnimalSize.MEDIUM, 20, 6);
        Enclosure dearLarge = new Enclosure(AnimalSize.LARGE, 20, 12);
        Enclosure cold = new Enclosure(AnimalSize.LARGE, 5, 1);
        ps.addEnclosure(dearLarge); ps.addEnclosure(cheapMed); ps.addEnclosure(small30); ps.addEnclosure(cold);
        ps.printAllEnclosures();

        Animal tiny = new Animal("Tiny", AnimalSize.SMALL, 15, 30);
        check("3c allocates", ps.allocateAnimal(tiny));
        check("3c picks the CHEAPEST that fits (cost 5)", small30.getOccupant() == tiny);
        Animal tiny2 = new Animal("Pip", AnimalSize.SMALL, 15, 30);
        check("3c next animal skips the occupied one, takes cost 6", ps.allocateAnimal(tiny2) && cheapMed.getOccupant() == tiny2);
        Animal big = new Animal("Hulk", AnimalSize.LARGE, 15, 30);
        check("3c large animal only fits the large one", ps.allocateAnimal(big) && dearLarge.getOccupant() == big);
        Animal late = new Animal("Late", AnimalSize.SMALL, 15, 30);
        check("3c no room -> false", !ps.allocateAnimal(late));
        check("3c no room -> nothing changed", small30.getOccupant() == tiny && cheapMed.getOccupant() == tiny2
                && dearLarge.getOccupant() == big && cold.getOccupant() == null);
        check("3c nothing matches temperature -> false",
                !ps.allocateAnimal(new Animal("Hot", AnimalSize.SMALL, 40, 50)));

        ps.removeAnimal(new Animal("Pip", AnimalSize.SMALL, 0, 50));   // equal by name + size
        check("3d removes the matching animal", cheapMed.getOccupant() == null);
        check("3d other animals untouched", small30.getOccupant() == tiny && dearLarge.getOccupant() == big);
        check("3d unknown animal throws",
                throwsIAE(() -> ps.removeAnimal(new Animal("Ghost", AnimalSize.SMALL, 10, 20))));
        check("3d same name, other size is NOT a match",
                throwsIAE(() -> ps.removeAnimal(new Animal("Tiny", AnimalSize.LARGE, 10, 20))));
        check("3c after a free-up the slot is reusable", ps.allocateAnimal(late) && cheapMed.getOccupant() == late);

        System.out.println();
        System.out.println(passed + " passed, " + failed + " failed");
        if (failed > 0) { System.exit(1); }
    }
}
