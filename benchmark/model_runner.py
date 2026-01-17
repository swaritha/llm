import time
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
from tqdm import tqdm
from benchmark.metrics import compute_quality_metrics
from benchmark.monitor import MemoryMonitor

def run_benchmark(config, prompts):
    results = []

    for model_cfg in config["models"]:
        name = model_cfg["name"]
        print(f"\nRunning {name}")

        tokenizer = AutoTokenizer.from_pretrained(name)
        model = AutoModelForCausalLM.from_pretrained(name)
        model.eval()

        monitor = MemoryMonitor()
        monitor.start()

        for prompt in tqdm(prompts):
            inputs = tokenizer(prompt, return_tensors="pt")
            start = time.time()

            outputs = model.generate(**inputs,
                max_new_tokens=config["generation"]["max_new_tokens"]
            )

            latency = time.time() - start
            tokens = outputs.shape[-1]
            tps = tokens / latency

            quality = compute_quality_metrics(tokenizer, outputs)

            results.append({
                "model": name,
                "latency": latency,
                "tokens_per_sec": tps,
                "output_length": quality["output_length"]
            })

        monitor.stop()

    return results
