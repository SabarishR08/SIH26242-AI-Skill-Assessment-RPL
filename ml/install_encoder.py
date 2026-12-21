#!/usr/bin/env python
"""Pre-download and verify sentence/embedding encoder models for the PathFinder ML pipeline.

Usage:
    python ml/install_encoder.py [--model-name BAAI/bge-base-en-v1.5]
"""
from __future__ import annotations

import argparse
import sys


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse command line arguments for the encoder installation script.

    Args:
        argv: Optional list of CLI argument strings. If None, sys.argv is used.

    Returns:
        argparse.Namespace: Parsed command-line arguments.
    """
    parser = argparse.ArgumentParser(
        description="Pre-download and cache embedding encoder model.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--model-name",
        default="BAAI/bge-base-en-v1.5",
        help="HuggingFace model ID (default: BAAI/bge-base-en-v1.5)",
    )
    return parser.parse_args(argv)


def download_and_verify_encoder(model_name: str) -> bool:
    """Download and verify that a HuggingFace encoder model and tokenizer load.

    Args:
        model_name: HuggingFace model identifier or local directory path.

    Returns:
        bool: True if the model and tokenizer load successfully, False otherwise.
    """
    print(f"Downloading and caching encoder model: {model_name}...")
    try:
        from transformers import AutoModel, AutoTokenizer

        AutoTokenizer.from_pretrained(model_name)
        AutoModel.from_pretrained(model_name)
        print(f"Successfully verified model {model_name}.")
        return True
    except ImportError:
        print("Error: 'transformers' package is not installed.", file=sys.stderr)
        return False
    except Exception as err:
        print(f"Failed to load model {model_name}: {err}", file=sys.stderr)
        return False


def main() -> int:
    args = parse_args()
    success = download_and_verify_encoder(args.model_name)
    return 0 if success else 1


if __name__ == "__main__":
    sys.exit(main())
