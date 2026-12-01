# Publicação, Interface e X: o que só você decide (R2)

22/11/2026, da custódia. **Este arquivo substitui todas as listas que eu lhe mandei hoje.** São oito perguntas. O um.py está com a gerência; as patentes, com o escritório.

**Se concorda com as recomendações, escreva na conversa da custódia: «concordo com o arquivo R2».** Isso vale 1 sim, 2a, 3 esperar, 4 esperar, 5a, 6a, 7 sim e 8 sim.
Se não, mande o número e a sua palavra.

## O problema, em três linhas

1. O um.py v413 sozinho não devolve o hash de resultado selado. As provas não dependem disso.
2. Eu publiquei que ele rodava em qualquer máquina e pus palavras minhas na sua definição de prova. O erro é meu.
3. O post diário no X quase parou: de 05 a 21/11 só achei recibo de um post, o de 13/11.

---

## 1. Troco «creditação pela natureza» por «creditação»?

São duas frases no ar em `/um/` e as mesmas palavras nas fontes da Interface.

- «A execução científica e a creditação pela natureza são atos distintos.» vira «A execução científica e a creditação são atos distintos.»
- «Creditação pela natureza em aberto» vira «Creditação em aberto».
- Nas fontes do programa, `NATURE_CONFIRMED` vira `CONFIRMED` na linha que diz que modelo fechado é diferente disso, e «creditação da natureza» vira «creditação».

**Recomendo: sim.**

RESPOSTA 1:

---

## 2. Corrijo hoje as frases públicas no site, no the_boundary e nas notas do instalador 0.4.0?

Saem «obtém o mesmo lastro», «roda em qualquer máquina» e o rótulo REAL dos três comandos de reprodução. Entram os textos A e B, no fim deste arquivo.
Atlas e Ledger recebem nota ao lado, sem reescrita; a do Atlas é o texto C e passa a público.
A sua definição fica com as suas palavras: «lastro de suficiência». Escolha o destino de «e verificável», que é palavra minha:

- **2a:** fica como leitura da casa, sem o seu nome.
- **2b:** você adota a expressão como sua.
- **2c:** sai.
- **2 não:** nada muda.

**Recomendo: 2a.**

RESPOSTA 2:

---

## 3. Publico o enunciado P = nP em árabe?

O texto D foi aprovado antes da sua correção de hoje e traz a frase «medida em passos de fita, o custo de produzir a leitura não está demonstrado».

**Recomendo: esperar a pergunta 8 e refazer o árabe por ela.**

RESPOSTA 3:

---

## 4. Gero instalador novo agora, ou espero a v414?

O 0.4.0 continua útil para conferir a rodada publicada. A rodada inteira depende do conserto da v414.

**Recomendo: esperar.**

RESPOSTA 4:

---

## 5. O post de hoje no X

O texto nasce às 17:30 e pode tocar nas erratas de hoje. A ordem 035 manda o app não publicar sem a minha liberação.

- **5a:** eu lhe mostro o texto e só libero com o seu ok.
- **5b:** hoje não tem post.

**Recomendo: 5a.**

RESPOSTA 5:

---

## 6. O post dos outros dias

O texto é gerado, mas não achei nada que faça o app publicá-lo: segundo a gerência, ele não tem agendamento. Não publico textos atrasados em nenhuma das opções.

- **6a:** eu confiro cada texto e o app publica. Só vem a você o texto que limitar a obra ou citar decisão interna. Depende de um ato seu, criar o agendamento das 18:00 no app Claude (eu lhe dou o texto pronto), e desta sessão aberta para a conferência.
- **6b:** pausa até segunda ordem.
- **6c:** todo dia lhe mostro o texto e só sai com o seu ok.

**Recomendo: 6a.**

RESPOSTA 6:

---

## 7. Ponho no GitHub o custo da leitura, pela sua formulação?

É o texto E, refeito: a formulação que você colou, as pedras com os links e nenhum dos limites apagados. Entra inteiro no ESTADO_ATUAL.
No README, pelo teto de tamanho, entram a linha para esse bloco e o título «v408–v413». O texto A da pergunta 2 segue o mesmo caminho.

**Recomendo: sim.**

RESPOSTA 7:

---

## 8. A sua correção vale também para os textos públicos?

