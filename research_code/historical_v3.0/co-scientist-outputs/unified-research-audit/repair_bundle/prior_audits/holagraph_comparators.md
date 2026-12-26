# Holagraph Slabs: comparator matrix and research positioning

**Target paper:** David E. Blackwell, *Holagraph Slabs: Engineering the Geometry of Empty Space* (27 March 2026), DOI [10.5281/zenodo.19261796](https://doi.org/10.5281/zenodo.19261796). **Evidence cutoff / access:** 17 November 2026.

## Bottom line

The paper is a conceptual emitter-array and feedback proposal, not a reported prototype. Its most defensible direction is a calibrated, reproducible structured-light interface with a specified viewing mechanism. A hybrid optical–acoustic interface is another plausible direction, but simultaneous visual–tactile output and modular holographic tiling already have experimental precedents.

The matrix contains **22 experimental setups from 20 distinct peer-reviewed publications**, plus two Holagraph target rows. Fairy Lights A/B and Williams 2013 fiber/CO₂ are separate physical configurations, not independent studies. The workbook, CSV and figure use identical IDs.

**Not established by the paper:** an arbitrary-angle visible sheet formed solely by an intensity isosurface in otherwise empty space, or a hand-pressure-bearing optical barrier at 10–20 kW. The latter does not follow from its own single-reflection force model at useful hand-load scales.

## 1. Inferred system and comparison dimensions

Paper pp.2–4, §§3–7 define emitter superposition E(r), an intensity isosurface |E|²=I₀, a first-order feedback recurrence, and nominal power / thermal budgets:

- **T01 — Media target:** I≈1000 W/m² over A=0.01 m², nominal optical power 10 W; electrical power 30–150 W. Section 7 gives a broader optical range of 10–20 W.
- **T02 — Reinforced target:** I≈2×10⁶ W/m² over the same area, nominal optical power 20 kW, with pressure p=2I/c. Section 7 gives 10–20 kW.

A square tile would have 100 mm sides; the paper specifies area, not an aperture shape. It does **not** supply emitter count or pitch, wavelength, polarization, aperture layout, calibrated amplitude units, surface thickness, viewing zone, measured resolution or latency, measured stiffness / force, or an experimental validation protocol. These are missing specifications, not zero-performance results.

The inferred comparison dimensions are:

| Dimension | Why it matters here | Matrix representation |
|---|---|---|
| Mechanism / material dependence | A cavity, particle, plasma and reconstructed image have different boundary and viewing conditions | family, mechanism, notes |
| Spatial geometry | The proposal spans nanoscale inspiration to macroscopic tile claims | feature_mm + feature_kind; span_mm + span_kind |
| Power | Optical output, incident power and electrical input are not interchangeable | optical_W + power_basis; electrical_W |
| Timing / addressability | Interference control does not by itself specify image refresh or tactile bandwidth | carrier, repetition, frame, update and voxel-rate fields |
| Viewing / interaction | An intensity contour is not yet a source-to-eye or skin-force model | view angle; capability codes; mechanism |
| Force | Particle manipulation, tactile sensation and static hand support are distinct | force_N + force_basis; direct photon-force capability |
| Evidence / calibration | A proposal must not be plotted as a measured setup | status; source access; original parameters; source locator |

Nanoscale cavities and optical-force metrology are mechanism comparators, not competing finished displays. Their inclusion prevents a comparison restricted to products that only look similar.

## 2. Normalization and evidence rules

All extracted lengths are normalized to **mm**, optical powers to **W**, forces to **N**, temporal frequencies to **Hz** and point throughput to **voxels/s**. Optical wavelength remains **nm**, pulse energy **µJ**, pulse duration **fs**. The editable workbook links normalized columns to original numbers and units in its Raw sheet. The CSV is a fixed snapshot.

1. **Preserve feature meaning.** Cavity / particle diameters, sheet separation, DMD pixel pitch and acoustic focal width are not a common resolution metric. Likewise, array gap, mirror diameter, chip aperture, actual draw extent and panel diagonal are not equivalent display areas. They are explicitly typed, not ranked on a misleading shared axis.
2. **Preserve timing meaning.** Acoustic carrier, laser repetition, binary pattern rate, whole-image refresh, camera frame rate and tactile vibration bandwidth remain separate. The `update_kind` field explains generic update-rate entries. In particular, 200,000 dots/s is not 200,000 video frames/s; 2880 slices/s is not 2880 volumes/s.
3. **Preserve power basis.** A source specification, incident beam exposure and proposal budget are distinct. No cross-family efficiency leaderboard or missing irradiance is calculated. Holagraph’s P=IA is a nominal budget, not a measured power-delivery efficiency; real apertures and oblique beams need Poynting-flux accounting.
4. **Preserve force coupling.** Skin output, particle trap force, a sensor’s resolution and its range are different. Only the first two verified extracted quantities enter `force_N`. Sensor resolution and range are not treated as delivered forces.
5. **Keep unknowns unknown.** NR / blank numeric cells mean not verified in the accessed source. They can reflect paywalls or limited abstract coverage, not necessarily an omission from the complete publication. No imputation or zero-filling is used.

This is a representative mechanism-based comparison, **not a systematic review or exhaustive priority search**. Search families were Mie-void light–matter enhancement; optical phased arrays and light sheets; particle / plasma / holographic volumetric displays; acoustic haptics and levitation; and radiation-pressure metrology. All comparator publications predate the access cutoff. No empty matrix cell justifies a global first-in-field claim.

CiteRight report 1887910 seeded Smalley, Hirayama, Ochiai, Carter and Ashkin. Their matches were checked against source content. Carter and Ashkin had low relevance scores for the broad combined query but directly match ultrasound haptics and optical levitation, respectively. Other rows were checked against primary publisher text, extended captions or author manuscripts. Source access and extraction locations are listed per row. The supplied Holagraph paper has no scholarly reference list.

## 3. Positioning figure

![Capability evidence map and photon-momentum calculation](positioning_figure.png)

**Panel A** is an evidence map, not a subjective score. Blue means demonstrated in the accessed setup; grey means not established / not applicable, rather than impossible in principle. Amber question marks are unvalidated Holagraph target claims. The scope of each capability is deliberately limited:

- **Programmable field / traps** includes wavefront and trap control, not necessarily a phase-only SLM. Sun’s 4096-emitter fixed array is not conflated with its separate 64-emitter tunable demonstrator.
- **No diffuser at image location** includes scattered light from particles, emission from plasma, and observer-directed holographic reconstruction. It does not mean absence of matter or source optics everywhere.
- **Noncontact human tactile output** excludes FlexiVol’s physical strip contact. Fairy Lights A’s plasma feedback is not photon radiation pressure and is not transferred to System B.
- **Direct photon force** excludes acoustic force and photophoresis. The ≥1 N column is a static noncontact optical-load reference, not any tactile detection threshold.
- **S22 visibility** is conservatively unestablished: geometric optical sheets and 3D reconstruction are supported by the accessible abstract / extended caption, but arbitrary-angle naked-eye observer coupling is not verified there.

**Panel B** is a single-pass dimensional calculation, not measured Holagraph performance or a safety envelope. The 16 mN acoustic line is only a reference force; it does not assign an optical power to the ultrasound device. NIST experiments support the relevant momentum scaling but are not plotted as newly extracted force datapoints.

## 4. Physics audit that changes the positioning

### Visibility must be specified separately from field intensity

Paper p.2 identifies the visible surface as “I(r)=|E(r)|²=I₀”. That defines a mathematical intensity contour. The scalar superposition does not specify how a viewer receives a visible image, or how its apparent surface is maintained across observer positions.

S03–S04 scatter RGB light from particles. S05–S07 generate emission in air / Xe; S07 re-images it. S19–S21 reconstruct wavefronts for viewers without requiring a material diffuser at every apparent image point. S22 is a close geometric light-sheet precedent. Therefore, the correction is **not** that every visible aerial image requires a solid screen. The paper needs a source-to-eye model, including view zones / occlusion, before its claim “Media mode is buildable today” (p.3) is established.

S01’s Mie void has material boundaries and an emitting WS₂ monolayer. Its enhancement ratios are relative to off-resonant cavities, not a force or power multiplier for a room-scale empty-space field. Scaling the geometry does not preserve the original boundary-value problem automatically.

### The stated optical power does not support a hand-load claim

The paper uses p=2I/c. Under single ideal normal reflection, a target intercepting optical power P receives at most F=2P/c. With c=299,792,458 m/s:

| Quantity | Calculated value | Interpretation |
|---|---:|---|
| Media, 10 W: ideal total force | 6.67×10⁻⁸ N = 66.7 nN | Not a pressure-bearing wall |
| Reinforced, 20 kW: ideal total force | 1.334×10⁻⁴ N = 0.133 mN | Optimistic intercepted tile force |
| Pressure at 2×10⁶ W/m² | 0.01334 Pa | Ideal reflective target |
| Analyst reference, 1 N over 0.01 m² | 100 Pa | Paper does not specify numerical hand force |
| Optical power for 1 N | ≈150 MW | Single ideal reflection |
| Required multiplier over 20 kW | ≈7495 | About 3.87 orders of magnitude |
| Photon-power equivalent of S11’s 16 mN | ≈2.40 MW | **Not** S11’s actual acoustic input power |

A bare hand is not a perfect mirror, and light does not stop propagating at an intensity contour. An optical intensity sheet is not a self-supporting material membrane. Feedback cannot supply missing net momentum. Resonant multipass buildup, mechanical support or another force carrier would require a different specified architecture and a new load / safety analysis; none is established in the paper. This audit does not claim that all cavity-optomechanical architectures obey the same source-power limit.

S16–S18 are useful checks: hundreds of watts to tens of kilowatts are measured through small mirror forces. S17’s actual high-power exposure was 92 kW, not its source’s 100 kW nameplate. S18 is a **2017** publication despite a 2016 date on its NIST landing page; the published PDF fixes the year.

### Calibration and control remain open

The emitter amplitudes Aₙ have no specified radiometric units or measurement plane, so Pinst=ΣAₙ² is not yet a calibrated optical-power budget. Vector polarization and finite-aperture constraints are also unspecified.

The recurrence Sₙ(t+Δt)=Sₙ(t)+α(Sₙ,target−Sₙ(t)) is an error-relaxation form, not demonstrated phase stabilization: the sensor observable, command mapping and latency are undefined. In the thermal update on p.4, physical power / heat-capacity units would require a Δt factor; alternatively the coefficients must be defined as per-step quantities. These are testable modelling gaps, not evidence of successful stabilization.

## 5. Gaps the setup could fill — conditional and prioritized

| Priority | Defensible opportunity | Existing baseline | Evidence to add |
|---|---|---|---|
| 1 | Reproducible closed-loop control of a specified 100 cm² structured-light region | S02 phased arrays; S22 light sheets; S09 dynamics-aware trajectories | A calibrated command-to-field map, sheet thickness and position error, intensity uniformity, sidelobe / crosstalk maps, drift and disturbance recovery versus open-loop synthesis. The area is a proposed benchmark, not demonstrated scalability. |
| 2 | Modular optical–haptic co-registration with an explicit viewing mechanism | S08 visual+tactile+audio; S12 ultrasound touch; S21 holographic tiling | Visual-to-tactile spatial error and latency across view positions; channel interference and perceptual evaluation. A separate acoustic force carrier is a change from the same-light pressure claim, not validation of it. |
| 3 | Open, repairable calibration and benchmark hardware | Paper’s stated goals; S08 publicly linked control code | Versioned BOM, alignment / calibration procedures, recorded command-response datasets, firmware and independent replication. This comparison does not show that all competitors are closed. |
| 4 | Calibrated low-force optical validation on material targets | S15 levitation; S16–S18 force metrology | A specified force target and uncertainty budget; thermal and air-current controls on instrumented non-human targets. This tests the model, not hand support at 20 kW. |

**Do not claim these as empty areas:** first free-space display; first programmable light-sheet geometry; first combined visual–tactile interface; first tiled holographic display; or useful hand-load support at the paper’s optical power. The first four have direct precedents in the matrix; the last lacks a supporting budget.

## 6. Minimal discriminating study

1. Specify a finite-aperture, physically normalized optical forward model with wavelength / polarization and the chosen viewing mechanism. Establish field and image quality before touch claims.
2. Compare open-loop synthesis with measured-feedback control at the same optical input and target geometry. Report intensity coefficient of variation, RMS surface-position error, thickness, sidelobes, drift and recovery after a defined perturbation.
3. If touch is required, specify the acoustic or material force carrier explicitly. Compare registration and task performance with an S08/S12-style baseline; account separately for optical, acoustic and wall-plug power.
4. Validate photon-force predictions only on calibrated non-human targets, with uncertainty and thermal controls. Do not use human exposure as a test of the proposed 20 kW reinforced mode.

**Recommended positioning sentence:** “Holagraph Slabs is a proposed framework for calibrated emitter-array synthesis of optical surface geometries; its experimental opportunity is to establish reproducible field control and interface registration under explicit visibility and force constraints.”

## 7. Compact comparison matrix

The workbook contains the full matrix, editable raw values, per-cell source comments, a source register, a data dictionary and the force audit. The compact table below is for navigation, not a common-axis ranking. Source labels identify external literature rather than implying that these papers came from the researcher’s library.

| ID | Setup | Selected normalized parameters (meaning retained) |
|---|---|---|
| S01 | Lu: WS2 / Mie void (2026) | 0.00173 mm cavity diameter (twice experimental radius) |
| S02 | Sun: fixed optical phased array (2013) | 0.576 mm chip aperture width, not image extent |
| S03 | Smalley: optical trap display (2018) | 0.01 mm image-point / particle scale; 10 Hz frame value; see qualifier in workbook |
| S04 | Rogers: OTD virtual backdrop (2021) | 0.01 mm estimated cellulose particle diameter; 9.2 mm actual horizontal draw extent; z unused; 12 Hz frame value; see qualifier in workbook |
| S05 | Ochiai: Fairy Lights A (2016) | 10 mm equivalent side of reported up-to-1cm3 workspace; 2 W optical (source setup specification, not delivered target power) |
| S06 | Ochiai: Fairy Lights B (2016) | 10 mm paper-level up-to-1cm3 workspace; not separately certified b volume; 10 W optical (source specification) |
| S07 | Kumagai: Xe / re-imaged plasma (2021) | 30 mm xe cell diameter, not verified image width; 7 W optical (maximum source output; actual graphic pulses117–271uj) |
| S08 | Hirayama: MATD (2019) | 2 mm display particle diameter; 234 mm array gap, not usable image width |
| S09 | Paneva: OptiTrap (2022) | 10 Hz frame value; see qualifier in workbook; 4.2e-05 N (vertical particle force inferred from speed tests, not hand force) |
| S10 | Bouzbib: FlexiVol (VX1) (2025) | 20 mm elastic strip width, not voxel resolution; 80 mm maximum volume height; 15 Hz frame value; see qualifier in workbook |
| S11 | Hoshi: airborne ultrasound touch (2010) | 20 mm acoustic focal diameter; 0.016 N (reported dc focal output, not full-tile static hand support) |
| S12 | Carter: UltraHaptics (2013) | 200 mm array long dimension inferred from20 touching10mm emitters; 40000 Hz acoustic carrier |
| S13 | Marzo: single-sided acoustic traps (2015) | 0.6 mm minimum particle diameter (range0.6–3.1mm); 40 mm reported z translation range; 40000 Hz acoustic carrier |
| S14 | Marzo: multiparticle HAT (2019) | 1 mm particle diameter lower end (1–3mm); 230 mm opposed-array gap; 40000 Hz acoustic carrier |
| S15 | Ashkin: optical levitation (1971) | 0.02 mm approximate glass sphere diameter; 0.25 W optical (approximate cw beam power from abstract) |
| S16 | Williams: 530W fiber / scale (2013) | 25 mm mirror diameter; 530 W optical (incident optical beam power) |
| S17 | Williams: 92kW CO2 / scale (2013) | 200 mm mirror diameter; beam diameter100mm; 92000 W optical (actual exposure, not100kw nameplate) |
| S18 | Williams: portable RPPM (2017) | 76 mm mirror diameter; 10000 W optical (upper validated optical power;range1–10kw) |
| S19 | Wakunami: see-through HOE (2016) | 73.6 mm holographic screen width |
| S20 | An: slim holographic video (2020) | 256.54 mm slm diagonal, not image width; 30 Hz frame value; see qualifier in workbook |
| S21 | Li: two tiled Holobricks (2022) | 0.0137 mm dmd pitch, not reconstructed voxel size; 24 Hz frame value; see qualifier in workbook |
| S22 | Dorrah: holographic light sheets (2023) | 0.468 mm minimum tested lateral sheet spacing, not resolution |

## Source register

- **S01 — Zhuoyuan Lu et al. (2026).** Light–matter interaction in van der Waals heterostructures with Mie voids. [10.1117/1.AP.8.2.026002](https://doi.org/10.1117/1.AP.8.2.026002). *External source: Primary author preprint + publisher metadata.* Checked: Author preprint pp.3,6,9; published record AP8(2),026002.

- **S02 — Jie Sun et al. (2013).** Large-scale nanophotonic phased array. [10.1038/nature11727](https://doi.org/10.1038/nature11727). *External source: Primary publisher abstract.* Checked: Publisher abstract; supplementary video description.

- **S03 — D. E. Smalley et al. (2018).** A photophoretic-trap volumetric display. [10.1038/nature25176](https://doi.org/10.1038/nature25176). *External source: CiteRight + primary publisher abstract.* Checked: Publisher abstract; supplementary video1.

- **S04 — Wesley Rogers and Daniel Smalley (2021).** Simulating virtual images in optical trap displays. [10.1038/s41598-021-86495-6](https://doi.org/10.1038/s41598-021-86495-6). *External source: Primary full text.* Checked: Theory; Experiment; Analysis.

- **S05, S06 — Yoichi Ochiai et al. (2016).** Fairy Lights in Femtoseconds: Aerial and Volumetric Graphics Rendered by Focused Femtosecond Laser Combined with Computational Holographic Fields. [10.1145/2850414](https://doi.org/10.1145/2850414). *External source: CiteRight + primary author preprint.* Checked: Author preprint abstract; §§3.5,4.2–4.3; Table2 p.6 (image checked).

- **S07 — Kota Kumagai, Shun Miura and Yoshio Hayasaki (2021).** Colour volumetric display based on holographic-laser-excited graphics using drawing space separation. [10.1038/s41598-021-02107-3](https://doi.org/10.1038/s41598-021-02107-3). *External source: Primary full text.* Checked: Experimental setup; Drawing volumetric graphics; Discussion; Fig.6.

- **S08 — Ryuji Hirayama et al. (2019).** A volumetric display for visual, tactile and audio presentation using acoustic trapping. [10.1038/s41586-019-1739-5](https://doi.org/10.1038/s41586-019-1739-5). *External source: CiteRight + primary abstract and extended captions.* Checked: Abstract; Extended Data1,3,7,9; supplementary videos2,5.

- **S09 — Viktorija Paneva et al. (2022).** OptiTrap: Optimal Trap Trajectories for Acoustic Levitation Displays. [10.1145/3517746](https://doi.org/10.1145/3517746). *External source: Primary author preprint.* Checked: Author preprint §4.1 p.5; §5.3 p.9.

- **S10 — Elodie Bouzbib et al. (2025).** FlexiVol: a Volumetric Display with an Elastic Diffuser to Enable Reach-Through Interaction. [10.1145/3706598.3714315](https://doi.org/10.1145/3706598.3714315). *External source: Primary author manuscript.* Checked: Author manuscript §§3.1–3.2 pp.4–5; §4.5 p.8.

- **S11 — Takayuki Hoshi, Masafumi Takahashi, Takayuki Iwamoto and Hiroyuki Shinoda (2010).** Noncontact Tactile Display Based on Radiation Pressure of Airborne Ultrasound. [10.1109/TOH.2010.4](https://doi.org/10.1109/TOH.2010.4). *External source: Primary abstract via search index; direct PubMed blocked.* Checked: Indexed original abstract; IEEE TOH3(3):155–165; PubMed27788070.

- **S12 — Tom Carter et al. (2013).** UltraHaptics: Multi-Point Mid-Air Haptic Feedback for Touch Surfaces. [10.1145/2501988.2502018](https://doi.org/10.1145/2501988.2502018). *External source: CiteRight + primary accepted manuscript.* Checked: Accepted manuscript Implementation pp.5–6; Discussion.

- **S13 — Asier Marzo et al. (2015).** Holographic acoustic elements for manipulation of levitated objects. [10.1038/ncomms9661](https://doi.org/10.1038/ncomms9661). *External source: Primary full text.* Checked: Results; Fig.2; Optimal single-beam acoustic traps.

- **S14 — Asier Marzo and Bruce W. Drinkwater (2019).** Holographic acoustic tweezers. [10.1073/pnas.1813047115](https://doi.org/10.1073/pnas.1813047115). *External source: Primary full text PMC6320506.* Checked: Main text; In-Plane Manipulation; Three-Dimensional Manipulation; Hardware.

- **S15 — A. Ashkin and J. M. Dziedzic (1971).** Optical Levitation by Radiation Pressure. [10.1063/1.1653919](https://doi.org/10.1063/1.1653919). *External source: CiteRight-verified original abstract only.* Checked: Original abstract in CiteRight report1887910.

- **S16, S17 — Paul A. Williams et al. (2013).** Use of radiation pressure for measurement of high-power laser emission. [10.1364/OL.38.004248](https://doi.org/10.1364/OL.38.004248). *External source: Primary full text.* Checked: Primary manuscript pp.1–3; setup and Fig.3 discussion.

- **S18 — Paul Williams et al. (2017).** Portable, high-accuracy, non-absorbing laser power measurement at kilowatt levels by means of radiation pressure. [10.1364/OE.25.004382](https://doi.org/10.1364/OE.25.004382). *External source: Primary full text.* Checked: Published PDF pp.1,3–6;Optics Express25(4),2017.

- **S19 — Koki Wakunami et al. (2016).** Projection-type see-through holographic three-dimensional display. [10.1038/ncomms12954](https://doi.org/10.1038/ncomms12954). *External source: Primary full text.* Checked: Design of DDHOE;Digital holographic projection;Holographic reconstruction.

- **S20 — Jungkwuen An et al. (2020).** Slim-panel holographic video display. [10.1038/s41467-020-19298-4](https://doi.org/10.1038/s41467-020-19298-4). *External source: Primary full text.* Checked: S-BLU architecture;Device implementation;Discussion.

- **S21 — Jin Li, Quinn Smithwick and Daping Chu (2022).** Holobricks: modular coarse integral holographic displays. [10.1038/s41377-022-00742-7](https://doi.org/10.1038/s41377-022-00742-7). *External source: Primary full text.* Checked: Abstract;Experimental setup;corrected publisher record.

- **S22 — Ahmed H. Dorrah et al. (2023).** Light sheets for continuous-depth holography and three-dimensional volumetric displays. [10.1038/s41566-023-01188-y](https://doi.org/10.1038/s41566-023-01188-y). *External source: Primary abstract+extended caption;main text paywalled.* Checked: Publisher abstract;Extended Data Fig.2.

- **T01, T02 — David E. Blackwell (2026).** Holagraph Slabs: Engineering the Geometry of Empty Space (Hillbilly Storm Chasers Research Division). [10.5281/zenodo.19261796](https://doi.org/10.5281/zenodo.19261796). *External source: Primary supplied DOI/PDF.* Checked: Paper pp.2–4,§§3–7.
