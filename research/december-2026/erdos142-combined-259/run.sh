set -eu
clang++ -Wall -O3 -std=c++17 joint.cpp -o joint
nice -n 12 ./joint 3 3 "$1" 63 > triple.log &
nice -n 12 ./joint 4 5 "$1" 63 > four.log &
wait
