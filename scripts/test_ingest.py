import tempfile
import unittest
import zipfile
from pathlib import Path
from ingest import catalog, ingest_zip, build_index, write, ingest_scores, RUBRIC_IDS, normalize_score, recover_rejected
import json
import struct
import zlib

class Intake(unittest.TestCase):
    def test_catalog(self):
        rows = catalog(Path("prompts"))
        self.assertEqual(len(rows), 11)
        for p in rows:
            self.assertIn(f"**{p['number']:03d}__MODEL_SLUG__HARNESS_SLUG__RUN_DATE__v1**", p["prompt"])
            self.assertIn(f'"prompt": "{p["id"]}"', p["prompt"])
            self.assertEqual(p["prompt"].count("## Submission contract — mandatory"), 1)
            self.assertNotIn("{model}-{harness}", p["prompt"])
            self.assertIn("## Monochrome art direction", p["prompt"])
            self.assertIn("R=G=B", p["prompt"])
    def test_import_duplicate_and_scores(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            runs = root / "runs"
            runs.mkdir()
            ids = {"001-festival-screenings", "002-museum-inventions"}
            meta = {"schema_version":1,"model":"test-model","harness":"test","date":"2026-11-30","version":1,"entry":"index.html","prompt":sorted(ids)[0]}
            for i, pid in enumerate(sorted(ids)):
                meta["prompt"] = pid
                z = root / f"anything-{i}.ZIP"
                with zipfile.ZipFile(z,"w") as a:
                    prefix = "wrapper/" if i else ""
                    a.writestr(prefix+"meta.json",json.dumps(meta))
                    a.writestr(prefix+"index.html","<!doctype html><title>Test</title>")
                ingest_zip(z,runs,ids)
                with self.assertRaises(ValueError):
                    ingest_zip(z,runs,ids)
            rows = build_index(runs,ids)
            self.assertEqual(len(rows),1)
            self.assertEqual(len(rows[0]["outputs"]),2)
            s = root / (rows[0]["run"]+".scores.json")
            write(s,{"scores":{sorted(ids)[0]:{"subs":[2,2,2,2,2]}}})
            ingest_scores(s,runs,ids)
            self.assertIsNone(build_index(runs,ids)[0]["avg"])
            self.assertEqual(build_index(runs,ids)[0]["legacy_scored"],1)
            new = {"rubric_version":2,"axes":{k:8.5 for k in RUBRIC_IDS},"notes":"tested"}
            write(s,{"scores":{sorted(ids)[1]:new}})
            ingest_scores(s,runs,ids)
            row = build_index(runs,ids)[0]
            self.assertEqual(row["avg"],8.5)
            self.assertEqual(row["scored"],1)
            self.assertEqual(row["legacy_scored"],1)
            self.assertEqual(row["titles"][sorted(ids)[0]],"Test")
            self.assertEqual(row["scores"][sorted(ids)[1]],new)
            self.assertEqual(row["previews"],{})
            preview = root / "previews" / row["run"] / sorted(ids)[0]
            preview.mkdir(parents=True)
            (preview / "desktop.webp").write_bytes(b"derived test fixture")
            self.assertEqual(build_index(runs,ids)[0]["previews"],{})
            (preview / "thumb.webp").write_bytes(b"derived test fixture")
            self.assertEqual(build_index(runs,ids)[0]["previews"][sorted(ids)[0]]["small"],f"previews/{row['run']}/{sorted(ids)[0]}/thumb.webp")
            for bad in (11,True,3.2,float("nan")):
                invalid = {**new,"axes":{**new["axes"],RUBRIC_IDS[0]:bad}}
                with self.assertRaises(ValueError):
                    normalize_score(invalid)
            with self.assertRaises(ValueError):
                normalize_score({"rubric_version":2,"axes":{}})
    def test_windows_zip_separators(self):
        """Windows ZIP path separators work, without allowing traversal or collisions."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            runs = root / "runs"
            runs.mkdir()
            pid = "001-festival-screenings"
            prefix = "001__recovered-test__opencode__2026-11-30__v1"
            meta = {"schema_version":1,"model":"recovered-test","harness":"opencode",
                    "date":"2026-11-30","version":1,"entry":"index.html","prompt":pid}
            zip_path = root / "windows.zip"
            with zipfile.ZipFile(zip_path,"w",compression=zipfile.ZIP_DEFLATED) as archive:
                archive.writestr(prefix + "\\index.html","<!doctype html><title>Recovered</title>")
                archive.writestr(prefix + "\\meta.json",json.dumps(meta))
            ingest_zip(zip_path, runs, {pid})
            self.assertTrue((runs / "recovered-test__opencode__2026-11-30" / pid / "index.html").is_file())
            self.assertEqual(build_index(runs,{pid})[0]["titles"][pid],"Recovered")
            cases = [
                ("wrapper\\..\\escape.txt", "bad"),
                ("\\absolute.txt","bad"),
                ("wrapper\\index.html","first"),
                ("wrapper/index.html","second"),
            ]
            for i, extra in enumerate((cases[:1], cases[1:2], cases[2:])):
                bad = root / f"unsafe-{i}.zip"
                with zipfile.ZipFile(bad,"w") as archive:
                    for filename, body in extra:
                        archive.writestr(filename,body)
                with self.assertRaises(ValueError):
                    ingest_zip(bad, runs, {pid})
            self.assertFalse((root / "escape.txt").exists())
    def test_canonical_gemini_harness(self):
        """Gemini aliases share a harness but not model identities or scores."""
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            runs = root / "runs"
            runs.mkdir()
            pid = "001-festival-screenings"
            meta = {"schema_version":1,"model":"hydrogen-thinking","harness":"gemini-chat",
                    "date":"2026-11-30","version":1,"entry":"index.html","prompt":pid}
            archive = root / "old-label.zip"
            with zipfile.ZipFile(archive, "w") as z:
                z.writestr("index.html", "<!doctype html><title>Hydrogen</title>")
                z.writestr("meta.json", json.dumps(meta))
            ingest_zip(archive, runs, {pid})
            canonical = "hydrogen-thinking__gemini-web__2026-11-30"
            project = runs / canonical / pid
            self.assertTrue((project / "index.html").is_file())
            self.assertEqual(json.loads((project / "meta.json").read_text())["harness"], "gemini-web")
            self.assertEqual(build_index(runs,{pid})[0]["harness"], "gemini-web")
            meta["harness"] = "gemini-web"
            duplicate = root / "duplicate.zip"
            with zipfile.ZipFile(duplicate, "w") as z:
                z.writestr("index.html", "<!doctype html><title>Duplicate</title>")
                z.writestr("meta.json", json.dumps(meta))
            with self.assertRaises(ValueError):
                ingest_zip(duplicate, runs, {pid})
            legacy_scores = root / "hydrogen-thinking__gemini-chat__2026-11-30.scores.json"
            write(legacy_scores, {"scores": {pid: {"subs":[2,2,2,2,2]}}})
            ingest_scores(legacy_scores, runs, {pid})
            self.assertEqual(build_index(runs,{pid})[0]["legacy_scored"], 1)

    def test_bom_recovery_and_muse_workspace(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            runs = root / "runs"
            runs.mkdir()
            inbox = root / "inbox"
            rejected = inbox / "rejected"
            rejected.mkdir(parents=True)
            ids = {"001-festival-screenings", "002-museum-inventions"}
            for i, encoding in enumerate(("utf-8-sig", "utf-16")):
                pid = sorted(ids)[i]
                meta = {"schema_version":1,"model":"test-model","harness":"dsh",
                        "date":"2026-12-07","version":1,"entry":"index.html","prompt":pid}
                archive = rejected / f"bom-{i}.zip"
                with zipfile.ZipFile(archive, "w") as z:
                    z.writestr("meta.json", json.dumps(meta).encode(encoding))
                    z.writestr("index.html", "<title>Original</title>")
                (rejected / (archive.name + ".errors.txt")).write_text(
                    "Unexpected UTF-8 BOM" if i == 0 else "'utf-8' codec can't decode byte 0xff in position 0")
            recover_rejected(inbox, runs, ids)
            self.assertEqual(len(build_index(runs, ids)[0]["outputs"]), 2)
            self.assertEqual(len(list((inbox / "recovered").glob("*.zip"))), 2)
            pid = sorted(ids)[0]
            meta.update(model="stealth-tinsel-alpha", prompt=pid)
            workspace = root / "workspace.zip"
            with zipfile.ZipFile(workspace, "w") as z:
                z.writestr("workspace/meta.json", json.dumps({"promptId":pid}).encode("utf-8-sig"))
                z.writestr("workspace/src/.gitkeep", "")
                z.writestr("workspace/src/index.html", "NOT THE FINAL")
                z.writestr("workspace/submission/.gitkeep", "")
                z.writestr("workspace/submission/meta.json", json.dumps(meta))
                z.writestr("workspace/submission/index.html", "<title>Final</title>")
                z.writestr("workspace/submission/assets/style.css", "body{}")
            self.assertTrue(ingest_zip(workspace, runs, ids))
            project = runs / "muse-ember-1.1__dsh__2026-12-07" / pid
            self.assertEqual((project / "index.html").read_text(), "<title>Final</title>")
            self.assertEqual(json.loads((project / "meta.json").read_text())["model"], "muse-ember-1.1")
            self.assertTrue((project / "assets/style.css").is_file())
            self.assertFalse((project / ".gitkeep").exists())
            with self.assertRaises(ValueError):
                ingest_zip(workspace, runs, ids)
            ambiguous = root / "ambiguous.zip"
            with zipfile.ZipFile(ambiguous, "w") as z:
                z.writestr("workspace/meta.json", json.dumps({"promptId":"wrong"}))
                z.writestr("workspace/submission/meta.json", json.dumps(meta))
                z.writestr("workspace/submission/index.html", "<title>Wrong</title>")
            with self.assertRaises(ValueError):
                ingest_zip(ambiguous, runs, ids)

    def test_iphone_pwa_import_and_rejections(self):
        from ingest import PWA_ID, validate_pwa_submission
        def png(size):
            def chunk(kind, data):
                return struct.pack(">I",len(data))+kind+data+struct.pack(">I",zlib.crc32(kind+data)&0xffffffff)
            header=struct.pack(">IIBBBBB",size,size,8,2,0,0,0)
            rows=b"".join(bytes([0])+bytes([255])*(size*3) for _ in range(size))
            return bytes((137,80,78,71,13,10,26,10))+chunk(b"IHDR",header)+chunk(b"IDAT",zlib.compress(rows))+chunk(b"IEND",b"")
        with tempfile.TemporaryDirectory() as t:
            root=Path(t)
            meta={"schema_version":1,"model":"pwa-test","harness":"ios","date":"2026-12-17","version":1,"entry":"index.html","prompt":PWA_ID}
            manifest={"name":"Creative Game","short_name":"Game","start_url":"./index.html","scope":"./","display":"standalone","theme_color":"#111","background_color":"#ffffff","icons":[{"src":f"./icon-{n}.png","sizes":f"{n}x{n}","type":"image/png"} for n in (192,512)]}
            (root/"meta.json").write_text(json.dumps(meta))
            (root/"manifest.webmanifest").write_text(json.dumps(manifest))
            (root/"index.html").write_text('<meta name="viewport" content="width=device-width,viewport-fit=cover"><link rel="manifest" href="./manifest.webmanifest"><link rel="apple-touch-icon" href="./apple-touch-icon.png"><script>navigator.serviceWorker.register("./sw.js")</script>')
            (root/"sw.js").write_text('self.addEventListener("install",()=>caches.open("v1"));self.addEventListener("fetch",()=>{});')
            for name,n in (("icon-192.png",192),("icon-512.png",512),("apple-touch-icon.png",180)):
                (root/name).write_bytes(png(n))
            validate_pwa_submission(root)
            zip_path=root/"valid-pwa.zip"
            with zipfile.ZipFile(zip_path,"w") as z:
                for name in ("index.html","meta.json","manifest.webmanifest","sw.js","icon-192.png","icon-512.png","apple-touch-icon.png"):
                    z.write(root/name,name)
            runs=root/"runs"
            runs.mkdir()
            ingest_zip(zip_path,runs,{PWA_ID})
            self.assertTrue((runs/"pwa-test__ios__2026-12-17"/PWA_ID/"sw.js").is_file())
            manifest["scope"]="/"
            (root/"manifest.webmanifest").write_text(json.dumps(manifest))
            with self.assertRaisesRegex(ValueError,"relative start_url"):
                validate_pwa_submission(root)
            manifest["scope"]="./"
            manifest["theme_color"]="#ff0000"
            (root/"manifest.webmanifest").write_text(json.dumps(manifest))
            with self.assertRaisesRegex(ValueError,"grayscale"):
                validate_pwa_submission(root)
            manifest["theme_color"]="#111"
            (root/"manifest.webmanifest").write_text(json.dumps(manifest))
            (root/"icon-512.png").write_bytes(png(192))
            with self.assertRaisesRegex(ValueError,"PNG header"):
                validate_pwa_submission(root)
            (root/"icon-512.png").unlink()
            with self.assertRaisesRegex(ValueError,"missing required root file"):
                validate_pwa_submission(root)

    def test_traversal(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t)
            z=root/"bad.zip"
            with zipfile.ZipFile(z,"w") as a:
                a.writestr("../escape","bad")
            with self.assertRaises(ValueError):
                ingest_zip(z,root,set())
            self.assertFalse((root.parent/"escape").exists())
