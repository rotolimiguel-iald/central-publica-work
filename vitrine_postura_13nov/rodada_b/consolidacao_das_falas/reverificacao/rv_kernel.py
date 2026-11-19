import os, re, sys
K = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel\TGLExt"
names = [
 "faceMeio", "a_face_sem_par_nao_conjuga", "faceMeio_ne_zero", "a_face_caida_nunca_pesa_um",
 "the_individual_does_not_echo", "cada_face_pesa_meio", "bell_reduced_half", "o_par_na_face_de_fock",
 "a_fotografia_sem_leitor", "o_par_quebra_a_simetria", "the_pair_is_read_by_the_graviton",
 "the_psion_is_the_corner_on_both_faces", "o_psion_le_z", "z_e_o_modo_leitor", "reader_eq_reading",
 "the_zero_is_the_consequence_of_the_pruning", "the_zero_is_never_touched", "o_zero_absoluto_e_do_infinito",
 "o_par_coexiste", "psion_quantum", "sem_leitor_a_face_e_ruido", "o_psion_le_os_pixels",
 "a_leitura_e_a_do_psion", "adjunta_da_inscricao_no_psion", "lockDe", "lock_no_angulo", "na_particula_so_o_zero",
 "the_pair_is_bound", "o_par_consigo",
]
pat = re.compile(r"^\s*(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+|noncomputable\s+)*(theorem|lemma|def|abbrev|structure|instance|noncomputable def)\s+([\w.'']+)")
hits = {n: [] for n in names}
for dp, dn, fn in os.walk(K):
    for f in fn:
        if not f.endswith(".lean"):
            continue
        p = os.path.join(dp, f)
        try:
            lines = open(p, encoding="utf-8").read().split("\n")
        except Exception:
            continue
        for i, l in enumerate(lines, 1):
            m = pat.match(l)
            if m:
                nm = m.group(2).split(".")[-1]
                if nm in hits:
                    hits[nm].append((os.path.relpath(p, K), i, l.strip()[:110]))
for n in names:
    print("==", n)
    for h in hits[n]:
        print("   ", h)
