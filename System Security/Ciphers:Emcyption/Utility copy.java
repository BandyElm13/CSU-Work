import java.io.File;
import java.io.FileInputStream;
import java.io.IOException;

public class Utility {
    Block block = new Block();
    Stream stream = new Stream();

    public Boolean checkArglength(String[] n) {
        if(n.length > 5 || n.length < 5) {
            System.out.println("invalid number of arguments");
            System.exit(1);
        }
        return true;
    }
    public String asciiTranslator(String n) {
        StringBuilder asciiVal = new StringBuilder();
        for (int i = 0; i < n.length(); i++) {
            char c = n.charAt(i);
            int ascii = (int) c;
            asciiVal.append(ascii);
        }
        return asciiVal.toString();
    }

    public Boolean checkFirstInput(String n) {
        if(n.equals("B") || n.equals("S")) {
            return true;
        }
        System.err.println("Invalid Function Type");
        System.exit(1);
        return false;
    }

     public Boolean checkFifthInput(String n) {
        if(n.equals("E") || n.equals("D")) {
            return true;
        }
        System.err.println("Invalid Mode Type");
        System.exit(1);
        return false;
    }
    

    public boolean checkIfInputFileExist(String n) {
        File file = new File(n);
        if(file.exists()) {
            return true;
        } else {
            System.err.println("Input File Does Not Exist");
            System.exit(1);
            return false;
        }
    }

        public boolean checkIfKeyFileExist(String n) {
        File file = new File(n);
        if(file.exists()) {
            return true;
        } else {
            System.err.println("Key File Does Not Exist");
            System.exit(1);
            return false;
        }
    }

    // public String readInputFile(File n) throws IOException {
    //     StringBuilder plaintext = new StringBuilder();
    //     try(FileReader readInput = new FileReader(n)) {
    //         int i;
    //         while ((i = readInput.read()) != -1) {
    //             plaintext.append((char) i);
    //         }
    //     }
    //     return plaintext.toString();
    // }

    // public String readKeyFile(File n) throws IOException {
    //     StringBuilder keyText = new StringBuilder();
    //     try(FileReader readKey = new FileReader(n)){
    //         int i;
    //         while ((i = readKey.read()) != -1) {
    //             keyText.append((char) i);
    //         }
    //     }
    //     return keyText.toString();
    // }

    public byte[] readInput(File n) throws IOException {
        try(FileInputStream plain = new FileInputStream(n)){
            return plain.readAllBytes();
        }
    }

      public byte[] readKeyInput(File n) throws IOException {
        try(FileInputStream key = new FileInputStream(n)){
            return key.readAllBytes();
        }
    }

    public byte[] blockAndEncrypt(byte[] plain, byte[] key) {
        return block.blockCipher(plain, key);
    }

    public byte[] blockAndDecrypt(byte[] plain, byte[] key) {
        return block.blockCipherDecryption(plain, key);
    }

    public String streamAndEncrypt(String plain, String key){
        return stream.streamCipher(plain, key);
    }

    public String streamAndDecrypt(String plain, String key) {
        return stream.streamCipher(plain, key);
    }
}
