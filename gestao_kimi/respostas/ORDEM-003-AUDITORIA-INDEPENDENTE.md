# ORDEM-003 r4 — AUDITORIA FINAL INDEPENDENTE: PASS

- Data: `2026-11-29 07:47 -03:00`.
- Revisor independente: `codex:/root/official_final_audit`.
- Ordem: `ORDEM-003`, revisão `4`, ação `fechar_ramos_decide_pivo`.
- Ordem SHA-256: `07928c0412d35e3d86a5642e65597442d73a0b6645d994f694bdf9e23913d187`.
- Estado: `CONCLUIDA`, stage `completed`, ciclo `1`.
- Estado SHA-256: `a2162cec64069a9a12e67e1012ea4015c3df4f62bc9b0e0bdbda1614324430c3`.

## Resultado formal medido

- Fonte ativa e candidata SHA-256: `9304df66a6968d4c077cb1739b768f591192224576c0bb4b04b9bb62880849df`.
- Sete alvos registrados e declarados exatamente uma vez.
- Recibo SHA-256: `df55e6904d0f045ae698378dd019114dbe19c102138841ce63645dbafcd1b1e3`.
- Lean `4.31.0`: `rc=0`, `sorry=false`, `axiomas_novos=false`.
- Log SHA-256: `ea2f67782ee951eb37a4c8fa1c6c4f870ccff5540d3c1a9fd1cb051b4c7da34a`.
- Olean SHA-256: `e356aceb7f1d683da932a47f515e26b2af7a85db55d841c5b3b95e9127f4c232`.
- Oito relatórios `#print axioms` validados exatamente uma vez; somente `propext`,
  `Classical.choice` e `Quot.sound`; `custoRamoDecideSome` não depende de axiomas.
- O log não contém `error:` nem `sorryAx`.

## Ressalva factual preservada

O JSON do compilador pinado lista seis dos oito relatórios porque o Lean quebrou os relatórios
de `bloco_transforma_pivo_apagado_av` e `bloco_transforma_pivo_aceso_av` em múltiplas linhas.
Os dois registros integrais estão no log bruto. O handler local lê esse log, exige cada relatório
exatamente uma vez, cruza os seis já presentes no JSON e recupera somente os dois ausentes;
conflito, ausência, duplicata, formato inválido ou axioma fora do trio bloqueiam a conclusão.
O recibo original não foi reescrito.

## Preservação

- Backup byte a byte da baseline: SHA-256
  `84d0af6ed329bd2f228a62ebf368f32ab6bdf45975f191785efd37b196d1822e`, `225990` bytes.
- Ordem original e `ORDEM-003-tipos.txt` permanecem intactos.
- `um.py` v415, `OSolverGF2.lean`, Atlas e README da memória comum conferem os hashes prévios;
  nenhum deles foi editado.

Veredito independente: `PASS`.
