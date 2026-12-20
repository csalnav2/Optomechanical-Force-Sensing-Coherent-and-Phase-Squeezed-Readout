# SPDX-License-Identifier: Apache-2.0
"""Audit a selected force-noise summary, without the private cavity solver."""
import csv
import hashlib
import json
import math
import sys
from datetime import datetime, timezone
from pathlib import Path


def check_noise(rows):
    """The contributions are variances normalized to coherent total variance."""
    out = []
    seen = set()
    for row in rows:
        regime, probe = row["regime"], row["probe"]
        if (regime, probe) in seen:
            raise ValueError("duplicate comparison")
        seen.add((regime, probe))
        components = [float(row[k]) for k in ("readout","backaction","thermal")]
        if any(not math.isfinite(v) or v < 0 for v in components):
            raise ValueError("negative or nonfinite noise")
        rms_ratio = math.sqrt(sum(components))
        if not math.isclose(rms_ratio,float(row["reported_rms_ratio"]),rel_tol=1e-10):
            raise ValueError("RMS mismatch")
        if probe == "coherent":
            assert abs(rms_ratio-1) < 1e-10
        out.append(dict(regime=regime,probe=probe,rms_ratio=rms_ratio,
                        change_pct=100*(rms_ratio-1)))
    for regime in {r["regime"] for r in rows}:
        assert {(r,p) for r,p in seen if r == regime} == {
            (regime,"coherent"),(regime,"phase-squeezed"),(regime,"amplitude-squeezed")}
    return out


def run(text):
    rows = list(csv.DictReader(text.splitlines()))
    return {"utc":datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "preview_sha256":hashlib.sha256(text.encode()).hexdigest(),
            "comparison":check_noise(rows)}


ARCHIVED_SUMMARY = 'regime,probe,readout,backaction,thermal,reported_rms_ratio\nreadout_limited,coherent,0.8077544426494345,0.05492730210016155,0.1373182552504039,1\nreadout_limited,phase-squeezed,0.3715300945319041,0.1936986433963221,0.1373182552504039,0.8381807640232685\nreadout_limited,amplitude-squeezed,2.5529019904394152,0.019924514797974583,0.1373182552504039,1.6462517305952316\nthermal_limited,coherent,0.12709710218607018,0.008642602948652772,0.8642602948652771,1\nthermal_limited,phase-squeezed,0.058458853206723095,0.030477747906030347,0.8642602948652771,0.9763180301408095\nthermal_limited,amplitude-squeezed,0.4016894590955766,0.0031350469394881213,0.8642602948652771,1.126536639839265\nbackaction_limited,coherent,0.1168831168831169,0.7727272727272728,0.11038961038961041,1\nbackaction_limited,phase-squeezed,0.05376088718538281,2.7249877332346224,0.11038961038961041,1.6997465195756736\nbackaction_limited,amplitude-squeezed,0.36940823347371393,0.2803016968169606,0.11038961038961041,0.87183687733445\nlossy_readout,coherent,0.8992805755395683,0.028776978417266185,0.07194244604316546,1\nlossy_readout,phase-squeezed,0.7655524193305222,0.07158114501490112,0.07194244604316546,0.9534547762681714\nlossy_readout,amplitude-squeezed,1.4372283297440385,0.01798037069148497,0.07194244604316546,1.235779570343631\n'

if __name__ == "__main__":
    result = run(ARCHIVED_SUMMARY)
    output = json.dumps(result, indent=2)
    print(output)
    if len(sys.argv)>1:
        Path(sys.argv[1]).write_text(output+"\n")
