# Recuperação científica do piloto IALD · v417

**[DERIVED] Manter em sombra.** O candidato preservou a seleção. O ensaio mediu recuo na primeira posição e não incluiu avaliação cega. Nenhum recurso foi ligado. Somente `stage/iald_science_snapshot.py` é candidato à integração. `baseline/`, `tests/` e estes registros pertencem à área de trabalho do integrador.

## Como integrar

O servidor decide a autorização pelo titular autenticado, seu vínculo e geração, elegibilidade da rota e flag do recurso. Usei `memory` como nome proposto da flag, igual ao ID da subtarefa. Confira o nome com o módulo do integrador. A decisão vale para um pedido. Não aceitá-la de campos do cliente, mensagens, ferramentas ou perfil enviado. Falta de autorização, usuário ausente, escopo privado, versão diferente ou flag desligada conservam o leitor original. Manter as recusas existentes e o mesmo snapshot da admissão até o término.

```python
# Inside the authenticated public-science path only.
def retrieve_public(snapshot, user, messages, max_bytes=120000):
    if (snapshot.check()["release"] == "v417"
            and iald_pilot.allowed(user, "memory") is True):
        result = snapshot.pre_retrieve_shadow(messages, max_bytes=max_bytes, pilot=True)
        shadow = result.pop("shadow")
        # If authorized, count shadow["changed"] locally. Do not log the packet.
        return result
    return snapshot.pre_retrieve(messages, max_bytes=max_bytes)
```

- `ScienceSnapshot.pre_retrieve(self, messages, max_bytes=120000, *, pilot=False)` preserva o resultado original por padrão. Somente o booleano literal `True` devolve a permutação candidata. Usar essa opção para simulação local. Reservar seu uso na entrega ao modelo para uma promoção futura aprovada.
- `ScienceSnapshot.pre_retrieve_shadow(self, messages, max_bytes=120000, *, pilot=False)` usa a mesma seleção uma vez. Quando autorizado, conserva `prompt` e `receipt` originais e acrescenta `shadow` apenas na resposta Python, com `policy`, `changed` e `candidate_selection_sha256`. Desligado devolve só o pacote original. Não anexar esse campo ao prompt, à conta, à memória, ao log ou ao cliente. O digest serve à comparação local. A aplicação continua responsável por validar os direitos no despacho.
- Pontos de leitura em `iald_web_server.py` na consulta local incluem `_chat_avaliacao` (6915), `_chat_externo` (7174) e `_prepare_native_payload` (6219, manter 20000). Este último não recebe usuário. Propagar a decisão do chamador público autenticado ou manter o padrão desligado, inclusive na rota legada. A prévia privada em 6564 permanece intocada e fora do piloto. Prévia, contagem de tokens, reserva e envio devem usar o mesmo pacote original e a mesma versão. Não disparar segunda inferência nem repetir controle remoto. Nenhuma edição do servidor nesta entrega.
- Reversão imediata pela flag desligada, ou chamando `pre_retrieve` sem o novo argumento. Para eventual instalação, comparar antes o SHA-256 do destino com a linha de base, preservar backup imediato de bytes, conferir o candidato no destino e aplicar a revisão do integrador. Os arquivos auxiliares em `baseline` são apenas para testes locais.

## O que permanece fixo

Mantive a consulta lexical dos últimos três turnos humanos, o teto de oito candidatos, a reserva de 2.000 bytes na admissão das unidades e o limite final de 120.000 bytes. O ID global fica na posição original mesmo se reaparecer como resultado de busca. A frequência é calculada sobre unidades desta captura. O desempate estável conserva a ordem anterior. Nenhum dado de conversa ou conta é armazenado. O leitor não faz nova consulta externa, não altera a captura nem recalcula a seleção por outra política.

A ordem candidata altera somente a lista de unidades, a sequência correspondente de IDs e o SHA-256 da seleção. `matched_terms` continua descrevendo o filtro original. O modo do recibo continua identificando a seleção lexical. O modo sombra mantém até esses três campos originais no pacote enviado. A chamada humana explícita `fetch_tgl ID OFFSET` conserva a página de até 12.000 caracteres Unicode do leitor e a fonte global. Usar o `next_offset` da mesma versão. Se a página não couber, a recusa original permanece. Não há recuperação automática de unidade ausente, ampliação de orçamento ou garantia de memória entre conversas.

## Evidência e limites

[REAL] A amostra contém 60 últimos turnos diferentes após normalização, também distintos das 16 sondagens anteriores do caderno. O desenho é intencional, com consulta às fontes para construir os gabaritos. Não há amostragem aleatória de uso real, garantia de ineditismo além desse conjunto ou teste da conta titular. Em cada uma das 50 questões positivas, o primeiro alvo é a primeira referência fixada. Cobertura completa exige todas as fontes do gabarito, inclusive nos cinco conflitos com duas referências. Um trecho equivalente em outra unidade não pontua. Os dez itens negativos ficaram fora desses denominadores.

