set -eu
cd "$(dirname "$0")"
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
clang++ -std=c++17 -Wall -Wextra -O2 -fsanitize=undefined -fno-sanitize-recover=all joint.cpp -o "$temp/check"
for item in '3 3 26 triple' '4 5 26 four'; do
    set -- $item
    "$temp/check" "$1" "$2" 4102444800 "$3" > "$temp/result"
    awk -v n="$3" '{print} $1=="N" && $3==n {exit}' sample/"$4".log > "$temp/expected"
    cmp "$temp/result" "$temp/expected"
    echo "$4 through n=$3 passed"
done
