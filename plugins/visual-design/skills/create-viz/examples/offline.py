"""Build a self-contained measurement example in a new directory."""

import csv
from pathlib import Path
import sys
from plotly.subplots import make_subplots

out = Path(sys.argv[1])
out.mkdir()
rows = [("run7", 0, 12, 2), ("run7", 1, None, None), ("run7", 2, 14, 4)]
with (out / "run7.csv").open("w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["run", "second", "raw_ms", "residual_ms"])
    writer.writerows(rows)
fig = make_subplots(specs=[[{"secondary_y": True}]])
for index, name in [(2, "Raw"), (3, "Residual")]:
    fig.add_scatter(
        x=[r[1] for r in rows],
        y=[r[index] for r in rows],
        name=name,
        connectgaps=False,
        secondary_y=index == 3,
    )
fig.update_xaxes(title_text="Time (s)")
fig.update_yaxes(title_text="Raw (ms)", secondary_y=False)
fig.update_yaxes(title_text="Residual (ms)", secondary_y=True)
chart = fig.to_html(full_html=False, include_plotlyjs=True, div_id="plot")
table = "".join(
    f"<tr><td>{sec}</td><td>{v if v is not None else 'missing'}</td><td>{delta if delta is not None else 'missing'}</td></tr>"
    for _, sec, v, delta in rows
)
(out / "index.html").write_text(
    f"""<!doctype html><meta charset="utf-8"><title>Run 7</title>
<h1>run7: delay relative to 10 ms</h1><a href="run7.csv" download>Download data</a>
<table tabindex="0"><caption>Exact samples</caption><tr><th>Time (s)</th><th>Raw (ms)</th><th>Residual (ms)</th></tr>{table}</table>{chart}""",
    encoding="utf8",
)
