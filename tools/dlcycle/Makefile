CC = clang
CXX = clang++
CFLAGS ?= -O2 -g -Wall -Wextra -Werror
CXXFLAGS ?= -O2 -g -Wall -Wextra -Werror
UNIQUE_FLAGS ?=
MODULES = libplain.so libnodelete.so libunique.so libtls.so libthreads.so libiconv_nss.so

all: dlcycle $(MODULES)

dlcycle: dlcycle.c
	$(CC) $(CPPFLAGS) $(CFLAGS) $(LDFLAGS) -o $@ $< -ldl -pthread

libplain.so: modules/plain.c
	$(CC) $(CPPFLAGS) $(CFLAGS) $(LDFLAGS) -shared -fPIC -o $@ $<

libnodelete.so: modules/plain.c
	$(CC) $(CPPFLAGS) $(CFLAGS) $(LDFLAGS) -shared -fPIC -Wl,-z,nodelete -o $@ $<

libunique.so: modules/unique.cc
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(UNIQUE_FLAGS) $(LDFLAGS) -shared -fPIC -o $@ $<

libtls.so: modules/tls.cc
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -shared -fPIC -o $@ $<

libthreads.so: modules/threads.c
	$(CC) $(CPPFLAGS) $(CFLAGS) $(LDFLAGS) -shared -fPIC -o $@ $< -pthread

libiconv_nss.so: modules/iconv_nss.c
	$(CC) $(CPPFLAGS) $(CFLAGS) $(LDFLAGS) -shared -fPIC -o $@ $<

.PHONY: all
