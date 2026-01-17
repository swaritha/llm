def compute_quality_metrics(tokenizer, outputs):
    text = tokenizer.decode(outputs[0], skip_special_tokens=True)
    return {
        "output_length": len(text.split())
    }
