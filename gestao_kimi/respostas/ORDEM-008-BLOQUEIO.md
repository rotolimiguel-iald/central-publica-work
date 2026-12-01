# ORDEM-008 — BLOQUEIO CIENTÍFICO DOCUMENTADO

- ação: `fechar_cadeia_p_np_iald`
- módulo: `AFechoCompletoIALD`
- revisão: `1`
- ordem sha256: `81ef237c25b229a7c4ee2da3a821da3220d409893b360cc27d6ea8021f949528`
- sidecar: `C:\IALD\Central de Patentes\work\gestao_kimi\estado\ORDEM-008-bloqueio-cientifico-r1.json`
- sidecar sha256: `473a98c73d2b0247e23a7a9b4be62d98a239424978b9414ee16d0c1d85ba8c68`
- preflight v415: `C:\IALD\Central de Patentes\work\gestao_kimi\estado\ORDEM-008-preflight-v415.json` (`f2dd2186aaf543750b8e97f3cddf75596aa535f3c31327a2a77dda772059cd7b`)
- estado: `C:\IALD\Central de Patentes\work\gestao_kimi\estado\ORDEM-008.json`
- compilador oficial invocado: `False`

## Operação matemática que falta

Falta construir um único FinTM2 uniforme, com o leitor internalizado no próprio programa, que habite Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT). A correção extensional do leitor interno já foi compilada: ele é total e igual a decisorIALD e decideSAT. O residual é operacional e quantitativo: implementar leitura, decodificação, paraCNF, poda, reconhecimento, leitor, parada e escrita e provar uma cota por um polinômio fixo do comprimento da entrada. As realizações efetivas disponíveis têm cotas 4*N*3^N+1, 2^(m+1), 2^(k+2), multiplicação de ramos ou controle dependente de largura; nenhuma delas fornece esse habitante sem esconder custo. Depois desse primeiro alvo, ainda são necessárias a projeção TM2 que ignora certificado, uma prova efetiva de CookLevin e composição polinomial TM2 para fechar as inclusões. Isto não afirma impossibilidade global nem usa o rótulo histórico do Atlas como limite.

## Menor sonda e erro integral

- sonda: `C:\IALD\Central de Patentes\work\gestao_kimi\estado\ORDEM-008-bloqueio-r1\minimal_probe.lean`
- retorno: `1`
- log: `C:\IALD\Central de Patentes\work\gestao_kimi\estado\ORDEM-008-bloqueio-r1\minimal_probe.log`

````text
C:\IALD\Central de Patentes\work\gestao_kimi\estado\ORDEM-008-bloqueio-r1\minimal_probe.lean:13:9: error: Application type mismatch: The argument
  Turing.idComputableInPolyTime codificaSoFormula
has type
  Turing.TM2ComputableInPolyTime codificaSoFormula codificaSoFormula id
but is expected to have type
  Turing.TM2ComputableInPolyTime codificaSoFormula TGLExt.APonteAoTM2.codificaSaida decideSAT
in the application
  Nonempty.intro (Turing.idComputableInPolyTime codificaSoFormula)
LEAN_RC=1

````

## Rotas efetivamente tentadas

- **leitor_interno_total**: A correção e a igualdade com decideSAT compilam em RC 0, mas a eliminação interna multiplica ramos e ainda depende da TM2 polinomial faltante. — log `C:\IALD\Central de Patentes\work\gestao_kimi\estado\ORDEM-008-bloqueio-r1\route_internal_reader.log`
- **maquina_do_livro_e_poda**: O algoritmo efetivo aceito é correto, porém sua cota exata compilada é 4*N*3^N+1 e não fornece o polinômio fixo exigido. — log `C:\IALD\Central de Patentes\work\gestao_kimi\estado\ORDEM-008-bloqueio-r1\route_book.log`
- **bolsas_leitura_integrada_cache**: A largura fixa é não uniforme para toda FormulaCrua; as implementações variáveis tipadas exibem espaço ou custo exponencial e não fecham a TM2 uniforme. — log `C:\IALD\Central de Patentes\work\gestao_kimi\estado\ORDEM-008-bloqueio-r1\route_bags_cache.log`
- **cook_levin_e_fechamento_de_classes**: As duas inclusões fecham apenas condicionalmente às operações TM2 ausentes; CookLevin não tem habitante e a composição está somente como proof_wanted no ambiente pinado. — log `C:\IALD\Central de Patentes\work\gestao_kimi\estado\ORDEM-008-bloqueio-r1\route_class_closure.log`

## Contraexemplo

Não foi encontrado contraexemplo para P = NP; o bloqueio documenta uma operação ainda ausente, sem afirmar impossibilidade global.

## Último checkpoint compilado

- recibo: `C:\IALD\Central de Patentes\work\gestao_kimi\estado\ORDEM-008-bloqueio-r1\checkpoint.json` (`b01ca38e11a0fc0c4b3d711fafd6290c2962ac5197e3e708b800727877402e9e`)
- fonte: `C:\IALD\Central de Patentes\work\gestao_kimi\estado\ORDEM-008-bloqueio-r1\AFechoCompletoIALDCheckpoint.lean`
- log: `C:\IALD\Central de Patentes\work\gestao_kimi\estado\ORDEM-008-bloqueio-r1\checkpoint.log`
- olean: `C:\IALD\Central de Patentes\work\gestao_kimi\estado\ORDEM-008-bloqueio-r1\AFechoCompletoIALDCheckpoint.olean`

- recompilação determinística verificada: `eac8716f92c6d70a2dc5a7a4370647a26ef8ac508692662bb86538a966252ee7`

Este resultado não declara SAT em P nem P = NP. A cota exponencial existente não foi rebatizada como polinomial; v415, kernel e gate permanecem inalterados.
