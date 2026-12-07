# isomer-census

Exhaustive census of alkane structural isomers by graph enumeration,
machine-checked against OEIS A000598.

An alkane C(n)H(2n+2) is a carbon skeleton: a free tree on n nodes with max
degree <= 4 (each carbon of degree d takes 4-d hydrogens; on any tree these
sum to 2n+2 automatically). So counting isomers = counting degree-constrained
trees, up to isomorphism. Every count in results/ is recomputed by
tests/test_counts.py and fails loudly on any deviation from the OEIS oracle.

Status (2026-12-07): n <= 12 reproduced (1,1,1,2,3,5,9,18,35,75,159,355).
Next: faster degree-constrained generator for n >= 13; heteroatom extensions
(alcohols/ethers, amines); canonical SMILES output per isomer.

Run: python3 -m pytest tests/   (or python3 tests/test_counts.py)
