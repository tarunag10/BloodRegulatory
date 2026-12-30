"""Opt-in legislation.gov.uk XML snapshot monitor.
Observation is not commencement. Effective dates remain caller-reviewed input.
"""
import argparse, datetime, hashlib, json, pathlib, re, subprocess, tempfile, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

MAX=4*1024*1024
NS="{http://www.legislation.gov.uk/namespaces/legislation}"
def check_url(url):
    parts=urllib.parse.urlsplit(url)
    # Explicit official legislation document path; no credentials, query, ports or fragments.
    if parts.scheme!="https" or parts.netloc not in {"www.legislation.gov.uk","legislation.gov.uk"} or parts.query or parts.fragment or not re.fullmatch(r"/[a-z]+/[0-9]{4}/[0-9]+(?:/[a-zA-Z0-9-]+)*/data\.xml",parts.path):
        raise ValueError("unsupported official XML URL")
    return url
class StrictRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        check_url(newurl)
        return super().redirect_request(req,fp,code,msg,headers,newurl)
def fetch(url):
    check_url(url)
    opener=urllib.request.build_opener(StrictRedirect())
    with opener.open(urllib.request.Request(url,headers={"User-Agent":"BloodRegulatory/0.3","Accept":"application/xml"}),timeout=20) as response:
        check_url(response.geturl())
        raw=response.read(MAX+1)
    if len(raw)>MAX:raise ValueError("response too large")
    return raw
def snapshot(url,raw,observed,effective):
    check_url(url)
    for d in [observed,effective]:
        if datetime.date.fromisoformat(d).isoformat()!=d:raise ValueError("invalid date")
    if len(raw)>MAX or b"<!DOCTYPE" in raw.upper() or b"<!ENTITY" in raw.upper():raise ValueError("invalid XML")
    if b"\x00" in raw:raise ValueError("expected UTF-8 XML")
    root=ET.fromstring(raw)
    if not root.tag.startswith(NS):raise ValueError("unexpected legislation XML namespace")
    rows=[]
    # Capture identified P1 provisions (typically sections/regulations/articles). This is not a complete statutory model.
    for e in root.iter(NS+"P1"):
        identifier=e.get("id")
        if not identifier:raise ValueError("unidentified provision")
        text=" ".join(" ".join(e.itertext()).split())
        rows.append({"id":identifier,"text":text,"references":[]})
    if not 1<=len(rows)<=256 or len({r["id"] for r in rows})!=len(rows):raise ValueError("unsupported or ambiguous provision inventory")
    return {"observed":observed,"version":{"source_id":url,"revision":hashlib.sha256(raw).hexdigest(),"effective_date":effective,"provisions":rows}}
def compare(binary,old,new,controls):
    a,b=old["version"],new["version"]
    if a["source_id"]!=b["source_id"] or new["observed"]<old["observed"]:raise ValueError("snapshot mismatch")
    if a["revision"]==b["revision"]:
        if a["provisions"]!=b["provisions"] or a["effective_date"]!=b["effective_date"]:raise ValueError("same revision with different metadata")
        return {"status":"identical_source_bytes"}
    payload={"source_url":a["source_id"],"observed_before":old["observed"],"observed_after":new["observed"],"before":a,"after":b,"controls":controls}
    with tempfile.TemporaryDirectory() as t:
        p=pathlib.Path(t)/"input.json";p.write_text(json.dumps(payload,ensure_ascii=False))
        return json.loads(subprocess.check_output([binary,"pro",str(p)],timeout=30))
def main():
    p=argparse.ArgumentParser();s=p.add_subparsers(dest="cmd",required=True)
    q=s.add_parser("snapshot");q.add_argument("url");q.add_argument("effective");q.add_argument("output");q.add_argument("--offline-xml");q.add_argument("--observed",default=datetime.date.today().isoformat())
    q=s.add_parser("compare");q.add_argument("binary");q.add_argument("before");q.add_argument("after");q.add_argument("--controls")
    a=p.parse_args()
    if a.cmd=="snapshot":
        raw=pathlib.Path(a.offline_xml).read_bytes() if a.offline_xml else fetch(a.url)
        r=snapshot(a.url,raw,a.observed,a.effective)
        # Store original bytes together with metadata in a new directory.
        dest=pathlib.Path(a.output);dest.mkdir()
        (dest/"source.xml").write_bytes(raw);(dest/"snapshot.json").write_text(json.dumps(r,ensure_ascii=False,indent=2))
    else:
        def load(d):
            d=pathlib.Path(d);m=json.loads((d/"snapshot.json").read_text());v=m["version"]
            rebuilt=snapshot(v["source_id"],(d/"source.xml").read_bytes(),m["observed"],v["effective_date"])
            if rebuilt!=m:raise ValueError("snapshot does not match original bytes")
            return m
        r=compare(a.binary,load(a.before),load(a.after),json.loads(pathlib.Path(a.controls).read_text()) if a.controls else [])
    print(json.dumps(r,ensure_ascii=False))
if __name__=="__main__":main()
