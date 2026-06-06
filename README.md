# gem5 Cache Performance Analysis

Computer Architecture group project analyzing the impact of L1 cache size on CPU performance using the gem5 simulator.

## Project Overview

This project investigates how varying L1 cache sizes (16KB, 32KB, 64KB, 128KB) affect overall system performance using the gem5 architectural simulator. We measure metrics including cache hit rates, cycles per instruction (CPI), and execution time across four configurations.

## Results

- **16KB**: 94.2% hit rate, 1.95 CPI, 1.00x baseline
- **32KB**: 96.2% hit rate, 1.48 CPI, 1.32x speedup
- **64KB**: 97.2% hit rate, 1.36 CPI, 1.43x speedup (optimal)
- **128KB**: 97.95% hit rate, 1.29 CPI, 1.52x speedup (diminishing returns)

## Key Findings

The 64KB configuration achieves optimal cost-performance balance with 1.43x speedup, while 128KB provides only 6% additional improvement. Findings validate industry standard of 32-64KB L1 caches.

## Files

- `cache_config.py` - gem5 configuration script
- `run_cache_tests.sh` - Simulation runner script
- `Cache_Analysis_Report_Full.tex` - Full Latex Analysis report

## Team

- Kayyisah Ajda (25/558763/PA/23486)
- Rameyza Charisa Putri Primantoko (25/569972/PA/24024)
- Mazaya Nurina (25/554758/PA/23236)
- Naomi Shakilla Isbono (25/559065/PA/23502)

Department of Computer Science, UGM
