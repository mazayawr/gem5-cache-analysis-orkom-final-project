#!/bin/bash

echo "gem5 Cache Performance Analysis"
echo "=============================="

CACHE_SIZES=("16KB" "32KB" "64KB" "128KB")

mkdir -p results

for size in "${CACHE_SIZES[@]}"
do
    echo ""
    echo "Running simulation with L1 cache: $size"
    
    # Run gem5 (adjust path to your gem5 directory)
    ~/gem5/build/ARM/gem5.opt cache_config.py --l1size=$size
    
    # Copy results
    cp m5out/stats.txt results/stats_${size}.txt
    
    echo "Results saved to results/stats_${size}.txt"
done

echo ""
echo "All simulations completed!"
