import json
from pathlib import Path
input = Path(__file__).resolve().parents[3] / "knowledge/raw_data/commits_diff_data.jsonl"
output1 = Path(__file__).resolve().parents[3] / "codebase"/"data_preprocessing"/"swihcripts"/ "group_1_word.jsonl"
output2 = Path(__file__).resolve().parents[3] / "codebase"/"data_preprocessing"/"swihcripts"/ "group_2_4_words.jsonl"
output3 = Path(__file__).resolve().parents[3] / "codebase"/"data_preprocessing"/"swihcripts"/ "group_5_7_word.jsonl"
output4 = Path(__file__).resolve().parents[3] / "codebase"/"data_preprocessing"/"swihcripts"/ "group_8_plus_word.jsonl"
repo_dict = {}
with input.open('r', encoding='utf-8') as f:
    for line in f:
        record = json.loads(line)
        if not isinstance(record, dict):
            continue
        if repo_dict.get(record['repo'],0) >= 100:
            continue
        msg = record.get("message")
        if not isinstance(msg, str) or not msg.strip():
            continue
        wordList = msg.split()
        word_count = len(wordList)
        if word_count == 1:
            output = output1
            group = "group_1_word"
        elif 2 <= word_count <= 4:
            output = output2
            group = "group_2_4_words"
        elif 5 <= word_count <= 7:
            output = output3
            group = "group_5_7_word"
        else:
            output = output4
            group = "group_8_plus_word"
        output.parent.mkdir(parents=True, exist_ok=True)
        with output.open('a', encoding='utf-8') as out:
            new_record = {"repo":record['repo'],'sha': record['sha'], 'message': record['message'], 'diff': record['diff'], 'group': group,'word_count': word_count}
            repo_dict[record['repo']] = repo_dict.get(record['repo'],0)+1
            json.dump(new_record, out)
            out.write('\n')
print(repo_dict)
print(len(repo_dict))
