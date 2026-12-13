"""Integration checks on private copies, using a local RomFS and optionally a NUP."""
from pathlib import Path
from unittest.mock import patch
import json
import os
import queue
import shutil
import struct
import sys
import tempfile
import tomllib
import zipfile

import pokopia_installer as mod
from patch_data import ROOT, BIN, IDX, decode_bank


def check_text(source, result, moves=False):
    edits = json.loads((ROOT / "3.0.0/pt-BR.json").read_text(encoding="utf-8"))
    if moves:
        edits.update(json.loads((ROOT / "3.0.0/golpes.json").read_text(encoding="utf-8")))
    binary = (result / BIN).read_bytes()
    index = (result / IDX).read_bytes()
    original = (source / IDX).read_bytes()
    assert binary.startswith((source / BIN).read_bytes())
    assert len(index) == len(original)
    seen = 0
    for slot in range(len(index)//32):
        pos = slot*32
        if index[pos:pos+32] == original[pos:pos+32]:
            continue
        off, size, stored, flags = struct.unpack_from("<4Q", index, pos)
        assert flags == 1 and off % 256 == 0
        raw = decode_bank(binary, off, stored)
        assert len(raw) == size
        count = struct.unpack_from("<I", raw)[0]
        stride = struct.unpack_from("<I", raw, 64)[0] // count
        for row in range(count):
            for col in range({8: 1, 12: 2, 32: 6}[stride]):
                field = 64 + row * stride + col * 4
                rel = struct.unpack_from("<I", raw, field)[0]
                if not rel:
                    continue
                start = field + rel
                assert 64 + count * stride <= start < len(raw)
                value = raw[start:raw.index(b"\0", start)].decode()
                key = f"{slot}:{row}:{col}"
                if key in edits:
                    assert value == edits[key], key
                    seen += 1
    assert seen == len(edits)
    print(f"OK: {seen} campos conferidos", flush=True)


def check(source, nup=None):
    app = mod.Installer.__new__(mod.Installer)
    app.events = queue.Queue()
    assert mod.inspect_romfs(source)["state"] == "original"
    with zipfile.ZipFile(mod.PATCH) as patch_file:
        assert sorted(patch_file.namelist()) == sorted([
            "pt-BR.json", "golpes.json", "imagens.patch", "posicoes.json",
            "manifest.json", "golpes/manifest.json",
        ])
        for member in ("pt-BR.json", "golpes.json"):
            assert patch_file.read(member) == (ROOT / "3.0.0" / member).read_bytes()
    print("OK: pacote sem arquivos originais do jogo", flush=True)
    with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ, {"LOCALAPPDATA": tmp}):
        folder = Path(tmp) / "nup_dump/base/romfs"
        for name in mod.ROMFS_FILES:
            (folder / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source / name, folder / name)
        index = folder / IDX
        previous = index.read_bytes()
        index.write_bytes(previous[:-1])
        assert mod.inspect_romfs(folder) is None
        index.write_bytes(previous)
        target, = mod.find_romfs(Path(tmp))
        root = Path(tmp)
        (root / "Recompia.exe").touch()
        (root / "pkp.ini").write_text("[fs]\nromfs = nup_dump/base/romfs\n")
        app.detect_worker(root, as_mod=True)
        event, candidates = app.events.get_nowait()
        assert event == "detected"
        mod_target, = candidates
        assert mod_target["mode"] == "recompia"
        app.install_worker(candidates)
        assert app.events.get_nowait()[0] == "status"
        event, outcomes = app.events.get_nowait()
        assert event == "complete" and not outcomes[0]["error"], outcomes
        assert mod.inspect_romfs(folder)["state"] == "original"
        destination = root / "mods" / mod.MOD_ID
        assert mod.inspect_romfs(destination / "romfs")["state"] == "translated"
        info = tomllib.loads((destination / "mod.toml").read_text(encoding="utf-8"))
        assert info["id"] == mod.MOD_ID and info["data"] == "romfs"
        assert info["game"] == ["3.0.0"]
        assert mod.install_recompia(None, mod_target) is None
        for moves in [True, False]:
            variant = dict(mod_target, moves=moves)
            with mod.prepare_package(variant) as archive:
                mod.install_recompia(archive, variant)
            assert mod.inspect_romfs(destination / "romfs")["state"] == mod.desired_state(variant)
            assert mod.inspect_romfs(folder)["state"] == "original"
            if moves:
                check_text(source, destination / "romfs", True)
        old_info = mod.MOD_INFO.replace(mod.APP_VERSION, "3.0.0-beta.2").replace(
            "Fork com contribuição de DigoTK.", "Adaptação de DigoTK.")
        (destination / "mod.toml").write_text(old_info, encoding="utf-8")
        (destination / "obsolete.txt").write_text("old")
        other = root / "mods" / "other"
        other.mkdir()
        (other / "marker").write_text("preserve")
        target_old = mod.inspect_recompia(root)
        assert target_old["previous"] == "3.0.0-beta.2"
        with mod.prepare_package(target_old) as archive:
            rename = Path.rename

            def fail_publish(path, goal):
                if goal == destination and path.parent.name.startswith(".ptbr-"):
                    raise PermissionError("simulated busy file")
                return rename(path, goal)

            with patch.object(Path, "rename", fail_publish):
                try:
                    mod.install_recompia(archive, target_old)
                except PermissionError:
                    pass
                else:
                    raise AssertionError("rollback not exercised")
            assert mod.existing_mod(destination) == "3.0.0-beta.2"
            assert (destination / "obsolete.txt").exists()
            assert mod.install_recompia(archive, target_old) == destination
            assert (target_old["mod_backup"] / "obsolete.txt").read_text() == "old"
            assert not (destination / "obsolete.txt").exists()
            assert mod.existing_mod(destination) == mod.APP_VERSION
            assert (other / "marker").read_text() == "preserve"
            assert mod.inspect_romfs(folder)["state"] == "original"
        print("OK: troca integral do mod, reversão, backup externo e outros mods", flush=True)
        (destination / "mod.toml").write_text("different")
        try:
            mod.install_recompia(None, mod_target)
        except FileExistsError:
            assert (destination / "mod.toml").read_text() == "different"
        else:
            raise AssertionError("mod preexistente")
        assert mod.find_romfs(root) == [target]
        print("OK: mod separado, metadados, originais, reinstalação, conflito", flush=True)
        with mod.prepare_package(target) as archive:
            replace = os.replace

            def fail_second(src, dst):
                if Path(dst).name == IDX:
                    raise PermissionError("falha simulada")
                replace(src, dst)

            with patch.object(os, "replace", fail_second):
                try:
                    app.apply_patch(archive, target)
                except PermissionError:
                    pass
                else:
                    raise AssertionError("faltou simular a falha")
            assert mod.inspect_romfs(folder)["state"] == "original"
            backup = app.apply_patch(archive, target)
            assert mod.inspect_romfs(backup)["state"] == "original"
            assert mod.inspect_romfs(folder)["state"] == "translated"
            layered = dict(target, romfs_path=Path(tmp) / "load" / mod.GAME_TITLE_ID_HEX / "romfs")
            app.replace_overlay(archive, layered)
            assert mod.inspect_romfs(layered["romfs_path"])["state"] == "translated"
            assert app.replace_overlay(archive, layered) is None
        print("OK: pasta, backup, reversão, índice incompatível, LayeredFS", flush=True)
        check_text(source, folder)
        if nup:
            dest = Path(tmp) / "test.nup"
            before = mod.read_nup_layout(nup)
            target = mod.inspect_nup(nup, before)
            assert target["state"] == "original"
            with mod.prepare_package(target) as archive:
                app.apply_nup_patch(archive, dict(target, output_path=dest))
            after = mod.read_nup_layout(dest)
            assert mod.inspect_nup(dest, after)["state"] == "translated"
            assert mod.inspect_nup(nup)["state"] == "original"
            changed = {i for i, f in enumerate(before["files"]) if f != after["files"][i]}
            assert changed == set(target["nup_file_indexes"].values())
            with nup.open("rb") as inp, dest.open("rb") as out:
                for p, q in zip(before["packages"], after["packages"], strict=True):
                    inp.seek(p["meta_offset"])
                    out.seek(q["meta_offset"])
                    assert inp.read(p["meta_size"]) == out.read(q["meta_size"])
            with dest.open("rb") as out:
                for name, index in target["nup_file_indexes"].items():
                    entry = after["files"][index]
                    assert entry["codec"] == 0
                    out.seek(entry["extent_offset"])
                    assert out.read(entry["extent_size"]) == (folder/name).read_bytes()
            print("OK: NUP, conteúdo dos quatro arquivos, metadados e demais entradas", flush=True)


if __name__ == "__main__":
    check(*map(Path, sys.argv[1:]))
