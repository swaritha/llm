 LLM Benchmarking CLI Tool
 Overview

This project is a command-line benchmarking tool designed to evaluate and compare Large Language Models (LLMs) from Hugging Face based on performance and efficiency metrics.

The tool benchmarks multiple models on a common prompt dataset and generates:

Latency measurements

Throughput (tokens/sec)

CSV results

Visual comparison plots

It is config-driven, modular, and reproducible, following good MLOps practices.

 Features

CLI-based execution

Supports multiple Hugging Face models

Configurable via YAML

Measures:

Latency

Tokens per second

Automatic CSV export

Automatic plot generation

Modular and extensible design

 Project Structure
llm-benchmark/
│
├── benchmark/
│   ├── __init__.py
│   ├── cli.py            # CLI entry point
│   ├── config.py         # Config loader
│   ├── dataset.py        # Prompt loader
│   ├── model_runner.py   # Model inference & benchmarking
│   ├── reporter.py       # Results saving & summary
│   └── plots.py          # Visualization logic
│
├── configs/
│   └── benchmark.yaml    # Benchmark configuration
│
├── data/
│   └── prompts.jsonl     # Prompt dataset
│
├── outputs/
│   ├── results.csv       # Benchmark results
│   ├── latency.png       # Latency comparison plot
│   └── throughput.png    # Throughput comparison plot
│
├── requirements.txt
└── README.md

 Setup Instructions
1 Create Virtual Environment
python -m venv venv


Activate:

Windows (PowerShell):

venv\Scripts\Activate.ps1

2️ Install Dependencies
pip install -r requirements.txt

 Configuration

Edit configs/benchmark.yaml to control:

Models to benchmark

Dataset path

Generation parameters

Output directory

Example:

models:
  - name: distilgpt2
    type: causal_lm
  - name: gpt2
    type: causal_lm

dataset:
  path: data/prompts.jsonl
  max_prompts: 2

generation:
  max_new_tokens: 50

output_dir: outputs

 Running the Benchmark

From the project root directory:

python -m benchmark.cli --config configs/benchmark.yaml

 Metrics Collected
🔹 Latency

Time taken (in seconds) to generate output for a prompt.

🔹 Throughput

Tokens generated per second.

Indicates inference efficiency.

🔹 Output Length

Used as a simple proxy for response completeness.

 Outputs

After execution, the following files are generated:

outputs/results.csv – detailed benchmark results

outputs/latency.png – average latency comparison

outputs/throughput.png – average throughput comparison

 Sample Results (Console)
===== BENCHMARK SUMMARY =====
           latency  tokens_per_sec
model
distilgpt2   2.8         18.2
gpt2         4.1         11.7

 Limitations

CPU-only inference (no GPU acceleration)

Limited to small models due to hardware constraints

Automated metrics only (no human evaluation)

Small dataset size for faster execution

 Future Improvements

GPU support (cuda)

Memory usage benchmarking

Additional quality metrics (BLEU, ROUGE)

Support for more model architectures

JSON export format

 Conclusion

This tool provides a lightweight and extensible framework for benchmarking LLMs, suitable for:

Academic evaluation

Model comparison

Performance analysis

MLOps demonstrations