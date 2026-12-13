#!/usr/bin/env python
"""Pre-download and verify sentence/embedding encoder models for the PathFinder ML pipeline.

Usage:
    python ml/install_encoder.py [--model-name BAAI/bge-base-en-v1.5]
"""
from __future__ import annotations

import argparse
import sys


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Pre-download and cache embedding encoder model.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--model-name",
        default="BAAI/bge-base-en-v1.5",
        help="HuggingFace model ID (default: BAAI/bge-base-en-v1.5)",
    )
    args = parser.parse_args()

    print(f"Downloading and caching encoder model: {args.model_name}...")
    try:
        from transformers import AutoModel, AutoTokenizer

        AutoTokenizer.from_pretrained(args.model_name)
        AutoModel.from_pretrained(args.model_name)
        print(f"Successfully verified model {args.model_name}.")
        return 0
    except ImportError:
        print("Error: 'transformers' package is not installed.", file=sys.stderr)
        return 1
    except Exception as err:
        print(f"Failed to load model {args.model_name}: {err}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