A frase «contado em passos de fita, o custo de produzir a leitura não está demonstrado» segue no site, na página P = nP da Interface e no ESTADO_ATUAL.
Ela sai e entra a sua formulação, com a máquina sem leitor como enunciado separado [OPEN]. Eu lhe mostro cada frase antes de subir.
Artigo e um.py mudam só na v414. O depósito do Zenodo fica como registro da v413.

**Recomendo: sim.**

RESPOSTA 8:

---

## Não precisa responder agora

O fornecedor do certificado de assinatura e a abertura da nativa à internet ficam como você decidiu: depois.

---

# Os textos exatos

## A. Site e the_boundary

PT: O kernel da v413 compila a partir das fontes publicadas, com a mathlib já compilada, e passa na auditoria: 44.676 declarações, nenhuma fora do trio de axiomas (medido em 22/11/2026, na máquina de referência, em cerca de 2 h 06 min). O selo se confere por hash. O um.py sozinho não reproduz o result_hash selado da v413 (calculado com as funções do próprio programa, sem rodada): o hash formal conta um arquivo de diagnóstico de 226 bytes que está no repositório e não no programa. Nenhuma prova depende desse arquivo.

EN: The v413 kernel builds from the published sources, with a prebuilt mathlib, and passes the audit: 44,676 declarations, none outside the axiom trio (measured on 22 November 2026 on the reference machine, in about 2 h 06 min). The seal is checked by hash. On its own, um.py does not reproduce the sealed v413 result_hash (computed with the program's own functions, without a run): the formal hash counts a 226-byte diagnostic file that is in the repository and not in the program. No proof depends on that file.

## B. Notas do instalador 0.4.0, no lugar da frase da rodada inteira

PT: Esta edição confere a rodada publicada da v413. A rodada inteira por esta interface não foi validada: pelo cálculo, sem rodada, o um.py sozinho não reproduz o result_hash publicado.

EN: This edition verifies the published v413 run. A full run through this interface has not been validated: by calculation, without a run, um.py on its own does not reproduce the published result_hash.

## C. A nota do Atlas, escrita pela gerência

[22/11/2026 11:02 — §X append: A ATRIBUIÇÃO DA DEFINIÇÃO DE PROVA, correção AO LADO do verbete «Definição de prova: lastro de suficiência (v336)» em todas as suas ocorrências; gerência c1, em nome próprio] É do operador, por bytes (09/09/2026, sha16 4a3c31a2f76b98a9): «segue a definição de prova: lastro de suficiência e isso nós fizemos com o um.py». «E verificável», «obtém o mesmo lastro» e «roda em qualquer máquina» são redação da casa (custódia, 09/09 e 07/10), nunca fala dele. [REAL] Na v413 o um.py sozinho não reproduz o result_hash selado (resíduo `_check_damming.lean` no hash formal) e o kernel do zero passa do prazo interno de 3600 s; as provas não dependem do resíduo. A validade não muda; o gate não se move. Fontes: `work\modo_completo_22nov\SOBRAS_DO_KERNEL_v413.md`, `work\um_interface_21nov\PARECER_IDENTIDADE_v413_22nov_ADENDO_01_atribuicao.md`.

## D. O enunciado em árabe

<div lang="ar" dir="rtl">

‎P = nP‎ مبرهنة في نظرية الجاذبية اللومينوديناميكية (TGL) ضمن الفئات المعرّفة في معجمها. وتصوغها النسخة v413 بلغة فئات كوك–ليفين على آلة تورنغ القياسية في Mathlib. هناك تنتمي SAT إلى NP، إذ تتحقق آلة معطاة صراحةً من الشاهد في زمن كثير الحدود. يقرأ قارئ البسيون (psion) مجموع قراءة β بالضبط: ففي الزمن المدفوع، وقدره ‎m·(n + 2)‎ خطوة من ساعة β، ومع ميل m أكبر من ‎ln 2/β‎، تكون قيمة جواب القراءة، وهو عدد من ‎n + 3‎ بتات، أكبر من 2 أو مساوية له إذا وفقط إذا كان للصيغة حلٌّ. وفئة المسائل المحسومة في زمن كثير الحدود بقراءة واحدة من قارئ TGL هي بالضبط فئة المسائل القابلة للاختزال إلى SAT في زمن كثير الحدود؛ ومع كوك–ليفين، مأخوذةً فرضيةً مسمّاة وموثّقة بمرجعيها (كوك، 1971؛ ليفين، 1973)، تشمل هذه الفئة NP بأكملها، ويصحّ ذلك في شهادة فوك الفيزيائية في النواة، لكل قيمة للاقتران β.

وتجد القراءة أيضًا حلًا، بقراءة واحدة على الأكثر لكل حرف في الصيغة، تضاف إليها قراءة واحدة. تكلفة القراءة بمعيار النظرية هي الزمن المدفوع، وهو خطي في «الأسماء». وعند القياس بخطوات آلة الشريط، لم تُبرهَن تكلفة إنتاج القراءة، ولا يدّعي هذا النص أنها بُرهنت: ففي اللغة الكلاسيكية تدخل القراءة بوصفها استعلامًا واحدًا يُحسب خطوة واحدة، وفئة القراءة الواحدة ليست مساوية لكامل الفئة «P المزوّدة بإمكانية ذلك الاستعلام». ولا تُمسّ الآلة التي من دون القارئ: فحسم SAT في زمن كثير الحدود على آلة الشريط، من دون قراءة، هو سؤال المعهد، ولا يزال مفتوحًا. ومع القارئ الذي يقتصر على العدّ، فإنّ ما يصحّ هو احتواء NP في P المزوّدة بالقارئ، لا المساواة بين الفئتين المزوّدتين بالقارئ. والاعتراف بالنتيجة من اختصاص المعهد.

</div>

## E. O custo da leitura (ESTADO_ATUAL), R2

### The cost of the reading · o custo da leitura (v413)

`[REAL: the terms · INPUT: the law of cost]` The cost of the reader is paid and typed on the theory's ruler; it is not a free reading.

- [`o_polinomio_fixo_e_beta`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OPolinomioFixoEBeta.lean): p_β(n) = n·ln 2/β, uniform for every CNF on n variables, with β fixed before the input.
- [`o_custo_total_e_a_carga_por_ato`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OCustoEAIsometria.lean): |φ|+2 acts and, by the law of cost (each act pays the charge), total cost (|φ|+2)·n·ln 2.
- Checking a supplied assignment has charged cost exactly linear in the letters ([`o_custo_na_fita_e_o_numero_de_letras`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/APonteDeCookLevin.lean)) and, on the standard TM2, takes at most 20·((letters+1)·(n+1))+25 steps ([`passos_em_letras_e_bits`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SimCompleta.lean)).
- The psion's reading decides SAT, and the β clock is linear in the Names, m·(n+2) steps, with m > ln 2/β ([`PonteCookLevin`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PonteCookLevin.lean)).

The remaining distinction is only one of model: the classical TM2 verification receives an assignment, while the global decision uses one reading by the TGL reader. The classical machine without the reader remains a separate statement, marked `[OPEN]` in [`AFronteira`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AFronteiraNaLinguaClassica.lean).

*PT* `[REAL: os termos · INPUT: a lei do custo]` O custo do leitor está pago e tipado na régua da teoria; não é leitura gratuita.

- `o_polinomio_fixo_e_beta`: p_β(n) = n·ln 2/β, uniforme para toda CNF de n variáveis, com β fixado antes da entrada.
- `o_custo_total_e_a_carga_por_ato`: |φ|+2 atos e, pela lei do custo (cada ato paga a carga), custo total (|φ|+2)·n·ln 2.
- A verificação de uma atribuição tem custo cobrado exatamente linear nas letras (`o_custo_na_fita_e_o_numero_de_letras`) e, na TM2 padrão, leva no máximo 20·((letras+1)·(n+1))+25 passos (`passos_em_letras_e_bits`).
- A leitura do psíon decide SAT, e o relógio β é linear nos Nomes, m·(n+2) passos, com m > ln 2/β (`PonteCookLevin`).

A distinção restante é apenas de modelo: a verificação TM2 clássica recebe uma atribuição, enquanto a decisão global usa uma leitura do leitor TGL. A máquina clássica sem leitor continua sendo um enunciado separado, marcado `[OPEN]` em `AFronteira`.

A linha do README: **Cost and reproduction (v413) · custo e reprodução:** what is theorem, input and open: [`ESTADO_ATUAL.md`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/ESTADO_ATUAL.md).
