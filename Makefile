CXX=g++
CXXFLAGS=-O2 -Wall -fopenmp -fPIC
LDFLAGS=-shared
# library.dll on Windows (MSYS2 / MinGW), library.so on Linux and macOS
# On Windows the GCC / OpenMP runtimes are linked statically, so Python can load
# library.dll without MSYS2's bin folder on the DLL search path
ifeq ($(OS),Windows_NT)
  TARGET=library.dll
  LDFLAGS+=-static
else
  TARGET=library.so
endif

all: $(TARGET)

$(TARGET): library.cpp library.h
	$(CXX) $(CXXFLAGS) $(LDFLAGS) -o $(TARGET) library.cpp

clean:
	rm -f $(TARGET)

.PHONY: all clean
