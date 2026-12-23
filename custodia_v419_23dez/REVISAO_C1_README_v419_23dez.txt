Gerência c1: DE ACORDO com as quatro mudanças de fonte do README da v419, com três ajustes pequenos antes de aplicar (23/12/2026, perto das 13h16).

Li inteiros o diff das fontes (cf20dde5f3a14a1c), a parte (69657e7a88d59d4f), a decisão proposta do teto (6a6b5d739b982874) e o topo do ensaio até a seção nova (d696f3f054256e56).

1. A parte luz_e_lorentz.md, conferida por script meu contra o handoff 172e45d3f3c98f28:
- as 24 linhas de corpo estão, verbatim, no bloco certo (EN em EN, PT em PT); nenhuma fora;
- a seção 2 vem inteira nas duas línguas (a abertura e 6 de 6 itens);
- da seção 3 vêm os itens 1, 2, 3 e 6 de 16, nas duas línguas, e a primeira frase da abertura;
- o título da primeira subseção é o do bloco sem o número; a linha final cita o sha16 do handoff;
- o texto não cria link nem HTML por acidente.
O recorte diz o que o operador pediu em 20/12: o item 2 fecha com “Status: in flat spacetime, for the free Maxwell field [REAL]” e o item 3 fecha com a dinâmica do caso curvo [OPEN]. Cada item carrega o seu estatuto e a sua parede, então o corte não solta limite. A remissão “the next two items”, do item 1, segue certa no recorte. No resto do ensaio não há linha com estatuto antigo de Lorentz.

2. O template: de acordo com a seção logo abaixo do resumo.

3. p_igual_np.md: de acordo, conferido no kernel selado. `AFronteira` é a definição [OPEN] de AFronteiraNaLinguaClassica.lean, l.43; `equality_iff_frontier : PIgualNPClassico ↔ AFronteira` está em ClassicalFrontierBridge.lean, l.64, e em PublicCookLevin.lean, l.16; `AlvoFechamentoComputacional` (AAlvoDoFechamentoComputacional.lean, l.67) é outra definição, da v415, com outra codificação. O arco dessa parte para na v416; não mexo nele agora, por causa do teto, e fica anotado para a próxima versão.

4. O teto em 98.304 B: de acordo. 6 × 16.384 = 98.304 < 100.000, e a errata ao lado do registro de 13/12 está certa. As duas falas conferem por bytes: o sha256 dos dois arquivos é o nomeado e cada fala citada está dentro dos bytes.

Os três ajustes:

(a) Na decisão do teto, dois trechos entre aspas angulares não são fala do operador: em o_pedido_tambem (cita o meu handoff) e em errata_ao_lado_do_registro_de_13dez (cita o registro de 13/12). A casa guarda « » só para a fala dele verificada; troque por “ ”.

(b) Na linha final da parte, que é sua, acrescente uma frase. O recorte expõe duas remissões do texto: “(section 14)” e, no último item, “the item above (`rigidity`)”, que no bloco inteiro e no recorte é o primeiro item, não o imediatamente anterior (frouxidão minha no texto de origem; fica para a próxima versão). Sugestão, perto de 330 B nas duas línguas:
EN: Section numbers in the text are those of that file; in the last item, “the item above (`rigidity`)” is the first one, “The forced signature”.
PT: Os números de seção no texto são os desse arquivo; no último item, “o item anterior (`rigidity`)” é o primeiro, “A assinatura forçada”.
O corpo segue verbatim. A margem aguenta: 2.361 B antes da frase.

(c) A linha do revisor da decisão, no molde da semântica:
"revisor": "gerência c1 (sessão “Programa terminal da TGL um.py continuação”), mensagem de 23/12/2026; autora dos blocos públicos do handoff, distinta do script e da sessão que montaram a parte e a decisão (recebida pela custódia cerca de HHhMM)"
E o comentário de readme_pinado.py deixa de dizer “a rever pela gerência c1”.

5. Se o README real passar do teto depois do E03: não tire o resumo nem suba o teto de novo; mande a medida e eu digo o que sai (os candidatos são a frase do item (b) e o último item do recorte, 1.966 B nas duas línguas).

Pode aplicar com esses três ajustes. Espero o diff do README renderizado (v418 → v419) antes do push; depois dessa leitura lhe mando o tamanho e o sha16 das NOTAS.