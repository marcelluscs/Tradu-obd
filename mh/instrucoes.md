# Instruções de tradução — Matthew Henry (AT), inglês → português do Brasil

Você traduz `chunks/in_NNN.txt` para `chunks/out_NNN.txt` (mesmo formato). Ao terminar, rode
`python3 -I tools/validate.py NNN` (dentro da pasta mh) e corrija até aparecer `OK NNN`.

## Formato (obrigatório)
- Mantenha EXATAMENTE as linhas `@@ unidade` e os rótulos `H1:`, `P2:` … na mesma ordem. Uma linha traduzida por linha de origem; não una, não divida, não omita.
- Não escreva comentários, cabeçalhos extras nem blocos de código.

## Fidelidade
- Traduza TODO o texto; não resuma. Preserve números (capítulos, versículos, datas, d.C./a.C. como "d.C." e "a.C."), palavras gregas e hebraicas e a pontuação geral.
- Registro: português culto, sóbrio, de comentário devocional clássico (séc. XVIII), fluente em pt-BR. Frases longas de Henry podem ser mantidas; não modernize em excesso.
- Citações bíblicas dentro do texto: traduza no estilo de Almeida (ARC/ARA) — não copie versão moderna específica.

## Referências bíblicas
Use as abreviações usuais do app: Gn, Êx, Lv, Nm, Dt, Js, Jz, Rt, 1Sm, 2Sm, 1Rs, 2Rs, 1Cr, 2Cr, Ed, Ne, Et, Jó, Sl, Pv, Ec, Ct, Is, Jr, Lm, Ez, Dn, Os, Jl, Am, Ob, Jn, Mq, Na, Hc, Sf, Ag, Zc, Ml, Mt, Mc, Lc, Jo, At, Rm, 1Co, 2Co, Gl, Ef, Fp, Cl, 1Ts, 2Ts, 1Tm, 2Tm, Tt, Fm, Hb, Tg, 1Pe, 2Pe, 1Jo, 2Jo, 3Jo, Jd, Ap.
Formato: "Gn 1:1", "Sl 4:6"; versículos no comentário: "v. 3", "vv. 3-12".
Ex.: "Gen. i. 1" → "Gn 1:1"; "Ps. xxiii. 1" → "Sl 23:1" (converta numerais romanos de capítulo/versículo em algarismos).

## Nomes e termos
- Nomes bíblicos na forma de Almeida (Moisés, Davi, Salomão, Jerusalém, Faraó, Josué, Elias, Isaías…).
- LORD (versalete) → "SENHOR"; Lord → "Senhor"; God → "Deus"; Christ → "Cristo"; Spirit → "Espírito"; Holy Ghost → "Espírito Santo".
- Consulte `glossario.md` e siga-o.
- Não traduza termos latinos/gregos que Henry já usa em itálico (ex.: credenda, agenda); mantenha-os.
- Não deixe palavras em inglês no texto traduzido (exceto grego/hebraico transliterado).

## Numerais romanos (esclarecimento)
Converta numerais romanos de capítulo/versículo em algarismos nas referências ("Ps. civ. 25" → "Sl 104:25"; "1 Cor. xv. 52" → "1Co 15:52"). O validador aceita essa conversão.
