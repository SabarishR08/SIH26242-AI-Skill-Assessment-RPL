"""Encoder model installer and verification script for PathFinder ML.

Pre-downloads and verifies required embedding models for offline skill assessment.
"""

from __future__ import annotations

import argparse
import sys


def main() -> int:
    """Download and cache specified HuggingFace/SentenceTransformer encoder model."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--model",
        default="BAAI/bge-base-en-v1.5",
        help="HuggingFace model identifier (default: BAAI/bge-base-en-v1.5)",
    )
    args = parser.parse_args()

    print(f"Verifying/downloading encoder model: {args.model}")
    try:
        from sentence_transformers import SentenceTransformer

        model = SentenceTransformer(args.model)
        dim = model.get_sentence_embedding_dimension()
        print(f"Encoder model '{args.model}' is ready. (Embedding dimension: {dim})")
        return 0
    except Exception as err:
        print(f"Failed to load encoder model '{args.model}': {err}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
