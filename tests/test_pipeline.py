import csv, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pipeline import process
def test_pipeline(tmp_path):
    src=tmp_path/"in.csv"
    with src.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=["sample_id","value"]); w.writeheader(); w.writerow({"sample_id":"SYN-001","value":"7"})
    out=tmp_path/"out.json"; result=process(src,out)
    assert result["row_count"] == 1
    assert json.loads(out.read_text())["pipeline_version"] == "1.0.0"
