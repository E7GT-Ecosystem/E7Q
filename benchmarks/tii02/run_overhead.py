# SPDX-License-Identifier: Apache-2.0
"""Spawn-safe entry point for the unchanged TII-02 matched benchmark."""

# A spawned checker loads this file as __mp_main__. Do not import benchmark
# orchestration or QED-C there; only the real parent runs the benchmark.
if __name__ == "__main__":
    from run_phase1 import main
    main()
