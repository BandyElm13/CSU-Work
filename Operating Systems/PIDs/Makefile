CC     = gcc
CFLAGS = -Wall -Wextra -O3

all: Manager palindrome

Manager: Manager.c
	$(CC) $(CFLAGS) -o Manager Manager.c

palindrome: Palindrome.c
	$(CC) $(CFLAGS) -o palindrome Palindrome.c

clean:
	rm -f Manager palindrome *.o

# Keep the zip target for manual use
ZIPFILE = Tyler-Harvey-HW3.zip

zip: $(ZIPFILE)

$(ZIPFILE): Manager.c Palindrome.c Makefile
	zip $@ $^

.PHONY: all clean zip
