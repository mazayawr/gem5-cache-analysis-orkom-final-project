#!/usr/bin/env python3
"""
Cache Performance Analysis Configuration Script for gem5
Simple in-order CPU with variable L1 cache sizes
"""

import m5
import argparse
from m5.objects import *

# Parse cache size argument
parser = argparse.ArgumentParser()
parser.add_argument('--l1size', type=str, default='32KB', help='L1 cache size')
args = parser.parse_args()

# Create system
system = System()
system.clk_domain = ClockDomain(clock='1GHz')
system.mem_mode = 'timing'

# CPU: Simple timing CPU (in-order)
system.cpu = TimingSimpleCPU()
system.cpu.clk_domain = system.clk_domain

# L1 Instruction Cache
system.cpu.icache = L1Cache()
system.cpu.icache.size = args.l1size
system.cpu.icache.assoc = 2
system.cpu.icache.block_size = 64

# L1 Data Cache
system.cpu.dcache = L1Cache()
system.cpu.dcache.size = args.l1size
system.cpu.dcache.assoc = 2
system.cpu.dcache.block_size = 64

# Memory Bus
system.membus = SystemXBar()
system.cpu.icache.mem_side = system.membus.slave
system.cpu.dcache.mem_side = system.membus.slave
system.cpu.pio = system.membus.master

# L2 Cache
system.l2cache = L2Cache()
system.l2cache.size = '256KB'
system.l2cache.assoc = 8
system.l2cache.block_size = 64

# L3 Cache
system.l3cache = L2Cache()
system.l3cache.size = '2MB'
system.l3cache.assoc = 16
system.l3cache.block_size = 64

# Connect caches
system.membus.master = system.l2cache.cpu_side
system.l2cache.mem_side = system.l3cache.cpu_side
system.l3cache.mem_side = system.membus.slave

# Memory controller
system.mem_ctrl = DDR3_1600_8x8()
system.mem_ctrl.dram.range = AddrRange(size='8GB')
system.membus.master = system.mem_ctrl.port

# System port
system.system_port = system.membus.slave

# Simple workload
process = Process()
process.cmd = ['/bin/echo', 'test']
system.cpu.workload = process
system.cpu.createThreads()

# Run simulation
root = Root(full_system=False, system=system)
m5.instantiate()

print(f"\nStarting gem5 with L1 cache: {args.l1size}")
exit_event = m5.simulate()
print(f"Simulation complete at tick {m5.curTick()}")
