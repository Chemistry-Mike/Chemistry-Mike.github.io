---
layout: showcase
title: Molecular visualization tools
kicker: Reproducible workflows
permalink: /tools/
nav_section: Skills & Experience
description: Practical PyMOL scripts, requirements, usage examples, and links to research data.
---
## Before you start

These Python scripts run **inside PyMOL** and use its `pymol.cmd` API. Open a copy of your structure and save your current PyMOL session first: the scripts can add hydrogens, change representations, and recolor atoms. Commands below describe the included scripts; compatibility with every PyMOL release has not been tested.

## Proline visualization

[Download fancyProlines.py]({{ '/PyMolScripts/fancyProlines.py' | relative_url }}).

Load your molecular structure, then run the downloaded script from the PyMOL command line:

```text
run /path/to/fancyProlines.py
proline_pentagons all
```

This highlights proline ring geometry and changes display settings. Your selection must contain proline residues with the required ring atoms. Read the [illustrated proline guide]({{ '/posts/2025/10/FancyProlines/' | relative_url }}) for context.

## Charged-residue visualization

[Download chargedResidues.py]({{ '/PyMolScripts/chargedResidues.py' | relative_url }}).

```text
run /path/to/chargedResidues.py
color_charged
```

The script adds hydrogens, styles acidic and basic side chains, and adjusts spheres, sticks, and surface display across the loaded structure. These colors are a visualization convention, not a calculation of protonation state or binding energy.

## Peptide styling

[Download peptideStyle.py]({{ '/PyMolScripts/peptideStyle.py' | relative_url }}). Inspect the script before running it because its styling commands operate on the loaded PyMOL scene.

## Research data and numerical checks

The p53 poster pages provide original downloadable tables, full-size figures, and asset checksums:

- [Sequence-context pilot]({{ '/research/p53-gsm-sequence-context/' | relative_url }}).
- [Reconstruction and short-MD pilot]({{ '/research/p53-gsm-short-md-pipeline/' | relative_url }}).

The [repository](https://github.com/Chemistry-Mike/Chemistry-Mike.github.io) includes scripts that check those tables against the reported values. These are exploratory analyses with the methods and limitations described on each page.

## Attribution and questions

The website repository includes its license. Cite the associated paper when reusing published findings, and retain any license or attribution supplied with a script or dataset. [Contact Michael](mailto:bakkerm@faf.cuni.cz) for questions about the workflows.
