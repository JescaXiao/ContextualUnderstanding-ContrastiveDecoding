from dataclasses import dataclass


@dataclass(frozen=True)
class ExperimentConfig:
    model_name: str = "/mnt/data/xiaowenxi/models/Qwen3-8B"
    dataset: str = "NQ"
    alpha: float = 1.0
    sample_size: int = 300
    seed: int = 2023
    top_k: int = 10
    max_new_tokens: int = 15
    device: str = "cuda"
    dtype: str = "bfloat16"
    max_input_tokens: int = 2048
    save_full_logits: str = "all"  # none, micd, or all


METHODS = ("closed_book", "open_book", "cad", "micd")
