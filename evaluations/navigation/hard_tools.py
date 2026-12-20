# SPDX-License-Identifier: Apache-2.0
"""Bounded, offline source checks for the hard navigation pilot.

The caller supplies an exported stage.sh tree. This tool exposes raw source
lines or simulator records, never benchmark answer keys or patch advice.
"""

import argparse
import hashlib
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
UHD_UPSTREAM = "006d7f7646fb66f2ae635cb44ef6442a6ad4fba7"
FIFO_HASHES = {
    "fpga/usrp3/lib/fifo_200/axi_fifo_legacy.v": "18adc8df2989500398717c9f77da8106b32009171c9bc41161ce7d32909ebf8a",
    "fpga/usrp3/lib/fifo/axi_fifo_bram.v": "be578dcdfefea280e1197911989f47bc92e9e79c9ba114e2d1f654c792c41c74",
    "fpga/usrp3/lib/control/ram_2port.v": "15989fab32eba3a98b71940b8eacd8d39b3498024da63ab8718064a988cbf062",
    "fpga/usrp3/lib/control/ram_2port_impl.vh": "ae6b452d2787ca23bb6be0b8e7e99abc8819265cff6c9a6b7bd5617e64b468db",
}
BENCH_HASH = "46fff1d91b65c234c7ee9c22c8f6d4fbf83de85118bfb6711d6d21de85282cff"
SOURCE_PATTERN = re.compile(
    r"include|CONFIG_|select |source |board_init|misc_init_r|revision|rev_type|"
    r"model|fdt|env_|BBFILE|MACHINE|SRCREV|SRC_URI|KERNEL_DEVICETREE|"
    r"fragment|ids =|override|xhci|usb[23]|phys|companion|battery_reg|status"
)


def _trusted_file(path, expected=None):
    if not path.is_file() or path.is_symlink():
        raise RuntimeError(f"missing or linked input: {path.name}")
    if expected and hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise RuntimeError(f"changed input: {path.name}")


def _inside(root, path):
    root = root.resolve(strict=True)
    path = path.resolve(strict=True)
    try:
        path.relative_to(root)
    except ValueError as error:
        raise RuntimeError("source relation escapes staged tree") from error
    return path


def _read(root, path):
    _inside(root, path)
    _trusted_file(path)
    return path.read_text()


def preflight(case_id, fixtures):
    """Check required source files before running a pinned tool or reading lines."""
    if case_id not in ("bubbles", "board", "carrier"):
        raise ValueError(f"unknown hard case: {case_id}")
    fixtures = Path(fixtures).resolve(strict=True)
    if case_id == "bubbles":
        stage = (HERE / "stage.sh").read_text()
        if (
            f"export_tree uhd EttusResearch/uhd {UHD_UPSTREAM}"
            not in stage.splitlines()
        ):
            raise RuntimeError("UHD upstream staging revision changed")
        _trusted_file(HERE / "fifo_tb.v", BENCH_HASH)
        for name, digest in FIFO_HASHES.items():
            _trusted_file(fixtures / "uhd" / name, digest)
    else:
        for path in _related_sources(fixtures, case_id):
            _inside(fixtures, path)
            _trusted_file(path)


def _related_sources(fixtures, case_id):
    """Follow explicit config, layer, and include relations from task entry points."""
    if case_id == "board":
        root = fixtures / "u-boot"
        configs = [
            root / "configs" / name
            for name in ("rpi_4_acpi_defconfig", "rpi_4_32b_defconfig")
        ]
        found = list(configs)
        targets = set()
        arch = None
        for config in configs:
            text = _read(fixtures, config)
            for name in re.findall(r"#include <configs/([^>]+)>", text):
                found.append(root / "configs" / name)
            targets.update(re.findall(r"CONFIG_TARGET_(\w+)=y", text))
            names = re.findall(r"CONFIG_ARCH_(\w+)=y", text)
            if names:
                arch = names[0].lower()
        if not arch or not targets:
            raise RuntimeError("board config relation missing")
        kconfig = root / "arch/arm" / f"mach-{arch}" / "Kconfig"
        found.append(kconfig)
        ktext = _read(fixtures, kconfig)
        board_sources = re.findall(r'^source "(board/[^"]+/Kconfig)"', ktext, re.M)
        if len(board_sources) != 1:
            raise RuntimeError("board owner ambiguous")
        owner = root / board_sources[0]
        _inside(fixtures, owner)
        found.append(owner)
        found.extend(sorted(owner.parent.glob("*.c")))
        found.extend((root / "common/board_r.c", root / "env/common.c"))
        return list(dict.fromkeys(found))

    root = fixtures / "carrier"
    local = root / "build/conf/local.conf"
    layers = root / "build/conf/bblayers.conf"
    found = [local, layers]
    machine_match = re.search(r'^MACHINE\s*=\s*"([^"]+)"', _read(fixtures, local), re.M)
    if not machine_match:
        raise RuntimeError("machine assignment missing")
    machine = machine_match.group(1)
    if not re.fullmatch(r"[A-Za-z0-9_-]+", machine):
        raise RuntimeError("invalid machine name")
    layer_names = re.findall(r"\$\{TOPDIR\}/\.\./([\w-]+)", _read(fixtures, layers))
    if not layer_names:
        raise RuntimeError("layer list missing")
    machine_files = []
    for name in layer_names:
        layer = root / name
        layer_conf = layer / "conf/layer.conf"
        if layer_conf.is_file():
            found.append(layer_conf)
        machine_files.extend(layer.glob(f"conf/machine/{machine}.conf"))
        found.extend(sorted(layer.glob("recipes-kernel/linux/linux-*.bb"))[:4])
    if len(machine_files) != 1:
        raise RuntimeError("machine configuration ambiguous")
    found.extend(machine_files)
    dtb_names = re.findall(
        r'KERNEL_DEVICETREE\s*\?=\s*"([^"]+)"', _read(fixtures, machine_files[0])
    )
    if len(dtb_names) != 1:
        raise RuntimeError("device tree selection ambiguous")
    if not re.fullmatch(r"[A-Za-z0-9_.-]+\.dtb", dtb_names[0]):
        raise RuntimeError("invalid device tree name")
    kernel = root / "kernel"
    first = list(kernel.rglob(dtb_names[0][:-4] + ".dts"))
    if len(first) != 1:
        raise RuntimeError("device tree source ambiguous")
    by_name = {}
    for candidate in kernel.rglob("*.dts*"):
        by_name.setdefault(candidate.name, []).append(candidate)
    queue = [(first[0], 0)]
    seen = set()
    while queue:
        path, depth = queue.pop(0)
        if path in seen or depth > 2:
            continue
        seen.add(path)
        found.append(path)
        for included in re.findall(
            r'^#include\s+[<"]([^>"]+)[>"]', _read(fixtures, path), re.M
        ):
            matches = by_name.get(Path(included).name, [])
            if len(matches) == 1:
                queue.append((matches[0], depth + 1))
    return list(dict.fromkeys(found))


