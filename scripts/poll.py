"""Single opt-in poll suitable for a scheduler. No automation installed by default."""
import argparse,datetime,json,pathlib,tempfile,os
from monitor import compare,fetch,snapshot
def run(binary,url,effective,root,controls,offline=None,observed=None):
    root=pathlib.Path(root)
    root.mkdir(parents=True,exist_ok=True)
    raw=fetch(url) if offline is None else pathlib.Path(offline).read_bytes()
    item=snapshot(url,raw,observed or datetime.date.today().isoformat(),effective)
    previous=root/"HEAD"
    old=None
    if previous.exists():
        identifier=previous.read_text().strip()
        if len(identifier)!=64 or any(c not in "0123456789abcdef" for c in identifier):raise ValueError("invalid HEAD")
        directory=root/identifier
        m=json.loads((directory/"snapshot.json").read_text())
        v=m["version"]
        old=snapshot(v["source_id"],(directory/"source.xml").read_bytes(),m["observed"],v["effective_date"])
        if old!=m or v["revision"]!=identifier:raise ValueError("stored snapshot mismatch")
    report={"status":"initial_snapshot"} if old is None else compare(binary,old,item,controls)
    revision=item["version"]["revision"]
    if old is not None and old["version"]["revision"]==revision:return report
    dest=root/revision
    if dest.exists():raise ValueError("revision already stored; manual review required")
    with tempfile.TemporaryDirectory(dir=root) as t:
        stage=pathlib.Path(t)/"stage";stage.mkdir()
        (stage/"source.xml").write_bytes(raw)
        (stage/"snapshot.json").write_text(json.dumps(item,indent=2))
        (stage/"report.json").write_text(json.dumps(report,indent=2))
        stage.rename(dest)
        next_head=pathlib.Path(t)/"HEAD";next_head.write_text(revision+"\n")
        os.replace(next_head,previous)
    return report
def main():
    p=argparse.ArgumentParser();p.add_argument("binary");p.add_argument("url");p.add_argument("effective");p.add_argument("state");p.add_argument("--controls");p.add_argument("--offline-xml");p.add_argument("--observed");a=p.parse_args()
    print(json.dumps(run(a.binary,a.url,a.effective,a.state,json.loads(pathlib.Path(a.controls).read_text()) if a.controls else [],a.offline_xml,a.observed)))
if __name__=="__main__":main()
