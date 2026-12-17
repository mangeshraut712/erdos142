#!/bin/sh
set -eu
dir=../audit/geometry
export TMPDIR="$PWD/tmp"
{ echo '#include <fstream>'
  sed '/^            loss.report();/a\
            std::ofstream stream("tmp/profiles", std::ios::binary);\
            stream.write((char*)x.data(),x.size()*sizeof(i64));\
            stream.write((char*)z.data(),z.size()*sizeof(i64));\
            stream.write((char*)\&R,sizeof(R)); assert(stream);
' "$dir/rim_state.cpp"
} >tmp/gen.cpp
clang++ -O3 -I"$dir" -std=c++17 -fsanitize=undefined -fno-sanitize-recover=all tmp/gen.cpp -o tmp/gen
tmp/gen <tmp/inputs >tmp/output
