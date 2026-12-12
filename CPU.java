
public class CPU extends Component{
	
	//This is telling coreCount will only be numbers
	public int coreCount;
	
	//This will print out the model name and how many cores 
	public void processTask() {
		System.out.println("CPU Action: The " + modelname + " is executing tasks using its " + coreCount + " cores.");
		
	}
}
