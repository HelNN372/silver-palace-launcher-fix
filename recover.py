"""Recover missing Silver Palace Global 1.0.1.0 metadata. Python 3.9+."""
import argparse
import hashlib
import json
from pathlib import Path


def build(root):
    game = root / "SilverPalace"
    for filename in (root / "SilverPalaceClient.exe",
                     game / "Binaries/Win64/SilverPalaceClient-Win64-Shipping.exe"):
        if not filename.is_file():
            raise ValueError(f"Missing {filename}")
    saved = game / "Saved"
    version = (saved / "Version/Version.txt").read_text("utf-8-sig").strip()
    pak = (game / "Content/Paks/version.txt").read_text("utf-8-sig").strip()
    lines = (saved / "Env/LaunchEnv.ini").read_text("utf-8-sig").splitlines()
    env = dict(line.strip().split("=", 1) for line in lines if "=" in line)
    if (version, pak, env.get("LaunchEnv"), env.get("LaunchRegion")) != (
            "1.0.1.0", "version: 1.0.1.0", "Release", "glb_release"):
        raise ValueError("Unsupported version or environment. No changes made.")
    fields = [{"gamePackageVersion": version}, {"gamePackageEnv": env["LaunchEnv"]},
              {"gamePackageRegion": env["LaunchRegion"]}, {"gamePackagePlatform": "Win64"},
              {"SilverPalacerPath": str(root)}]
    data = json.dumps(fields, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    return data + b"\n" + hashlib.sha256(data).hexdigest().encode("ascii")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Folder containing SilverPalaceClient.exe")
    parser.add_argument("--write", action="store_true", help="Create missing configuration")
    args = parser.parse_args()
    root = args.folder.resolve(strict=True)
    data = build(root)
    target = root / "SDKGamedata/Version/game.conf.dat"
    if target.parent.resolve() != target.parent or target.is_symlink():
        raise ValueError("Unexpected redirected configuration path.")
    print(target)
    if target.exists():
        raise ValueError("Configuration already exists. Leaving it unchanged.")
    if not args.write:
        print("Preview only. No files written. This checks metadata only.")
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("xb") as file:
        file.write(data)
    if target.read_bytes() != data:
        raise OSError("Read-back failed. Check the configuration before opening the launcher.")
    print("Created configuration. Open the official launcher and verify the game.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        raise SystemExit(str(error))
