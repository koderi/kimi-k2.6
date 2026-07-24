#!/usr/bin/env python3
"""
Example inference with the model
"""

from transformers import AutoModel, AutoTokenizer

def main():
    model_id = "example-user/my-ai-model-300gb"
    
    print(f"Loading model: {model_id}")
    tokenizer = AutoTokenizer.from_pretrained(model_id)
    model = AutoModel.from_pretrained(model_id)
    
    # Example text
    text = "Hello, this is a test."
    
    # Tokenize
    inputs = tokenizer(text, return_tensors="pt")
    
    # Inference
    with torch.no_grad():
        outputs = model(**inputs)
    
    print("Inference completed!")
    print(f"Output shape: {outputs.last_hidden_state.shape}")

if __name__ == "__main__":
    main()
