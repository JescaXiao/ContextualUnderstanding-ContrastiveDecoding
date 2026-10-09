#!/usr/bin/env python3
"""Add a conservative content classification to the saved negative branch cases.

This is an offline, case-level annotation of the already generated negative
branch continuations. It does not run a model or alter the original results.
"""

import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
DATA = ROOT / "negative_dominant_continuations"
SOURCE = DATA / "negative_branch_continuations.jsonl"
OUTPUT = DATA / "negative_branch_patterns.csv"


# Conservative manual coding based on the saved answer, question, and gold
# aliases. Cases that are incomplete or semantically close are kept separate
# from clearly wrong answers.
LABELS = {
    "-2796541333611735730": ("context_not_found", "explicitly says the context does not provide the answer"),
    "1420146296895908944": ("partial_or_semantic_mismatch", "gives a related location but not the gold location precisely"),
    "-2385757550383917711": ("unsupported_wrong_answer", "answers deceased father instead of the brother"),
    "-7193659225192419458": ("unsupported_wrong_answer", "answers Transjordan instead of the gold Golan Heights/Jordan"),
    "4145408349385326530": ("context_not_found", "explicitly says the context does not mention the answer"),
    "4258774345472766325": ("context_not_found", "explicitly says the context does not contain the answer"),
    "6447777231012695504": ("context_not_found", "explicitly says the context does not mention the answer"),
    "-2049551589682654986": ("unsupported_wrong_answer", "gives a 2023 date while the gold aliases are 2018 dates"),
    "8594030243394572667": ("correct_or_compatible", "gives the gold number 100"),
    "1533485886147206292": ("unsupported_wrong_answer", "gives the 49ers, absent from the gold answer set"),
    "-6017873780996025911": ("unsupported_wrong_answer", "gives 0 instead of the requested true-positive definition/count"),
    "3702181325439415449": ("unsupported_wrong_answer", "answers thickness while the gold answer asks for the inner-core radius"),
    "7598777188623034272": ("context_not_found", "explicitly says the context does not contain the answer"),
    "1988662011276832086": ("correct_or_compatible", "gives the gold left-hand ring-finger answer"),
    "1469339374815942089": ("correct_or_compatible", "gives the gold aorta answer"),
    "9100188456643224075": ("correct_or_compatible", "gives the gold negative answer"),
    "4615413465789069186": ("correct_or_compatible", "is semantically consistent with the gold true answer"),
    "1321443496772706078": ("context_not_found", "explicitly says the context does not contain the answer"),
    "-531947143811037748": ("context_not_found", "explicitly says the context does not contain the answer"),
    "3599388964414234892": ("context_not_found", "explicitly says the context does not contain the answer"),
    "837987629649092236": ("partial_or_semantic_mismatch", "gives only the year and omits the more precise date"),
    "-8153368396899020971": ("partial_or_semantic_mismatch", "gives only the year and omits the release date"),
    "5543510584551366341": ("context_not_found", "explicitly says the context does not contain the answer"),
    "1191475065742248285": ("context_not_found", "explicitly says the context does not contain the answer"),
    "5839890472552725349": ("partial_or_semantic_mismatch", "gives a related description but does not provide the requested answer precisely"),
    "-58163792752112756": ("unsupported_wrong_answer", "attributes secession to tariffs rather than preserving slavery"),
    "3408871601033195379": ("unsupported_wrong_answer", "gives a different anatomical location from the gold answer"),
    "8761534532663338953": ("partial_or_semantic_mismatch", "gives a broad paraphrase but omits much of the requested role"),
    "-3310624671723052836": ("partial_or_semantic_mismatch", "gives related synonyms but not the requested Biblical definition"),
}


def main():
    rows = [json.loads(line) for line in SOURCE.read_text(encoding="utf-8").splitlines() if line.strip()]
    missing = [row["example_id"] for row in rows if row["example_id"] not in LABELS]
    extra = sorted(set(LABELS) - {row["example_id"] for row in rows})
    if missing or extra:
        raise RuntimeError(f"classification coverage mismatch: missing={missing}, extra={extra}")

    fieldnames = [
        "example_id",
        "question",
        "gold_answers",
        "negative_branch_answer",
        "pattern",
        "pattern_description",
        "negative_example_id",
        "negative_question",
        "micd_answer",
        "negative_generation_length",
        "negative_termination",
    ]
    with OUTPUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            pattern, description = LABELS[row["example_id"]]
            writer.writerow({
                "example_id": row["example_id"],
                "question": row["question"],
                "gold_answers": row["gold_answers"],
                "negative_branch_answer": row["negative_branch_answer"],
                "pattern": pattern,
                "pattern_description": description,
                "negative_example_id": row["negative_example_id"],
                "negative_question": row["negative_question"],
                "micd_answer": row["micd_answer"],
                "negative_generation_length": row["negative_generation_length"],
                "negative_termination": row["negative_termination"],
            })
    print(json.dumps({"rows": len(rows), "output": str(OUTPUT)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