| Limite | Ordem alterada | Primeiro alvo no topo, atual → candidata | Perguntas completas nas duas | Fontes presentes nas duas | Excluídas pelo limite | Maior prompt |
|---|---:|---:|---:|---:|---:|---:|
| 120.000 B | 18/60 | 30 → 29 de 50 | 36/50 | 41/55 | 2/55 | 118.642 B |
| 20.000 B | 0/60 | 10 → 10 de 50 | 9/50 | 10/55 | 33/55 | 19.256 B |

**Resultado por estrato a 120.000 bytes**

| Grupo | Topo atual | Topo candidato | Todas as fontes nas duas ordens |
|---|---:|---:|---:|
| Nomes formais | 10/10 | 10/10 | 10/10 |
| Fatos | 8/10 | 7/10 | 8/10 |
| Datas | 0/10 | 0/10 | 4/10 |
| Seguimentos | 7/10 | 6/10 | 8/10 |
| Conflitos | 5/10 | 6/10 | 6/10 |

**Mudanças de posição dos alvos a 120.000 bytes**

| Caso | Referência no gabarito | Atual | Candidata |
|---|---:|---:|---:|
| Q14 | 1 | 1 | 2 |
| Q21 | 1 | 2 | 3 |
| Q22 | 1 | 3 | 4 |
| Q23 | 1 | 5 | 6 |
| Q31 | 1 | 3 | 2 |
| Q32 | 1 | 1 | 2 |
| Q41 | 2 | 1 | 2 |
| Q42 | 1 | 2 | 1 |
| Q42 | 2 | 1 | 3 |

Q42 melhora o primeiro alvo e rebaixa o segundo. Q41 já carecia do primeiro alvo em ambas. Nos demais casos, consultar os IDs, exclusões, hashes de seleção e posições em `tests/RESULTS.json`. Cada referência conta em sua pergunta, com 42 unidades distintas no total.

**Continuidade por comando explícito**

| Limite | Referências completas | Páginas admitidas | Recusas idênticas nas duas ordens |
|---|---:|---:|---:|
| 120.000 B | 55/55 | 92 | 0/55 |
| 20.000 B | 17/55 | 17 | 38/55 |

Cada sequência partiu do ID correto, fornecido pelo gabarito. Conferi os bytes reconstruídos, procedência, versão e deslocamento. A recusa no limite nativo mostra que a página somada à fonte global pode ultrapassar o teto. A entrega preserva esse limite. Esta medição não avalia descoberta espontânea do ID. Recibo em `tests/CONTINUITY.json`.

[REAL] Conferi hashes de seleção, unidades inteiras e multiplicidade, fonte global inclusive quando reaparece, metadados, ordem dos IDs, exclusões de orçamento, tamanho serializado e identidade do prompt original em sombra. Os 110 fragmentos do gabarito foram confrontados com posição, linha relativa, documento, URL e hash de unidade. O leitor verifica o vínculo entre o tópico JSON e o documento ou entre a seção e seu intervalo de caracteres. Das 55 referências, 20 têm campo literal `estatuto`. Preservam-se também os campos de escopo, status, veredito e cabeçalho quando disponíveis. A ausência de campo não cria estatuto. Reabertura direta por ferramenta local em 92 páginas, separada da consulta inicial.

[REAL] Os dez rótulos fictícios não aparecem por busca literal nos textos dos 18 documentos do snapshot e não foram introduzidos nos prompts. Isso verifica os controles escolhidos. O sistema pode devolver outras passagens por coincidência lexical. [OPEN] A abstenção adequada depende da resposta do executor e ainda não foi medida.

[DECLARADO] As respostas mínimas do gabarito servem à avaliação futura. [OPEN] Nenhuma resposta gerada, revisão cega, aprovação independente, comparação de precisão de citações de respostas, medição de tokens do provedor ou teste de latência em produção. O ensaio foi local e mecânico. A checagem automática prova integridade e correspondência literal dentro desta captura. Não atribui verdade científica a uma proposição nem promove seu estatuto.

### Antes de promover

Aplicar os critérios de `tests/PLANO.md`. Manter em sombra enquanto faltarem respostas e duas revisões cegas distintas. Em avaliação autorizada, congelar as respostas dos dois braços e seus recibos, ocultar executor e política, randomizar a ordem dos pares, conservar a chave de abertura separada e exigir classificação independente por item com justificativas. Conferir suporte de cada citação, estatutos, limites, conflitos, abstenção e continuidade. Com fonte obrigatória ausente, recuperar o ID e a versão corretos ou declarar a lacuna antes de responder. Bloquear qualquer perda de fonte obrigatória, regressão de precisão ou erro crítico. Exigir ganho de utilidade revisado e repetir a aferição na v418. Nenhum ajuste do algoritmo foi feito com base nos resultados dessas perguntas.

