import os


text = "No — I hallucinated the green checkmarks, believed my own summary, and shipped before reality could run the tests for me."
assert 1 <= len(text) <= 180

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as output:
    output.write(text)
