import java.io.File;
import java.io.FileNotFoundException;
import java.io.FileOutputStream;
import java.io.IOException;

public class Cipher {

       public static void main(String[] args) throws FileNotFoundException, IOException {
        Utility utility = new Utility();

        utility.checkArglength(args);

        String cipher = args[0];
        String inputFile = args[1];
        String output = args[2];
        String key = args[3];
        String eOrD = args[4];

        utility.checkFirstInput(cipher);
        utility.checkFifthInput(eOrD);
        utility.checkIfInputFileExist(inputFile);
        utility.checkIfKeyFileExist(key);

        File plaintextfile = new File(inputFile);
        File keyFile = new File(key);
        File outputFile = new File(output);

        byte[] input = utility.readInput(plaintextfile);
        byte[] keyInput = utility.readKeyInput(keyFile);

try (FileOutputStream writer = new FileOutputStream(outputFile)) {
        if(cipher.equals("B") && eOrD.equals("E")) {
            byte[] results = utility.blockAndEncrypt(input, keyInput);
             writer.write(results);
        } else if(cipher.equals("B") && eOrD.equals("D")) {
            byte[] results = utility.blockAndDecrypt(input, keyInput);
             writer.write(results);

        } else if(cipher.equals("S") && eOrD.equals("E")) {
            String streamInput = new String(input);
            String streamKeyInput = new String(keyInput);
            String results = utility.streamAndEncrypt(streamInput, streamKeyInput);
            writer.write(results.getBytes());
        } else if (cipher.equals("S") && eOrD.equals("D")) {
              String streamInput = new String(input);
            String streamKeyInput = new String(keyInput);
            String results = utility.streamAndDecrypt(streamInput, streamKeyInput);
            writer.write(results.getBytes());
        }
        }
     }
}