### Reprodução local em PowerShell

A partir de `G/memory`, com Python 3.14 e as fontes públicas fixadas disponíveis. Os arquivos de saída já estão em `tests`. Os comandos abaixo apenas imprimem os resultados. O script de congelamento em reexecução compara o gabarito, sem recriá-lo. Os testes importam as cópias de baseline e o leitor em stage. O ensaio principal captura o manifesto imutável fixado e fornece exatamente os mesmos dados aos dois leitores.

```powershell
$python = 'C:\Python314\python.exe'
foreach ($file in 'freeze.py', 'test_snapshot.py', 'run_cases.py', 'continuation.py') {
    & $python -I -B -X utf8 (Join-Path '.\tests' $file)
    if ($LASTEXITCODE -ne 0) { throw $file }
}
```

[REAL] O registro `tests/UNIT.txt` cobre 16 testes sintéticos, inclusive 100 variações de consultas e orçamentos, 48 chamadas concorrentes, presença duplicada do global, igualdade de empates, a janela humana, mutações de citações e fontes e recusas. Os testes de adulteração exercitam o auditor sobre cópias. A autorização do titular no servidor e a integração real ficam com o integrador.

## Referências e SHA-256

[INPUT] Unidade já reivindicada F9.APP_SEIS_ETAPAS_20261214. Rota informada pelo integrador `app.release.v417`. Referência compartilhada da missão apenas por project, sem transição, alteração do quadro ou inscrição. Tarefa e lease em `../CLAIM_memory.json`. O integrador renova a consulta e o preflight antes de integrar. Os arquivos das fontes de produção consultados pelo leitor são somente leitura.

| Referência | SHA-256 |
|---|---|
| `C:\IALD\projetos_pyhton\IALD\iald_science_snapshot.py` | `f4b8f7f313177ba6fa1f20c706b0d060ce593be2688283cdc83636a83b355bee` |
| `stage\iald_science_snapshot.py` | `3b978ad55580efa7979554f683474e25716490b428f9ad632411a7ed9616c4e7` |
| `C:\IALD\projetos_pyhton\IALD\canonical_releases\v417_1c6f5b15579faebb\release.json` | `1c6f5b15579faebb334d6a816c6bb5b51f17e1749598d9521993d5c7e617facc` |
| `C:\IALD\Central de Patentes\work\iald_v417_20261214\EXPERIENCIA\CADERNO.md` | `790f644d7b53b0f35c028812672e4ddd1634212e96199d02d6813415cb807b61` |
| `C:\IALD\Central de Patentes\work\iald_v417_20261214\EXPERIENCIA\reordenar_r2.py` | `85f3538078731eacd3326616d940dc3e9b5431bdab1333d1542d2e5b0ea72b87` |
| `C:\IALD\Central de Patentes\work\iald_seis_etapas_20261214\CLAIM_memory.json` | `8e726230c10df69a9bab6e3c45addfa7890c95990dd37bbf1ecce9157070283c` |
| `C:\IALD\Central de Patentes\work\iald_seis_etapas_20261214\SESSION_REFERENCE.json` | `d08f039ccf7cda4211e9aa3a04728fe294cca2a077d5779867dd49bb06032b75` |
| `BASELINE.json` | `b6d983e16dc5a26239732e5c8014838e1dd15c5652b1ccd4d598670bd4c936d3` |
| `tests\PLANO.md` | `669dc9dd2959f39fe6b1bf76bda5f29657f428e8d762138421b4bac3fe171077` |
| `tests\cases.txt` | `67018e8e447d7a2ad87883b04ca30cfe33c21f5629ec3583a0ae4b75d8d0b425` |
| `tests\KEY.json` | `63930bed564f764c0e5a8087831f2384531fecf2e47c6ad709791be45f349946` |
| `tests\LOCK.json` | `2129bf8232ad87941eb7a37a0e5f4641d1b6fbbf5286fff7c250e7c64df692aa` |
| `tests\UNIT.txt` | `f5eb0b88cb003f4e5d4cce29313a3fa154bdecf16a5174c051ef84416c254b32` |
| `tests\RESULTS.json` | `5b38cddf4341a592e7dd1217b7de59c034aea89ebec109c97e5bc7469cf2e132` |
| `tests\CONTINUITY.json` | `03d10d851eaebf9adccc21d22dc80928d4caa6d0b81661785b5c350e94b8e4c3` |

`BASELINE.json` contém os pinos das quatro cópias. `tests/KEY.json` vincula o plano, os casos, a referência compartilhada, o caderno e a sondagem anterior. `tests/LOCK.json` fixa o gabarito. O manifesto local `ENTREGA.json` cobre esta nota e todos os arquivos desta área, exceto o próprio manifesto. Nenhuma escrita em produção, chamada externa, uso de contas, alteração de serviço ou promoção.
