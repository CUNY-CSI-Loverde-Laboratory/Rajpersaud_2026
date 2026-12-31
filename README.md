# Rajpersaud_2026

Force field, analysis scripts, and simulation pipeline for:

> T. Rajpersaud, T. Ateeq, L. Leon, S. Pantano, S. M. Loverde.
> *Chiral patterning drives peptide coacervate formation in coarse-grained SIRAH simulations.*
> J. Chem. Theory Comput. 2026. https://pubs.acs.org/doi/10.1021/acs.jctc.6c02029
> Preprint: https://chemrxiv.org/doi/full/10.26434/chemrxiv.15009363/v1

## Contents

- `forcefield/sirah.test.ff/` — SIRAH force field for GROMACS with the D-chiral
  parameters used in the paper. See [`forcefield/README.md`](forcefield/README.md)
  for what was changed and how to use it.
- `BetaSheetFraction/`, `ContactAnalysis/`, `DihedralAngles/`, `HydrogenBonding/`,
  `RadialDensity/`, `RadiusGyration/` — analysis scripts, batch inputs and plotting
  code for each analysis in the paper.
- `mylibrary.py`, `plotCollect.py` — shared helper functions and plotting.
