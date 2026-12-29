#!/usr/bin/env python3
"""Run all deterministic Python verification suites bundled with this paper."""
import os
import subprocess
import sys
import time

SCRIPTS = ['verify_formal_group_padic_foliation_denominators_elliptic_5d.py', 'verify_higher_s_hyperelliptic_cartier_delay_klein_x7_5d.py', 'verify_superelliptic_wr_cartier_delay_density_breaker_5d.py', 'verify_superelliptic_escape_hatches_pfree_jacobian_measures_5d.py', 'verify_clifford_tensor_relativity_noncomm_s_minus2_flows_5d.py', 'verify_tensor_shuffle_hopf_dwork_robba_higher_calculus_5d.py']

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    env = os.environ.copy()
    for var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
        env.setdefault(var, "4")
    total_t0 = time.time()
    for name in SCRIPTS:
        path = os.path.join(here, name)
        print(f"\n=== Running {name} ===")
        t0 = time.time()
        res = subprocess.run([sys.executable, "-u", path], env=env)
        dt = time.time() - t0
        if res.returncode != 0:
            print(f"FAILED: {name} (exit={res.returncode}, {dt:.2f}s)")
            sys.exit(res.returncode)
        print(f"PASSED: {name} ({dt:.2f}s)")
    print(f"\nALL {len(SCRIPTS)} VERIFICATION SUITES PASSED in {time.time() - total_t0:.2f}s.")

if __name__ == "__main__":
    main()