def _source_lines(fixtures, case_id):
    prefix = "R" if case_id == "board" else "C"
    observations = []
    paths = _related_sources(fixtures, case_id)
    if case_id == "carrier":
        selected_paths = []
        for path in paths:
            name = str(path.relative_to(fixtures))
            if "plugin-manager" in name and not re.search(
                r"xhci|usb3-1", path.read_text()
            ):
                continue
            if (
                "/kernel/" not in name
                or "plugin-manager" in name
                or path.suffix == ".dts"
            ):
                selected_paths.append(path)
        paths = selected_paths
    for path in paths:
        name = path.relative_to(fixtures)
        lines = path.read_text(errors="replace").splitlines()
        matches = [
            (number, line.strip())
            for number, line in enumerate(lines, 1)
            if SOURCE_PATTERN.search(line)
        ]
        if "plugin-manager" in str(name):
            starts = [
                index
                for index, line in enumerate(lines)
                if re.search(r"fragment[^ {]*xusb", line)
            ]
            selected = []
            for start in starts[:3]:
                stop = next(
                    (
                        index
                        for index in range(start + 1, len(lines))
                        if re.search(r"^\s*fragment[^ {]*\s*\{", lines[index])
                    ),
                    min(start + 90, len(lines)),
                )
                relevant = [
                    (index + 1, lines[index].strip())
                    for index in range(start, stop)
                    if re.search(
                        r"fragment|ids =|override|xhci|usb[23]|phys|companion|status",
                        lines[index],
                    )
                ]
                middle = [
                    (number, line) for number, line in relevant if "usb3-1" in line
                ]
                selected.extend(
                    relevant
                    if len(relevant) <= 10
                    else relevant[:3] + middle[:4] + relevant[-3:]
                )
        else:
            selected = matches if len(matches) <= 5 else matches[:2] + matches[-3:]
        alias = f"F{len(observations) + 1}"
        observations.append(f"{prefix}{len(observations) + 1}: {alias}={name}")
        for number, line in selected:
            observations.append(
                f"{prefix}{len(observations) + 1}: {alias}:{number} {line[:140]}"
            )
        if len(matches) > len(selected):
            observations.append(
                f"{prefix}{len(observations) + 1}: {alias} matches={len(matches)} shown={len(selected)}"
            )
    return "\n".join(observations)


def _bubbles(fixtures):
    result = subprocess.run(
        ["sh", str(HERE / "check-fifo.sh"), str(fixtures / "uhd")],
        check=True,
        capture_output=True,
        text=True,
        timeout=30,
    )
    records = [
        "B1: legend after cycle writes reads input_ready output_valid space occupied",
        "B2: legend read cycle decimal_output_data",
    ]
    module = None
    for line in result.stdout.splitlines():
        if line in ("axi_fifo_legacy", "axi_fifo_bram"):
            module = line
            records.append(f"B{len(records) + 1}: module={module}")
        elif module and line.startswith("after "):
            fields = line.split()
            if int(fields[1]) in {0, 1, 2, 3, 63, 64, 65, 70, 135, 148} | set(
                range(136, 146)
            ):
                records.append(f"B{len(records) + 1}: module={module} {line}")
        elif module and line.startswith("read "):
            if int(line.split()[1]) >= 135:
                records.append(f"B{len(records) + 1}: module={module} {line}")
        elif (
            line.startswith("write ")
            or line.startswith("read ")
            or line.startswith("after ")
        ):
            continue
        else:
            raise RuntimeError("unexpected FIFO trace format")
    if len(records) < 30 or len(records) > 70:
        raise RuntimeError("unexpected FIFO trace length")
    return "\n".join(records)


def verify(case_id, fixtures):
    """Return bounded raw observations with stable line IDs."""
    preflight(case_id, fixtures)
    fixtures = Path(fixtures).resolve(strict=True)
    return (
        _bubbles(fixtures) if case_id == "bubbles" else _source_lines(fixtures, case_id)
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=("bubbles", "board", "carrier"))
    parser.add_argument("--fixtures", required=True, type=Path)
    args = parser.parse_args()
    print(verify(args.case, args.fixtures))


if __name__ == "__main__":
    main()
