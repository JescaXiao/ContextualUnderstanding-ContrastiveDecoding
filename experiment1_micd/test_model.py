import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

MODEL_PATH = "/mnt/data/xiaowenxi/models/Qwen3-8B"

print("Loading tokenizer...")
tokenizer = AutoTokenizer.from_pretrained(
    MODEL_PATH,
    local_files_only=True,
)

print("Loading model...")
model = AutoModelForCausalLM.from_pretrained(
    MODEL_PATH,
    torch_dtype=torch.float16,
    device_map="auto",
    local_files_only=True,
)

print("Model loaded.")
print("dtype:", model.dtype)
print("device:", model.device)

messages = [
    {
        "role": "user",
        "content": "What is the capital of France?"
    }
]

prompt = tokenizer.apply_chat_template(
    messages,
    tokenize=False,
    add_generation_prompt=True,
    enable_thinking=False,
)

print("\n===== PROMPT =====")
print(prompt)

inputs = tokenizer(
    prompt,
    return_tensors="pt",
    add_special_tokens=False,
)

inputs = {
    k: v.to(model.device)
    for k, v in inputs.items()
}

print("\n===== INPUT SHAPE =====")
for k, v in inputs.items():
    print(k, v.shape, v.device)

print("\n===== FORWARD =====")

with torch.no_grad():
    outputs = model(**inputs)

print("logits shape:", outputs.logits.shape)
print("logits dtype:", outputs.logits.dtype)

print("\n===== TEST PASSED =====")
