"""
RelEx: Main Pipeline Entry Point
"""
import argparse
from relex.ingest import ingest_document
from relex.chunker import chunk_and_filter
from relex.extractor import extract_cir
from relex.validator import validate_cir
from relex.compliance.checker import check_compliance
from relex.emitter.yaml_emitter import emit_yaml
import os


def main():
    parser = argparse.ArgumentParser(description="RelEx: End-to-end SLO extraction pipeline")
    parser.add_argument('--input', type=str, required=True, help='Input document (txt)')
    parser.add_argument('--output', type=str, required=True, help='Output directory')
    args = parser.parse_args()

    # 1. Ingest
    doc = ingest_document(args.input)

    # 2. Chunk & Filter
    chunks = chunk_and_filter(doc)

    # 3. Extract CIRs
    cirs = []
    for chunk in chunks:
        cir = extract_cir(chunk)
        if cir:
            cirs.append(cir)

    # 4. Validate CIRs
    valid_cirs = [validate_cir(c) for c in cirs if validate_cir(c)]

    # 5. Compliance Check
    compliant_cirs = [c for c in valid_cirs if check_compliance(c)]

    # 6. Emit YAML
    os.makedirs(args.output, exist_ok=True)
    for i, cir in enumerate(compliant_cirs):
        yaml_path = os.path.join(args.output, f'cir_{i+1}.yaml')
        with open(yaml_path, 'w') as f:
            f.write(emit_yaml(cir))
    print(f"Done. {len(compliant_cirs)} CIRs emitted to {args.output}")

if __name__ == "__main__":
    main()
