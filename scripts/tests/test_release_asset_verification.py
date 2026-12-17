"""Downloaded distribution must match both sidecars and the tagged source."""
import shutil
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import pack_core_release as core
import pack_skills_release as skills
from verify_release_assets import verify_assets


class ReleaseAssetVerificationTests(unittest.TestCase):
    def test_rejects_modified_packages_even_with_fresh_sidecar(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            version = "1.2.3"
            archive = out / skills.zip_filename(version)
            core_zip = out / core.zip_filename(version)
            skills.write_zip(ROOT / "skills", archive, version)
            core.write_core_zip(ROOT / "skills/core", core_zip, version)
            skills.write_sha256_sidecar(archive)
            skills.write_sha256_sidecar(core_zip)
            for name in ("install-online.sh", "install-online.ps1", "README.md"):
                destination = "bootstrap-README.md" if name == "README.md" else name
                shutil.copyfile(ROOT / "scripts/bootstrap" / name, out / destination)
            verify_assets(out, "v" + version)
            with zipfile.ZipFile(archive, "a") as package:
                package.writestr("unexpected.txt", "not part of the release")
            with self.assertRaisesRegex(ValueError, "digest mismatch"):
                verify_assets(out, version)
            skills.write_sha256_sidecar(archive)
            with self.assertRaisesRegex(ValueError, "member list mismatch"):
                verify_assets(out, version)
