# AI Chat application


## Local Development Setup
This application is build using **FastAPI**  and uses [`uv`](https://docs.astral.sh/uv/) as the dependency manager and runner. Follow these given steps:

### Prerequisites

- Python **3.9+** installed  
- [`uv`](https://docs.astral.sh/uv/getting-started/installation/) installed  

Check installation:
```bash
python --version
uv --version
```
###  Run the application
```bash
uv sync
uvicorn app.main:app --reload
```