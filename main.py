"""vigax: compact http utility for gzip ratio (python)"""
import sys

def run(args: list[str]) -> int:
    print("vigax: gzip-ratio ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
