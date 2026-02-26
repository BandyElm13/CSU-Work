FILES = Cipher.java Block.java Stream.java Utility.java
all:
	javac -g $(FILES)
run:
	java Cipher B p.txt o.txt k.txt E
clean:
	rm *.class
package:
	zip -r Harvey-Tyler-PA1.zip $(FILES) Makefile