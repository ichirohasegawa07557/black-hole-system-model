CC=gcc
CFLAGS=-O2 -Wall -Wextra
TARGET=black_hole_orbit

all: $(TARGET)

$(TARGET): black_hole_orbit.c
	$(CC) $(CFLAGS) black_hole_orbit.c -lm -o $(TARGET)

clean:
	rm -f $(TARGET)
