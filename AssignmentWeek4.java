
public class AssignmentWeek4 {

	public static void main(String[] args) {
		
		//This is showing the two main hardware and that is CPU and GPU
		CPU myCPU = new CPU();
		GPU myGPU = new GPU();
		
		System.out.println("--- PC Hardware Simulation Start ---");
		
		//This is the detail of the model for CPU
		myCPU.manufacturer = "Intel";
		myCPU.modelname = "i7-8750h";
		myCPU.price = 220.00;
		//This is showing how many core count. 
		myCPU.coreCount = 6;
		
		//This is the detail of the model for GPU
		myGPU.manufacturer = "NVIDIA";
		myGPU.modelname = "GTX 1660";
		myGPU.price = 350.00;
		
		//This is showing how many memory 
		myGPU.vramSize = 6;
		
		System.out.println("Configuration Loaded.");
		
		//This will go to Component and show me the name and model and say it is booting up
		myCPU.powerON();
		myGPU.powerON();
		
		//This will print the status message to my console showing the CPU tasks
		myCPU.processTask();
		
		//This will do the same thing like the CPU but how many memory 
		myGPU.renderGraphics();
		
		//This is showing my component to see if its in good health if not it would crash
		myCPU.runDiagnostic();
		myGPU.runDiagnostic();
		
		//This is saying that its going to test my GPU temperature 
		System.out.println("\n--- Temperature Monitring (Encapsulation Test) ---");
		
		//I set this because this is actual my GPU running
		myGPU.setoperatingtemperature(87.8);
		
		//This will print out what is my temperature for my GPU
		System.out.println("Check: " + myGPU.manufacturer + "'s reported temperature is: " + myGPU.getoperatingtemperature() + "°C");
		
		//Then it will end it right here.
		System.out.println("\n--- PC Hardware Simulation Ends ---");
	}
}
