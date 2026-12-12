# Molecular Laboratory 3D

### An interactive scientific environment for molecular visualization, crystallography and structural biology

**Author: Prof. Pietro Oliva, Ph.D.**

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Platform](https://img.shields.io/badge/platform-Web-green)
![Offline](https://img.shields.io/badge/offline-supported-success)
![Education](https://img.shields.io/badge/education-STEM-orange)
![Language](https://img.shields.io/badge/interface-Italian-lightgrey)

---

## Overview

Molecular Laboratory 3D is an interactive, browser-based scientific
environment designed for the exploration and quantitative analysis
of molecular, macromolecular and crystalline structures.

The project was developed to support experimental and computational
activities in chemistry, physics, crystallography, structural biology
and interdisciplinary STEM education.

Rather than providing a purely graphical representation of matter,
the laboratory allows students and teachers to investigate the
relationship between microscopic geometry, chemical composition,
crystallographic symmetry and electrostatic properties.

The application runs entirely on the client side and requires no
remote computational services, user accounts or API keys.

---

## Launch the laboratory

The online version is intended to be available at:

[**Open Molecular Laboratory 3D**](https://pietrooliva.github.io/Molecular-Laboratory-3D/)

---

## Main features

### Molecular visualization

- Interactive three-dimensional rendering.
- Rotation, translation and zoom.
- Automatic rotation.
- Fullscreen visualization.
- Adjustable atomic and bond dimensions.
- Hydrogen visibility control.
- Atomic labels.
- Dynamic chemical element legend.
- Chemical composition and atom counting.
- PNG image export.

### Molecular representations

The available representations automatically adapt to the nature
of the imported structure.

| Representation | Molecules | Proteins | Crystals |
|---|---|---|---|
| Ball & Stick | Yes | Yes | Yes |
| Stick | Yes | Yes | Yes |
| Space Filling | Yes | Yes | Yes |
| Wireframe | Yes | Yes | Yes |
| Cross | Yes | Yes | Yes |
| Cartoon | No | Yes | No |
| Cartoon + Stick | No | Yes | No |

### Colour schemes

- Chemical elements (Jmol convention).
- Molecular chains.
- Amino acid residues.
- Secondary structure.
- Rainbow representation.

Colour schemes are enabled according to the structural
information available in the imported file.

The dynamic legend provides the chemical symbol, element name,
atomic number and number of atoms.

### Molecular surfaces

The laboratory supports several molecular surface representations:

- Van der Waals surface (VDW).
- Solvent Accessible Surface (SAS).
- Solvent Excluded Surface (SES).
- Adjustable surface transparency.

### Molecular electrostatic potential (MEP)

When compatible partial atomic charges are available in the
imported structure, the application computes an approximate
three-dimensional electrostatic potential field.

The electrostatic potential is calculated using the
point-charge approximation:

$$
V(\mathbf{r}) =
\frac{1}{4\pi\varepsilon_0}
\sum_{i=1}^{N}
\frac{q_i}{|\mathbf{r}-\mathbf{r}_i|}
$$

where:

- $q_i$ is the partial charge associated with atom $i$;
- $\mathbf{r}_i$ is its position;
- $\mathbf{r}$ is the observation point;
- $\varepsilon_0$ is the vacuum permittivity.

For charges expressed in elementary charge units and distances
expressed in angstroms, the numerical expression becomes:

$$
V(\mathbf{r}) =
14.399645478
\sum_{i=1}^{N}
\frac{q_i}{|\mathbf{r}-\mathbf{r}_i|}
\quad [\mathrm{V}].
$$

The potential is evaluated on a three-dimensional numerical grid
and mapped onto a triangulated molecular surface.

Available features include:

- Adjustable spatial resolution.
- Adaptive computational grid.
- Adjustable potential range.
- Continuous colour mapping.
- Transparent and opaque electrostatic surfaces.
- Partial atomic charge inspection.

No arbitrary partial charges are assigned when compatible charge
data are unavailable.

**Scientific limitation:** this implementation is a classical
point-charge approximation. It is not an ab initio calculation
of the molecular electrostatic potential and does not explicitly
reconstruct the electronic density.

### Crystallography

The crystallographic environment provides:

- Visualization of crystal structures.
- Unit cell representation.
- Supercell generation along the three lattice directions.
- Lattice parameters.
- Crystallographic angles.
- Space group information, when available.
- Unit cell volume.
- Crystal density, when available in the source file.

The unit cell volume is calculated from the lattice parameters:

$$
V_{\mathrm{cell}} =
abc\sqrt{
1+2\cos\alpha\cos\beta\cos\gamma
-\cos^2\alpha
-\cos^2\beta
-\cos^2\gamma
}.
$$

### Structural biology

For compatible macromolecular structures, the laboratory provides:

- Protein cartoon representations.
- Alpha helix and beta sheet visualization.
- Chain selection.
- Residue-based colour schemes.
- Secondary structure colour schemes.
- Ligand visualization.
- Crystallographic water visibility control.
- Structural metadata inspection.

### Quantitative geometric analysis

The laboratory allows users to perform direct geometric
measurements on the imported atomic coordinates.

| Quantity | Selected atoms | Unit |
|---|---:|---|
| Interatomic distance | 2 | Å |
| Bond angle | 3 | Degrees |
| Dihedral angle | 4 | Degrees |

The measurements are stored in an interactive register
and can be exported in CSV format for subsequent analysis.

---

## Supported file formats

| Extension | Format |
|---|---|
| `.mol` | MDL Molfile |
| `.sdf` | Structure Data File |
| `.pdb` | Protein Data Bank |
| `.cif` | Crystallographic Information File |
| `.mmcif` | Macromolecular CIF |
| `.xyz` | Cartesian atomic coordinates |
| `.mol2` | Tripos MOL2 |
| `.pqr` | Atomic coordinates, charges and radii |

The availability of specific scientific tools depends on the
information contained in the imported file and on the capabilities
of the corresponding structural parser.

Structures can be imported using the file selection interface
or by dragging and dropping a local file into the application.

---

## Educational applications

Molecular Laboratory 3D is intended for use in:

- Secondary school chemistry laboratories.
- University-level science education.
- General and molecular physics.
- Organic and inorganic chemistry.
- Crystallography and solid-state physics.
- Biochemistry and structural biology.
- Computational science education.
- Interdisciplinary STEM activities.

Possible laboratory activities include:

1. Investigation of molecular geometry.
2. Measurement of bond lengths and bond angles.
3. Comparison of molecular conformations.
4. Analysis of molecular polarity.
5. Exploration of electrostatic potential surfaces.
6. Investigation of crystalline unit cells.
7. Comparison of crystal lattice geometries.
8. Exploration of protein secondary structures.
9. Export and quantitative analysis of experimental
   or computational structural data.

---

## Offline usage

Download the project directory while preserving its internal
folder structure.

```text
Molecular-Laboratory-3D/
├── index.html
├── README.md
├── libs/
│   └── 3Dmol-min.js
└── models/
```

Open `index.html` in a modern WebGL-compatible browser.

Alternatively, start a local HTTP server from the project directory:

```bash
python3 -m http.server 8000
```

Then open:

```text
http://localhost:8000
```

The local HTTP server does not require an Internet connection.

All molecular rendering and numerical calculations are
performed locally within the browser.

---

## Technology

The application is built using:

- HTML5
- CSS3
- JavaScript
- WebGL
- 3Dmol.js

No backend infrastructure is required.

### External scientific resources

Compatible molecular and crystallographic structures
can be obtained from resources such as:

- [MolView](https://molview.org/)
- [PubChem](https://pubchem.ncbi.nlm.nih.gov/)
- [RCSB Protein Data Bank](https://www.rcsb.org/)
- [Crystallography Open Database](https://www.crystallography.net/cod/)

These resources are not required for offline operation.

---

## Scientific and computational limitations

The laboratory is primarily intended for scientific visualization,
quantitative geometric analysis and educational experimentation.

It is not a substitute for dedicated quantum chemistry,
molecular dynamics or crystallographic refinement software.

In particular:

- Electrostatic potentials depend on the imported partial charges.
- Molecular geometries depend on the quality of the source data.
- Crystallographic replication depends on the available structural
  and symmetry information.
- Numerical grid resolution may be reduced automatically to
  limit computational cost.
- Large structures may require additional computational resources.

---

## Development roadmap

Potential future developments include:

- Integration of a two-dimensional molecular structure editor.
- Molecular structure generation.
- Conformational analysis.
- Improved electrostatic potential calculations.
- Additional crystallographic analysis tools.
- Interactive scientific laboratory worksheets.
- Extended molecular metadata inspection.
- Multilingual interface.

---

## Acknowledgements

Molecular Laboratory 3D uses the 3Dmol.js molecular visualization
library.

**Reference:**

Rego, N. and Koes, D. (2015).
3Dmol.js: molecular visualization with WebGL.
*Bioinformatics*, 31(8), 1322–1324.

https://doi.org/10.1093/bioinformatics/btu829

Official project:

https://3dmol.org/

Third-party libraries and molecular datasets retain their
respective licences and attribution requirements.

---

## Author

**Prof. Pietro Oliva, Ph.D.**

Physicist, astrophysicist and university lecturer.

Scientific computing, physics education and interdisciplinary
STEM laboratory development.

GitHub: https://github.com/pietrooliva

---

## Version

**1.0.0 — December 2026**

First public release.

---

*From molecular visualization to quantitative scientific exploration.*

## Licence

The original application code is released under the
[MIT License](LICENSE).

Copyright (c) 2026 Pietro Oliva.

Third-party software and scientific datasets are excluded
from this licence and remain subject to their respective terms.

- [3Dmol.js licence](libs/LICENSE-3Dmol.txt)
- [Scientific data sources](models/SOURCES.md)
