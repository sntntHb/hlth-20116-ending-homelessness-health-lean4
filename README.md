# HLTH-20116: Lean 4 Elementary Ordered-Field Quantitative Model Inspired by HLTH-20116: The Grand Challenge of Ending Homelessness and Housing-Health Integration

[![Verify Lean 4](https://github.com/sntntHb/hlth-20116-ending-homelessness-health-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20116-ending-homelessness-health-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25521794.svg)](https://doi.org/10.5281/zenodo.25521794)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) theoretical model formalization inspired by **HLTH-20116** (Benjamin F. Henwood, Suzanne L. Wenzel, Philip F. Mangano, MaryEllen Hombs, Deborah K. Padgett, Thomas Byrne, Eric Rice, Sarah C. Butts, and Mathew C. Uretsky, *"The Grand Challenge of Ending Homelessness"*, *American Academy of Social Work and Social Welfare (Grand Challenges for Social Work Working Paper No. 9)*, 2015, `https://openalex.org/W3040877543`).

## Verification
```bash
lean -o EndingHomelessnessHealthResolution.olean EndingHomelessnessHealthResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25521794`](https://doi.org/10.5281/zenodo.25521794)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25521793`](https://doi.org/10.5281/zenodo.25521793)

## Scope & Limitations (Archived)

This archived repository provides an elementary ordered-field quantitative formalization (partially template-based) inspired by the cited literature. The machine-checked proofs establish elementary algebraic and order-theoretic properties of the formal model and **do not resolve the underlying empirical, clinical, or public-health policy open problems** discussed in the referenced work.
