#!/usr/bin/env python3
"""Convert original Google NQ JSONL(.gz) to the Experiment 1 TSV format."""

import argparse
import gzip
import json
import re
from collections import Counter
from pathlib import Path
from typing import Dict, Iterable, List, TextIO, Tuple


def open_jsonl(path: Path) -> TextIO:
    if path.name.endswith(".gz"):
        return gzip.open(path, "rt", encoding="utf-8")
    return path.open("r", encoding="utf-8")


def iter_examples(path: Path) -> Iterable[Dict]:
    """Yield examples from original NQ JSONL or HF NQ Parquet."""
    if path.suffix == ".parquet":
        try:
            import pyarrow.parquet as pq
        except ImportError as exc:
            raise RuntimeError("Reading Parquet input requires pyarrow.") from exc

        for row in pq.ParquetFile(path).read().to_pylist():
            document = row["document"]
            document_tokens = [
                {
                    "token": token,
                    "html_token": is_html,
                    "start_byte": start,
                    "end_byte": end,
                }
                for token, is_html, start, end in zip(
                    document["tokens"]["token"],
                    document["tokens"]["is_html"],
                    document["tokens"]["start_byte"],
                    document["tokens"]["end_byte"],
                )
            ]
            annotations = []
            for annotation_id, long_answer, short_answers, yes_no in zip(
                row["annotations"]["id"],
                row["annotations"]["long_answer"],
                row["annotations"]["short_answers"],
                row["annotations"]["yes_no_answer"],
            ):
                annotations.append(
                    {
                        "annotation_id": annotation_id,
                        "long_answer": long_answer,
                        "short_answers": [
                            {
                                "start_token": start_token,
                                "end_token": end_token,
                                "start_byte": start_byte,
                                "end_byte": end_byte,
                                "text": text,
                            }
                            for start_token, end_token, start_byte, end_byte, text in zip(
                                short_answers["start_token"],
                                short_answers["end_token"],
                                short_answers["start_byte"],
                                short_answers["end_byte"],
                                short_answers["text"],
                            )
                        ],
                        "yes_no_answer": yes_no,
                    }
                )
            yield {
                "example_id": str(row["id"]),
                "question_text": row["question"]["text"],
                "document_html": document["html"],
                "document_tokens": document_tokens,
                "annotations": annotations,
            }
        return

    with open_jsonl(path) as source:
        for line in source:
            yield json.loads(line)


def span_bytes(document_html: str, start_byte: int, end_byte: int) -> str:
    html_bytes = document_html.encode("utf-8")
    if not (0 <= start_byte < end_byte <= len(html_bytes)):
        raise ValueError(f"Invalid byte span: {start_byte}:{end_byte}")
    return html_bytes[start_byte:end_byte].decode("utf-8")


def span_document_tokens(example: Dict, start_token: int, end_token: int) -> str:
    """Return the official simplified-NQ text for a [start_token, end_token) span."""
    tokens = example["document_tokens"][start_token:end_token]
    if not tokens or len(tokens) != end_token - start_token:
        raise ValueError(f"Invalid token span: {start_token}:{end_token}")
    # This matches Google's text_utils: preserve HTML tokens and replace
    # embedded blanks with underscores so token boundaries remain exact.
    return " ".join(re.sub(" ", "_", str(token["token"])) for token in tokens)


def long_answer_key(annotation: Dict) -> Tuple[int, int]:
    answer = annotation["long_answer"]
    return int(answer["start_byte"]), int(answer["end_byte"])


def choose_long_answer(example: Dict) -> Tuple[int, int]:
    valid = [long_answer_key(a) for a in example.get("annotations", [])]
    valid = [span for span in valid if span[0] >= 0 and span[1] > span[0]]
    if not valid:
        raise ValueError("No valid long answer annotation")
    return Counter(valid).most_common(1)[0][0]


def answer_aliases(example: Dict, chosen_long_span: Tuple[int, int]) -> List[str]:
    aliases = set()
    document_html = example["document_html"]
    for annotation in example.get("annotations", []):
        if long_answer_key(annotation) != chosen_long_span:
            continue
        for short in annotation.get("short_answers", []):
            text = str(short.get("text", "")).strip()
            if text:
                aliases.add(text)
            else:
                start, end = int(short["start_byte"]), int(short["end_byte"])
                if start >= 0 and end > start:
                    aliases.add(span_bytes(document_html, start, end).strip())
        yes_no = annotation.get("yes_no_answer", -1)
        if yes_no in (0, "0", "NO", "no"):
            aliases.add("no")
        elif yes_no in (1, "1", "YES", "yes"):
            aliases.add("yes")
    if not aliases:
        raise ValueError("Chosen long answer has no short or yes/no answer aliases")
    return sorted(aliases)


def convert(paths: Iterable[Path], output: Path, limit: int) -> Dict[str, int]:
    output.parent.mkdir(parents=True, exist_ok=True)
    paths = list(paths)
    written = 0
    stats = {
        "input_files": len(paths),
        "raw_examples": 0,
        "valid_examples": 0,
        "no_valid_answer": 0,
        "no_valid_gold_context": 0,
        "rejected_examples": 0,
    }
    rejected_path = output.with_suffix(".rejected.jsonl")
    with output.open("w", encoding="utf-8", newline="") as out:
        out.write("example_id\tquestion\tgold_ctx\tanswers\n")
        with rejected_path.open("w", encoding="utf-8") as rejected:
            for path in paths:
                for line_number, example in enumerate(iter_examples(path), 1):
                    if limit and written >= limit:
                        break
                    stats["raw_examples"] += 1
                    try:
                        start, end = choose_long_answer(example)
                        chosen = next(a for a in example["annotations"] if long_answer_key(a) == (start, end))
                        token_start = int(chosen["long_answer"]["start_token"])
                        token_end = int(chosen["long_answer"]["end_token"])
                        context = span_document_tokens(example, token_start, token_end)
                        # Validate the annotation's byte offsets independently.
                        span_bytes(example["document_html"], start, end)
                        aliases = answer_aliases(example, (start, end))
                    except (KeyError, TypeError, ValueError) as exc:
                        message = str(exc)
                        if "long answer" in message.lower() or "span" in message.lower():
                            stats["no_valid_gold_context"] += 1
                        if "alias" in message.lower():
                            stats["no_valid_answer"] += 1
                        stats["rejected_examples"] += 1
                        rejected.write(json.dumps({
                            "source_file": str(path),
                            "source_row": line_number,
                            "example_id": str(example.get("example_id", "")),
                            "reason": message,
                        }, ensure_ascii=False) + "\n")
                        continue
                    row = {
                        "example_id": str(example["example_id"]),
                        "question": example["question_text"],
                        "gold_ctx": context,
                        "answers": aliases,
                    }
                    fields = [row["example_id"], row["question"], row["gold_ctx"], json.dumps(aliases, ensure_ascii=False)]
                    out.write("\t".join(value.replace("\t", " ").replace("\r", " ").replace("\n", " ") for value in fields) + "\n")
                    written += 1
                    stats["valid_examples"] += 1
    stats_path = output.with_suffix(".stats.json")
    stats_path.write_text(json.dumps(stats, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return stats


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", nargs="+", type=Path, required=True, help="Original NQ JSONL(.gz) or HF NQ Parquet files")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--limit", type=int, default=0, help="0 means all valid examples")
    args = parser.parse_args()
    stats = convert(args.input, args.output, args.limit)
    print(json.dumps(stats, ensure_ascii=False, sort_keys=True))
    print(f"wrote {stats['valid_examples']} examples to {args.output}")


if __name__ == "__main__":
    main()
