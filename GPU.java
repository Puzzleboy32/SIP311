
public class GPU extends Component {
	
	// This is telling the computer this will be number
	public int vramSize;
	
	//This will print out saying what is my part and how much GB 
	public void renderGraphics() {
		System.out.println("GPU Action: The " + modelname + " is rendering high-fidelity graphics using its " + vramSize + "GB of VRAM.");
	}

}
