import unittest, tempfile, shutil, json, copy, subprocess, sys
from pathlib import Path
from test_toolkit import ROOT, load, v, i, r
E=load('evaluate','scripts/evaluate.py'); H=load('handoff','scripts/handoff.py')
class V3(unittest.TestCase):
    def test_duplicate_yaml(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); d=root/'skills'/'technical-docs';shutil.copytree(ROOT/'skills/technical-docs',d); p=d/'SKILL.md'; p.write_text(p.read_text().replace('name: technical-docs','name: technical-docs\nname: technical-docs',1));self.assertTrue(v.validate(root))
    def test_invalid_metadata_type(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); d=root/'skills'/'technical-docs';shutil.copytree(ROOT/'skills/technical-docs',d);p=d/'SKILL.md';p.write_text(p.read_text().replace('version: "3.0.0"','version: 3',1));self.assertTrue(v.validate(root))
    def test_eval_inventory(self): self.assertEqual(len(E.cases()),77)
    def test_no_results(self): self.assertEqual(E.score(E.cases(),[])['not-run'],77)
    def result(self): return {'id':next(iter(E.cases())), 'status':'pass','reviewer':'fixture','evidence':'synthetic test','agent':'fixture','run_id':'test'}
    def test_partial_results(self): self.assertFalse(E.score(E.cases(),[self.result()])['complete_pass'])
    def test_duplicate_results(self): self.assertRaises(ValueError,E.score,E.cases(),[self.result(),self.result()])
    def test_invalid_provenance(self):
        row=self.result();row['evidence']='';self.assertRaises(ValueError,E.score,E.cases(),[row])
    def test_full_fixture_results(self):
        rows=[dict(self.result(),id=k) for k in E.cases()];self.assertTrue(E.score(E.cases(),rows)['complete_pass'])
    def test_install_all(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest=Path(tmp)/'skills';names=sorted(p.name for p in (ROOT/'skills').iterdir());i.install(dest,names);self.assertEqual(len(list(dest.glob('*/SKILL.md'))),16)
    def test_install_profile(self):
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run([sys.executable,str(ROOT/'scripts/install.py'),'--profile','codex','--project',tmp,'--skill','technical-docs'],check=True,capture_output=True);self.assertTrue((Path(tmp)/'.agents/skills/technical-docs/SKILL.md').exists())
    def test_preflight_conflict(self):
        with tempfile.TemporaryDirectory() as tmp:
            d=Path(tmp);(d/'technical-docs').mkdir();self.assertRaises(FileExistsError,i.install,d,['codebase-documenter','technical-docs']);self.assertFalse((d/'codebase-documenter').exists())
    def graph(self): return {'nodes':[{'id':'a','label':'A','group':'Core'},{'id':'b','label':'B'}],'edges':[{'source':'a','target':'b'},{'source':'b','target':'a'}]}
    def test_dot_group_cycle(self):
        s=r.dot_source(self.graph());self.assertIn('cluster_',s);self.assertIn('n1 -> n0',s)
    def test_dot_quote_escape(self):
        g=self.graph();g['nodes'][0]['label']='A"; image="bad';self.assertIn('\\"',r.dot_source(g))
    def test_invalid_node_id(self):
        g=self.graph();g['nodes'][0]['id']='bad id';self.assertRaises(ValueError,r.dot_source,g)
    @unittest.skipUnless(shutil.which('dot'),'Graphviz required')
    def test_png(self): self.assertTrue(r.graphic(self.graph(),'png').startswith(b'\x89PNG\r\n\x1a\n'))
    @unittest.skipUnless(shutil.which('dot'),'Graphviz required')
    def test_svg(self): self.assertIn(b'<svg',r.graphic(self.graph(),'svg'))
    @unittest.skipUnless(shutil.which('dot'),'Graphviz required')
    def test_evidence_escape(self):
        g=self.graph();g['nodes'][0]['evidence']='<img src=x onerror=alert(1)>';s=r.render(g);self.assertIn('&lt;img',s);self.assertNotIn('<img src=x',s)
    def handoff(self):return json.loads((ROOT/'integration/handoff-example.json').read_text())
    def test_handoff_example(self):self.assertEqual(H.validate(self.handoff()),[])
    def test_handoff_false_verified(self):
        x=self.handoff();x['outcome']='verified';self.assertTrue(H.validate(x))
    def test_handoff_readonly_write(self):
        x=self.handoff();x['artifacts']=[{'path':'a','owner':'unknown','state':'created'}];self.assertTrue(H.validate(x))
    def test_handoff_valid_verified(self):
        x=self.handoff();x['outcome']='verified';x['checks'][0]['status']='pass';self.assertEqual(H.validate(x),[])
    def test_handoff_duplicate_checks(self):
        x=self.handoff();x['checks']*=2;self.assertTrue(H.validate(x))
if __name__=='__main__':unittest.main()
