---
title: "Computational NMR Spectroscopy: Advancing Quantum Methods for Disordered Biomolecules"
excerpt: "Developing and refining advanced computational schemes (MD/ADMA/DFT/QM/MM) to achieve high-accuracy NMR chemical shift predictions for Intrinsically Disordered Proteins (IDPs) and to deconstruct the 31P NMR signal in modified nucleic acids.<br/><img src='/images/Front5-NMR.png'>"
collection: portfolio
related_publications:
  - /publication/2022-PCCP-ADMA
  - /publication/2024-JCIM-Clustering
content_updated: "2026-12-17"
research_question: "How can computational NMR predictions become more tractable for flexible biomolecules?"
approach_summary: "Combining molecular dynamics, fragmentation, quantum chemistry, and ensemble selection."
evidence_summary: "The linked publications assess accuracy and computational efficiency for the systems studied; the trade-offs require target-specific validation."
description: "How can computational NMR predictions become more tractable for flexible biomolecules? Combining molecular dynamics, fragmentation, quantum chemistry, and ensemble selection."
---

## Project Goal: Accelerating Quantum Accuracy for Dynamic Biomolecules

This research combines molecular dynamics, protein fragmentation, and quantum chemical calculations to predict and interpret NMR chemical shifts in dynamic biomolecules. It focuses on improving the efficiency of predictions for intrinsically disordered proteins and understanding the contributions to phosphorus NMR signals in modified nucleic acids.

***

## Part 1: Fragment-Based NMR Prediction for IDPs

<div style="text-align: center;">
  <img src="/images/P5-FragmentationApproach.png" style="width: 100%">
</div>

This section details the development and streamlining of a multi-scale computational framework to calculate highly accurate CSs for IDPs, focusing on efficiency and quantum accuracy.

### Core Methodological Refinements (MD/ADMA/DFT)

1.  **Efficiency through Machine Learning-Based Clustering:**
    * To address the high computational cost of demanding QM calculations, we implemented machine-learning based cluster analysis.
    * This technique generated compact Cluster Ensembles (CLUSTER ensembles) that accurately represent the system's dynamic behavior with significantly fewer structures than traditional sampling (REGULAR ensembles).
    * **Impact:** A CLUSTER ensemble of just 50 structures yielded ensemble averages comparable to those obtained from a REGULAR ensemble containing 500 MD frames, dramatically reducing computational time.

2.  **Enhanced Accuracy via Partial Geometry Optimization:**
    * A novel step involving partial re-optimization of the MD geometries along vibrational normal mode coordinates was introduced.
    * This refinement substantially decreased errors associated with the ensemble averaging, enhancing the overall quality and stability of the computational framework.

3.  **Optimal QM Parameters:** The refined MD/ADMA/DFT framework utilized the 6-311++G(d,p) basis set in conjunction with the B3LYP functional, which was found to be the optimal choice for this application.

***

## Part 2: Deconstructing the 31P NMR Signal in Modified Nucleic Acids

<div style="text-align: center;">
  <img src="/images/P5-GuanosineStructures.png" style="width: 100%">
</div>

This section details the establishment and application of a Quantum Mechanics/Molecular Mechanics (QM/MM) pipeline to investigate the subtle effects of modifications in DNA/RNA on the 31P NMR CSs.

### Investigation Strategy: Signal Decomposition

The project's goal is to quantitatively separate the total experimental CS into its distinct contributions:

1.  **Purely Electronic Effects ($\Delta\delta_{\text{Static}}$):** Changes arising solely from the chemical/electronic presence of a modification (e.g., an abasic site or a $\text{}^{19}\text{F}$ label), holding the geometry constant.
2.  **Geometric/Dynamic Effects ($\Delta\delta_{\text{Dynamic}}$):** Changes caused by bond rotations and conformational flexibility.

### Computational Pipeline

* **QM/MM Setup:** A representative nucleic acid fragment, terminated with appropriate caps and solvated with explicit ions, was established to model modified structures.
* **NMR Calculation:** Chemical shielding values were calculated using the GIAO method, followed by rigorous benchmarking of various functionals and basis sets.
* **Decomposition:** The difference between the total experimental shift ($\Delta\delta_{\text{Experimental}}$) and the purely calculated static electronic contribution ($\Delta\delta_{\text{Static}}$) provided a crucial quantitative estimation of the dynamic and geometric influence on the $^{31}$P signal.

***

## Significance and Outlook

This combined body of work establishes state-of-the-art computational methodologies for two highly dynamic classes of biomolecules. It delivers both an efficient, high-accuracy computational engine for IDP CS prediction and a robust analytical tool for interpreting the electronic and conformational factors governing the $^{31}$P signal in modified nucleic acids, which is crucial for accurately interpreting experimental NMR data on these complex systems.

---

## Project Collaborators

<div style="overflow: auto; margin-bottom: 20px;"> <img src="{{ '/images/profile-jana-pavlikova.jpg' | prepend: site.baseurl }}" alt="Jana Pavlíková, Ph.D." style="float: left; margin-right: 15px; width: 200px; height: auto; border-radius: 50%;"> <p>Dr. Jana Přecechtělová Pavlíková is a key collaborator, focusing on Intrinsically Disordered Proteins (IDPs), as she is a principal developer of this exact multi-scale computational methodology. Her expertise lies in coupling Molecular Dynamics (MD) with fragmentation techniques and Density Functional Theory (DFT) to accurately compute NMR chemical shifts. She has validated the use of clustering and partial re-optimization to achieve quantum-level accuracy, improving computational efficiency.</p> </div>

<div style="overflow: auto; margin-bottom: 20px;"> <img src="{{ '/images/profile-gary-meints.png' | prepend: site.baseurl }}" alt="Dr. Meints" style="float: left; margin-right: 15px; width: 200px; height: auto; border-radius: 50%;"> <p>Dr. Gary Meints addresses deconstructing the 31P NMR signal in modified nucleic acids, given his extensive background in the experimental analysis of this core subject. His research group uses 31P Dynamic NMR to characterize subtle, sequence-dependent dynamics of the DNA phosphate backbone (specifically the BI​/BII​ conformational equilibrium). This provides the crucial experimental data and physical chemistry benchmark required to validate and interpret our proposed QM/MM decomposition strategy.</p> </div>
