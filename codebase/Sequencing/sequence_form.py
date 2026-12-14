""" converting the train.jsonl file into sequences of token ids using the trained tokenizer """

import json 
from pathlib import Path 
from tokenizers import Tokenizer 


base_dir = Path(__file__).resolve().parents[2]
train_file = base_dir / "knowledge" / "processed_data" / "train.jsonl"
tokenizer_file = base_dir / "knowledge" / "Token_Vocab" / "bpe_tokenizer.json"

tokenizer = Tokenizer.from_file(str(tokenizer_file))
sequences = []
with train_file.open(encoding='utf-8') as f:
    for line in f:
        record = json.loads(line)
        diff = record.get("diff", "")
        message = record.get("message", "")
        seq_str = f"<|diff|>{diff}<|message|>{message}<|eos|>"
        ids = tokenizer.encode(seq_str).ids
        sequences.append(ids)
print("Total sequences:", len(sequences))
print("First sequence IDs:", sequences[0][:25])
print("Decoded back to check:", tokenizer.decode(sequences[0][:25], skip_special_tokens=False))


""" padding and truncating the sequences to a fixed length of 512 tokens """
import torch
MAX_LEN = 512
pad_id = tokenizer.token_to_id("<|pad|>")
padded_sequences = []
for ids in sequences:
    if len(ids) > MAX_LEN:
        ids = ids[:MAX_LEN]
    pad_needed = MAX_LEN  - len(ids)
    ids = ids + [pad_id] * pad_needed
    padded_sequences.append(ids)
    
"""converitng into a tensor data format"""
data_tensor = torch.tensor(padded_sequences,dtype = torch.long)
print(data_tensor.shape)
print(data_tensor.ndim)
print(data_tensor[0][:25])

""" saving the tensor data into a file """
tensor_file = base_dir / "knowledge" / "tensor_data" / "train_tensor_sequences.pt"
torch.save(data_tensor, tensor_file)
