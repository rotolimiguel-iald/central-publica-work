# LEIA_ACOM — conjunto ACOM das pastas frias do work (14/11/2026)

Ordem do operador (14/11/2026): «concordo com a regra para não encher de novo. pode prosseguir», respondendo a «Quer que eu rode o ACOM nas três pastas frias esta noite?». Feito pela sessão central-de-patentes-be (gerente central do LAR MIGUEL).

- Pastas: rite394_20261015, fecho_objetivo_o25, v388_kernel (em `C:\IALD\Central de Patentes\work`).
- 698318 arquivos, 147.96 GB; 223681 cópias de conteúdo repetido guardadas uma vez só; contêineres somam 17.84 GB.
- Formato: ACOM_ARCHIVE v1 do dispositivo ACOM (BR 10 2025 026951-1), `acom_archive.py`, sem cifra.
- Ensaio de restauração completo antes de apagar: OK (698318 arquivos; 3052 comparados byte a byte).
- Ficaram nas pastas, no lugar, os arquivos citados pela regra de `C:\IALD\Central de Patentes\work\espaco_lar_14nov\referencias_frias_refinadas.json` (sha256 3125b87c94c9df41d378ef5f07239f52ed06589095ee7c8fdac45a1e5780c232): apontados por memória, rotas, scripts ou bancada, e os publicados no repositório público central-publica-work. Inventários (listas de tudo o que se viu) não contam.

## Restaurar

```
python "C:\IALD\Central de Patentes\work\_ACOM_FRIO_14nov\restaurar_acom_frio.py" "C:\IALD\Central de Patentes\work\_ACOM_FRIO_14nov" <destino> --pasta <nome da pasta>
```

Sem `--pasta`, restaura as três. O `acom_pack.py unpack` também lê cada parte, mas sem recriar as cópias nem as datas originais.

## Arquivos do conjunto (sha256 lido do arquivo)

