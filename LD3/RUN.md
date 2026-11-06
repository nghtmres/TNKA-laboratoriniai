# L3 setup / L3 paleidimas

LT: išskleiskite Lab03_Materials.zip ir Lab03_Data.zip į tą patį katalogą. Terminalą atverkite tame kataloge. Pirmiausia skaitykite index_lt.html; EN: open index_en.html. Use oz_sources.jsonl for the independent checkpoint; open references only afterwards. Complete student_methods.py; its initial NotImplementedError is intentional.

## Setup once / Aplinkos paruošimas

Use Python 3.10 or 3.11. Internet is needed for package/model setup; evaluation uses local models. Model weights require roughly 400 MB plus the Python/PyTorch environment. CPU works; runtime varies. No paid API is used.

```sh
python3 -m venv .venv
# macOS / Linux:
source .venv/bin/activate
# Windows PowerShell instead: .venv\Scripts\Activate.ps1
python -m pip install numpy scikit-learn torch -r requirements.txt
python prepare_data.py --source oz12.jsonl --out DATA/oz
python prepare_model.py --out DATA/t5-small --revision df1b051c49625cf57a3d0d8d3863ed4d13564fe4
python prepare_encoder.py --out DATA/all-MiniLM-L6-v2
```

Open Lab03_LT.ipynb or Lab03_EN.ipynb in VS Code/Jupyter and select this environment. The notebook checks setup and guides your implementation; it is not a completed submission. CLI evaluation below is the reproducible experiment. Keep model/data directories out of your submitted code archive.

## Experiment / Eksperimentas

Record the hypothesis BEFORE execution. Complete embedding selection before these commands. All methods receive the same source IDs; references enter ROUGE only, never the models.

```sh
python evaluate.py --data DATA/oz/oz12.jsonl --model DATA/t5-small --encoder DATA/all-MiniLM-L6-v2 --split validation --limit 8 --max-new-tokens 32 --out validation32.json
python evaluate.py --data DATA/oz/oz12.jsonl --model DATA/t5-small --encoder DATA/all-MiniLM-L6-v2 --split validation --limit 8 --max-new-tokens 64 --out validation64.json
# Choose length on validation, freeze the choice, then test once. 64 is an EXAMPLE.
python evaluate.py --data DATA/oz/oz12.jsonl --model DATA/t5-small --encoder DATA/all-MiniLM-L6-v2 --split test --limit 4 --max-new-tokens 64 --out final_test.json
```

Report macro ROUGE-1/2/L F1, actual output length, runtime and source-based fact checks. ROUGE is not factual accuracy. Model loading is excluded from reported method runtime; include it separately for end-to-end timing. No training occurs here. The sentence splitter is dialogue-aware but not a general parser: inspect its boundaries.

MiniLM produces 384-dimensional masked-mean-pooled, L2-normalized sentence vectors, with a 256-token limit per sentence. Compute and normalize the mean of ALL sentence vectors, rank by cosine, select two highest scores (ties by source index), then restore original order. Show your scores and truncation count. Neither embedding similarity nor T5 fluency proves factual correctness. --reference-method is for teachers only and cannot be used from the student ZIP.
