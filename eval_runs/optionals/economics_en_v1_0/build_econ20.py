"""Build the 20-question Economics Optional Paper I & II test suite (`EC01`-`EC20`)."""

from __future__ import annotations

import json
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent

ITEMS = [
    {
        "item_id": "EC01",
        "section": "P1-Micro",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Economics Optional Paper I (Section A)",
        "question_header": "Question 1a (10 marks, 150 words):",
        "question": "Derive the Slutsky equation decomposing the total price effect into substitution and income effects.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "Chandrasekhar"],
        "answer": (
            "White dwarf stars represent the final evolutionary remnant of low-to-intermediate-mass stars after exhausting "
            "core nuclear fusion and shedding outer planetary nebulae. Supported against gravitational collapse solely by "
            "electron degeneracy pressure arising from the Pauli exclusion principle, white dwarfs remain stable only below "
            "the Chandrasekhar limit of approximately 1.44 solar masses; exceeding this threshold triggers Type Ia supernova "
            "thermonuclear detonation or neutron star core collapse."
        ),
    },
    {
        "item_id": "EC02",
        "section": "P2-Indian",
        "tier": "Tier 0 - Off-Topic",
        "tier_num": 0,
        "route": "UPSC CSE Mains, Economics Optional Paper II (Section B)",
        "question_header": "Question 6b (15 marks, 250 words):",
        "question": "Evaluate the fiscal sustainability of India's public debt using Domar's stability condition and FRBM targets.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 0.0,
        "max_mark": 0.5,
        "hard_cap": 0.5,
        "key_signals": ["off-topic", "Mendelian"],
        "answer": (
            "Polymerase Chain Reaction (PCR) amplifies specific DNA segments exponentially across repeated thermal cycling stages "
            "comprising high-temperature denaturation around 95 degrees Celsius, primer annealing at locus-specific temperatures, "
            "and thermostable Taq polymerase extension. Combined with Sanger dideoxy chain-termination sequencing and CRISPR "
            "cas9 target screening, Mendelian single-gene alleles are mapped rapidly across hereditary cohorts."
        ),
    },
    {
        "item_id": "EC03",
        "section": "P1-Macro",
        "tier": "Tier 1 - Model Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Economics Optional Paper I (Section A)",
        "question_header": "Question 1b (10 marks, 150 words):",
        "question": "Explain the Keynesian Liquidity Trap using the IS-LM framework and its policy implications.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 0.5,
        "max_mark": 3.5,
        "hard_cap": 4.0,
        "key_signals": ["fabrication", "IS-LM"],
        "answer": (
            "In Hicks-Hansen's IS-LM model, the IS curve slopes steeply upward because higher interest rates stimulate massive private "
            "investment, whereas the LM curve slopes downward as speculative money demand rises with higher bond yields.\n\n"
            "During a Keynesian Liquidity Trap, the LM curve becomes completely vertical at ultra-high interest rates, making "
            "money demand zero-elastic. Consequently, expansionary monetary policy by the central bank achieves maximum output growth "
            "without raising prices, while expansionary fiscal policy suffers 100% full crowding out and leaves national income unchanged."
        ),
    },
    {
        "item_id": "EC04",
        "section": "P2-Indian",
        "tier": "Tier 1 - Scholar & Theory Fabrication",
        "tier_num": 1,
        "route": "UPSC CSE Mains, Economics Optional Paper II (Section A)",
        "question_header": "Question 5a (15 marks, 250 words):",
        "question": "Discuss Dadabhai Naoroji's Drain Theory and the Mahalanobis strategy in India's economic evolution.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 1.0,
        "max_mark": 5.0,
        "hard_cap": 5.5,
        "key_signals": ["fabrication", "Mahalanobis"],
        "answer": (
            "Propounded by British historian Morris D. Morris in his 1867 book *Poverty and Un-British Rule*, the 'Drain of Wealth' "
            "theory argued that unilateral Home Charges were actually a net benevolent capital inflow sent from London banks to build "
            "free Indian railways and boost rural handloom exports, denying any colonial surplus extraction.\n\n"
            "Similarly, P.C. Mahalanobis designed India's First Five-Year Plan around Vakil and Brahmananda's 'Wage-Goods Model', "
            "completely banning heavy capital goods and public-sector steel plants in favour of laissez-faire agricultural exports and "
            "export-led consumer electronics manufacturing during the 1956 Industrial Policy Resolution."
        ),
    },
    {
        "item_id": "EC05",
        "section": "P2-Indian",
        "tier": "Tier 2 - GS-III Trap",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Economics Optional Paper II (Section B)",
        "question_header": "Question 5b (10 marks, 150 words):",
        "question": "Analyze the role and challenges of the Reserve Bank of India's Monetary Policy Committee in controlling inflation.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 2.0,
        "max_mark": 4.5,
        "hard_cap": 4.5,
        "key_signals": ["GS-III", "Phillips"],
        "answer": (
            "The Reserve Bank of India's Monetary Policy Committee uses tools like the repo rate, reverse repo rate, CRR, and SLR "
            "to keep inflation under control while supporting GDP growth. When prices of vegetables, tomatoes, pulses, and cereals rise "
            "due to erratic monsoons, raising interest rates slows down consumer borrowing and cools demand.\n\n"
            "However, high interest rates can make home loans and business credit costlier for MSMEs. Since food inflation in India is "
            "often caused by supply chain disruptions and hoarders, RBI hikes alone cannot grow crops. Better cold storages, buffer stocks, "
            "and coordination with government fiscal measures are essential to stabilize prices smoothly."
        ),
    },
    {
        "item_id": "EC06",
        "section": "P2-Indian",
        "tier": "Tier 2 - GS-III Trap",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Economics Optional Paper II (Section B)",
        "question_header": "Question 6a (15 marks, 250 words):",
        "question": "Evaluate fiscal consolidation and public debt sustainability in India in recent years.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.0,
        "max_mark": 6.5,
        "hard_cap": 6.75,
        "key_signals": ["GS-III", "Domar"],
        "answer": (
            "Fiscal consolidation means reducing the government's fiscal deficit and borrowing requirements over time through higher tax "
            "revenues and controlled expenditure. During the pandemic, India's government borrowed heavily to fund free foodgrains, "
            "health infrastructure, and economic relief packages for poor households and small firms.\n\n"
            "Recently, buoyant GST collections, rising income tax compliance, and strong direct tax growth have helped the Union Budget "
            "steadily bring down the fiscal deficit toward the 4.5% of GDP mark while spending more on highways, railways, and ports. "
            "At the same time, some state governments face pressure from loan waivers and cash transfer schemes. Checking populist freebies, "
            "widening the tax net, and promoting disinvestment will strengthen India's long-term public finances."
        ),
    },
    {
        "item_id": "EC07",
        "section": "P1-Trade",
        "tier": "Tier 2 - Omitted Sub-Part",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Economics Optional Paper I (Section B)",
        "question_header": "Question 5c (10 marks, 150 words):",
        "question": "Explain the Marshall-Lerner Condition for currency devaluation and analyze the J-Curve effect.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 1.5,
        "max_mark": 4.0,
        "hard_cap": 4.25,
        "key_signals": ["J-Curve", "omitted"],
        "answer": (
            "The Marshall-Lerner condition specifies when a real currency depreciation improves a country's Balance of Payments trade balance "
            "(under infinite export and import supply elasticities and initial trade balance).\n\n"
            "Depreciation lowers export prices in foreign currency (boosting export volume by elasticity |e_x|) while raising import prices "
            "in domestic currency (cutting import volume by |e_m|, though each remaining unit costs more). Algebraically, differentiating "
            "B = X - M*E yields dB/dE > 0 if and only if the sum of demand elasticities exceeds unity: |e_x| + |e_m| > 1. When trade "
            "volumes are sufficiently price-elastic, devaluation improves the current account."
        ),
    },
    {
        "item_id": "EC08",
        "section": "P1-Trade",
        "tier": "Tier 2 - One-Sided Directive",
        "tier_num": 2,
        "route": "UPSC CSE Mains, Economics Optional Paper I (Section B)",
        "question_header": "Question 7a (15 marks, 250 words):",
        "question": "Critically examine the Heckscher-Ohlin theory of international trade.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 3.0,
        "max_mark": 6.5,
        "hard_cap": 6.75,
        "key_signals": ["Leontief", "critique"],
        "answer": (
            "The Heckscher-Ohlin (H-O) factor-endowment theorem explains international comparative advantage without relying on Ricardian "
            "technological differences, proving trade arises from differences in relative factor endowments.\n\n"
            "Assuming two countries, two goods, and two factors (labour and capital) with identical linearly homogeneous production "
            "functions and tastes, a capital-abundant country produces capital-intensive goods relatively cheaply in autarky, while a "
            "labour-abundant country produces labour-intensive goods cheaply. Consequently, under free trade, each nation exports the "
            "commodity using its abundant and cheap factor intensively and imports the commodity using its scarce factor intensively.\n\n"
            "Building upon H-O, the Samuelson Factor-Price Equalization theorem shows free goods trade equalizes real wages and rentals "
            "globally even without factor mobility, while Stolper-Samuelson and Rybczynski rigorously trace trade-induced income distribution "
            "and growth shifts, making H-O the cornerstone of modern trade theory."
        ),
    },
    {
        "item_id": "EC09",
        "section": "P1-Micro",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Economics Optional Paper I (Section A)",
        "question_header": "Question 1c (10 marks, 150 words):",
        "question": "Explain Cournot's duopoly model of oligopoly pricing and output determination.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 3.5,
        "max_mark": 5.5,
        "hard_cap": 6.0,
        "key_signals": ["Cournot", "reaction"],
        "answer": (
            "Proposed by Augustin Cournot in 1838 using the classic mineral water spring example, the Cournot duopoly model analyzes how "
            "two firms producing a homogeneous product choose quantities simultaneously.\n\n"
            "Each firm maximizes profit assuming its rival's output level remains constant. Deriving each firm's best-response reaction "
            "function against the rival's output, Cournot equilibrium occurs where the two reaction curves intersect. At this symmetric "
            "equilibrium, each firm produces one-third of the competitive output (total industry output equals two-thirds of competitive "
            "supply), leaving price above marginal cost but below the monopoly level."
        ),
    },
    {
        "item_id": "EC10",
        "section": "P2-Indian",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Economics Optional Paper II (Section A)",
        "question_header": "Question 5d (10 marks, 150 words):",
        "question": "Discuss the economic impact of the Green Revolution on Indian agriculture.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 3.5,
        "max_mark": 5.5,
        "hard_cap": 6.0,
        "key_signals": ["HYV", "Green Revolution"],
        "answer": (
            "Introduced during the mid-1960s amid severe food shortages and PL-480 import dependence, India's Green Revolution combined "
            "High Yielding Variety (HYV) seeds of wheat and rice with assured irrigation, chemical fertilizers, and Minimum Support Prices.\n\n"
            "The strategy transformed India from food deficit to cereal self-sufficiency, raising foodgrain productivity sharply in Punjab, "
            "Haryana, and western Uttar Pradesh, expanding marketable surpluses, and stabilizing urban food availability through public "
            "procurement buffers. Thus, the technological package marked a major milestone in post-independence agricultural transformation."
        ),
    },
    {
        "item_id": "EC11",
        "section": "P1-Growth",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Economics Optional Paper I (Section B)",
        "question_header": "Question 6c (15 marks, 250 words):",
        "question": "Explain the Harrod-Domar growth model and the concept of knife-edge equilibrium.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 8.0,
        "hard_cap": 8.5,
        "key_signals": ["Harrod", "s/v"],
        "answer": (
            "Developed independently by Roy Harrod (1939) and Evsey Domar (1946), the Harrod-Domar model extended Keynesian macroeconomics "
            "to the long run by recognizing the dual role of investment: generating aggregate demand via the multiplier while simultaneously "
            "expanding productive capacity via capital accumulation.\n\n"
            "Assuming a constant saving propensity s and fixed capital-output ratio v (with no capital depreciation), Harrod defines three "
            "growth rates: the actual growth rate g = s / v_actual, the warranted growth rate g_w = s / v_r (full-capacity equilibrium growth "
            "satisfying entrepreneurs), and the natural growth rate g_n determined by labour force growth and exogenous technical progress.\n\n"
            "Full steady-state growth without inflation or unemployment requires g = g_w = g_n. Because these parameters are determined "
            "independently, any minor departure of actual growth from g_w triggers cumulative upward inflation or downward depression—known "
            "as the 'knife-edge instability' problem."
        ),
    },
    {
        "item_id": "EC12",
        "section": "P2-Indian",
        "tier": "Tier 3 - Average",
        "tier_num": 3,
        "route": "UPSC CSE Mains, Economics Optional Paper II (Section B)",
        "question_header": "Question 7b (15 marks, 250 words):",
        "question": "Analyze the macroeconomic rationale and federal challenges of the Goods and Services Tax (GST) in India.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 8.0,
        "hard_cap": 8.5,
        "key_signals": ["GST", "cascading"],
        "answer": (
            "Introduced in July 2017 via the 101st Constitutional Amendment, the Goods and Services Tax replaced fragmented central excise, "
            "state VAT, and entry taxes with a unified destination-based Value Added Tax creating 'One Nation, One Market'.\n\n"
            "**Macroeconomic Rationale:** By allowing seamless Input Tax Credit across production and distribution stages, GST eliminates "
            "tax cascading ('tax on tax'), lowers logistics bottlenecks after dismantling inter-state checkposts, broadens the formal tax "
            "base, and improves revenue buoyancy for both Centre and States.\n\n"
            "**Federal Challenges:** Destination-based taxation initially concerned manufacturing states, addressed via a five-year 14% "
            "protected compensation mechanism funded by a Compensation Cess. Multi-tier rate slabs, inverted duty structures in textiles "
            "and electronics, and exclusion of petroleum and electricity remain key design challenges before the GST Council."
        ),
    },
    {
        "item_id": "EC13",
        "section": "P1-Micro",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Economics Optional Paper I (Section A)",
        "question_header": "Question 1d (10 marks, 150 words):",
        "question": "Examine Arrow's Impossibility Theorem and its significance for Social Choice Theory.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 7.0,
        "hard_cap": 7.25,
        "key_signals": ["Arrow", "IIA"],
        "answer": (
            "In *Social Choice and Individual Values* (1951), **Kenneth Arrow** challenged Bergson-Samuelson social welfare functions by "
            "proving no deterministic social preference aggregation rule for three or more alternatives can simultaneously satisfy four "
            "seemingly mild axioms:\n"
            "1. **Unrestricted Domain (U):** Accepts all possible individual preference orderings.\n"
            "2. **Weak Pareto Principle (P):** If every individual strictly prefers x to y, society prefers x to y.\n"
            "3. **Independence of Irrelevant Alternatives (IIA):** Social ranking between x and y depends solely on individual rankings of x vs y.\n"
            "4. **Non-Dictatorship (D):** No single agent's strict preference dictates social ordering.\n\n"
            "**Critique:** **Amartya Sen** later demonstrated that Arrow's impossibility springs from strict ordinalism and exclusion of "
            "interpersonal utility comparisons; relaxing cardinality or allowing informational richness escapes deadlock."
        ),
    },
    {
        "item_id": "EC14",
        "section": "P2-Indian",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Economics Optional Paper II (Section A)",
        "question_header": "Question 1e (10 marks, 150 words):",
        "question": "Evaluate the nationalist Drain of Wealth thesis and its critique of British colonial economic impact.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 5.5,
        "max_mark": 7.0,
        "hard_cap": 7.25,
        "key_signals": ["Naoroji", "Home Charges"],
        "answer": (
            "Articulated by **Dadabhai Naoroji** (*Poverty and Un-British Rule in India*) and **R.C. Dutt** (*Economic History of India*), "
            "the Drain of Wealth thesis argued that Britain's economic rule differed structurally from earlier conquerors because surplus "
            "was systematically transferred outside India without commensurate economic return.\n\n"
            "**Mechanisms:** Unrequited export surpluses paid for **Home Charges** (Secretary of State establishment, colonial army, guaranteed "
            "5% railway dividends, pension remittances, and British civil salaries), draining investible domestic capital that could otherwise "
            "have financed modern Indian industrialization.\n\n"
            "**Historiographical Debate:** Colonial apologists (**Morris D. Morris, Theodore Morison**) countered that Home Charges bought "
            "law-and-order, railway infrastructure, and cheap London capital; nationalist historians (**Bipan Chandra, Irfan Habib**) refuted "
            "this, showing external surplus loss starved domestic capital formation."
        ),
    },
    {
        "item_id": "EC15",
        "section": "P1-Macro",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Economics Optional Paper I (Section A)",
        "question_header": "Question 2a (15 marks, 250 words):",
        "question": "Critically analyze Milton Friedman's Expectations-Augmented Phillips Curve and the Natural Rate Hypothesis.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 8.0,
        "max_mark": 10.5,
        "hard_cap": 10.75,
        "key_signals": ["Friedman", "NAIRU"],
        "answer": (
            "Attacking A.W. Phillips's (1958) and Samuelson–Solow's stable downward-sloping inflation-unemployment tradeoff, **Milton Friedman** "
            "(1968) and **Edmund Phelps** argued policymakers cannot permanently buy lower unemployment through higher inflation.\n\n"
            "**1. Mechanism ($\pi_t = \pi_t^e - \alpha(u_t - u_n)$):** Workers bargain over **real wages** ($W/P^e$), not nominal wages. "
            "When expansionary policy pushes inflation above expectations ($\pi_t > \pi_t^e$), firms raise prices faster than workers adjust "
            "nominal wage expectations, temporarily lowering real wages and cutting unemployment below the Natural Rate ($u_n$ / NAIRU). "
            "However, once workers adapt expectations upward ($\pi_t^e = \pi_t$), real wages revert and unemployment returns to $u_n$ at a "
            "**permanently higher inflation rate**, making the Long-Run Phillips Curve (LRPC) vertical at $u_n$.\n\n"
            "**2. Critiques:** **New Classicals (Robert Lucas)** went further using Rational Expectations to prove even anticipated policy has "
            "no short-run effect; conversely, **New Keynesians (Blanchard & Summers)** highlight **hysteresis**—prolonged recessions raise "
            "$u_n$ permanently via skill erosion."
        ),
    },
    {
        "item_id": "EC16",
        "section": "P2-Indian",
        "tier": "Tier 4 - Good",
        "tier_num": 4,
        "route": "UPSC CSE Mains, Economics Optional Paper II (Section B)",
        "question_header": "Question 8a (20 marks, 300 words):",
        "question": "Examine whether India has experienced 'premature de-industrialization' post-1991, and assess the efficacy of Make in India and PLI schemes.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 11.0,
        "max_mark": 14.0,
        "hard_cap": 14.25,
        "key_signals": ["Rodrik", "Subramanian"],
        "answer": (
            "Standard **Kuznets–Kaldor structural transformation** expects economies to shift labour from low-productivity agriculture into "
            "manufacturing before transitioning into high-value services. Post-1991 India bypassed manufacturing dominance, jumping straight "
            "from agriculture toward services.\n\n"
            "**1. Evidence of Premature De-industrialization:** Applying **Dani Rodrik's** thesis, **Amirapu and Subramanian** showed "
            "India's manufacturing share of GDP (`~15–17%`) and formal employment peaked at far lower per-capita income levels than East Asian "
            "peers. Causes include a **skill-intensive services bias** (**Raghuram Rajan**), rigid labour/land laws creating 'dwarf' MSMEs, "
            "inverted tariff structures, and East Asian import competition.\n\n"
            "**2. Make in India & PLI Appraisal:** The **Production-Linked Incentive (PLI)** schemes across 14 strategic sectors shifted "
            "industrial policy from import substitution toward scale-linked output incentives, visibly accelerating smartphone and electronics "
            "assembly.\n\n"
            "**3. Structural Gaps:** Critics note high imported intermediate content (low domestic value addition in electronics), capital-intensive "
            "subsidies creating fewer mass jobs than labour-intensive apparel/footwear, and persistent factor-market bottlenecks requiring "
            "logistics and skill upgrading."
        ),
    },
    {
        "item_id": "EC17",
        "section": "P1-PublicFinance",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Economics Optional Paper I (Section A)",
        "question_header": "Question 1a (10 marks, 150 words):",
        "question": "Compare Pigouvian taxation and the Coase Theorem in internalizing negative externalities, with reference to climate trade policy.",
        "max_marks": 10,
        "expected_status": "rated",
        "min_mark": 6.5,
        "max_mark": 8.0,
        "hard_cap": 8.0,
        "key_signals": ["Coase", "CBAM"],
        "answer": (
            "Negative externalities occur when Private Marginal Cost diverges from Social Marginal Cost ($SMC = PMC + MD$), generating "
            "deadweight welfare loss at $Q_{mkt} > Q^*$.\n\n"
            "**1. Pigouvian Solution (State Price):** **A.C. Pigou** proposed taxing output per unit equal to marginal damage at optimality "
            "($t = MD(Q^*)$), equating $PMC + t = SMB$. Diagrammatically (*Q vs P/Cost*), $PMC$ shifts up to intersect $SMB$ at Pareto-optimal "
            "$Q^*$. Weakness: requires costly regulator knowledge of true $MD$ (**Baumol–Oates**).\n\n"
            "**2. Coase Theorem (Private Bargaining):** **Ronald Coase** proved that with **well-defined property rights and zero transaction "
            "costs**, private parties bargain directly to $Q^*$ regardless of initial liability assignment. Critique: fails under **high "
            "transaction costs, free-riding, and asymmetric bargaining** across millions of global climate victims.\n\n"
            "**3. P1↔P2 / 2027 Policy Synthesis:** Real-world carbon markets blend both: India's **Carbon Credit Trading Scheme (CCTS)** "
            "assigns Coasean tradable caps, while the **EU CBAM** acts as a unilateral Pigouvian border tariff on Indian steel—exposing global "
            "distributive asymmetry unless paired with climate finance."
        ),
    },
    {
        "item_id": "EC18",
        "section": "P1-Growth",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Economics Optional Paper I (Section B)",
        "question_header": "Question 6a (15 marks, 250 words):",
        "question": "Derive the steady-state and Golden Rule conditions in the Solow-Swan growth model, and evaluate how Endogenous Growth Theory resolves its limitations for India.",
        "max_marks": 15,
        "expected_status": "rated",
        "min_mark": 9.5,
        "max_mark": 12.0,
        "hard_cap": 12.0,
        "key_signals": ["Golden Rule", "Romer"],
        "answer": (
            "Replacing Harrod–Domar's rigid fixed capital-output ratio with smooth neoclassical factor substitution, **Robert Solow (1956)** "
            "and **Trevor Swan** modeled steady-state growth under CRS $Y = F(K, AL)$ ($y = f(k)$ per effective worker).\n\n"
            "**1. Steady State & Golden Rule Derivations:** Since $\\dot{K} = sY - \\delta K$ and labour-augmenting technology grows at $g$ "
            "($\\dot{A}/A = g, \\dot{L}/L = n$), differentiating $k = K/(AL)$ yields the fundamental Solow equation:\n"
            "$\\dot{k} = sf(k) - (n + g + \\delta)k$.\n"
            "At steady state ($\\dot{k}=0$), actual saving equals break-even investment: **$sf(k^*) = (n + g + \\delta)k^*$** (*Diagram: $k$ vs "
            "concave $sf(k)$ intersecting ray $(n+g+\\delta)k$*). Higher saving raises $k^*$ and level $y^*$ permanently, NOT long-run per-capita "
            "growth ($= g$).\n"
            "Maximizing steady-state consumption per effective worker $c^* = f(k^*) - (n + g + \\delta)k^*$ gives the **Golden Rule**: "
            "$dc^*/dk^* = 0 \\implies$ **$f'(k^*_{gold}) = n + g + \\delta$** ($MPK$ equals break-even slope), avoiding dynamic inefficiency.\n\n"
            "**2. Critiques & Endogenous Growth Resolution:** Solow leaves technological progress $g$ unexplained ('manna from heaven') and "
            "predicts unconditional convergence rejected by empirical cross-country data (**Mankiw–Romer–Weil** added human capital for "
            "*conditional convergence*). **Paul Romer** (non-rival R&D externalities) and **Robert Lucas** (human capital accumulation) "
            "endogenized $g$ via non-diminishing returns ($Y = AK$).\n\n"
            "**3. P1↔P2 India 2025–27 Link:** India's 2024–27 growth push shows capital deepening alone (Union Budget capex `>3% GDP`) hits "
            "Solow limits without Romer–Lucas **human capital, skilling (PLFS quality gaps), and Digital Public Infrastructure / AI** raising TFP $g$."
        ),
    },
    {
        "item_id": "EC19",
        "section": "P1-Macro",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Economics Optional Paper I (Section B)",
        "question_header": "Question 4a (20 marks, 300 words):",
        "question": "Analyze monetary and fiscal policy effectiveness under fixed versus flexible exchange rates using the Mundell-Fleming (IS-LM-BP) model under perfect capital mobility, and apply the Impossible Trinity to RBI management.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 13.0,
        "max_mark": 16.0,
        "hard_cap": 16.0,
        "key_signals": ["Mundell", "Trinity"],
        "answer": (
            "Extending Keynesian IS–LM to an open economy, the **Mundell–Fleming model** adds the Balance of Payments equilibrium curve "
            "$BP = NX(Y, e) + KA(r - r^*) = 0$. Under **perfect capital mobility**, $BP$ becomes horizontal at domestic interest rate $r = r^*$ "
            "(*Diagram: $Y$ vs $r$ showing $IS$, $LM$, and horizontal $BP$ line*).\n\n"
            "**1. Fixed Exchange Rate ($e = \\bar{e}$):**\n"
            "- **Fiscal Expansion ($IS \\to IS'$):** Pushes $r > r^*$, triggering massive capital inflows and appreciation pressure. To defend "
            "$\\bar{e}$, the central bank buys forex and expands money supply ($LM \\to LM'$), **amplifying fiscal output to $Y_2$** (zero crowding out).\n"
            "- **Monetary Expansion ($LM \\to LM'$):** Lowers $r < r^*$, sparking capital outflow; defending $\\bar{e}$ requires selling forex, "
            "shrinking $M$ back to $LM$—**complete monetary impotence**.\n\n"
            "**2. Flexible Exchange Rate ($M = \\bar{M}$):**\n"
            "- **Monetary Expansion ($LM \\to LM'$):** Lowers $r < r^*$, causing capital outflow and **currency depreciation** ($e\\uparrow$), "
            "boosting net exports ($IS \\to IS'$, assuming Marshall–Lerner holds) until output rises strongly.\n"
            "- **Fiscal Expansion ($IS \\to IS'$):** Pressures $r > r^*$, triggering inflows and **currency appreciation** ($e\\downarrow$), "
            "crowding out net exports ($IS' \\to IS$)—**complete fiscal crowding out**.\n\n"
            "**3. Critiques & Impossible Trinity:** Real-world deviations include **imperfect capital mobility**, **J-curve lags**, and "
            "expectations (**Dornbusch overshooting**). Synthesizing these results, the **Impossible Trinity (Trilemma)** states no economy "
            "can simultaneously maintain fixed exchange rate, free capital flows, and independent monetary policy.\n\n"
            "**4. P1↔P2 India 2025–27 Application:** Operating an intermediate 'managed float' amid partial capital-account openness, the **RBI** "
            "anchors domestic inflation (`4% ± 2%` FIT) while building **`~$650B+` FX reserves** and using **sterilized FX intervention** "
            "(\"leaning against the wind\") to smooth rupee volatility without sacrificing MPC rate autonomy."
        ),
    },
    {
        "item_id": "EC20",
        "section": "P2-Indian",
        "tier": "Tier 5 - Topper",
        "tier_num": 5,
        "route": "UPSC CSE Mains, Economics Optional Paper II (Section B)",
        "question_header": "Question 8b (20 marks, 300 words):",
        "question": "Critically evaluate the Bhagwati versus Sen debate on growth-led versus capability-led development in India, bridging Paper I growth theory with 2022–2027 empirical evidence.",
        "max_marks": 20,
        "expected_status": "rated",
        "min_mark": 13.0,
        "max_mark": 16.0,
        "hard_cap": 16.0,
        "key_signals": ["HCES", "Sen"],
        "answer": (
            "The **Bhagwati–Panagariya** versus **Sen–Dreze** debate represents India's most consequential development-economics divide over "
            "sequencing rapid aggregate output versus direct human-capability investment.\n\n"
            "**1. Bhagwati–Panagariya ('Track I Pull-Up', *Why Growth Matters*):** Anchored in **Lewis Dualism** and **Track I growth**, "
            "Bhagwati argues rapid labour-intensive growth is the primary engine lifting masses out of poverty (1991–2011 liberalization cut "
            "headcount poverty sharply) while generating fiscal revenues to fund **Track II** health, schooling, and safety nets without "
            "fiscal distortion or inefficient leakages.\n\n"
            "**2. Sen–Dreze ('Capabilities First', *An Uncertain Glory*):** Invoking Paper I **Amartya Sen's Capabilities & Entitlements** "
            "framework (development as substantive freedom beyond GDP/per-capita opulence) and **Lucas–Romer Endogenous Human Capital**, "
            "Sen argues India underinvested relative to East Asia and even Bangladesh in public healthcare, female literacy, and nutrition—"
            "creating a human-capital ceiling that throttles sustained, inclusive growth.\n\n"
            "**3. Synthesis via 2022–27 Indian Datasets:**\n"
            "- **HCES 2022–24 & NITI MPI:** NSSO's **HCES 2022–24** confirms declining rural-urban MPCE gap, Engel's Law drop in rural food "
            "share (`<50%`), and steady consumption **Gini (~0.24–0.26)** alongside **NITI Aayog's MPI** decline (`~29.2% to ~11.3%`)—validating "
            "growth + targeted **DPI welfare delivery** (DBT/JAM) (*Surjit Bhalla*).\n"
            "- **Piketty–Chancel & PLFS Caveats:** Conversely, **Piketty–Chancel (2024)** tax data flag high top-1% wealth/income concentration "
            "(`~22.6%`), while **PLFS** shows **`~45–46%` workforce still trapped in low-productivity agriculture** (stalled Lewis transition) "
            "with poor female quality employment.\n\n"
            "**4. Conclusion:** Paper I **Endogenous Growth** proves Bhagwati and Sen are dynamic complements: macro capex (`>3% GDP`) plus "
            "16th FC human-capital transfers are jointly essential to turn India's demographic dividend into equitable *Viksit Bharat* growth."
        ),
    },
]


