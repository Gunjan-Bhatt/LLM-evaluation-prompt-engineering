# LLM Evaluation & Prompt Engineering

A practical Python starter project for comparing prompt templates and assessing LLM responses for relevance, correctness, and groundedness.

## Evaluation dimensions
- **Relevance:** Does the response address the user's question?
- **Correctness:** Is the response consistent with the supplied reference answer?
- **Groundedness:** Are claims supported by the provided context?

The included evaluator uses transparent, simple baseline checks to demonstrate the workflow. These are not a substitute for expert review or validated model-based evaluation.

## Run
```bash
pip install -r requirements.txt
python main.py
```

Set `OPENAI_API_KEY` in a local `.env` file to enable optional LLM response generation. Never commit API keys. Without a key, the project evaluates the included example response data.

## Project structure
- `prompts/`: prompt templates.
- `data/evaluation_samples.json`: small example dataset.
- `src/evaluator.py`: baseline scoring logic.
- `main.py`: runnable entry point.

## Limitations
The example metrics are lightweight heuristics for learning and should not be presented as validated benchmark scores.

## License
MIT
