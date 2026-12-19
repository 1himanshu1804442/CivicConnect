"""Generate synthetic demo images for CivicConnect's AI service.

Uses paths relative to this script so it works on any machine/OS instead of
relying on hardcoded user-specific directories.
"""

import argparse
import sys
from pathlib import Path

# Resolve ai-service root relative to this script so imports work anywhere.
AI_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(AI_ROOT))
sys.path.insert(0, str(AI_ROOT / "tests"))

from conftest import (
    create_synthetic_garbage_image,
    create_synthetic_pothole_image,
    create_synthetic_repaired_image,
    create_synthetic_streetlight_image,
    create_synthetic_water_leak_image,
)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate synthetic CivicConnect demo photos.")
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=AI_ROOT / "demo_photos",
        help="Target directory for generated demo images (default: ai-service/demo_photos).",
    )
    parser.add_argument(
        "--extra-dir",
        type=Path,
        action="append",
        default=[],
        help="Optional additional output directory (can be supplied multiple times).",
    )
    args = parser.parse_args()

    destinations = [args.out_dir, *args.extra_dir]

    samples = {
        "1_pothole_defect.jpg": create_synthetic_pothole_image(),
        "2_pothole_repaired_after.jpg": create_synthetic_repaired_image(),
        "3_garbage_overflow.jpg": create_synthetic_garbage_image(),
        "4_water_leak_burst.jpg": create_synthetic_water_leak_image(),
        "5_streetlight_outage.jpg": create_synthetic_streetlight_image(),
    }

    for dest in destinations:
        dest.mkdir(parents=True, exist_ok=True)
        for filename, img_bytes in samples.items():
            file_path = dest / filename
            file_path.write_bytes(img_bytes)
            print(f"Generated: {file_path} ({len(img_bytes)} bytes)")

    print("\nSuccessfully generated all 5 synthetic demo images.")


if __name__ == "__main__":
    main()
