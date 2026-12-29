# E-commerce Multimodal AI System

A multimodal AI system for e-commerce content generation,
product retrieval, and fine-grained fashion understanding.

## Project Modules

- Product Content Generation
- Multimodal Product Retrieval
- Fine-grained Fashion Understanding

## Development Environment

- Python 3.10
- Conda
- PyTorch
- Hugging Face Transformers
- FAISS
- Visual Studio Code

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/7i4ns/ecommerce-multimodal.git
cd ecommerce-multimodal
```

### 2. Create the Python environment

```bash
conda env create -f environment.yml
conda activate ali_multimodal
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
python -m pip install -r requirements-dev.txt
python -m pip check
```

### 4. Configure VS Code

Open the project directory in VS Code.

Install the recommended extensions and select the
`ali_multimodal` Python interpreter.

### 5. Run tests

```bash
python -m pytest -v
```

## Project Structure

```text
ecommerce-multimodal/
├── src/
│   └── ecommerce_ai/
│       ├── api/
│       ├── service/
│       ├── dao/
│       ├── models/
│       ├── common/
│       └── config.py
├── tests/
├── scripts/
├── configs/
├── docs/
├── environment.yml
├── requirements.txt
├── requirements-dev.txt
└── pyproject.toml
```

## Coding Standards

- Python 3.10+
- Black formatting with an 88-character line limit
- isort import ordering
- Flake8 and Pylint code quality checks
- mypy static type checking
- Google-style docstrings
- Type annotations for public APIs
- pytest for automated testing

## Path Management

Do not hardcode machine-specific absolute paths.

Use pathlib and the centralized path configuration in
`src/ecommerce_ai/config.py`.

Local dataset directories must not be committed to Git.

## Git Workflow

- Create a feature branch for each development task.
- Follow Conventional Commits.
- Run local quality checks and tests before pushing.
- Submit a pull request for code review before merging.

## Project Status

Currently in the development environment setup and
baseline validation stage.