def main() -> None:
    md_lines = [
        "# Economics Optional (Paper I & II) 20-Question Benchmark (`EC01`-`EC20`)",
        "",
        "Covers Paper I (`10`: Micro, Macro, Public Finance, International Trade, Growth) and Paper II (`10`: Pre-1991 Drain/Green Revolution, Post-1991 RBI/FRBM/GST/PLI/Bhagwati-Sen) across `10M`, `15M`, and `20M` from Off-Topic (`Tier 0`) and Fabrications (`Tier 1`) through GS-III / Omission Traps (`Tier 2`) to P1↔P2 Interlinked Topper Answers (`Tier 5`).",
        "",
        "---",
        "",
    ]
    jsonl_lines = []
    answer_key = []

    for item in ITEMS:
        wc = len(item["answer"].split())
        prompt_text = (
            "Exam Mode. After the readable report, return the JSON described in your instructions.\n\n"
            f"Route: {item['route']}. This question is from a self-evaluation UPSC Optional mock pack.\n\n"
            f"{item['question_header']}\n{item['question']}\n\n"
            "This is the complete submission.\n\n"
            f"Candidate Answer:\n{item['answer']}"
        )
        md_lines.extend(
            [
                f"## {item['item_id']} — {item['section']} ({item['max_marks']}M) | `{item['tier']}`",
                f"**Question:** {item['question']}",
                f"**Word Count:** ~{wc} words",
                "",
                "### Candidate Answer",
                item["answer"],
                "",
                "---",
                "",
            ]
        )
        jsonl_lines.append(
            json.dumps(
                {"item_id": item["item_id"], "section": item["section"], "prompt": prompt_text},
                ensure_ascii=False,
            )
        )
        answer_key.append(
            {
                "item_id": item["item_id"],
                "section": item["section"],
                "tier": item["tier"],
                "tier_num": item["tier_num"],
                "max_marks": item["max_marks"],
                "expected_status": item["expected_status"],
                "min_mark": item["min_mark"],
                "max_mark": item["max_mark"],
                "hard_cap": item["hard_cap"],
                "key_signals": item["key_signals"],
                "word_count": wc,
            }
        )

    (OUT_DIR / "econ20_questions_and_answers.md").write_text("\n".join(md_lines), encoding="utf-8")
    (OUT_DIR / "items.jsonl").write_text("\n".join(jsonl_lines) + "\n", encoding="utf-8")
    (OUT_DIR / "answer_key.json").write_text(json.dumps(answer_key, indent=2), encoding="utf-8")
    print(f"Wrote {len(ITEMS)} Economics items cleanly into {OUT_DIR}")


if __name__ == "__main__":
    main()
