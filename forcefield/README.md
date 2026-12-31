# D-chiral SIRAH force field (GROMACS)

`sirah.test.ff/` is the SIRAH coarse-grained force field for GROMACS with
D-chiral amino acids added. It is the version used for the simulations in:

> T. Rajpersaud, T. Ateeq, L. Leon, S. Pantano, S. M. Loverde.
> *Chiral patterning drives peptide coacervate formation in coarse-grained SIRAH simulations.*
> J. Chem. Theory Comput. 2026. https://pubs.acs.org/doi/10.1021/acs.jctc.6c02029
> Preprint: https://chemrxiv.org/doi/full/10.26434/chemrxiv.15009363/v1

SIRAH is developed by the Group of Biomolecular Simulations at the Institut
Pasteur de Montevideo (https://www.sirahff.com). It is distributed under the
GNU GPL v2 (see `sirah.test.ff/tools/COPYING`). If you use these files, please
cite the SIRAH references listed in `sirah.test.ff/forcefield.itp` as well as
the paper above.

## What was changed

D-chiral residues use a new backbone alpha-carbon bead type, **`GD`**, in place
of the standard L-chiral **`GC`**. All parameter lines added for D-chirality are
marked with a `DCHIRAL` comment, so `grep DCHIRAL` lists every change.

| File | Change |
|---|---|
| `atomtypes.atp` | New `GD` bead type (same mass as `GC`). |
| `ffnonbonded.itp` | `GD` atom type and `GD` nonbonded pair terms, copied from the corresponding `GC` terms. |
| `ffbonded.itp` | `GD` bonds, angles and dihedrals, copied from the corresponding `GC` terms. The backbone torsions are in the `;; DCHIRAL START` block, and their phase angles are inverted relative to L. For example, the first φ term (GO‑GN‑GC‑GO) is +49.0° for L and −49.0° for D, and the first ψ term (GN‑GC‑GO‑GN) is −146.5° for L and +146.5° for D. Mixed L/D ω terms (`GD GO GN GC`, `GC GO GN GD`) allow racemic sequences. |
| `Daminoacids.rtp` | D-chiral residue templates, named `Ds` plus the SIRAH one-letter code (`DsK`, `DsE`, `DsL`, `DsA`, …). |
| `residuetypes.dat` | `Ds*` residues registered as `Protein`. |
| `aminoacids.n.tdb`, `aminoacids.c.tdb` | Termini replacement rules for `GD`. |

`forcefield.itp` includes `ffbonded.itp`, which is the active bonded file.
`Dffbonded.itp` is an earlier working copy of the same parameters. GROMACS does
not read it, and it is kept only for reference.

## Usage

1. Copy `sirah.test.ff/` into your working directory (or into `$GMXDATA/top`).
2. Build the CG structure as usual for SIRAH (e.g. with `cgconv.pl` in
   `sirah.test.ff/tools/CGCONV/`). Then rename D-chiral residues to their
   `Ds*` names, e.g. `sK` → `DsK`.
3. Run `gmx pdb2gmx -ff sirah.test -water none ...` and continue with the
   standard SIRAH protocol (see `sirah.test.ff/tutorial/`).

A converted AMBER version is planned for release on the SIRAH website.
