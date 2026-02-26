import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class Block {
    List<byte[]> blocks = new ArrayList<>();
    int blockSize = 16;
    byte pad = (byte) 0x81;

    public byte[] blockCipher(byte[] plaintext, byte[] key) {

        if(plaintext.length == 0) {
            return new byte[0];
        }
        byte[] padded = padding(plaintext);
        xOr(padded, key);
        byte[] results = swap(key);
        blocks.clear();
        return results;
    }
    

    public byte[] blockCipherDecryption(byte[] cipherText, byte[] key) {
        blocks.clear();
        for (int i = 0; i < cipherText.length; i+= 16) {
            int end = Math.min(i + 16, cipherText.length);
            byte[] block = Arrays.copyOfRange(cipherText, i ,end);
            blocks.add(block);
        }

        swap(key);
        byte[] xOrBlock = concatBlock();
        xOr(xOrBlock, key);

        byte[] paddedPlian = concatBlock();
        return unPadded(paddedPlian);
    }


    public byte[] padding(byte[] n) {
        int paddingLength = blockSize - (n.length % blockSize);
        if(paddingLength == 0) {
            paddingLength = blockSize;
        }
        
        byte[] padded = new byte[n.length + paddingLength];
        System.arraycopy(n, 0, padded,0, n.length);
            for(int i = n.length; i < padded.length; i ++) {
                padded[i] = pad;
            }
            return padded;
        }


    public List<byte[]> xOr(byte[] plain, byte[] key) {
        blocks.clear();
        for (int i = 0; i < plain.length; i += 16) {
            int endBlock = Math.min(i + 16, plain.length);
            byte[] block = Arrays.copyOfRange(plain,i , endBlock);
            byte[] temp = new byte[block.length];
            for (int j = 0; j < block.length; j++) {
                temp[j] = (byte) (block[j] ^ key[j % key.length]);
            }
            blocks.add(temp);
        }
        return blocks;
    }
    

    public byte[] swap(byte[] key){
        for (int i = 0; i < blocks.size(); i++) {
            byte[] block = blocks.get(i);
            byte[] bBuild = block.clone();
            int start = 0;
            int end = block.length - 1;
            while (start < end) {
                int keyByte = (key[start % key.length] & 0xFF) % 2;
                if(keyByte == 1) {
                    byte temp = bBuild[start];
                    bBuild[start] = bBuild[end];
                    bBuild[end] = temp;
                    end--;
                }
                start++;
            }
            blocks.set(i, bBuild);
        }
        
        return concatBlock();
    }



    public byte[] unPadded(byte[] n) {
        if(n == null || n.length == 0) {
            return n;
        }
        int numberOfPads = 0;
        for (int i = n.length - 1; i >= 0; i--) {
            if(n[i] == pad) {
                numberOfPads++;
            } else {
                break;
            }
        }
        if(numberOfPads == 0) {
            return  n;
        }
        if (numberOfPads == n.length) {
            return new byte[0];
        }
        return Arrays.copyOfRange(n,0, n.length - numberOfPads);
    }

    public byte[] concatBlock() {
        int total = blocks.stream().mapToInt(b -> b.length).sum();
        byte[] result = new byte[total];
        int offset = 0;
        for(byte[] block : blocks) {
            System.arraycopy(block, 0, result, offset, block.length);
            offset += block.length;
        }
        return result;
    }
} 
