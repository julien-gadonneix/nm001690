"""Scale of the nm001690 BrainVision files vs the figshare 29519639 source (receipt).

python 2026-12-23_vhdr-resolution.py <nm001690 clone> <dir with the annexed .eeg files> <figshare dir> <figshare files.json>

Reads only the paths given. Prints per-recording statistics, no signal values.
"""

import hashlib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import mne
import numpy as np
import pandas as pd
import scipy.io as sio

clone, data, source, listing = (Path(p) for p in sys.argv[1:5])
md5 = {f["name"]: f["computed_md5"] for f in json.loads(listing.read_text())}


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(clone), *args], capture_output=True, text=True, check=True).stdout


def resolution(vhdr: str) -> float:
    (value,) = re.findall(r"^Ch1=Cz,,([^,]+),µV$", vhdr, flags=re.M)
    return float(value)


print("nm001690 HEAD (main):", git("rev-parse", "origin/main").strip())
print("MNE", mne.__version__)
rows = []
participants = pd.read_csv(clone / "participants.tsv", sep="\t")
for sub, upstream in zip(participants.participant_id, participants.upstream_file):
    stem = f"{sub}/eeg/{sub}_task-eyesclosedrest_eeg"
    key = git("show", f"origin/main:{stem}.eeg").strip().rsplit("/", 1)[-1]
    eeg = (data / f"{stem}.eeg").read_bytes()
    raw = sio.loadmat(source / upstream, squeeze_me=True, struct_as_record=False)["raw"]
    unit = raw.hdr.chanunit[list(raw.hdr.label).index(raw.label)]
    src = np.asarray(raw.trial, dtype=float)  # Cz, upstream unit
    stored = np.frombuffer(eeg, dtype="<f4").astype(float)
    ratio = stored / src
    old, new = resolution(git("show", f"origin/main:{stem}.vhdr")), resolution((clone / f"{stem}.vhdr").read_text("utf8"))
    with tempfile.TemporaryDirectory() as tmp:  # PR header + vmrk from the clone, .eeg from the data dir
        for suffix, origin in ((".vhdr", clone), (".vmrk", clone), (".eeg", data)):
            (Path(tmp) / f"{Path(stem).name}{suffix}").symlink_to((origin / f"{stem}{suffix}").resolve())
        mne_uv = mne.io.read_raw_brainvision(Path(tmp) / f"{Path(stem).name}.vhdr", verbose="ERROR").get_data()[0] * 1e6
    rows.append((sub, upstream, hashlib.md5((source / upstream).read_bytes()).hexdigest() == md5[upstream],
                 key == f"SHA256E-s{len(eeg)}--{hashlib.sha256(eeg).hexdigest()}.eeg", stored.size, src.size, raw.label, unit,
                 f"{np.median(ratio):.6g}", f"{np.abs(ratio / 1e7 - 1).max():.1e}", old, f"{np.median(stored * old / src):.6g}",
                 new, f"{np.abs(stored * new / src - 1).max():.1e}", f"{np.abs(mne_uv / src - 1).max():.1e}"))

head = ("participant", "source file", "md5 = figshare", ".eeg sha256 = annex key", "samples (.eeg)", "samples (source)",
        "source channel", "source unit", "stored / source, median", "max |stored / (1e7 x source) - 1|",
        "resolution (main)", "decoded / source (main)", "resolution (PR)", "max |decoded / source - 1| (PR)",
        "max |MNE uV / source - 1| (PR)")
print("\n| " + " | ".join(head) + " |\n|" + "---|" * len(head))
for row in rows:
    print("| " + " | ".join(str(v) for v in row) + " |")
