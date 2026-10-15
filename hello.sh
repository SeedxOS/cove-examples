#!/usr/bin/env bash
# A first shell script: variables, a loop, a function and a pipeline.
# Run it with: bash hello.sh

greet() {
  echo "Hello, $1!"
}

greet "shell on Cove"

echo "Counting down:"
for n in 3 2 1; do
  echo "  $n"
done

echo "Files in this folder, largest first:"
ls -S | head -n 5

echo "Today is $(date +%A), and this is bash $BASH_VERSION."
