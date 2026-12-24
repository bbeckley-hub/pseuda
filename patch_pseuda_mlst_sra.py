#!/usr/bin/env python3
"""patch_pseuda_mlst_sra.py — standalone patcher for the PSEUDA MLST generator.

Adds the SAURUS-style 📥 SRA Runs export to generate_mlst.py (PSEUDA v2.1,
chunked-data edition):

  1. HTML: "📥 SRA Runs" export button between 🧪 BioSamples and 📦 BioProjects
  2. JS:   `sra` export branch — collects every SRA run (SRR/ERR/DRR) from the
           exported rows, splits comma/semicolon/space-separated cells, drops
           NA-like values and duplicates, sorts, and downloads
           pseuda_mlst_<date>_sra_runs.txt (one run per line)
  3. How-to: the export list now mentions 📥 SRA Runs
  4. How-to: "Downloading raw reads" guide (SRA Explorer / fastq-dl)

The sra_run / sra_experiment / sra_sample columns already flow into the
chunked JSON (hidden by default) — this patch only adds the export.
Follow-up: the same two code patches (button + JS branch) can be replicated
on master / past / geography / gene pages.

Usage (run from ~/pseuda/merged):
    python3 patch_pseuda_mlst_sra.py                  # patch ./generate_mlst.py
    python3 patch_pseuda_mlst_sra.py path/to/file.py  # patch another copy
    python3 patch_pseuda_mlst_sra.py --check          # verify only, no writes
    python3 patch_pseuda_mlst_sra.py --diff           # print unified diff, no writes

Idempotent; .bak backup on write; file written only if ALL patches apply.
"""
import argparse
import difflib
import shutil
import sys
from pathlib import Path

BTN_ANCHOR = """            <button class="export-btn secondary" data-fmt="biosample">🧪 BioSamples</button>
            <button class="export-btn secondary" data-fmt="bioproject">📦 BioProjects</button>"""

BTN_ADD = """            <button class="export-btn secondary" data-fmt="biosample">🧪 BioSamples</button>
            <button class="export-btn secondary" data-fmt="sra">📥 SRA Runs</button>
            <button class="export-btn secondary" data-fmt="bioproject">📦 BioProjects</button>"""

JS_ANCHOR = r"""        } else if (fmt === 'bioproject') {
            const vals = [...new Set(rows.map(r => (r.bioproject || '').trim())
                .filter(s => s && s !== '—'))].sort();
            download(base + '_bioprojects.txt', vals.join('\n') + '\n', 'text/plain');
        }"""

JS_ADD = r"""        } else if (fmt === 'sra') {
            const runs = [...new Set(rows.flatMap(r => String(r.sra_run || '').split(/[,;\s]+/)
                .map(s => s.trim())
                .filter(s => s && s !== '—' && !/^(na|n\/a|none|unknown|missing)$/i.test(s))))].sort();
            download(base + '_sra_runs.txt', runs.join('\n') + '\n', 'text/plain');
        } else if (fmt === 'bioproject') {
            const vals = [...new Set(rows.map(r => (r.bioproject || '').trim())
                .filter(s => s && s !== '—'))].sort();
            download(base + '_bioprojects.txt', vals.join('\n') + '\n', 'text/plain');
        }"""

LIST_ANCHOR = """                <li>Every export (TSV, CSV, JSON, 🧬 Accessions, 🧪 BioSamples, 📦 BioProjects)
                    follows your current filters and selection, so you can pull exactly the
                    subset you plan to download.</li>"""

LIST_ADD = """                <li>Every export (TSV, CSV, JSON, 🧬 Accessions, 🧪 BioSamples, 📥 SRA Runs, 📦 BioProjects)
                    follows your current filters and selection, so you can pull exactly the
                    subset you plan to download.</li>"""

GUIDE_ANCHOR = """                <li><strong>Downloading genomes:</strong> export with <strong>🧬 Accessions</strong>,
                    then run
                    <code>datasets download genome accession --inputfile accessions.txt</code>
                    from the NCBI Datasets command-line tools.</li>"""

GUIDE_ADD = GUIDE_ANCHOR + """
                <li><strong>Downloading raw reads — no tools to install:</strong>
                    (1) export <strong>📥 SRA Runs</strong> (or click any SRA run cell in the table);
                    (2) open <a href="https://sra-explorer.info/" target="_blank" rel="noopener">SRA Explorer</a>
                    and paste the run accession(s) (SRR/ERR/DRR…) into the search box, then
                    <em>Add to collection</em>;
                    (3) click <em>Bash script for downloading FastQ</em> and copy it;
                    (4) paste into your terminal — <code>curl</code>/<code>wget</code> saves each
                    <code>.fastq.gz</code> directly. Prefer retries and logging? Use
                    <code>fastq-dl</code> instead, one run per line:
                    <code>while read acc; do fastq-dl --accession "$acc" --provider SRA --outdir fastqs; done &lt; pseuda_mlst_sra_runs.txt</code></li>"""

PATCHES = [
    ("HTML: 📥 SRA Runs export button", BTN_ANCHOR, BTN_ADD),
    ("JS: sra export branch (dedup + NA filter + sort)", JS_ANCHOR, JS_ADD),
    ("How-to: export list mentions 📥 SRA Runs", LIST_ANCHOR, LIST_ADD),
    ("How-to: Downloading raw reads guide", GUIDE_ANCHOR, GUIDE_ADD),
]


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("target", nargs="?", default="generate_mlst.py")
    ap.add_argument("--check", action="store_true", help="verify only, do not write")
    ap.add_argument("--diff", action="store_true", help="print unified diff, no writes")
    args = ap.parse_args()

    path = Path(args.target)
    if not path.exists():
        sys.exit(f"❌ File not found: {path}")
    original = path.read_text(encoding="utf-8")
    patched = original
    failures = []

    for label, old, new in PATCHES:
        if patched.count(new) >= 1:
            print(f"   skip:  {label} (already applied)")
        elif patched.count(old) == 1:
            patched = patched.replace(old, new)
            print(f"   patch: {label}")
        else:
            failures.append(label)
            n_old = patched.count(old)
            print(f"   FAIL:  {label} — anchor not found ({n_old} matches)")

    if failures:
        sys.exit("❌ Patch does not apply cleanly; file left untouched. "
                 "Check that you are patching the PSEUDA generate_mlst.py (v2.1 chunked).")

    if patched == original:
        print("✅ Already fully patched — nothing to do.")
        return

    if args.check:
        print("✅ Check passed — all anchors found, patch applies cleanly.")
        return

    if args.diff:
        print("".join(difflib.unified_diff(
            original.splitlines(keepends=True),
            patched.splitlines(keepends=True),
            fromfile=str(path), tofile=str(path) + ".patched")))
        return

    shutil.copy2(path, path.with_suffix(path.suffix + ".bak"))
    path.write_text(patched, encoding="utf-8")
    print(f"✅ Patched {path} (backup: {path}.bak)")
    print("   Rebuild the page:  python3 generate_mlst.py")


if __name__ == "__main__":
    main()