- `INDICE.json.xz` — c269247c54f4c0ec6546e6226b3fda0c46c6c9389ecb2676dd1f619cbb3cccc9
- `parte_000.acom` (o índice empacotado) — f227daecbee3c731f470caf15405dc27f146c07d08b561772da84f84dae7f9d4
- `restaurar_acom_frio.py` — 0071dd480b0a20ae5a11fc5dd93b500adb33cd87e50991686d4bf27a3f6f2b9c
- `parte_001.acom` — 6222a0c1c37068c417051b60882e1a45ecd130d1c5eac68838275cf178762239 — 846 arquivos, 1.46 → 0.04 GB — de `fecho_objetivo_o25\__pycache__\neff_protocol_evaluate.cpython-312.pyc` a `fecho_objetivo_o25\kernel\.lake\build\ir\TGLExt\F1Fecho394\OrbitalSpatialLorentzR2.c.hash`
- `parte_002.acom` — 1161ff0b9e0d42d608e9abb2ca5cf9a87788e3483e6297e5d67cdbd34198463c — 831 arquivos, 1.46 → 0.04 GB — de `fecho_objetivo_o25\kernel\.lake\build\ir\TGLExt\F1Fecho394\OrbitalSpatialLorentzR2.setup.json` a `fecho_objetivo_o25\kernel\.lake\build\ir\TGLExt\NullMomentumDual.c.hash`
- `parte_003.acom` — 8d9db3972269e81d91467b4e7d1c783e936e871e7cc4161a334d279f1b682aa6 — 915 arquivos, 1.46 → 0.04 GB — de `fecho_objetivo_o25\kernel\.lake\build\ir\TGLExt\NullMomentumDual.setup.json` a `fecho_objetivo_o25\kernel\.lake\build\ir\TGLExt\ShootingLocalInverse.c.hash`
- `parte_004.acom` — 583ddb51a1b648c7e12059f19393ec85e0129eef914cceff060fc90d2e15d4eb — 798 arquivos, 1.46 → 0.04 GB — de `fecho_objetivo_o25\kernel\.lake\build\ir\TGLExt\ShootingLocalInverse.setup.json` a `fecho_objetivo_o25\kernel\.lake\build\ir\TGLExt\UnitaryStateDerivative.c.hash`
- `parte_005.acom` — d59fa6c3749be05ea2a900c57bbc6d110d384379129678b2635a5d6a83a5857c — 801 arquivos, 1.46 → 0.04 GB — de `fecho_objetivo_o25\kernel\.lake\build\ir\TGLExt\UnitaryStateDerivative.setup.json` a `fecho_objetivo_o25\kernel\.lake\build\ir\TGLExt\V351ScalarRightActionLimits.c.hash`
- `parte_006.acom` — e05615ace6ff1bdb482e0fc96b983b919e7f53f244def6a200b444d55b10888b — 19932 arquivos, 1.76 → 0.70 GB — de `fecho_objetivo_o25\kernel\.lake\build\ir\TGLExt\V351ScalarRightActionLimits.setup.json` a `fecho_objetivo_o25\kernel\.lake\packages\mathlib\.lake\build\ir\Mathlib\Computability\TuringMachine\Config.c.hash`
- `parte_007.acom` — 30789b745ad10b7cae21e17891ac1226ebe01866fcc6ebfb14256b138df40eaa — 30300 arquivos, 1.46 → 0.32 GB — de `fecho_objetivo_o25\kernel\.lake\packages\mathlib\.lake\build\ir\Mathlib\Computability\TuringMachine\PostTuringMachine.c` a `fecho_objetivo_o25\kernel\.lake\packages\mathlib\.lake\build\lib\lean\Mathlib\Analysis\CStarAlgebra\ContinuousFunctionalCalculus\Instances.olean.hash`
- `parte_008.acom` — 4013c9f007ff4e367527893656a24b6ff1e25c3d78284b9aac2605aeea011455 — 26004 arquivos, 1.46 → 0.36 GB — de `fecho_objetivo_o25\kernel\.lake\packages\mathlib\.lake\build\lib\lean\Mathlib\Analysis\CStarAlgebra\ContinuousFunctionalCalculus\Instances.olean.private` a `fecho_objetivo_o25\kernel\.lake\packages\mathlib\.lake\build\lib\lean\Mathlib\Data\Seq\Basic.olean.hash`
- `parte_009.acom` — 091bb119d1afbc483e4670c9f1d922200cb451f91a55ebbe53043d907be37cbc — 23316 arquivos, 1.46 → 0.36 GB — de `fecho_objetivo_o25\kernel\.lake\packages\mathlib\.lake\build\lib\lean\Mathlib\Data\Seq\Basic.olean.private` a `fecho_objetivo_o25\kernel\.lake\packages\mathlib\.lake\build\lib\lean\Mathlib\RingTheory\Coalgebra\CoassocSimps.ilean.hash`
- `parte_010.acom` — 48b18c660785202da028bc43e5466b15d6fff6c811c26cf1ba84fe6987ecb23a — 28464 arquivos, 1.46 → 0.34 GB — de `fecho_objetivo_o25\kernel\.lake\packages\mathlib\.lake\build\lib\lean\Mathlib\RingTheory\Coalgebra\CoassocSimps.ir` a `fecho_objetivo_o25\kernel\.lake\packages\proofwidgets\widget\js\RefreshComponent.js`
- `parte_011.acom` — 38942f1c61de38e23e8ed14393a1dd6fa92afdfe86e88018d35109af66578809 — 9996 arquivos, 0.76 → 0.56 GB — de `fecho_objetivo_o25\kernel\.lake\packages\proofwidgets\widget\js\rubiks.js` a `rite394_20261015\cache\diamante_rede\scripts\rodada_massas_pequenas.py`
- `parte_012.acom` — c4a584984453014da6c0490650f066d118eb04f742a08e37d72d1771e6a31dcd — 15 arquivos, 2.50 → 1.69 GB — de `rite394_20261015\cache\galaxies\nsa_v1_0_1.fits` a `rite394_20261015\cache\lensing\act_dr6\kappa_alm_data_act_dr6_lensing_v1_baseline.fits`
- `parte_013.acom` — fdb2837584c3cf00689042acb2091276070aea8681d9c9e707543d8a0f9e2f29 — 2 arquivos, 1.50 → 0.03 GB — de `rite394_20261015\cache\lensing\act_dr6\mask_act_dr6_lensing_v1_healpix_nside_4096_baseline.fits` a `rite394_20261015\cache\lensing\act_dr6\N_L_kk_act_dr6_lensing_v1_baseline.txt`
- `parte_014.acom` — c9f9892310b577c2316c99a6ce74f9b4155f961ba26e3f3ad5434d22ac0f9bf4 — 1 arquivos, 16.50 → 10.51 GB — de `rite394_20261015\cache\lensing\kids1000\KiDS_DR4.1_ugriZYJHKs_SOM_gold_WL_cat.fits` a `rite394_20261015\cache\lensing\kids1000\KiDS_DR4.1_ugriZYJHKs_SOM_gold_WL_cat.fits`
- `parte_015.acom` — 0cda9118e2edcf0be997fac527e71d3cb1bfede8ac2ebdceb5a3ae3a824196f7 — 188 arquivos, 2.01 → 1.42 GB — de `rite394_20261015\cache\lensing\planck\COM_Lensing_4096_R3.00.tgz` a `rite394_20261015\cache\tlm_memo\737357d512b4e987547c9152284df81159c595fa2462e417af9582a58bddea10.npy`
- `parte_016.acom` — 90b689755af1a6c77c6044d9a3d3071479d3d36e18c5deac8405ef40e10f9258 — 318 arquivos, 1.96 → 0.71 GB — de `rite394_20261015\cache\tlm_memo\73ff00319bd43b921fd2738e89589584172dc40f46d4fea71c9046ea3389fe86.npy` a `rite394_20261015\miktex_data\miktex\data\le\pdftex\latex.fmt`
- `parte_017.acom` — 7e4d439c3bf9d600dd6bd5a2a018a36ed6be3e254d8ef58e1413dd79a7baaef2 — 93598 arquivos, 1.92 → 0.49 GB — de `rite394_20261015\miktex_data\miktex\data\le\pdftex\pdflatex.fmt` a `rite394_20261015\r3\tgl_kernel\.lake\build\ir\TGLExt\F1Fecho394\BosonicSectors.c.hash`
- `parte_018.acom` — efd00d334c942dc1625867cae561c4f7b4bf11c55618194c2da6564f8b9f559c — 200000 arquivos, 0.65 → 0.12 GB — de `rite394_20261015\r3\tgl_kernel\.lake\build\ir\TGLExt\F1Fecho394\BosonicSectors.setup.json` a `v388_kernel\kernel_src\.lake\packages\mathlib\.lake\build\lib\lean\Mathlib\CategoryTheory\Monoidal\Rigid\Functor.trace`
- `parte_019.acom` — a77b5128b0934eac9efc8cc72719120f57f3f8395279229d8bcea20259271d80 — 38312 arquivos, 0.02 → 0.02 GB — de `v388_kernel\kernel_src\.lake\packages\mathlib\.lake\build\lib\lean\Mathlib\CategoryTheory\Monoidal\Rigid\FunctorCategory.ilean.hash` a `v388_kernel\TheCouplingRunsBoundedBelow.lean.antes_afericao`
