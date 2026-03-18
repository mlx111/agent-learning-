# Paper Writer Agent

Local-first Streamlit app for English paper drafting with paragraph-level evidence binding and IEEE citations.

## Qwen Integration

This app is integrated with Tongyi Qwen (ChatTongyi).

1. Install dependencies from `requirements.txt`.
2. Set environment variable `DASHSCOPE_API_KEY` (or put it in `.env`).
3. Launch the app.

If the API key or dependencies are unavailable, the app falls back to local deterministic generation.

## Run

```bash
streamlit run paper_writer_agent/app.py
```

## Output

- `manuscript.md`
- `references.bib`
