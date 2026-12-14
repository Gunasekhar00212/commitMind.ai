import json 
from pathlib import Path
from tokenizers import Tokenizer , decoders , models , pre_tokenizers , processors
from tokenizers.models import BPE
from tokenizers.trainers import BpeTrainer

train_file = Path(__file__).resolve().parents[3] / "commitMind.ai" / "knowledge" / 'processed_data' / 'train.jsonl'
dst  = Path(__file__).resolve().parents[3] / "commitMind.ai" / "knowledge" / 'Token_Vocab'

VOCAB_SIZE = 4096

dst.mkdir(parents=True, exist_ok=True)

tokenizer = Tokenizer(BPE(unk_token = "<|unk|>"))
tokenizer.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space = False)
tokenizer.decoder = decoders.ByteLevel()

special_tokens = [
    "<|pad|>",
    "<|unk|>",
    "<|diff|>",
    "<|message|>",
    "<|eos|>",
]

trainer = BpeTrainer(vocab_size = VOCAB_SIZE, min_frequency = 2 ,special_tokens = special_tokens,intial_alphabet = pre_tokenizers.ByteLevel.alphabet(),show_progress = True)

def text_iterator():
    with train_file.open(encoding = 'utf-8') as f:
        for line in f:
            record = json.loads(line)
            if record.get("diff"):
                yield record.get("diff")
            if record.get("message"):
                yield record.get("message")


tokenizer.train_from_iterator(text_iterator(),trainer = trainer)


tokenizer.save(str(dst / "bpe_tokenizer.json"))
tokenizer.model.save(str(dst))