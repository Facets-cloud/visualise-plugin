import json, subprocess, sys, tempfile, unittest
from pathlib import Path
CLI = Path(__file__).resolve().parents[1] / 'plugins' / 'visualise' / 'bin' / 'render.py'
class RendererTest(unittest.TestCase):
    def run_view(self, block, omissions="Overview"):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d); source=p/'source.md'; source.write_text('# Report\n\n## Results\nThere are 2 checks.\n\n| Name | Count |\n| --- | --- |\n| A | 2 |\n| B | 3 |\n')
            proposal={'version':1,'title':'Report','source':str(source),'omissions':omissions,'blocks':[block]}
            (p/'view.json').write_text(json.dumps(proposal)); r=subprocess.run([sys.executable,str(CLI),str(p/'view.json'),str(p/'out.html')],capture_output=True,text=True)
            return r, (p/'out.html').read_text() if (p/'out.html').exists() else ''
    def test_dashboard_places_metrics_before_wide_and_compact_blocks(self):
        from html.parser import HTMLParser
        with tempfile.TemporaryDirectory() as d:
            p=Path(d); source=p/'source.md'; source.write_text('# Report\n\n## Results\nThere are 2 checks.\n\n| Name | Count |\n| --- | --- |\n| A | 2 |\n| B | 3 |\n')
            blocks=[{'type':'table','title':'Table','section':'Results','columns':['Name','Count'],'rows':[['A','2']],'total_rows':2},{'type':'kpi','title':'Count','section':'Results','value':'2','context':'checks'},{'type':'callout','title':'Note','section':'Results','kind':'risk','text':'Check'}]
            (p/'view.json').write_text(json.dumps({'version':1,'title':'Report','source':str(source),'omissions':'Overview','blocks':blocks}))
            r=subprocess.run([sys.executable,str(CLI),str(p/'view.json'),str(p/'out.html')],capture_output=True,text=True); self.assertEqual(r.returncode,0,r.stderr)
            h=(p/'out.html').read_text(); self.assertIn('class="metric-strip"',h); self.assertIn('class="dashboard-grid"',h); self.assertLess(h.index('class="metric-strip"'),h.index('class="dashboard-grid"')); self.assertIn('class="tile tile-kpi"',h); self.assertIn('class="tile tile-table tile-wide"',h); self.assertIn('class="tile tile-callout"',h); self.assertIn('aria-label="Source: Results"',h)
    def test_multiple_sources_are_grouped_and_links_retained(self):
        from html.parser import HTMLParser
        with tempfile.TemporaryDirectory() as d:
            p=Path(d); source=p/'source.md'; source.write_text('# Report\n\n## First\nOne.\n\n## Second\nTwo.\n\n## Third\nThree.\n')
            block={'type':'callout','title':'Note','section':'First','sections':['Second','Third','Second'],'kind':'risk','text':'Note'}
            (p/'view.json').write_text(json.dumps({'version':1,'title':'Report','source':str(source),'omissions':'Overview','blocks':[block]}))
            r=subprocess.run([sys.executable,str(CLI),str(p/'view.json'),str(p/'out.html')],capture_output=True,text=True); self.assertEqual(r.returncode,0,r.stderr)
            h=(p/'out.html').read_text(); self.assertIn('<details class="source-menu">',h); self.assertIn('↗ 3 sources',h)
            for section in ('First','Second','Third'): self.assertIn('aria-label="Source: '+section+'"',h)
    def test_table_coverage(self):
        b={'type':'table','title':'Checks','section':'Results','columns':['Name','Count'],'rows':[['A','2']],'total_rows':2}
        r,h=self.run_view(b); self.assertEqual(r.returncode,0,r.stderr); self.assertIn('1 included',h); self.assertIn('2 source rows',h)
        b['total_rows']=1; r,_=self.run_view(b); self.assertNotEqual(r.returncode,0)
    def test_duplicate_selected_row_is_rejected(self):
        b={'type':'table','title':'Checks','section':'Results','columns':['Name','Count'],'rows':[['A','2'],['A','2']],'total_rows':2}
        r,_=self.run_view(b); self.assertNotEqual(r.returncode,0)
    def test_rejects_non_markdown_and_overwriting_source(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d); src=p/'source.txt'; src.write_text('# Results\n2 checks')
            v=p/'view.json'; v.write_text(json.dumps({'version':1,'title':'Report','source':str(src),'omissions':'Overview','blocks':[{'type':'quote','title':'q','section':'Results','text':'2 checks'}]}))
            r=subprocess.run([sys.executable,str(CLI),str(v),str(p/'out.html')],capture_output=True,text=True); self.assertNotEqual(r.returncode,0)
            md=p/'source.md'; src.rename(md); data=json.loads(v.read_text()); data['source']=str(md); v.write_text(json.dumps(data))
            r=subprocess.run([sys.executable,str(CLI),str(v),str(md)],capture_output=True,text=True); self.assertNotEqual(r.returncode,0); self.assertEqual(md.read_text(),'# Results\n2 checks')
    def test_html_is_escaped(self):
        b={'type':'status','title':'<script>alert("x")</script>','section':'Results','state':'ok','detail':'safe'}
        r,h=self.run_view(b); self.assertEqual(r.returncode,0,r.stderr); self.assertNotIn('<script>alert("x")</script>',h)
    def test_omissions_do_not_introduce_numbers(self):
        b={'type':'quote','title':'Quote','section':'Results','text':'There are 2 checks.'}
        r,_=self.run_view(b, 'There are 99 omitted.'); self.assertNotEqual(r.returncode,0)
    def test_invented_number_rejected(self):
        b={'type':'kpi','title':'Checks','section':'Results','value':'99','context':'checks'}
        r,_=self.run_view(b); self.assertNotEqual(r.returncode,0)
    def test_number_next_to_unit_is_checked(self):
        b={'type':'kpi','title':'Latency','section':'Results','value':'99ms','context':'latency'}
        r,_=self.run_view(b); self.assertNotEqual(r.returncode,0)
    def test_quote_must_match_section(self):
        b={'type':'quote','title':'Quote','section':'Results','text':'There are 2 checks.'}
        r,h=self.run_view(b); self.assertEqual(r.returncode,0,r.stderr)
        b['text']='There are 99 checks.'; r,_=self.run_view(b); self.assertNotEqual(r.returncode,0)
