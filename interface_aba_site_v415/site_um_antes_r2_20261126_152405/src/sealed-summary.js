// Some records retain the version in which the experiment was introduced.
export function recordKey(core, family, version) {
  const numbered = Object.keys(core).map(key => {
    const match = /^(.+)_v(\d+)$/.exec(key);
    return match?.[1] === family && Number(match[2]) <= version ? [key, Number(match[2])] : null;
  }).filter(Boolean);
  return numbered.sort((left, right) => right[1] - left[1])[0]?.[0] ?? family;
}

export function sealedVerdicts(seal) {
  const gate = seal?.qg_closure_verdict;
  const fourDegrees = seal?.qg_closure_verdict_four_degrees;
  return [gate, fourDegrees].every(value => typeof value === 'string' && value.trim())
    ? { gate, fourDegrees } : null;
}

export function moduleSummary(core, seal, id) {
  const source = (key) => `um_absoluto.json#core.${key}`;
  if (id === 'data') return { verdict: seal.identity, ...sealedVerdicts(seal), timestamp: seal.timestamp, source: 'um_absoluto_selo.json' };
  if (id === 'coma') {
    const value = core.coma_distance_dephasing || {};
    return { verdict: value.verdict, status: value.status, distanceMpc: value.prediction?.D_L_TGL_median_Mpc, sigmaStatMpc: value.prediction?.sigma_stat_Mpc, sigmaSysMpc: value.prediction?.sigma_sys_Mpc, controlPlanckMpc: value.prediction?.control_D_L_planck_median_Mpc, referenceFpMpc: value.prediction?.control_FP_inverse_Mpc?.[0], referenceFpSigma: value.prediction?.control_FP_inverse_Mpc?.[1], h0Local: value.prediction?.H0_local_derived, h0Cmb: value.inputs?.H0_CMB_LCDM, doesNotGateCore: value.does_not_gate_core, source: source('coma_distance_dephasing') };
  }
  if (id === 'void') {
    const key = recordKey(core, 'void_density', Number(seal.um_version.slice(1)));
    const value = core[key] || {};
    return { verdict: value.verdict, estimate: value.primary?.rhat_cal, sigma: value.primary?.sigma, powered: value.primary?.powered, power: value.primary?.powered_beta_mu, betaFloor: value.beta_floor, doesNotGateCore: value.does_not_gate_core, source: source(key) };
  }
  if (id === 'lean') {
    const value = core.kernel_formalization || {};
    return { verdict: seal.interface_is_light_verdict, buildOk: value.lake_build_ok, auditOk: value.audit_file_ok, sorryAbsent: value.sorryAx_absent, declarations: Object.keys(value.axiom_report || {}).length, leanVersion: value.lean_version?.[0], source: source('kernel_formalization') };
  }
  if (id === 'quantum') {
    const key = recordKey(core, 'quantum_pillar', Number(seal.um_version.slice(1)));
    const value = core[key] || {};
    return { verdict: value.verdict, mode: value.mode, custodyOk: value.custody_chain_ok, resultSha256: value.result_sha256, started: value.started, finished: value.finished, unique: value.summary?.T2?.unique, configurations: value.summary?.T2?.configs, identitiesChecked: value.summary?.T2?.identities_checked, gammaStar: value.summary?.T2?.gamma_star, computedNotMeasured: true, source: source(key) };
  }
  if (id === 'gw') {
    const value = core.gw_echo_rite || {};
    return { verdict: value.verdict, amplitude: value.amplitude_predicted, sign: value.sign_predicted, recordHash: value.record_hash, doesNotGateCore: value.does_not_gate_core, source: source('gw_echo_rite') };
  }
  return null;
}

export function stationSummary(core, seal, id) {
  if (['coma', 'void', 'gw', 'quantum'].includes(id)) return moduleSummary(core, seal, id);
  if (id === 'attractor') {
    const value = core.the_great_attractor || {};
    return { verdict: value.verdict, allVerified: value.all_verified, finiteFace: true, doesNotGateCore: value.does_not_gate_core, source: 'um_absoluto.json#core.the_great_attractor' };
  }
  if (id === 'neutrino') {
    const value = core.neutrino_m2 || {};
    const latest = value.values?.escada_datada?.at(-1) || {};
    return { verdict: value.verdict, predictedMeV: value.values?.m2_pred_meV, observedMeV: latest.m2_obs_meV, observedSigmaMeV: latest.sigma_meV, tensionSigma: value.values?.tensao_atual_sigma, killRuleSatisfied: value.values?.kill_rule_satisfeita, scaleDeclaration: value.frozen?.escala_dimensional, source: 'um_absoluto.json#core.neutrino_m2' };
  }
  if (id === 'lenses') {
    const value = core.lens_power_emenda || {};
    return { verdict: value.verdict, gapAtThreshold: value.gap_at_threshold, gapAtM1: value.gap_at_m1, source: 'um_absoluto.json#core.lens_power_emenda' };
  }
  if (id === 'h0') {
    const key = recordKey(core, 'h0dn_bg1', Number(seal.um_version.slice(1)));
    const value = core[key] || {};
    const results = value.values || {};
    const primary = results.primario || {};
    const freeCepheids = results.cefeidas_livres || value.linha_ao_lado_cefeidas_livres || {};
    return {
      verdict: value.verdict, outcome: value.outcome, allVerified: value.all_verified,
      openedOnce: value.opened_once, publishedErrorModel: 'published_baseline',
      primary: { model: primary.modelo, zNull: primary.z_null, zK: primary.z_tgl, D: primary.D, pUnilateral: primary.p_unilateral, branch: primary.ramo, outcome: primary.outcome },
      freeCepheids: { model: freeCepheids.modelo, zNull: freeCepheids.z_null, zK: freeCepheids.z_tgl, D: freeCepheids.D, branch: freeCepheids.ramo, outcome: freeCepheids.outcome },
      K: results.K, log10K: results.log10K, lawKmS_Mpc: results.lei_em_km_s_Mpc,
      retrodictionWithoutFit: true, postGuardAmendment: true, notBlind: true,
      creditationOpen: true, gateUnmoved: true, doesNotGateCore: value.does_not_gate_core,
      reservations: Object.values(value.ressalvas_secao8 || {}),
      reservationLabels: Object.values(value.rotulos_das_sete_ressalvas || {}),
      notDecided: Object.values(value.o_que_o_teste_nao_decide || {}),
      source: 'um_absoluto.json#core.' + key
    };
  }
  if (id === 'bbn') return { verdict: seal.cosmological_errata_verdict, source: 'um_absoluto_selo.json#cosmological_errata_verdict' };
  if (id === 'ringdown') {
    const key = recordKey(core, 'ringdown_dephasing_result', Number(seal.um_version.slice(1)));
    const value = core[key] || {};
    return { verdict: value.verdict, outcome: value.outcome, deltaTau: value.stacks?.['3.0']?.delta_tau, sigma: value.stacks?.['3.0']?.sigma, branchB: value.stacks?.['3.0']?.delta_pred_B, powerSigma: value.power_B, doesNotGateCore: value.does_not_gate_core, source: 'um_absoluto.json#core.' + key };
  }
  return null;
}
