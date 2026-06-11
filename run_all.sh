#!/bin/bash

mkdir -p results

for trace in matrix stride linkedlist
do
  for block in 4 32
  do
    for assoc in 1 2 4
    do
      echo "Running ${trace}, block=${block}, assoc=${assoc}"
      ./dineroIV/dineroIV -l1-usize 32768 -l1-ubsize $block -l1-uassoc $assoc -informat d < ${trace}.trace > results/${trace}_b${block}_a${assoc}.txt
    done
  done
done

echo "All simulations completed."
