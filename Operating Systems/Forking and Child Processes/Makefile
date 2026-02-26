CC = gcc
CFLAGS = -Wall -g -std=c99
BINS = Generator OddEven PerfectSquare Factorial
all: $(BINS)

Generator: Generator.o
	$(CC) $(CFLAGS) -o $@ $^

OddEven: OddEven.o
	$(CC) $(CFLAGS) -o $@ $^

PerfectSquare: PerfectSquare.o
	$(CC) $(CFLAGS) -o $@ $^ -lm

Factorial: Factorial.o
	$(CC) $(CFLAGS) -o $@ $^

%.o: %.c
	$(CC) $(CFLAGS) -c $<

clean:
	rm -f $(BINS) *.o $(ZIPFILE)

# Keep the zip target for manual use
ZIPFILE = Tyler-Harvey-HW2.zip

zip: $(ZIPFILE)

$(ZIPFILE): Generator.c OddEven.c PerfectSquare.c Factorial.c Makefile
	zip $@ $^

.PHONY: all clean zip