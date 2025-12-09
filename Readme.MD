**Project**

- **Name**: Reviews Translator & Evaluator

**Overview**
- **Purpose**: Translate product reviews to Brazilian Portuguese and classify each review as `Positive`, `Negative`, or `Neutral` using an Ollama LLM. The script reads reviews from a text file, sends them to the model, and prints translated reviews with their evaluations.

**Requirements**
- **Python**: 3.8+
- **Ollama**: An Ollama server must be running and reachable at `http://localhost:11434/`.
- **Python package**: `ollama` (the script imports `Client` from `ollama`). Install with `pip install ollama` if available.

**Installation**
- Create and activate a virtual environment (recommended):
```
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```
- Install dependencies:
```
pip install ollama
```

**Usage**
- Place your reviews file in the project root as `Reviews_App_ChatGPT.txt` (see Input Format below).
- Run the main script:
```
python Challenge_Alura.py
```
- The script will print a list of processed reviews and a summary of counts by sentiment.

**Input Format**
- `Reviews_App_ChatGPT.txt` is read line-by-line and split by the dollar sign (`$`). Each line is expected to contain fields separated by `$` (the script uses index `2` for the review text). Example line pattern:
```
<id>$<user>$<review_text>$...
```

**Files**
- `Challenge_Alura.py`: Main script — reads `Reviews_App_ChatGPT.txt`, sends each review to an Ollama model (`gemma3:12b` in the script), receives a translation and evaluation separated by `###`, collects results and prints a sentiment summary.
- `Call_LLM.py` and `Call_LLM_Ollama.py`: helper/example scripts (present in repo) for calling LLMs — keep for reference.
- `Reviews_App_ChatGPT.txt`: Input reviews file (must exist in project root).

**Behavior / Notes**
- The script streams model responses and expects the returned string to contain `###` as a separator between the translated review and the sentiment label.
- The sentiment label must be one of: `Positive`, `Negative`, or `Neutral`.
- The script currently prints results to stdout; you can modify it to save outputs to a CSV or JSON if you prefer.
- Ensure the Ollama daemon is running and the model `gemma3:12b` is available locally or adjust the model name accordingly.

**Example Output (console)**
```
[['1','user1','This product is ok.','Este produto é ok.','Neutral'], ...]
****************************************************************************************************
['Negative = 2', 'Positivo = 5', 'Neutral = 3']
```

**Troubleshooting**
- If you see connection errors, verify Ollama is running and accessible at `http://localhost:11434/`.
- If `ollama` package is not found on PyPI, you may be using a custom client; check the environment or vendor instructions for installing the Python client for Ollama.

**Next steps / Suggestions**
- Add CLI flags (input file, output file, model name, host) for more flexibility.
- Save results to CSV/JSON for downstream analysis.
- Add logging and error handling for failed model calls.

**License & Contact**
- https://www.linkedin.com/in/leonardo-horodenko/
