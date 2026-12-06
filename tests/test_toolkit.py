import importlib.util, pathlib, tempfile, unittest, shutil
ROOT=pathlib.Path(__file__).resolve().parents[1]
def load(name,path):
    spec=importlib.util.spec_from_file_location(name,ROOT/path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
v=load('validate','scripts/validate.py');i=load('install','scripts/install.py');r=load('render','skills/architecture-diagram/scripts/render.py')
class Toolkit(unittest.TestCase):
    def test_structure(self): self.assertEqual(v.validate(ROOT),[])
    def test_catalog(self): self.assertEqual(len(list((ROOT/'skills').glob('*/SKILL.md'))),16)
    def test_dry_run(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)/'target';i.install(p,['technical-docs'],True);self.assertFalse(p.exists())
    def test_install(self):
        with tempfile.TemporaryDirectory() as d:
            i.install(d,['technical-docs']);self.assertTrue((pathlib.Path(d)/'technical-docs/SKILL.md').exists())
    def test_no_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            i.install(d,['technical-docs']);self.assertRaises(FileExistsError,i.install,d,['technical-docs'])
    def test_unknown(self):
        with tempfile.TemporaryDirectory() as d: self.assertRaises(ValueError,i.install,d,['../escape'])
    def test_bad_edge(self): self.assertRaises(ValueError,r.render,{'nodes':[{'id':'a'}],'edges':[{'source':'a','target':'b'}]})
    @unittest.skipUnless(shutil.which("dot"), "Graphviz required")
    def test_escaped(self): self.assertIn('&lt;script&gt;',r.render({'nodes':[{'id':'a','label':'<script>'}],'edges':[]}))
    def test_duplicate(self): self.assertRaises(ValueError,r.render,{'nodes':[{'id':'a'},{'id':'a'}],'edges':[]})
if __name__=='__main__': unittest.main()
