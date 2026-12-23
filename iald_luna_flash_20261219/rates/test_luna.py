import hashlib, math, sys, tempfile, unittest
from pathlib import Path
from unittest.mock import Mock, patch
from types import ModuleType

ROOT = Path(__file__).resolve().parent
sys.path[:0] = [str(ROOT / "stage"), "C:/IALD/projetos_pyhton/IALD"]
for name in ("iald_app_memory", "iald_jev_control", "iald_memoria_canonica"):
    sys.modules[name] = ModuleType(name)
sys.modules["iald_memoria_canonica"].payload_tokens = Mock(side_effect=AssertionError)
import iald_motores as m
import iald_orcamento as b
import iald_wallet_runtime as wr

MODEL = "gpt-6-luna"
class Luna(unittest.TestCase):
    def setUp(self):
        self.cfg = m.carregar_config({"IALD_OPENAI_MODELO": MODEL}.get)
        self.cfg.cota_global_usd = 10

    def test_config(self):
        self.assertEqual(self.cfg.precos(MODEL), (.1, .01, .5, .125))
        self.assertEqual(self.cfg.janela, 1050000)
        self.assertEqual(m.janela_do_plano(self.cfg, m.GRATUITO), 32768)
        self.assertEqual(m.carregar_config({}.get).modelo, m.MODELO_MAIS_BARATO)
        self.assertEqual(self.cfg.precos("gpt-5.6-luna"), (.2,.02,1.2,.25))

    def test_payload(self):
        self.cfg.max_saida_pensar = 200000
        for effort in ("none", "minimal", "", "low", "medium", "high", "xhigh", "max"):
            self.cfg.esforco_pensar = effort
            p = m.montar_payload(self.cfg, MODEL, [], "think")
            self.assertEqual(p["model"], MODEL)
            self.assertEqual(p["reasoning_effort"], "low" if effort in ("none","minimal","") else effort)
            self.assertEqual(p["max_completion_tokens"], 128000)
        with self.assertRaises(ValueError):
            m.montar_payload(self.cfg, MODEL, [], "think", ferramentas=[{}])
        self.assertEqual(m.montar_payload(self.cfg, MODEL, [], ferramentas=[{}])["reasoning_effort"], "none")

    def run_call(self, n, extra, expected):
        with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
            db = b.SpendingGuard(Path(tmp)/"guard.db")
            wallet = wr.Wallet(Path(tmp)/"wallet.db")
            owner = hashlib.sha256(b"offline fixture").hexdigest()
            wallet.ensure_account(owner)
            def balance():
                return wallet.snapshot(owner)["balance_nano_usd"]
            before = balance()
            wallet.begin_task(owner, "test-task")
            task = wr.Task(wallet, owner, "test-task", "fixture")
            guard = wr.Guard(db, task, "openai")
            ledger = Mock()
            legacy = m.ContaDoPedido(ledger,"fixture",MODEL,self.cfg.precos(MODEL))
            account = b.ReservedAccount(guard,legacy,self.cfg,"fixture",False,MODEL)
            payload = m.montar_payload(self.cfg, MODEL, [], "think", max_tokens=1000)
            with patch.object(b, "input_estimates", return_value=(n,n)):
                account.iniciar_chamada(payload)
            bound = math.ceil(n*b.RESERVATION_MARGIN)
            cap = (bound*.125+500 if bound<=272000 else bound*.25+750)/1e6
            self.assertAlmostEqual(db.used_today(),cap,12)
            usage = dict(prompt_tokens=n, completion_tokens=1000,
                         prompt_tokens_details=dict(cached_tokens=4000, **extra))
            if expected is None:
                with self.assertRaises(b.BudgetError):
                    account.uso(usage)
                self.assertAlmostEqual(db.used_today(),cap,12)
                return
            account.uso(usage)
            account.fechar()
            self.assertAlmostEqual(db.used_today(),expected,12)
            self.assertAlmostEqual(ledger.registrar.call_args.args[5],expected,12)
            self.assertEqual(before-balance(),round(expected*1e9))
            wallet.finish_task(owner,"test-task","completed")

    def test_window_and_output(self):
        self.cfg.janela = 2_000_000
        guard = Mock()
        account = b.ReservedAccount(guard,Mock(),self.cfg,"fixture",False,MODEL)
        for n,limit in [(1_049_001,1000),(100,128001)]:
            with patch.object(b,"input_estimates",return_value=(n,n)), self.assertRaises(b.WindowError):
                account.iniciar_chamada(dict(max_completion_tokens=limit))
        guard.reserve.assert_not_called()

    def test_rate_boundary(self):
        account = b.ReservedAccount(Mock(),Mock(),self.cfg,"fixture",False,MODEL)
        self.assertEqual(account._rates(272000),(.125,.01,.5))
        self.assertEqual(account._rates(272001),(.25,.02,.75))

    def test_custom_window(self):
        cfg = m.carregar_config({"IALD_OPENAI_MODELO":MODEL,"IALD_OPENAI_JANELA":"65536"}.get)
        self.assertEqual(cfg.janela,65536)

    def test_short(self):
        self.run_call(12000,dict(cache_write_tokens=7000), (100+40+875+500)/1e6)
    def test_threshold(self):
        self.run_call(272000,dict(cache_write_tokens=0),(26800+40+500)/1e6)
    def test_long(self):
        self.run_call(272001,dict(cache_write_tokens=1000),(267001*.2+80+250+750)/1e6)
    def test_missing_writes(self):
        self.run_call(300000,{},(296000*.25+80+750)/1e6)
    def test_bad_split(self):
        self.run_call(12000,dict(cache_write_tokens=8001),None)
    def test_mixed_lifetimes(self):
        self.run_call(12000,dict(cache_write_tokens=7000,cache_write_tokens_details=dict(
            ttl_30m_tokens=3000,ttl_12h_tokens=4000)),(100+40+375+1000+500)/1e6)

if __name__ == "__main__":
    unittest.main(verbosity=2)

