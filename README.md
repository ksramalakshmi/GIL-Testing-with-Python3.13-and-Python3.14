# Python 3.14 Free-Threading Benchmarks

Simple benchmarks comparing **Python 3.14’s free-threaded (no-GIL)** build against the traditional **GIL-enabled** Python.  
These scripts highlight where the removal of the Global Interpreter Lock helps — and where it doesn’t.

---

## What's This About?

Python 3.14 introduced **official support for free-threading**, allowing true parallel execution of Python code without the Global Interpreter Lock (GIL).  

This repository provides small, focused benchmark scripts that compare **multi-threaded performance** between:
- **Standard Python (with GIL)**, and  
- **Free-threaded Python 3.14 (no GIL)**  

---

## Quick Start

Run each benchmark using both versions of Python:

```bash
# Standard Python (with GIL)
python test_factorial.py
python test_training.py
python test_dataloader.py
python test_augmentation.py
python test_gil_workers.py

# Free-threaded Python (no GIL)
python3.14 test_factorial.py
python3.14 test_training.py
python3.14 test_dataloader.py
python3.14 test_augmentation.py
python3.14 test_gil_workers.py
```

## Benchmark Scripts

### 1. `test_factorial.py`
**Purpose:** Pure Python CPU-bound computation  
**Workload:** Computes `factorial(50000)` across 6 threads  
**Result:** ✅ *3–4× faster* with free-threading  
**Why:** Fully Python-level computation benefits from true parallelism.

---

### 2. `test_training.py`
**Purpose:** Simulated ML batch training with heavy arithmetic loops  
**Workload:** Parallel numeric operations across 4 threads  
**Result:** ✅ *3–4× faster* with free-threading  
**Why:** CPU-bound Python math scales well with multiple threads.

---

### 3. `test_augmentation.py`
**Purpose:** Image augmentation with Pillow  
**Workload:** Multi-threaded image transformations  
**Result:** ⚠️ *No speedup* with free-threading  
**Why:** Pillow already releases the GIL during C-level operations — GIL removal has minimal effect.

---

### 4. `test_gil_workers.py`
**Purpose:** Simple threaded countdown loop  
**Workload:** Pure Python loop counting down from 10 million  
**Result:** ✅ *3–4× faster* with free-threading  
**Why:** Demonstrates performance boost on tight Python loops.

---

### 5. `test_dataloader.py`
**Purpose:** PyTorch-style data loading benchmark  
**Workload:** Loads synthetic data with multiple worker threads (0, 2, 4, 8)  
**Result:** ✅ *Faster* with free-threading, especially with higher worker counts  
**Why:** True parallelism improves multi-worker I/O and preprocessing.
