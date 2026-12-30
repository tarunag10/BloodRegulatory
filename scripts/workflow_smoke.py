import pathlib,sys
from monitor import snapshot,compare,check_url
b=str(pathlib.Path(sys.argv[1]).resolve())
url="https://www.legislation.gov.uk/ukpga/2020/1/data.xml"
def xml(text):return f'<Legislation xmlns="http://www.legislation.gov.uk/namespaces/legislation"><P1 id="section-1"><Pnumber>1</Pnumber><P1para><Text>{text}</Text></P1para></P1></Legislation>'.encode()
a=snapshot(url,xml("Before"),"2026-01-01","2025-01-01")
z=snapshot(url,xml("After"),"2026-01-02","2025-01-01")
r=compare(b,a,z,[{"id":"control","provisions":["section-1"]}])
assert r["status"]=="candidate_changes" and r["comparison"]["affected_controls"]==["control"]
assert compare(b,a,a,[])["status"]=="identical_source_bytes"
for url in ["https://www.legislation.gov.uk.evil.org/ukpga/2020/1/data.xml","http://www.legislation.gov.uk/ukpga/2020/1/data.xml","https://www.legislation.gov.uk@evil.org/ukpga/2020/1/data.xml"]:
    try:check_url(url)
    except ValueError:pass
    else:raise AssertionError("host accepted")
print("Offline official-format XML snapshots, impact and source allowlist passed")
from poll import run
import tempfile
url="https://www.legislation.gov.uk/ukpga/2020/1/data.xml"
with tempfile.TemporaryDirectory() as t:
    p=pathlib.Path(t);source=p/"source.xml";source.write_bytes(xml("Before"))
    assert run(b,url,"2025-01-01",p/"state",[],source,"2026-01-01")["status"]=="initial_snapshot"
    assert run(b,url,"2025-01-01",p/"state",[],source,"2026-01-02")["status"]=="identical_source_bytes"
    source.write_bytes(xml("After"))
    assert run(b,url,"2025-01-01",p/"state",[],source,"2026-01-03")["status"]=="candidate_changes"
    assert len(list((p/"state").glob("*/source.xml")))==2
print("Repeated snapshot poll passed")
