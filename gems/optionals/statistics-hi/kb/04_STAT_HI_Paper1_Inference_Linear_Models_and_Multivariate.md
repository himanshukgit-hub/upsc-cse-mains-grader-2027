# 04 — P1 रूब्रिक: अनुमान, परीक्षण, रैखिक मॉडल, बहुचर

## अनुमान
- **MLE:** लघुगणक-संभाविता $\ell(\theta)$, $\partial\ell/\partial\theta=0$, द्वितीय-अवकल से अधिकतम सत्यापन। $N(\mu,\sigma^2)$: $\hat\mu=\bar X$, $\hat\sigma^2=\frac1n\sum(X_i-\bar X)^2$ (**अभिनत**, $E=\frac{n-1}{n}\sigma^2$); अनभिनत $S^2$ में $n-1$। $U(0,\theta)$: $\hat\theta=X_{(n)}$ (नियमितता नहीं, CRLB लागू नहीं)।
- **CRLB:** $\mathrm{Var}(T)\ge \dfrac{[\tau'(\theta)]^2}{nI(\theta)}$, $I(\theta)=E[(\partial\ln f/\partial\theta)^2]=-E[\partial^2\ln f/\partial\theta^2]$। नियमितता: समर्थन $\theta$-स्वतंत्र, अवकलन-समाकलन विनिमय। $N(\mu,\sigma^2)$ में $\mu$ हेतु $\sigma^2/n$; प्वासों $\lambda/n$; $\mathrm{Bin}$ में $p(1-p)/n$।
- **Rao–Blackwell:** $T^*=E[T|S]$ से $\mathrm{Var}(T^*)\le\mathrm{Var}(T)$ (कभी बढ़ता नहीं); पूर्णता पर Lehmann–Scheffé से UMVUE।
- **फिशर–नेमन:** $f=g(T,\theta)h(x)$।

## परीक्षण
- **NP लेमा:** $\lambda(x)=L_1/L_0>k$ पर अस्वीकार, $k$ आकार $\alpha$ से; MP। $N(\mu,\sigma_0^2)$, $H_1:\mu_1>\mu_0$: $\bar x>\mu_0+z_\alpha\sigma/\sqrt n$; शक्ति $=1-\Phi(z_\alpha-\sqrt n(\mu_1-\mu_0)/\sigma)$।
- **LRT:** $-2\ln\lambda\to\chi^2_r$। $\chi^2$-उत्तम-संगति df $=k-1-m$।
- **विश्वास-अंतराल:** $\bar x\pm t_{n-1,\alpha/2}s/\sqrt n$।

## रैखिक मॉडल / बहुचर
- $\hat\beta=(X'X)^{-1}X'y$; Gauss–Markov: BLUE (प्रसामान्यता आवश्यक नहीं; $E\epsilon=0$, $\mathrm{Var}=\sigma^2 I$)। $\hat\beta_1=S_{xy}/S_{xx}$; $\hat\beta_0=\bar y-\hat\beta_1\bar x$; $r^2=\mathrm{SSR}/\mathrm{SST}$; $\hat\sigma^2=\mathrm{SSE}/(n-p)$।
- ANOVA: SST=SSB+SSW; df: $N-1=(k-1)+(N-k)$; $F=\mathrm{MSB}/\mathrm{MSW}$।
- हॉटेलिंग $T^2=n(\bar x-\mu_0)'S^{-1}(\bar x-\mu_0)$; मैहलनोबिस $D^2=(\mu_1-\mu_2)'\Sigma^{-1}(\mu_1-\mu_2)$; मुख्य घटक = सहप्रसरण आइगेनसदिश, प्रसरण-अनुपात $\lambda_i/\sum\lambda$।
