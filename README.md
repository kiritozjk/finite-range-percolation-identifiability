# Identical rectangular count laws and opposite percolation in finite-range dependent random fields

Jingkun Zhang is the accountable human author (Independent Researcher, ORCID 0009-0002-5055-2527). ChatGPT (OpenAI) is credited as a substantive AI research collaborator, not a scholarly author.

## Result and scope

For each fixed integer k >= 2, two binary stationary random fields on the square lattice are constructed as bounded-radius translation-equivariant factors of iid marks, with a common positive uniform finite-energy bound, identical occupation-count laws on every individual finite axis-aligned rectangle, and identical joint laws on every set of at most k sites. One percolates almost surely and the other almost surely does not. The pair and constants may depend on k. This is not k-wise independence or equality of the joint vector of all counts. The analytic proof has been internally audited; finite exact checks support the local modules and geometry, not the infinite-phase proof. Exhaustive novelty, independent review and full formalization remain open.

The construction combines a finite matching-law module, parity masking, a locally thinned random cross skeleton and independent site noise. It extends the earlier [rectangle-count result](https://doi.org/10.5281/zenodo.24674473), which did not establish finite-range dependence. Benjamini, Gurel-Gurevich and Peled (arXiv:1201.3261v1, Theorem 19) established opposite percolation phases for k-wise independent laws with common marginal; the precise combined requirements here are distinguished, not asserted globally first.

## Files

- [Full six-page research note](C02_research_note_v0.2.pdf)
- [Frozen reproducibility ZIP](C02_result_v0.2.zip): editable LaTeX, PDF, code, checks and manifest.
- [Proof companion](proof.md), [finite verifier](verify_c02_v02.py), [verification log](CHECKS.txt), [artifact registry](ARTIFACTS.md), [中文说明](README_CN.md), [scoped licenses](LICENSE.md).

Run `python verify_c02_v02.py` using Python 3 standard library only. Extract the ZIP for editable LaTeX. Finite checks are not an independent proof of infinite percolation.

Original scholarly text, figures and documentation are licensed CC BY 4.0 and original Python code MIT, only to the extent of rights held. Third-party materials and independently owned content are excluded. The frozen PDF and ZIP retain historical private-candidate wording, superseded for approved materials by the authorization of 2026-11-30. No exclusive rights over mathematical facts are claimed.

First proof-bearing public disclosure: [2026-11-30 14:44:50 UTC](https://github.com/kiritozjk/finite-range-percolation-identifiability/commit/fe6f464344a14110fc39dc6e34de4f489f99cc1c). The full remote ZIP was SHA-256 verified; the standalone PDF was restored from that exact ZIP and verified. Zenodo v0.2 Published, version DOI [10.5281/zenodo.24688606](https://doi.org/10.5281/zenodo.24688606); authenticated release detail confirms the version and title. Concept DOI 10.5281/zenodo.24688605. Actual Zenodo landing-page metadata verified: exact title, creator/ORCID, affiliation, date, open software classification, AI contribution disclosure, CC BY 4.0 with separately stated MIT code scope, linked v0.2 tag. Listed archive kiritozjk/finite-range-percolation-identifiability-v0.2.zip (442.4 kB), displayed MD5 d5f66203c95fbac608820d2c33cea28e. Independent download and verification of the outer archive bytes remain unavailable; original GitHub binaries were SHA-256 verified.
