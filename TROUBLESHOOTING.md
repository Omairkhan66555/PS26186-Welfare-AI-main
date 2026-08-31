# Troubleshooting — PS 26186 Demo

## Error: ModuleNotFoundError: No module named 'sklearn'

This means the required Python packages were not installed.

### Recommended on Windows

Open Command Prompt in the demo folder and run:

```bat
py -m pip install -r requirements.txt
py -m streamlit run app.py
```

Or simply double-click:

```text
run_demo.bat
```

The updated `run_demo.bat` installs/checks the required packages automatically.

## If Python 3.14 causes package installation problems

Use Python 3.12 or 3.13 for this prototype. Then run:

```bat
py -3.12 -m pip install -r requirements.txt
py -3.12 -m streamlit run app.py
```

## Important

The demo uses synthetic data only. It is a concept prototype for internal screening, not a clinical or personnel decision system.
