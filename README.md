# RelEx: A Living-Compiler Architecture for Bootstrapping Executable Service-Level Objectives from Unstructured Text

RelEx is an end-to-end pipeline that ingests plain-text documents, mines SLI/SLO/SLA statements with an LLM, normalises them into a canonical intermediate representation (CIR), and materialises vendor-neutral YAML manifests ready for Git-Ops CI/CD.

## Features
- Ingests arbitrary plain-text documents
- Semantic chunking and filtering using a RoBERTa classifier
- LLM-based extraction of SLI/SLO/SLA statements into CIR (Canonical Intermediate Representation)
- CIR validation and compliance checking (Prolog-based)
- Vendor-neutral YAML emission (Prometheus, OpenSLO, Sloth, etc.)
- Continuous feedback loop for model improvement
- Kubernetes-native, scalable, and secure

## Project Structure
- `relex/` - Python core modules
- `go_emitter/` - Go emitter service for high-throughput YAML emission
- `examples/` - Example input documents and output YAML
- `configs/` - Configuration files (YAML/JSON)
- `tests/` - Unit and property-based tests

## Installation

### Prerequisites
- Python 3.10+
- Go 1.20+
- Docker (for containerized deployment)
- Helm (for Kubernetes deployment)

### Setup
```bash
# Clone the repository
$ git clone https://github.com/ahmadpanah/relex.git
$ cd relex

# Create and activate a virtual environment
$ python -m venv venv
$ source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install Python dependencies
$ pip install -r requirements.txt

# Build Go emitter
$ cd go_emitter && go build -o emitter .
```

## Usage

### End-to-End Pipeline Example
```bash
python -m relex.pipeline --input examples/design_doc.txt --output out/
```

### Kubernetes Deployment
```bash
helm install relex ./helm/relex
```

## Results Reproduction
- See `examples/` for sample input and output.
- Run the provided demo scripts to reproduce the main results from the paper.

## Citation
If you use RelEx in your research, please cite:
```
@article{ahmadpanah2025relex,
  title={RelEx: A Living-Compiler Architecture for Bootstrapping Executable Service-Level Objectives from Unstructured Text},
  author={Ahmadpanah, Seyed Hossein and Mirabi, Meghdad and Sobhanloo, Sanaz},
  journal={xxxx.xxxxx},
  year={2025}
}
```

For questions or contributions, open an issue or pull request on GitHub.
