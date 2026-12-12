# Didattica Aumentata

### An interactive Web-based augmented reality environment for science, mathematics and cultural heritage

**Project: Prof. Pietro Oliva, Ph.D.**  
*Selected experiences are co-credited to L. Lembo and P. Oliva in their source pages.*

![Platform](https://img.shields.io/badge/platform-Web-green)
![Technology](https://img.shields.io/badge/technology-WebAR-blue)
![Experiences](https://img.shields.io/badge/experiences-39-blue)
![Education](https://img.shields.io/badge/education-STEAM-orange)
![Language](https://img.shields.io/badge/interface-Italian-lightgrey)

---

## Overview

**Didattica Aumentata** (Augmented Learning) is a collection of interactive,
browser-based three-dimensional educational experiences designed to bring
scientific concepts, historical instruments, mathematical objects and cultural
heritage into a common digital learning environment.

The project combines real-time 3D rendering, camera-based augmented reality,
interactive manipulation and, where available, animation and audio. Its
educational purpose is to complement conventional teaching materials with
objects that can be observed from different perspectives and explored directly
by students.

The collection spans STEM disciplines and the humanities. It is intended for
classroom demonstrations, guided laboratory activities, independent exploration
and interdisciplinary teaching.

The application pages run on the client side. The current implementation does
not require a dedicated application backend, user account or API key. An
Internet connection is normally required to access the hosted pages and their
external JavaScript dependency.

---

## Launch the experiences

The collection is hosted within the author's GitHub Pages website. Each
experience has its own HTML entry point. Select a title in the catalogue below
to open the corresponding experience directly.

**Launch the project:** [Didattica Aumentata — interactive catalogue](https://pietrooliva.github.io/DidatticaAumentata/)

**Source repository:** [DidatticaAumentata on GitHub](https://github.com/pietrooliva/pietrooliva.github.io/tree/main/DidatticaAumentata)

**Suggested starting points:** [Electric dipole](https://pietrooliva.github.io/DidatticaAumentata/dipolo.html) · [Local Universe](https://pietrooliva.github.io/DidatticaAumentata/localuniverse.html) · [Greek vessel](https://pietrooliva.github.io/DidatticaAumentata/vasogreco.html)

The new `index.html` provides a responsive Italian-language catalogue with
seven thematic areas, live search and category filters. All 39 original
experience URLs are preserved. The homepage does not preload the 3D assets.
The catalogue links have been checked against the repository inventory;
device-level operation and availability of each hosted experience have not
been independently tested.

---

## Main features

### Interactive three-dimensional visualization

- Real-time rendering of glTF 2.0 models, with materials and textures where provided.
- Manual rotation using mouse or single-finger touch gestures.
- Translation using right-button drag or two-finger gestures in supported pages.
- Model scaling using the mouse wheel or pinch gestures.
- Automatic rotation for static models and playback of embedded animation clips where present.
- Start/stop controls for animation and audio.
- Model-dependent initial orientation, scale and lighting.
- Automatic model fitting and centering in selected, more recently updated viewers.

### Augmented reality

The pages use A-Frame and AR.js to render three-dimensional content against a
live camera background. They configure AR.js with a webcam source and a
camera entity, rather than requiring a printed fiducial marker in the HTML
scenes inspected.

This implementation provides a camera-based AR presentation. It should not be
confused with a full spatial-mapping system: persistent world anchors, physical
surface detection, metric registration and occlusion by real-world objects are
not established features of the current collection.

Camera and motion-sensor access depend on browser capabilities, device
permissions and the security context. Desktop and mobile interaction handlers
are included in the source pages, but compatibility can vary.

### Multimedia learning

Where the relevant resources are available, students can combine visual
inspection with audio playback and model animation. Audio content is stored
alongside the models, typically as `background.mp3`.

The audio controls do not imply that every scene has an audio recording or
that every model has a built-in animation. Static models can instead be rotated
automatically. Some scenes also include supplementary images.

---

## Catalogue of educational experiences

The following thematic organization is a suggested teaching classification,
not an existing navigation hierarchy. All 39 HTML entry points are included.
The descriptions identify the subject or suggested learning context; they do
not imply that a quantitative simulation, assessment system or complete lesson
is implemented in each viewer.

The credit column identifies model authors where documented in the repository.
License links point to the original accompanying notices. **Not documented**
means that an explicit model license was not found in the inspected model
metadata or accompanying files; it does not imply public-domain status.

### Physics and engineering

| Experience | Educational focus | Model credit and license |
|---|---|---|
| [Biot–Savart law](https://pietrooliva.github.io/DidatticaAumentata/biotsavart.html) | Magnetic fields associated with electric currents | Sophia Sun — [CC BY 4.0](models/filo/licensa.txt) |
| [Electric dipole](https://pietrooliva.github.io/DidatticaAumentata/dipolo.html) | Animated electric field geometry of a dipole | License not documented; generated glTF model |
| [Electric quadrupole](https://pietrooliva.github.io/DidatticaAumentata/quadrupolo.html) | Animated electric field geometry of a quadrupole | License not documented; generated glTF model |
| [Solenoid](https://pietrooliva.github.io/DidatticaAumentata/solenoide.html) | Electromagnetism and solenoids | Not documented |
| [Gravitation](https://pietrooliva.github.io/DidatticaAumentata/gravity.html) | Visual representation of gravitation | v124entkl — [CC BY 4.0](models/gravitation/license.txt) |
| [Block and tackle](https://pietrooliva.github.io/DidatticaAumentata/carrucola.html) | Pulleys, simple machines and mechanical advantage | arloopa — [CC BY 4.0](models/carrucola/license.txt) |
| [Pressure–volume–temperature (PVT) surface](https://pietrooliva.github.io/DidatticaAumentata/PTV.html) | Thermodynamic states of water in P–V–T space | Not documented |
| [Vector addition](https://pietrooliva.github.io/DidatticaAumentata/sovrapp.html) | Vector composition and superposition | nilsausta — [CC BY 4.0](models/sovrapp/license.txt) |

### Astronomy, cosmology and scientific instruments

| Experience | Educational focus | Model credit and license |
|---|---|---|
| [Armillary sphere](https://pietrooliva.github.io/DidatticaAumentata/armillare.html) | Celestial coordinate systems; historical instrument dated 1771 | Virtual Museums of Małopolska — [CC BY 4.0](models/armillary_sphere/license.txt) |
| [Planispheric astrolabe](https://pietrooliva.github.io/DidatticaAumentata/astrolabe.html) | Historical astronomical observation and stereographic projection | Virtual Museums of Małopolska — [CC BY 4.0](models/astrolabe/license.txt) |
| [Astronomical clock](https://pietrooliva.github.io/DidatticaAumentata/clock.html) | Astronomical timekeeping; monstrance clock | Virtual Museums of Małopolska — [CC0 1.0](models/astronomical_clock/license.txt) |
| [Blaeu celestial globe (1603)](https://pietrooliva.github.io/DidatticaAumentata/bleau_globe.html) | Historical celestial cartography | David Neikirk — [CC BY-NC-SA 4.0](models/bleau_globe/license.txt) |
| [Da Vinci Globe](https://pietrooliva.github.io/DidatticaAumentata/davinciglobe.html) | Historical terrestrial cartography | Jean-Christophe Sekinger — [CC BY-NC-SA 4.0](models/davinci_globe/license.txt) |
| [Cosmography of the Local Universe](https://pietrooliva.github.io/DidatticaAumentata/localuniverse.html) | Three-dimensional distribution of nearby cosmic structures | Daniel Pomarède — [CC BY 4.0](models/cosmography/license.txt) |
| [Moon](https://pietrooliva.github.io/DidatticaAumentata/moon.html) | Lunar surface and morphology | Akshat — [CC BY 4.0](models/moon/license.txt) |
| [Mysterium Cosmographicum](https://pietrooliva.github.io/DidatticaAumentata/mysterium.html) | Kepler's historical cosmological model and nested solids | rongrafico — [CC BY-SA 4.0](models/mysterium/license.txt) |
| [Astronomical quintant](https://pietrooliva.github.io/DidatticaAumentata/quintante.html) | Historical angular measurements | Virtual Museums of Małopolska — [copyright notice](models/quintant/license.txt); redistribution permission requires verification |
| [Celestial sphere](https://pietrooliva.github.io/DidatticaAumentata/sferaceleste.html) | Spatial geometry of the apparent sky | commonfactory — [CC BY 4.0](models/sferaceleste/license.txt) |
| [Astronomical theodolite](https://pietrooliva.github.io/DidatticaAumentata/teodolite.html) | Angular observation and scientific instrumentation | Virtual Museums of Małopolska — [CC BY 4.0](models/astronomical_theodolite/license.txt) |
| [Earth–Moon system](https://pietrooliva.github.io/DidatticaAumentata/terra_luna.html) | Orbital geometry of the Earth–Moon system | SebastianSosnowski — [CC BY 4.0](models/earth-moon/license.txt) |
| [Inclinometer](https://pietrooliva.github.io/DidatticaAumentata/inclinometer.html) | Measurement of inclination and instrument geometry | Not documented |

### Mathematics and geometry

| Experience | Educational focus | Model credit and license |
|---|---|---|
| [The Area of a Circle tablet](https://pietrooliva.github.io/DidatticaAumentata/circle.html) | Historical mathematical artefact concerning circle area | IPCH Digitization Lab — [CC BY-NC 4.0](models/circle_tablet/license.txt) |
| [The Area of a Trapezoid tablet](https://pietrooliva.github.io/DidatticaAumentata/trapezio.html) | Historical mathematical artefact concerning trapezoid area | IPCH Digitization Lab — [CC BY-NC 4.0](models/trapezoid_tablet/license.txt) |
| [Platonic solids](https://pietrooliva.github.io/DidatticaAumentata/solidiplatonici.html) | Regular polyhedra and spatial symmetry | rosaliarenda — [CC BY 4.0](models/solidi_platonici/license.txt) |
| [Saddle surface (Hypar Approximately)](https://pietrooliva.github.io/DidatticaAumentata/sella.html) | Hyperbolic-paraboloid-like geometry | jjkostick — [CC BY 4.0](models/sella/license.txt) |

### History, art and cultural heritage

| Experience | Educational focus | Model credit and license |
|---|---|---|
| [Bosch — The Garden of Earthly Delights](https://pietrooliva.github.io/DidatticaAumentata/bosch.html) | Three-dimensional presentation of the triptych | Glenn Gunhouse — [CC BY 4.0](models/bosch/license.txt) |
| [Tankard depicting the Queen of Sheba and Solomon](https://pietrooliva.github.io/DidatticaAumentata/brocca.html) | Decorative arts and historical iconography | Virtual Museums of Małopolska — [CC0 1.0](models/brocca/license.txt) |
| [Denarius of Caracalla](https://pietrooliva.github.io/DidatticaAumentata/caracalla.html) | Roman numismatics and imperial portraiture | Frank McMains — [CC BY 4.0](models/roman_silver_denarius_of_caracalla/license.txt) |
| [Silver coin of the Emperor of Ethiopia](https://pietrooliva.github.io/DidatticaAumentata/coin.html) | Ethiopian numismatics and history | revenorror — [CC BY-NC-SA 4.0](models/coin/license.txt) |
| [Ethiopian Coptic stone icon](https://pietrooliva.github.io/DidatticaAumentata/coptic.html) | Five-panel religious artefact and iconography | Digitales Marktarchiv — [CC BY 4.0](models/coptic/license.txt) |
| [Pietro da Cortona — Triumph of Divine Providence](https://pietrooliva.github.io/DidatticaAumentata/cortona.html) | Baroque art and spatial composition | ZeuxisVR — [CC BY 4.0](models/pietro_da_cortona_triumph_of_divine_providence/license.txt) |
| [Guillotine](https://pietrooliva.github.io/DidatticaAumentata/guillotine.html) | Historical object for contextual study of the French Revolution | SuperfuntimesV — [CC BY 4.0](models/guillotine/license.txt) |
| [Bust of Emperor Trajan](https://pietrooliva.github.io/DidatticaAumentata/traiano.html) | Roman portraiture and imperial history | mikesira — [CC BY-NC-SA 4.0](models/trajan/license.txt) |
| [Greek vessel](https://pietrooliva.github.io/DidatticaAumentata/vasogreco.html) | Ancient ceramics; model nodes refer to a *lebes gamikos* | Not documented |

### Chemistry, biology and medicine

| Experience | Educational focus | Model credit and license |
|---|---|---|
| [Penicillin](https://pietrooliva.github.io/DidatticaAumentata/penicillin.html) | History of antibiotics and Alexander Fleming | Thomas Flynn — [CC BY 4.0](models/penicillin/license.txt) |
| [Human skull](https://pietrooliva.github.io/DidatticaAumentata/skull.html) | Three-dimensional cranial anatomy; exploding skull model | WitmerLab at Ohio University — [CC BY-NC-ND 4.0](models/skull/license.txt) |

### Music and musical instruments

| Experience | Educational focus | Model credit and license |
|---|---|---|
| [Cello](https://pietrooliva.github.io/DidatticaAumentata/cello.html) | Instrument morphology; starting point for the study of acoustics | VM-Models — [CC BY 4.0](models/cello/license.txt) |

### Additional experiences

| Experience | Description | Model credit and license |
|---|---|---|
| [Té e Tisane — N. 11](https://pietrooliva.github.io/DidatticaAumentata/Ternano_11.html) | Dedicated interactive scene identified by its original page title | Not documented |
| [Yale model](https://pietrooliva.github.io/DidatticaAumentata/yale.html) | Additional 3D experience; object identity requires confirmation | Not documented |

---

## Educational methodology

The project is designed to support a progression from observation to
interpretation and disciplinary reasoning. A possible learning sequence is:

1. **Observation:** inspect the object from different viewpoints and identify its
   geometrical or structural features.
2. **Description:** use the terminology appropriate to the discipline and
   distinguish direct observation from interpretation.
3. **Modelling:** relate the observed structure to a physical law, mathematical
   representation, historical context or artistic convention.
4. **Verification:** compare the visual model with textbook material, primary
   sources, experimental measurements or analytical predictions.
5. **Communication:** explain the findings using sketches, equations, written
   descriptions or oral presentations.

### Suggested classroom applications

| Discipline | Example activity |
|---|---|
| Physics | Compare the spatial symmetries of electric dipole and quadrupole fields; connect field-line geometry to the principle of superposition. |
| Thermodynamics | Identify isothermal, isobaric and isochoric sections of a PVT surface and discuss phase coexistence. |
| Astronomy | Compare the armillary sphere, astrolabe and celestial globe as historical representations of the sky. |
| Mathematics | Investigate the symmetry of regular polyhedra and connect historical area tablets to modern geometrical reasoning. |
| History and art | Observe iconography, materials and composition, then contextualize the digital artefact using historical sources. |
| Biology and chemistry | Explore cranial anatomy or discuss the history of penicillin in the context of scientific discovery. |
| Music and physics | Relate the structure of the cello to the physical principles of vibrating strings and resonant bodies. |

These activities are teaching suggestions, not automatically generated tasks or
assessment features of the application.

### Scientific interpretation

For example, the electric dipole and quadrupole experiences can be used to
introduce the electrostatic field of a distribution of point charges:

$$
\mathbf{E}(\mathbf{r}) =
\frac{1}{4\pi\varepsilon_0}
\sum_{i=1}^{N} q_i
\frac{\mathbf{r}-\mathbf{r}_i}{|\mathbf{r}-\mathbf{r}_i|^3}.
$$

Students can discuss the geometry, symmetry and superposition of the field.
The current viewers load pre-existing glTF geometry and animations; they do
not expose a numerical solver for arbitrary charge configurations. The equation
is provided as a teaching reference, not as a claim about a real-time simulation
implemented by the HTML pages.

Likewise, digital representations of historical artefacts should be used with
appropriate source criticism. Their accuracy, scale, provenance and any
reconstruction assumptions depend on the underlying model and its creator.

---

## How to use

1. Open an experience using a link in the catalogue.
2. Allow camera access if requested. On compatible mobile devices, use the
   **Consentire** button to grant motion-sensor access when prompted.
3. Rotate the model using a mouse drag or a single-finger drag.
4. Zoom with the mouse wheel or a two-finger pinch.
5. Translate the model with a right-button drag or two-finger movement where
   supported by the selected viewer.
6. Use **Avvia Animazione** / **Ferma Animazione** to start or stop animation or
   automatic rotation.
7. Use **Riproduci Audio** / **Interrompi Audio** where an audio file is present.

The exact interaction behaviour and scaling limits vary between pages.
The interface is primarily in Italian.

### System requirements

- A modern browser with WebGL support and hardware acceleration enabled where possible.
- A camera for the augmented reality background.
- A secure context (HTTPS, or localhost for development) for camera access.
- Compatible device sensors and permission settings where motion access is requested.
- Sufficient graphics memory and network bandwidth for high-resolution models and textures.

No native mobile application or browser extension is required by the source
pages. The experience may nevertheless vary across browsers and devices.

---

## Technology and architecture

| Component | Role |
|---|---|
| HTML5, CSS and JavaScript | Standalone application pages, controls and interaction logic |
| [A-Frame](https://aframe.io/) | Declarative 3D scene construction and WebGL rendering |
| [AR.js](https://github.com/AR-js-org/AR.js) | Camera-based augmented reality integration |
| [Three.js](https://threejs.org/) | Underlying 3D graphics and geometric transformations through A-Frame |
| [aframe-extras](https://github.com/c-frame/aframe-extras) | Animation mixer; pages reference release 6.1.1 from jsDelivr |
| [glTF 2.0](https://www.khronos.org/gltf/) | Three-dimensional geometry, materials, textures and animations |
| HTML Audio | Playback of accompanying MP3 resources |
| GitHub Pages | Static Web hosting |

The application uses local copies of A-Frame, AR.js and gesture scripts.
`aframe-extras` is currently loaded from an external CDN. The collection does
not have a fully offline dependency configuration as published.

### Repository structure

```text
DidatticaAumentata/
├── index.html                    # Searchable project homepage
├── README.md                     # This documentation
├── biotsavart.html               # Individual experience entry points
├── dipolo.html
├── quadrupolo.html
├── localuniverse.html
├── vasogreco.html
├── ...                           # Other standalone HTML pages
├── libs/
│   ├── aframe-master.min.js
│   ├── aframe-master.min.js.map
│   ├── aframe-ar.js
│   ├── AR.js
│   ├── gesture-detector.js
│   └── gesture-handler.js
└── models/
    ├── dipolo/
    │   ├── dipolo_elettrico_animato.gltf
    │   ├── ...
    │   └── background.mp3
    ├── armillary_sphere/
    │   ├── scene.gltf
    │   ├── ...
    │   ├── background.mp3
    │   └── license.txt
    └── ...                       # Model-specific asset directories
```

A glTF file can reference external binary buffers and texture images. Preserve
the entire corresponding asset directory when copying or deploying a scene.
Some models use filenames other than `scene.gltf`; the HTML page specifies the
actual model entry point.

### Local development

If the project directory is already available locally, open a terminal in
`DidatticaAumentata/` and run:

```bash
python3 -m http.server 8000
```

Then open the catalogue or an individual experience, for example:

```text
http://localhost:8000/
http://localhost:8000/dipolo.html
```

Serving the directory over HTTP on localhost is preferable to opening the HTML
files through `file://`, which may cause browser restrictions when loading glTF
buffers, textures and camera resources.

To obtain the directory without initially downloading the entire parent
repository, a sparse, blob-filtered checkout can be used:

```bash
git clone --depth 1 --filter=blob:none --sparse \
  https://github.com/pietrooliva/pietrooliva.github.io.git
cd pietrooliva.github.io
git sparse-checkout set DidatticaAumentata
cd DidatticaAumentata
python3 -m http.server 8000
```

The selected directory is itself substantial in size; allow sufficient disk
space and download time. These instructions describe a local copy for authorized
use. They do not grant redistribution rights for third-party content.

---

## Current implementation status and limitations

*Repository inventory reviewed on 12 December 2026; homepage added in the same update.*

| Item | Observed state |
|---|---|
| Individual experience entry points | 39, plus the central homepage |
| Model directories | 41 |
| Model asset volume | Approximately 858 MB (819 MiB), excluding libraries and HTML |
| Central launch page | Responsive, searchable catalogue with seven thematic areas |
| Rendering libraries | A-Frame and AR.js stored locally; aframe-extras loaded from CDN |
| Audio references | Present in all 39 HTML pages; three referenced MP3 files absent |
| Model attribution | Asset-specific license notices available for many, but not all, models |
| Automated compatibility tests | Not established by this source review |

### Known issues

- `PTV.html`, `biotsavart.html` and `vasogreco.html` reference `background.mp3`
  files that are absent from their respective model directories (`ptv`, `filo`,
  `vaso`). Audio playback for these pages cannot be expected to work as written.
- `models/fraunhofer/` and `models/stradivari_1737/` are present, but none of the
  39 current HTML entry points references them directly. They are not listed as
  launchable experiences. Their documented subjects are Fraunhofer's refractor
  in Tartu Old Observatory (Muinsuskaitseamet, [CC BY-SA 4.0](models/fraunhofer/license.txt))
  and an original Stradivari from 1737 (Gianpaolo Coro, CC BY 4.0, according to
  the [embedded glTF metadata](models/stradivari_1737/scene.gltf)).
- Initial model fitting, zoom limits and gesture handling differ between
  generations of viewers. The newer `fit-to-screen` implementation appears in
  the electric dipole, electric quadrupole, Biot–Savart and Greek vessel pages.
- Large model assets may lead to long initial loading times and substantial
  bandwidth use. The parent GitHub Pages site has already received a deployment
  size warning; asset optimization is advisable before substantial expansion.
- The current pages rely on an external CDN for one JavaScript dependency.
  A fully offline configuration would require a local, properly licensed copy
  of that dependency and a review of all resource references.
- The object identity of `yale.html`, provenance of several models, audio
  rights and redistribution conditions for the astronomical quintant need
  further documentation.

The inventory is based on the repository tree, HTML source, selected glTF
metadata and accompanying model notices. It is not a full browser test or a
legal clearance of every asset. The catalogue does not guarantee that each
experience is currently accessible on every device.

---

## Licensing, attribution and third-party content

### Original application code

The project is publicly accessible on GitHub. However, no project-specific
`LICENSE` file was present in `DidatticaAumentata/` at the time of review.
Public access to source code is not equivalent to an open-source license.
A software license for the original application code should be selected and
published by the relevant rights holders before unrestricted reuse is offered.

The title pages of `bosch.html`, `coin.html` and `coptic.html` credit L. Lembo
and P. Oliva. Any licensing decision should respect the contributions and
rights of all authors.

### Three-dimensional models and media

Many models originate from independent artists, museums, researchers and
institutional digitization projects. They retain their respective licenses.
The catalogue above links to the original attribution notices where present.
Those notices contain source URLs, model titles, author names and license terms.
Additional attribution may be embedded in the glTF `asset.extras` metadata.

The collection contains, among other terms, CC0 1.0, CC BY 4.0, CC BY-SA 4.0,
CC BY-NC 4.0, CC BY-NC-SA 4.0 and CC BY-NC-ND 4.0. These terms are not
interchangeable. NonCommercial, ShareAlike and NoDerivatives restrictions must
be respected when applicable. In particular, the human skull model carries a
NoDerivatives restriction, and the astronomical quintant has copyright-only
metadata rather than an identified Creative Commons grant.

The absence of a license notice is not evidence that an asset is freely
redistributable. Audio recordings, textures, photographs and modified model
files may have separate rights. The presence of a model in this public
repository does not establish that all rights for its redistribution have
been cleared.

Before further redistribution or relicensing, confirm the applicable rights,
retain the original attribution notices, document modifications where required
and obtain any necessary permissions. The same applies to the bundled
third-party JavaScript libraries, whose upstream notices and license terms
must be preserved.

**No blanket license is asserted for the complete collection.**

For the Creative Commons license texts, see [Creative Commons licenses](https://creativecommons.org/share-your-work/cclicenses/).

---

## Proposed roadmap

The following are proposed improvements, not features already implemented:

- A shared viewer component to reduce duplicated HTML and JavaScript.
- Consistent automatic framing, interaction controls and resource error handling.
- Conditional audio and animation controls based on asset availability.
- A complete per-asset provenance and licensing manifest, including audio.
- Optimization of meshes, textures and loading performance while respecting asset licenses.
- A fully local dependency configuration for offline classroom use.
- Accessibility improvements, including keyboard interaction, textual descriptions and audio transcripts where rights permit.
- Cross-browser and mobile-device testing.
- Optional learning objectives and teacher-guided activity sheets for individual experiences.

---

## Acknowledgements

The project brings together Web-based graphics technologies and digital
resources created by a broad community of developers, artists, museums and
researchers. Particular acknowledgement is due to the contributors identified
in the catalogue and to the A-Frame, AR.js, Three.js, aframe-extras and glTF
communities.

The original model notices are retained in the corresponding asset directories
where available. Their authors and institutions should be credited whenever
their models are reused or presented, in accordance with the applicable terms.

## Author and related projects

**Prof. Pietro Oliva, Ph.D.**  
Physics and astrophysics · Scientific education · Digital learning environments

- [GitHub profile](https://github.com/pietrooliva)
- [Project source](https://github.com/pietrooliva/pietrooliva.github.io/tree/main/DidatticaAumentata)
- [Molecular Laboratory 3D](https://pietrooliva.github.io/Molecular-Laboratory-3D/) — a complementary browser-based environment for molecular visualization, crystallography and structural biology.

For questions, corrections, suggestions and attribution updates, please use the
project's GitHub repository or contact the project author.

---

*Didattica Aumentata — interactive 3D learning across science and the humanities.*
