public class Component {

// There are two strings and when I put something this will print out and the other is double and its saying it will be number with decimals
    public String manufacturer;
    public String modelname;
    public double price;


    //This is private that means some people can access like for computer only knows the temperature. Its also decimal.
    private double operatingtemperature;
    
    //This will print out the CPU or GPU that is on and progressing. 
    public void powerON() {
        System.out.println("Status: " + modelname + " from " + manufacturer + " is booting up and initializing!");

    }
    
    //The next will check the health to see if its good. 
    public void runDiagnostic() {
        System.out.println("Status: " + modelname + " is running a quick health. All systems are ok ");
    }

    //This will show the name and price. 
    public void printSpecs() {
        System.out.println(" Specs for " + modelname + ": Manufacturer: " + manufacturer + ", Price: $" + price);
    }

    // This is showing the temperature but its only GPU
    public void setoperatingtemperature(double newTemp) {
        this.operatingtemperature = newTemp;
        System.out.println("Alert: " + modelname + "'s temperature is now set to: " + newTemp + "°C.");
    }

    public double getoperatingtemperature() {
        return this.operatingtemperature;
    }
}