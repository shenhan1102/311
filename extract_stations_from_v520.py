import json
import re
import sys
from pathlib import Path

src_path = Path(sys.argv[1] if len(sys.argv) > 1 else "311_地震分析_V5.20_底圖穩定修正版_3.html")
out_path = Path(sys.argv[2] if len(sys.argv) > 2 else "stations_311.json")

if not src_path.exists():
    raise FileNotFoundError(f"找不到來源 HTML：{src_path}")

html = src_path.read_text(encoding="utf-8")
m = re.search(r"const\s+DATA\s*=\s*(\[.*?\]);", html, re.S)
if not m:
    raise ValueError("在 HTML 中找不到 const DATA = [...];")

data = json.loads(m.group(1))
out_path.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print(f"已匯出 {len(data)} 筆測站資料至 {out_path}")
