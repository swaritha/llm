import json

def load_prompts(path, max_prompts=None):
    prompts = []
    with open(path) as f:
        for line in f:
            prompts.append(json.loads(line)["prompt"])
            if max_prompts and len(prompts) >= max_prompts:
                break
    return prompts
