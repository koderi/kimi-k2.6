#!/usr/bin/env python3
"""
Download AI Model from Hugging Face
"""

from huggingface_hub import snapshot_download
import os

def download_model(model_id, local_dir="./models"):
    """
    Download model dari Hugging Face
    
    Args:
        model_id: Model ID di format 'username/model-name'
        local_dir: Folder tujuan
    """
    print(f"Downloading {model_id}...")
    
    snapshot_download(
        repo_id=model_id,
        repo_type="model",
        local_dir=local_dir,
        local_dir_use_symlinks=False
    )
    
    print(f"✅ Model downloaded to {local_dir}")

if __name__ == "__main__":
    model_id = "example-user/my-ai-model-300gb"
    download_model(model_id)
