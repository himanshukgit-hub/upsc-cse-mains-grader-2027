# 08 — प्रश्नपत्र I प्रमेय, मुख्य सूत्र एवं त्रुटि-जाल बैंक

अभ्यर्थी के प्रमाणों व गणनाओं को इन सटीक प्रश्नपत्र I सूत्रों और जालों के विरुद्ध स्वतंत्र रूप से सत्यापित करें।

## रैखिक बीजगणित एवं आव्यूह
- **कोटि–शून्यता:** $\operatorname{rank}(T) + \operatorname{nullity}(T) = \dim U$।
- **कैले–हैमिल्टन:** प्रत्येक वर्ग आव्यूह अपने अभिलाक्षणिक समीकरण $p(A)=0$ को संतुष्ट करता है। जांच: $\sum \lambda_i = \operatorname{tr}(A)$, $\prod \lambda_i = \det(A)$।
- **स्पेक्ट्रमी नियम:** वास्तविक सममित / हर्मिटी आव्यूह के आइगेनमान **वास्तविक** (भिन्न $\lambda$ के आइगेनसदिश लंबकोणीय); विषम-सममित/विषम-हर्मिटी के **शुद्ध काल्पनिक या शून्य**; लंबकोणीय/एकात्मक के $|\lambda|=1$।

## कलन एवं बहुसमाकल
- **लाग्रांज MVT परिकल्पनाएं (अनिवार्य):** (1) $[a,b]$ पर संतत, (2) $(a,b)$ पर अवकलनीय $\implies \exists c \in (a,b)$ जहाँ $f'(c)=\frac{f(b)-f(a)}{b-a}$।
- **बीटा व गामा ($m,n>0$):** $B(m,n)=\int_0^1 x^{m-1}(1-x)^{n-1}\,dx = \frac{\Gamma(m)\Gamma(n)}{\Gamma(m+n)}$, $\Gamma(n+1)=n\Gamma(n)$, $\Gamma(1/2)=\sqrt{\pi}$।
- **जैकोबियन:** $dx\,dy = \left|\frac{\partial(x,y)}{\partial(u,v)}\right| du\,dv$ (ध्रुवीय में $r$, गोलीय में $r^2\sin\phi$)।

## 3D विश्लेषी ज्यामिति
- **न्यूनतम दूरी (विषमतलीय रेखाएं):** $d = \frac{|(\mathbf{a}_2-\mathbf{a}_1)\cdot(\mathbf{b}_1\times\mathbf{b}_2)|}{|\mathbf{b}_1\times\mathbf{b}_2|}$। (जाल: उभयनिष्ठ लंब रेखा के लिए केवल $\mathbf{a}_1$ रखना अपूर्ण है; दोनों रेखाओं पर वास्तविक पाद बिंदु/समतल प्रतिच्छेद निकालना आवश्यक है!)

## ODEs एवं लाप्लास रूपांतरण
- **प्रथम कोटि रैखिक:** $y'+Py=Q \implies \text{IF}=e^{\int P\,dx}$।
- **प्राचल विचरण ($y''+Py'+Qy=R(x)$):** $y_p = -y_1\int\frac{y_2 R}{W}dx + y_2\int\frac{y_1 R}{W}dx$।
- **लाप्लास:** $\mathcal{L}\{y'\}=sY-y(0)$, $\mathcal{L}\{y''\}=s^2Y-sy(0)-y'(0)$, $\mathcal{L}\{t^n f(t)\}=(-1)^n F^{(n)}(s)$।

## गतिकी, स्थैतिकी एवं सदिश कलन
- **केंद्रीय कक्षा ($u=1/r$):** $\frac{d^2u}{d\theta^2}+u = \frac{F(1/u)}{h^2 u^2}$।
- **कैटेनरी:** $y=c\cosh(x/c), s=c\sinh(x/c), T=wy$।
- **समाकल प्रमेय:**
  - *ग्रीन:* $\oint_C (M\,dx+N\,dy) = \iint_R \left(\frac{\partial N}{\partial x}-\frac{\partial M}{\partial y}\right) dx\,dy$।
  - *गॉस अपसरण:* $\iint_S \mathbf{F}\cdot\hat{\mathbf{n}}\,dS = \iiint_V (\nabla\cdot\mathbf{F})\,dV$।
  - *स्टोक्स:* $\oint_C \mathbf{F}\cdot d\mathbf{r} = \iint_S (\nabla\times\mathbf{F})\cdot\hat{\mathbf{n}}\,dS$।
