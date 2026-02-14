from flask import Flask, request, jsonify
from flask_cors import CORS
from transformers import GPT2LMHeadModel, GPT2TokenizerFast
import torch
import math

import uuid
import time

app = Flask(__name__)
CORS(app)

# Load GPT-2 model and tokenizer
model_id = 'gpt2'
try:
    print(f"Loading {model_id} model...")
    device = 'cpu'
    model = GPT2LMHeadModel.from_pretrained(model_id).to(device)
    tokenizer = GPT2TokenizerFast.from_pretrained(model_id)
    # Set pad token
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token
    print("Model loaded successfully.")
except Exception as e:
    print(f"Error loading model: {e}")
    model = None
    tokenizer = None

def calculate_perplexity(text, req_id):
    if not model or not tokenizer:
        return None
    
    # Debug: Unique request ID
    print(f"[{req_id}] Calculating PPL (Len: {len(text)})")

    encodings = tokenizer(text, return_tensors='pt')
    seq_len = encodings.input_ids.size(1)
    
    if seq_len == 0:
        return 0.0

    max_length = model.config.n_positions
    stride = 512

    nlls = []
    prev_end_loc = 0
    for begin_loc in range(0, seq_len, stride):
        end_loc = min(begin_loc + max_length, seq_len)
        trg_len = end_loc - prev_end_loc
        input_ids = encodings.input_ids[:, begin_loc:end_loc].to(device)
        target_ids = input_ids.clone()
        target_ids[:, :-trg_len] = -100

        with torch.no_grad():
            outputs = model(input_ids, labels=target_ids)
            neg_log_likelihood = outputs.loss

        nlls.append(neg_log_likelihood)

        prev_end_loc = end_loc
        if end_loc == seq_len:
            break

    ppl = torch.exp(torch.stack(nlls).mean())
    print(f"[{req_id}] PPL Result: {ppl.item()}")
    return ppl.item()

def get_category(ppl, text_len):
    if text_len < 10:
        return {
            "label": "Too Short",
            "category_id": 0,
            "description": "Please provide at least 10 characters for a meaningful analysis.",
            "color": "#747d8c"
        }
    
    # Tuned Thresholds for better sensitivity
    if ppl < 25:
        return {
            "label": "AI Generated",
            "category_id": 1,
            "description": "Very low perplexity. Patterns match typical AI generation.",
            "color": "#ff4757"
        }
    elif ppl < 45:
        return {
            "label": "Minimal AI",
            "category_id": 2,
            "description": "Low perplexity. Structured and fairly predictable.",
            "color": "#ffa502"
        }
    elif ppl < 75:
        return {
            "label": "Partial AI / Human",
            "category_id": 3,
            "description": "Mixed complexity. Could be edited AI or straightforward human writing.",
            "color": "#eccc68"
        }
    else:
        return {
            "label": "Human Written",
            "category_id": 4,
            "description": "High complexity and burstiness. Likely natural human writing.",
            "color": "#2ed573"
        }

@app.route('/api/detect', methods=['POST'])
def detect_ai():
    if not model:
        return jsonify({"error": "Model not loaded"}), 500

    req_id = str(uuid.uuid4())[:8]
    data = request.json
    text = data.get('text', '').strip()

    if not text:
        return jsonify({"error": "No text provided"}), 400

    try:
        perplexity = calculate_perplexity(text, req_id)
        category_data = get_category(perplexity, len(text))

        return jsonify({
            "perplexity": perplexity,
            "req_id": req_id,
            **category_data
        })
    except Exception as e:
        print(f"[{req_id}] Error: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000, threaded=True)
