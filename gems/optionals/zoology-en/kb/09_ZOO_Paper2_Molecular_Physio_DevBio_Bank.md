# 09 — Paper II Bank: Molecular Genetics, Evolution, Biochemistry, Physiology & Dev Bio

## 1. Cell Biology, Molecular Genetics & Evolution
- **Cell Signalling:**
  - *GPCR:* Ligand -> $\alpha_s$-GTP activates Adenylyl Cyclase -> cAMP -> PKA phosphorylates CREB; or $\alpha_q$ -> PLC-$\beta$ -> $PIP_2 \to IP_3$ ($ER\ Ca^{2+}$ release) + $DAG$ (PKC).
  - *RTK:* Ligand dimerization -> cross-autophosphorylation -> GRB2-SOS -> Ras-GTP -> Raf -> MEK -> ERK -> nuclear transcription.
- **Prokaryotic Operons:**
  - *Lac Operon:* Negative inducible (`lacI` repressor binds `O`; **allolactose** induces conformational release) + Positive control (**CAP–cAMP** binds upstream of promoter when glucose is absent). Structural genes: `lacZ` ($\beta$-galactosidase), `lacY` (permease), `lacA` (transacetylase).
  - *Trp Operon:* Repressible (`trpR` aporepressor + **tryptophan corepressor**); **Attenuation** in leader `trpL` (`14`-aa peptide with `2` tandem Trp codons): low Trp stalls ribosome at `1`, forming **`2-3` antiterminator** (read-through); high Trp allows rapid translation through `1-2`, forming **`3-4` rho-independent terminator** hairpin.
- **DNA Replication & Repair:** Helicase (`DnaB`), SSB, Primase (`DnaG`), DNA Pol III (`5'->3'` synthesis, `3'->5'` exonuclease proofreading), Pol I (removes RNA primers), Ligase; **BER** (small base damage, glycosylase), **NER** (bulky thymine dimers, XP complex), **MMR** (MutS/MutL/MutH), **HR vs NHEJ** (DSBs).
- **CRISPR-Cas9:** Synthetic `sgRNA` (`crRNA + tracrRNA`) + `Cas9` endonuclease recognizes `5'-NGG-3'` **PAM** -> HNH cleaves target strand, RuvC cleaves non-target strand -> blunt DSB repaired by error-prone **NHEJ** (knockout) or template-guided **HDR** (precise knock-in).
- **Population Genetics:** **Hardy–Weinberg** $p^2 + 2pq + q^2 = 1$; Selection against recessive ($\Delta q = \frac{-spq^2}{1 - sq^2}$); Genetic drift variance $\sigma^2 = \frac{pq}{2N_e}$; **Kimura's Neutral Theory** ($k = \mu$, molecular clock).

---

## 2. Biochemistry & Mammalian Physiology
- **Enzyme Kinetics:** $V_0 = \frac{V_{max}[S]}{K_m + [S]}$; Lineweaver–Burk ($1/V_0$ vs $1/[S]$). **Competitive:** apparent $K_m \uparrow$, $V_{max}$ unchanged; **Non-competitive:** $K_m$ unchanged, $V_{max} \downarrow$; **Uncompetitive:** both $K_m \downarrow$ and $V_{max} \downarrow$ (parallel lines).
- **Oxidative Phosphorylation:** Inner mitochondrial membrane Complexes `I` (`NADH dehydrogenase`, `4 H+`), `II` (`Succinate dehydrogenase`, `0 H+`), `III` (`Cytochrome bc1`, `4 H+`), `IV` (`Cytochrome c oxidase`, `2 H+`, inhibited by `CN-, CO, N3-`). Proton-motive force ($\Delta p$) drives $F_0F_1$ ATP synthase (`~2.5 ATP/NADH`, `~1.5 ATP/FADH2`). **DNP / UCP1 (thermogenin)** uncouple oxidation from phosphorylation, dissipating $\Delta p$ as heat.
- **Respiration & Circulation:** Bohr shift ($\uparrow pCO_2, \downarrow pH, \uparrow 2,3\text{-BPG}, \uparrow T$ shifts Hb-$O_2$ curve right, offloading $O_2$); Haldane effect (deoxygenated Hb binds more $CO_2/H^+$); Chloride shift (Hamburger phenomenon via Band-3 `AE1` exchanger).
- **Renal Counter-Current:** Descending Loop of Henle (thin, `AQP1`, $H_2O$-permeable) vs. Thick Ascending Limb (impermeable to $H_2O$, active **`NKCC2`** $Na^+/K^+/2Cl^-$ cotransporter creates `~1200 mOsm/L` medullary hyperosmolarity). **Vasa recta** counter-current exchanger preserves gradient; **ADH (vasopressin)** inserts **`AQP2`** into collecting duct via $V_2$-cAMP.
- **Muscle & Nerve:** Action potential: resting `-70 mV` (`Na+/K+ ATPase`), threshold `-55 mV`, `NaV` opening (`+30 mV`), `KV` efflux hyperpolarization. **Sliding filament:** Sarcoplasmic reticulum `Ca2+` binds **Troponin-C** -> shifts tropomyosin -> exposes actin myosin-binding site -> ATP hydrolysis cocks myosin head -> `Pi` release triggers power stroke -> fresh ATP detaches cross-bridge.

---

## 3. Developmental Biology
- **Fertilization:** Capacitation (cholesterol efflux, hyperactivation) -> ZP3 binding -> **Acrosome reaction** (hyaluronidase/acrosin) -> Fast electrical block ($Na^+$ depolarization) -> Slow **cortical reaction** (`Ca2+` wave exocytoses cortical granules hardening ZP2/ZP3).
- **Spemann–Mangold Organizer & Neural Induction:** Dorsal lip of blastopore (induced by Nieuwkoop centre nuclear **$\beta$-catenin** + *VegT* -> *Nodal/Goosecoid*) secretes **Chordin, Noggin, and Follistatin**, which bind and inhibit ventralizing **`BMP4`** in overlying ectoderm -> default neural plate fate.
- **Hox Genes:** Homeodomain (`60`-aa helix-turn-helix) transcription factors arranged in `4` vertebrate clusters (`HoxA–D`) exhibiting **`3' -> 5'` spatial and temporal colinearity** along the anterior–posterior axis (anterior genes expressed earlier and more anteriorly).
- **Placenta & Reproductive Tech:** Epitheliochorial (pig/horse), endotheliochorial (carnivores), hemochorial (human/rodents); IVF/ICSI, **SCNT** (nuclear reprogramming), Yamanaka **iPSCs** (`Oct4, Sox2, Klf4, c-Myc`).
