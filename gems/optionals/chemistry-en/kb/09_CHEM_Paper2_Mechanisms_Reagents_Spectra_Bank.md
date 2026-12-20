# 09 — Paper II Verified Mechanisms, Pericyclic Rules & Spectra Bank

## 1. Woodward-Hoffmann Rules (`CHEM-P2` Sec A)
| Electron Count | Thermal ($\Delta$) | Photochemical ($h\nu$) | Examples |
| :--- | :--- | :--- | :--- |
| **$4n$ ($\text{e.g. } 4\pi$)** | **Electrocyclic:** Conrotatory<br>**Cycloaddition:** $[\pi 2_s + \pi 2_a]$ (rare) | **Electrocyclic:** Disrotatory<br>**Cycloaddition:** $[\pi 2_s + \pi 2_s]$ (allowed) | Butadiene $\rightleftharpoons$ cyclobutene; `[2+2]` alkene dimerization |
| **$4n+2$ ($\text{e.g. } 6\pi$)** | **Electrocyclic:** Disrotatory<br>**Cycloaddition:** $[\pi 4_s + \pi 2_s]$ (*endo* TS) | **Electrocyclic:** Conrotatory<br>**Cycloaddition:** Antarafacial (unfavored) | $(2E,4Z,6E)$-octa-2,4,6-triene $\to$ *cis* ($\Delta$) vs *trans* ($h\nu$); Diels-Alder |
| **Sigmatropic $[1,j]$ H** | $4n$: Antarafacial (`[1,3]-H` forbidden suprafacially)<br>$4n+2$: Suprafacial (`[1,5]-H` allowed) | Reversed | `[1,5]-H` shift in cyclopentadiene; `[3,3]` Cope/Claisen via chair TS |

---

## 2. Key Organic Mechanisms & Stereochemical Outcomes
- **$S_N2$ vs $S_N1$:** $S_N2$ = concerted bimolecular backside attack, pentacoordinate TS, $100\%$ Walden inversion, $1^\circ > 2^\circ \gg 3^\circ$, favored in polar aprotic solvents ($\text{DMSO, DMF, acetone}$). $S_N1$ = rate-determining $\text{C}-\text{X}$ ionization to planar $sp^2$ carbocation, racemization (often partial inversion via tight ion pair), $3^\circ > 2^\circ \gg 1^\circ$, favored in polar protic solvents ($\text{H}_2\text{O, EtOH}$).
- **Wittig vs HWE:**
  - *Unstabilized ylide* ($\text{Ph}_3\text{P=CHR}$) $\to$ puckered $[2+2]$ cycloaddition kinetic oxaphosphetane $\to$ **$(Z)$-alkene**.
  - *Stabilized ylide* ($\text{Ph}_3\text{P=CHCO}_2\text{Et}$) or *HWE phosphonate* ($\text{(RO)}_2\text{P(O)CH}^-\text{CO}_2\text{Et}$) $\to$ **$(E)$-alkene** (+ water-soluble dialkylphosphate byproduct in HWE).
- **Norrish Type I & II:** Both typically proceed via $n \to \pi^*$ ($S_1 \xrightarrow{\text{ISC}} T_1$). Type I = $\alpha$-cleavage (acyl + alkyl radical; favored by stable $3^\circ$/benzylic radical). Type II = intramolecular $\gamma$-H abstraction via 6-membered chair TS $\to$ 1,4-biradical $\to$ $\beta$-cleavage (alkene + methyl ketone) + Yang cyclobutanol.
- **Felkin-Anh vs Cram Chelation:** Felkin-Anh places electronegative/large $\alpha$-substituent perpendicular to $\text{C=O}$ ($\pi^*_{\text{C=O}} \leftrightarrow \sigma^*_{\text{C-X}}$ stabilization); Bürgi-Dunitz $107^\circ$ attack past $\text{H}$ gives *anti* diastereomer. Bidentate chelation ($\text{Mg}^{2+}, \text{Zn}^{2+}, \text{Ti}^{4+}$) locks $\text{C=O}$ & $\alpha$-$\text{OR}$ *syn* $\to$ attack from less hindered side gives *syn* diastereomer.

---

## 3. Polymers & Molecular Spectroscopy Reference
- **Carothers Equation:** $DP_n = \frac{1}{1-p}$ (stoichiometric $r=1$); $DP_n = \frac{1+r}{1+r-2rp}$ ($r = N_A/N_B \le 1$). At $p=0.99, r=1$: $DP_n = 100$. At $p=0.99, r=0.98$: $DP_n = \frac{1.98}{1.98 - 1.9404} = 50.0$.
- **IR Diagnostic Bands ($\text{cm}^{-1}$):** Aliphatic ketone $\text{C=O}$ $\sim 1715$; **conjugated aryl/$\alpha,\beta$-unsat ketone** $\sim 1685\text{–}1690$ (single-bond resonance weakens $\text{C=O}$); ester $\sim 1735$; amide $\sim 1650\text{–}1680$; broad $\text{O-H}$ $3200\text{–}3600$; $\text{C}\equiv\text{N}$ $\sim 2250$.
- **$^1\text{H}$ NMR $\delta$ (ppm):** Alkane $0.8\text{–}1.5$; $\text{CH}_3\text{C=O}$ $2.1$; $\text{CH}_2\text{C=O}$ $2.3\text{–}3.0$; $\text{OCH}_3$ $3.7\text{–}4.0$; alkene $4.5\text{–}6.5$; **aryl $\text{H}$** $6.5\text{–}8.2$ (*ortho* to $\text{C=O}$ deshielded $\sim 7.9\text{–}8.0$); aldehyde $9.5\text{–}10.2$; $\text{RCOOH}$ $10\text{–}12$.
- **MS Fragmentation:** Aromatic ketones ($\text{ArCOCH}_2\text{CH}_3$) give $\alpha$-cleavage acylium base peak $\text{ArC}\equiv\text{O}^+$ ($m/z\ 105$) followed by $-\text{CO}$ loss to $\text{C}_6\text{H}_5^+$ ($m/z\ 77$).

---

## Classic Paper II Traps to Catch
1. Inverting $4n$ vs $4n+2$ conrotatory/disrotatory rules or omitting $\Delta$ vs $h\nu$ switch.
2. Assigning $(R)/(S)$ using lowest-priority group in front WITHOUT reversing result.
3. Missing **conjugation lowering** of $\nu_{\text{C=O}}$ or forgetting $\text{DBE} = C + 1 - (H+X-N)/2$.
