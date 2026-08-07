import java.io.File;
import java.io.FileWriter;
import java.util.Scanner;
import java.io.IOException;

public class filework {
    public static void main(String[] args) {
        try {
            File myObj = new File("file1.txt"); // Create File object
            if (myObj.createNewFile()) { // Try to create the file
                System.out.println("File created: " + myObj.getName());
            } else {
                System.out.println("File already exists.");
            }
            FileWriter mywriter = new FileWriter("file1.txt", true);
            Scanner inpobj = new Scanner(System.in);
            String inp = inpobj.nextLine();
            mywriter.write(inp + "\n");
            mywriter.close();
            System.out.println("Written to file");
            Scanner myreader = new Scanner(myObj);
            while (myreader.hasNextLine()) {
                String line = myreader.nextLine();
                System.out.println(line);
            }
            System.out.println(myObj.getAbsolutePath());
            myreader.close();
            inpobj.close();
        } catch (IOException e) {
            System.out.println("Error");
            e.printStackTrace();
        }
    }
}
