# upload_model_to_modal.py
import modal
from modal import Image

# Create the app
app = modal.App("model-upload-test")

# Create the image with the local directory added directly
image = Image.debian_slim().pip_install(
    "torch",
    "transformers",
    "bitsandbytes",
    "accelerate",
    "peft"
).add_local_dir(
    "/Volumes/HomeX/ryangriegox/.llama/checkpoints/Llama3.1-8B-HF",
    remote_path="/root/model"
)

# Test function to verify the model is accessible
@app.function(image=image, gpu="T4")
def test_model_access():
    import os
    from transformers import AutoTokenizer

    model_path = "/root/model"
    print(f"Checking if model exists at: {model_path}")
    print(f"Files in model directory: {os.listdir(model_path)}")

    # Test loading tokenizer
    tokenizer = AutoTokenizer.from_pretrained(
        model_path,
        trust_remote_code=True,
        local_files_only=True
    )
    print(f"Tokenizer loaded successfully! Vocab size: {tokenizer.vocab_size}")
    return "Model access successful!"

# Run the test
with app.run():
    result = test_model_access.remote()
    print(result)
