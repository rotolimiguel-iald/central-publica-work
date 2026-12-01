"""Run the actual transaction against temporary byte copies; process supervision is synthetic."""
import sys
import unittest
from contextlib import contextmanager
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch
from build import D, dump, pin, read, sha
import install as tx


class Transaction(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory(dir=D)
        self.addCleanup(self.temp.cleanup)
        stage = Path(self.temp.name)
        self.root = stage/'app'
        self.root.mkdir()
        self.folder = stage/'r2'
        (self.folder/'files').mkdir(parents=True)
        self.plan = read(D/'PLAN.json')
        for row in self.plan['files']:
            dest, source = Path(row['path']),Path(row['source'])
            before, after = dest.read_bytes(),source.read_bytes()
            self.assertEqual(sha(before),row['before'])
            dest, source = self.root/dest.name, self.folder/'files'/source.name
            dest.write_bytes(before)
            source.write_bytes(after)
            row.update(path=str(dest),source=str(source))
        ident = self.plan['identity'].copy()
        pkg = self.root/'canonical_releases'/'science'
        pkg.mkdir(parents=True)
        manifest = pkg/'release.json'
        ident.pop('manifest_sha256')
        manifest.write_bytes(dump(dict(identity=ident)))
        ident['manifest_sha256']=pin(manifest)
        self.plan['identity']=ident
        self.catalog=self.root/'iald_nucleo_fixo.json'
        self.catalog.write_bytes(dump(dict(science_snapshot=dict(path=str(manifest),sha256=pin(manifest)),
            operational_core=dict(current_release=ident['release']),jev_control=dict(release=ident['release']),
            selected_science_identity=ident)))
        self.plan_file=self.folder/'PLAN.json'
        self.plan_file.write_bytes(dump(self.plan))
        delivery=self.folder/'DELIVERY.json'
        delivery.write_bytes(dump(dict(plan_sha256=pin(self.plan_file),artifacts=[],maintenance=[])))
        review=self.folder/'REVIEW.json'
        review.write_bytes(dump(dict(plan_sha256=pin(self.plan_file),delivery_sha256=pin(delivery),
                                    status='PASS',reviewer='fixture-only')))
        self.args=SimpleNamespace(action='apply',go=pin(self.plan_file),review_sha256=pin(review))
        self.frozen=False
        self.windows=0
        self.fail_startup=False
        self.idle=True
        self.last_resume=None
        @contextmanager
        def window(quiet):
            self.assertFalse(self.frozen)
            quiet()
            self.frozen=True
            self.windows+=1
            identity=dict(supervisor_pid=17,supervisor_created=3.0,resume_allowed=False)
            try:
                yield identity
            finally:
                self.last_resume=identity['resume_allowed']
                self.frozen=False
        def restart(identity):
            self.assertFalse(self.frozen)
            self.assertTrue(identity['resume_allowed'])
            if self.fail_startup:
                self.fail_startup=False
                raise RuntimeError('Simulated missing health receipt')
            return dict(status='PASS')
        maintenance=SimpleNamespace(stopped_web=window,assert_quiesced=lambda:self.assertTrue(self.frozen),
                                    await_restart=restart)
        psutil=SimpleNamespace(Process=lambda pid:SimpleNamespace(pid=pid,ppid=lambda:17,create_time=lambda:3.0),
                               CONN_LISTEN=1,net_connections=lambda **kw:[SimpleNamespace(status=1,pid=25,laddr=SimpleNamespace(port=8082))])
        adapter=SimpleNamespace(Adapter=lambda cfg:SimpleNamespace(quiet=lambda:self.idle))
        self.enterContext(patch.multiple(tx,D=self.folder,A=self.root))
        self.enterContext(patch.dict(sys.modules,maintenance=maintenance,continuous_update_adapter=adapter,psutil=psutil))
        self.enterContext(patch.object(sys,'path',sys.path.copy()))

    def states(self, field):
        return all(pin(Path(r['path']))==r[field] for r in self.plan['files'])

    def test_apply_revert_backups_and_reentry(self):
        tx.run(self.args)
        self.assertTrue(self.states('after'))
        backups=read(self.folder/'INSTALL_INTENT.json')['backups']
        for row in self.plan['files']:
            self.assertEqual(pin(Path(backups[row['path']])),row['before'])
        with self.assertRaises(RuntimeError):
            tx.run(self.args)
        self.args.action='revert'
        tx.run(self.args)
        self.assertTrue(self.states('before'))
        self.assertEqual(self.windows,2)

    def test_no_go_no_review_or_wrong_plan(self):
        for go, review in [(None,None),('0'*64,self.args.review_sha256),(self.args.go,'0'*64)]:
            with self.assertRaises(RuntimeError):
                tx.run(SimpleNamespace(action='apply',go=go,review_sha256=review))
        self.assertEqual(self.windows,0)

    def test_wrong_manifest_and_idle(self):
        self.idle=False
        with self.assertRaises(RuntimeError):
            tx.run(self.args)
        self.idle=True
        catalog=read(self.catalog)
        catalog['science_snapshot']['sha256']='a'*64
        self.catalog.write_bytes(dump(catalog))
        with self.assertRaises(RuntimeError):
            tx.run(self.args)
        self.assertEqual(self.windows,0)
        self.assertTrue(self.states('before'))

    def test_source_target_and_path_cas(self):
        row=self.plan['files'][0]
        for key in ('source','path'):
            original=row[key]
            row[key]=str(D/Path(original).name)
            with self.assertRaises(RuntimeError):
                tx.check_plan(self.plan,self.root,self.folder)
            row[key]=original
        Path(row['path']).write_bytes(b'concurrent')
        with self.assertRaises(RuntimeError):
            tx.run(self.args)
        self.assertEqual(self.windows,0)

    def test_partial_replacement_is_reversed(self):
        swap=tx.swap
        middle=Path(self.plan['files'][1]['path'])
        def failing(src,dest,before,after,tag,quiesced):
            if dest==middle:
                raise OSError('Simulated interruption')
            swap(src,dest,before,after,tag,quiesced)
        with patch.object(tx,'swap',side_effect=failing), self.assertRaises(OSError):
            tx.run(self.args)
        self.assertTrue(self.states('before') and self.last_resume)
        with self.assertRaises(FileExistsError):
            tx.run(self.args)
        self.assertEqual(self.windows,1)

    def test_post_startup_failure_reverts(self):
        self.fail_startup=True
        with self.assertRaises(RuntimeError):
            tx.run(self.args)
        self.assertTrue(self.states('before') and self.last_resume)
        self.assertEqual(self.windows,2)
        self.assertTrue((self.folder/'STARTUP_ROLLBACK.json').exists())

    def test_unknown_bytes_preserved(self):
        swap=tx.swap
        first,second,*_=[Path(r['path']) for r in self.plan['files']]
        def race(src,dest,*args):
            if dest==second:
                first.write_bytes(b'third-party')
                raise OSError('Concurrent write')
            swap(src,dest,*args)
        with patch.object(tx,'swap',side_effect=race),self.assertRaisesRegex(RuntimeError,'Third-party'):
            tx.run(self.args)
        self.assertFalse(self.last_resume)
        self.assertEqual(first.read_bytes(),b'third-party')

    def test_corrupt_backup_refuses_revert(self):
        tx.run(self.args)
        backups=read(self.folder/'INSTALL_INTENT.json')['backups']
        Path(next(iter(backups.values()))).write_bytes(b'damaged')
        self.args.action='revert'
        with self.assertRaisesRegex(RuntimeError,'Backup unavailable'):
            tx.run(self.args)
        self.assertTrue(self.states('after'))


if __name__=='__main__':
    suite=unittest.defaultTestLoader.loadTestsFromTestCase(Transaction)
    names=[t._testMethodName for t in suite]
    result=unittest.TextTestRunner(verbosity=2).run(suite)
    if not result.wasSuccessful():
        raise SystemExit(1)
    (D/'TRANSACTION_TESTS.json').write_bytes(dump(dict(status='PASS',tests=names,
        plan_sha256=pin(D/'PLAN.json'), installer_sha256=pin(D/'install.py'),
        scope='Trocas em cópias no staging. Supervisor, prontidão e GO sintéticos.')))

