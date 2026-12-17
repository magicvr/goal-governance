"""Check downloaded release packages against the tagged checkout before publishing."""

import argparse
import zipfile
from pathlib import Path

import pack_core_release as core
import pack_skills_release as skills


def verify_assets(directory: Path, version: str) -> None:
    root = Path(__file__).resolve().parents[1]
    expected = set()
    for filename, original in (
        ("install-online.ps1", "install-online.ps1"),
        ("install-online.sh", "install-online.sh"),
        ("bootstrap-README.md", "README.md"),
    ):
        if (directory / filename).read_bytes() != (root / "scripts/bootstrap" / original).read_bytes():
            raise ValueError(f"bootstrap mismatch: {filename}")
        expected.add(filename)
    for package, select, source in (
        (skills, skills.inventoriable_files, root / "skills"),
        (core, core.inventoriable_core_files, root / "skills/core"),
    ):
        archive = directory / package.zip_filename(version)
        sidecar = directory / package.sha256_filename(version)
        expected.update((archive.name, sidecar.name))
        if sidecar.read_text(encoding="ascii").strip() != f"{skills.file_sha256(archive)}  {archive.name}":
            raise ValueError(f"digest mismatch: {archive.name}")
        members = {
            f"{package.archive_root_name(version)}/{p.relative_to(source).as_posix()}": p
            for p in select(source)
        }
        with zipfile.ZipFile(archive) as zf:
            if sorted(zf.namelist()) != sorted(members):
                raise ValueError(f"member list mismatch: {archive.name}")
            for name, path in members.items():
                if zf.read(name) != path.read_bytes():
                    raise ValueError(f"content mismatch: {name}")
    if expected != {p.name for p in directory.iterdir()}:
        raise ValueError("unexpected release assets")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("version")
    args = parser.parse_args()
    verify_assets(args.directory, args.version)
