"""Build public test images from checked-in assets, without production readiness claims."""
import os
import re
import shutil
import subprocess
import sys

import build
import release


def main():
    tag = os.environ.get("GITHUB_REF", "")
    if tag.startswith("refs/tags/") and (
        not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", build.VERSION)
        or tag != "refs/tags/v" + build.VERSION
    ):
        raise SystemExit("Release tag must match v" + build.VERSION)
    if os.environ.get("FOCUS_ALLOW_ADHOC_DMG") != "1":
        raise SystemExit("Set FOCUS_ALLOW_ADHOC_DMG=1 for an ad hoc preview")
    with build.candidate_lock():
        if build.signing_profile(build.APP.parent) or build.signing_identity(None) != "-":
            raise SystemExit("Use an isolated checkout without a signing profile")
        build.build_candidate()
        subprocess.run([sys.executable, "scripts/verify.py", "package"], cwd=build.ROOT, check=True)
        output = build.APP.parent / "preview"
        output.mkdir(exist_ok=True)
        for arch in build.TARGETS.values():
            image = release.package_dmg(arch)
            dest = output / f"Guijing-{build.VERSION}-{arch}.dmg"
            shutil.copyfile(image, dest)
            checksum = build.digest(dest)
            if checksum != image.with_suffix(".dmg.sha256").read_text().split()[0]:
                raise RuntimeError(f"Checksum mismatch for {arch}")
            dest.with_suffix(".dmg.sha256").write_text(f"{checksum}  {dest.name}\n")
            print(dest)


if __name__ == "__main__":
    main()
