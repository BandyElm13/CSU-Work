public class Stream {
    public String streamCipher(String plaintext, String key) {

        return xOr(plaintext, key);
    }

    public String xOr(String plain, String key) {
        StringBuilder builder = new StringBuilder();
        for (int i = 0; i < plain.length(); i++) {
            char cipherText = (char) (plain.charAt(i) ^ key.charAt(i % key.length()));
            builder.append(cipherText);
        }
        return builder.toString();
    }
}
