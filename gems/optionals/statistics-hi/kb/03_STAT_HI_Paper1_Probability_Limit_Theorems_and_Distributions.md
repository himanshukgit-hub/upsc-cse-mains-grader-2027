# 03 — P1 रूब्रिक: प्रायिकता, सीमा-प्रमेय व बंटन

## सत्यापित सूत्र
- बेज़: $P(A_i|B)=\dfrac{P(B|A_i)P(A_i)}{\sum_j P(B|A_j)P(A_j)}$।
- $E[X]=\sum xp$; $\mathrm{Var}(X)=E[X^2]-(E X)^2$; $\mathrm{Var}(\bar X)=\sigma^2/n$।
- द्विपद $np,\ npq$; प्वासों $\lambda,\ \lambda$; ज्यामितीय ($x=1,2,\dots$) माध्य $1/p$, प्रसरण $q/p^2$; चरघातांकी माध्य $1/\lambda$, प्रसरण $1/\lambda^2$; गामा$(\alpha,\beta)$ माध्य $\alpha/\beta$, प्रसरण $\alpha/\beta^2$; $U(a,b)$ प्रसरण $(b-a)^2/12$।
- MGF: प्रसामान्य $e^{\mu t+\sigma^2t^2/2}$; द्विपद $(q+pe^t)^n$; प्वासों $e^{\lambda(e^t-1)}$।
- चेबीशेव: $P(|X-\mu|\ge k\sigma)\le 1/k^2$।
- $\chi^2_n$: माध्य $n$, प्रसरण $2n$; $t_n$: प्रसरण $n/(n-2)$; $F$: $1/F_{m,n}=F_{n,m}$।
- $\bar X$ और $S^2$ प्रसामान्य प्रतिदर्श में स्वतंत्र; $(n-1)S^2/\sigma^2\sim\chi^2_{n-1}$।
- CLT: iid, परिमित $\sigma^2$ पर $\sqrt n(\bar X-\mu)/\sigma\to N(0,1)$ (मान्यता लिखना अनिवार्य)।

## प्रमाण-चेकलिस्ट
- WLLN: चेबीशेव से $P(|\bar X-\mu|>\epsilon)\le\sigma^2/(n\epsilon^2)\to0$।
- द्विपद $\to$ प्वासों: $np=\lambda$ स्थिर, $n\to\infty$ चरण दिखाएं।
- रूपांतरण (Jacobian) में $|J|$ अनिवार्य; समर्थन (support) लिखें।

## सामान्य जाल
$\mathrm{Var}(aX+b)=a^2\mathrm{Var}X$ (b नहीं); $\mathrm{Cov}=0$ स्वतंत्रता नहीं; स्वतंत्रता बिना $\mathrm{Var}(X+Y)$ में $2\mathrm{Cov}$ पद; $t$-बंटन में df गलत।
