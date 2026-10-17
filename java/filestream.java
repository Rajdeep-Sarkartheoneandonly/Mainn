import java.io.FileWriter;
import java.io.BufferedReader;
import java.io.BufferedWriter;
import java.io.InputStreamReader;
import java.io.IOException;
import java.util.ArrayList;
import java.util.Collections;

public class filestream {
    public static void main(String[] args) {
        try (BufferedWriter output = new BufferedWriter(new FileWriter("file2.txt"))) {
            BufferedReader reader = new BufferedReader(new InputStreamReader(System.in));
            int value = 5;
            ArrayList<Integer> mylist = new ArrayList<Integer>();
            while (value != 0) {
                System.out.print("Enter value : ");
                value = Integer.parseInt(reader.readLine());
                if (value != 0)
                    mylist.add(value);
            }
            Collections.sort(mylist);
            for (int i : mylist) {
                System.out.println(i);
                output.write(i);
                output.newLine();
            }
        } catch (IOException e) {
            System.out.println("Error");
        }
    }
}
