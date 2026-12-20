# 08 — Paper I Verified Constants, Equations & Classic Traps Bank

## Fundamental Constants (SI & Chemical Units)
- $R = 8.31446\text{ J K}^{-1}\text{mol}^{-1} = 0.082057\text{ L atm K}^{-1}\text{mol}^{-1}$ | $1\text{ L atm} = 101.325\text{ J}$ | $1\text{ cal} = 4.184\text{ J}$
- $F = 96485\text{ C mol}^{-1}$ | $\frac{2.303 RT}{F} = 0.05916\text{ V}$ at $298.15\text{ K}$ | $1\text{ eV} = 1.60218\times 10^{-19}\text{ J}$
- $h = 6.62607\times 10^{-34}\text{ J s}$ | $c = 2.99792\times 10^8\text{ m s}^{-1}$ | $m_e = 9.10938\times 10^{-31}\text{ kg}$ | $N_A = 6.02214\times 10^{23}\text{ mol}^{-1}$ | $k_B = 1.38065\times 10^{-23}\text{ J K}^{-1}$

---

## Core Verified Equations (`CHEM-P1`)
1. **Quantum Mechanics:**
   - 1D Box ($0 \le x \le L$): $\psi_n(x) = \sqrt{\frac{2}{L}}\sin\left(\frac{n\pi x}{L}\right)$, $E_n = \frac{n^2 h^2}{8mL^2}$ ($n=1,2,\dots$); radial nodes $= n - l - 1$, angular nodes $= l$, total nodes $= n - 1$.
2. **Solid State:**
   - Bragg's Law: $n\lambda = 2d_{hkl}\sin\theta$. Cubic spacing: $d_{hkl} = \frac{a}{\sqrt{h^2+k^2+l^2}}$.
   - Packing Efficiency: SC $52.4\%$ ($Z=1$), BCC $68.0\%$ ($Z=2$, $4r=\sqrt{3}a$), FCC/CCP $74.0\%$ ($Z=4$, $4r=\sqrt{2}a$).
3. **Thermodynamics & Phase Equilibria:**
   - Isothermal Ideal Gas: $\Delta U = 0, \Delta H = 0$, $\Delta S_{\text{sys}} = nR\ln\frac{V_2}{V_1}$, $\Delta G = -nRT\ln\frac{V_2}{V_1}$.
   - Reversible $q_{\text{rev}} = -w_{\text{rev}} = nRT\ln(V_2/V_1) \Rightarrow \Delta S_{\text{univ}} = 0$.
   - Irreversible against constant $P_{\text{ext}}$: $w_{\text{irr}} = -P_{\text{ext}}(V_2 - V_1)$, $q_{\text{irr}} = -w_{\text{irr}}$, $\Delta S_{\text{surr}} = -q_{\text{irr}}/T$, $\Delta S_{\text{univ}} = \Delta S_{\text{sys}} + \Delta S_{\text{surr}} > 0$.
   - Clausius-Clapeyron: $\ln\left(\frac{P_2}{P_1}\right) = -\frac{\Delta H_{\text{vap}}}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right)$.
   - Gibbs Phase Rule: $F = C - P + 2$ (reduced/condensed: $F' = C - P + 1$).
4. **Electrochemistry & Kinetics:**
   - Nernst: $E = E^\circ - \frac{RT}{nF}\ln Q = E^\circ - \frac{0.05916}{n}\log_{10} Q$ ($298\text{ K}$); $\Delta G^\circ = -nFE^\circ = -RT\ln K$.
   - Henderson-Hasselbalch: $\text{pH} = pK_a + \log_{10}\left(\frac{[\text{A}^-]}{[\text{HA}]}\right)$.
   - 2nd-Order ($A + A \to P$, rate $= k[A]^2$): $\frac{1}{[A]_t} - \frac{1}{[A]_0} = kt$, $t_{1/2} = \frac{1}{k[A]_0}$ (watch factor of $2$ if $-\frac{d[A]}{dt} = 2k[A]^2$!).
   - Michaelis-Menten: $v = \frac{V_{\max}[S]}{K_M + [S]}$, $K_M = \frac{k_{-1} + k_2}{k_1}$, $V_{\max} = k_{\text{cat}}[E]_0$; Lineweaver-Burk: $\frac{1}{v} = \frac{K_M}{V_{\max}}\frac{1}{[S]} + \frac{1}{V_{\max}}$.
5. **Coordination & Inorganic:**
   - Octahedral CFSE: $(-0.4\,n_{t2g} + 0.6\,n_{eg})\Delta_o + n_{\text{pair}} P$; $\Delta_t \approx \frac{4}{9}\Delta_o$; $\mu_s = \sqrt{n(n+2)}\text{ BM}$.
   - Spectrochemical Series: $\text{I}^- < \text{Br}^- < \text{Cl}^- < \text{F}^- < \text{OH}^- < \text{H}_2\text{O} < \text{NH}_3 < \text{en} < \text{bipy} < \text{CN}^- \approx \text{CO}$.

---

## Classic Paper I Traps to Catch
1. **$\text{N}_2$ vs $\text{O}_2$ MO crossover:** Below $\text{O}_2$ ($\text{B}_2, \text{C}_2, \text{N}_2$), $s$-$p$ mixing pushes $\sigma_{2p_z}$ ABOVE $\pi_{2p_{x,y}}$; $\text{B}_2$ is paramagnetic ($\pi_{2p}^1\pi_{2p}^1$).
2. **State vs Path confusion:** Writing $\Delta S_{\text{sys}} = q_{\text{irr}}/T$ instead of $q_{\text{rev}}/T$! ($\Delta S_{\text{sys}}$ is path-independent; only $\Delta S_{\text{surr}} = -q_{\text{actual}}/T$).
3. **Unit mismatch:** Plugging $\Delta H_{\text{vap}}$ in $\text{kJ mol}^{-1}$ directly with $R = 8.314\text{ J K}^{-1}\text{mol}^{-1}$, or $P\Delta V$ in $\text{L atm}$ without multiplying by $101.325\text{ J L}^{-1}\text{atm}^{-1}$.
4. **CFSE pairing energy:** Forgetting to subtract/account for $P$ in low-spin $d^6$ ($+2P$ relative to 0 pairs, or net $+2P$ vs free ion $d^6$ having 1 pair $\to$ net $+2P$ extra pairs; clarify basis!).
