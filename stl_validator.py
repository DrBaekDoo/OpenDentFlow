"""
OpenDentFlow - Dental STL Mesh Validator
Inspects intraoral scan (.stl) files for CAD/CAM readiness.
"""

from dataclasses import dataclass
from pathlib import Path
import struct


@dataclass
class STLReport:
    filename: str
    triangle_count: int
    file_size_kb: float
    is_binary: bool
    is_valid: bool
    notes: str


def inspect_stl(file_path: str | Path) -> STLReport:
    """Inspect a dental STL file and return basic CAD/CAM readiness metrics."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"STL file not found: {path}")

    size_bytes = path.stat().st_size
    size_kb = round(size_bytes / 1024, 2)

    with path.open("rb") as f:
        header = f.read(80)
        count_bytes = f.read(4)

    if len(count_bytes) < 4:
        return STLReport(path.name, 0, size_kb, False, False, "File too small to be a valid STL.")

    triangle_count = struct.unpack("<I", count_bytes)[0]
    expected_binary_size = 84 + (triangle_count * 50)
    is_binary = size_bytes == expected_binary_size

    if is_binary and triangle_count > 0:
        return STLReport(
            filename=path.name,
            triangle_count=triangle_count,
            file_size_kb=size_kb,
            is_binary=True,
            is_valid=True,
            notes="Valid binary STL ready for downstream CAD/CAM processing.",
        )

    # Fallback check for ASCII STL
    text_head = header.decode("ascii", errors="ignore").strip().lower()
    if text_head.startswith("solid"):
        return STLReport(
            filename=path.name,
            triangle_count=0,
            file_size_kb=size_kb,
            is_binary=False,
            is_valid=True,
            notes="ASCII STL detected. Consider converting to binary for faster clinical workflows.",
        )

    return STLReport(path.name, 0, size_kb, False, False, "Unrecognized or corrupted STL format.")
