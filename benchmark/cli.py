import argparse
from benchmark.config import load_config
from benchmark.dataset import load_prompts
from benchmark.model_runner import run_benchmark
from benchmark.reporter import save_results


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True)
    args = parser.parse_args()

    config = load_config(args.config)
    prompts = load_prompts(
        config["dataset"]["path"],
        config["dataset"].get("max_prompts")
    )

    run_benchmark(config, prompts)
    results = run_benchmark(config, prompts)
    save_results(results, config["output_dir"])


if __name__ == "__main__":
    main()
