#!/usr/bin/env python3
"""Create the clean-150 manifest with the 13 overlong c+ inputs removed."""

import json
from pathlib import Path


SOURCE = Path("outputs/clean_baseline_150_v2_20260927/sample_manifest.json")
OUTPUT = Path("manifests/clean_baseline_150_v3_137_sample_manifest.json")
EXCLUDED_SOURCE_INDICES = [182, 106, 43, 519, 449, 384, 371, 326, 108, 245, 338, 27, 505]


def main():
    manifest = json.loads(SOURCE.read_text(encoding="utf-8"))
    excluded = set(EXCLUDED_SOURCE_INDICES)
    indices = [int(value) for value in manifest["source_example_indices"] if int(value) not in excluded]
    if len(indices) != 137 or len(set(indices)) != 137:
        raise ValueError(f"Expected 137 filtered indices, found {len(indices)}")
    output = dict(manifest)
    output.update({
        "sample_size": 137,
        "source_example_indices": indices,
        "example_ids": [manifest["example_ids"][i] for i, source_index in enumerate(manifest["source_example_indices"]) if int(source_index) not in excluded],
        "excluded_source_example_indices": EXCLUDED_SOURCE_INDICES,
        "excluded_reason": "relevant prompt exceeds max_input_tokens=2048 and left truncation removes the instruction",
        "generation_max_new_tokens": 128,
    })
    # Keep IDs aligned with the filtered source indices, independent of the
    # original manifest's positional representation.
    original_by_source = dict(zip(map(int, manifest["source_example_indices"]), manifest["example_ids"]))
    output["example_ids"] = [original_by_source[index] for index in indices]
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"output": str(OUTPUT), "sample_size": len(indices), "excluded": EXCLUDED_SOURCE_INDICES}))


if __name__ == "__main__":
    main()
