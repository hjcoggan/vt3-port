"""Shared output paths for extraction tools.

VT3_DUMP overrides the dump directory. By default, dump sits beside the repository,
matching tools/recomp/run_match.sh.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def extracted_dir(*parts: str) -> str:
    dump = os.environ.get("VT3_DUMP")
    if not dump:
        dump = os.path.join(HERE, "..", "..", "..", "dump")
    return os.path.join(os.path.abspath(os.path.expanduser(dump)), "extracted-en", *parts)
