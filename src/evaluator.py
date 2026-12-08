import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def token_set(text):
    return {word.strip('.,!?;:').lower() for word in text.split() if word.strip('.,!?;:')}

def evaluate(sample):
    candidate=token_set(sample['candidate_answer'])
    reference=token_set(sample['reference_answer'])
    context=token_set(sample['context'])
    relevance=len(candidate & token_set(sample['question'])) / max(1,len(token_set(sample['question'])))
    correctness=len(candidate & reference) / max(1,len(reference))
    groundedness=len(candidate & context) / max(1,len(candidate))
    return {'relevance_keyword_overlap':round(relevance,3),'correctness_reference_overlap':round(correctness,3),'groundedness_context_overlap':round(groundedness,3)}

def main():
    samples=json.loads((ROOT/'data'/'evaluation_samples.json').read_text(encoding='utf-8'))
    for index,sample in enumerate(samples,1):
        print(f'Example {index}: {sample["question"]}')
        for metric,value in evaluate(sample).items(): print(f'  {metric}: {value:.3f}')
        print()
if __name__=='__main__': main()
