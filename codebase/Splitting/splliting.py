import json
from pathlib import Path 
from collections import Counter
import random

out = Path(__file__).resolve().parents[3] / "commitMind.ai" / "knowledge" / 'processed_data'

with (out / "LLM_KNOWLEDGE.jsonl").open(encoding = "utf-8") as f:
    records = [lines for lines in f if lines.strip()]
random.Random(42).shuffle(records)
n = len(records)
a,b = int(n * 0.8) , int(n * 0.9)

for name , part in {"train":records[:a],"valid":records[a:b],"test":records[b:]}.items():
    (out / f"{name}.jsonl").write_text(" ".join(l if l.endswith('\n') else l + 'n' for l in part),encoding='utf-8')
    print(f'{name}: {len(part)}')