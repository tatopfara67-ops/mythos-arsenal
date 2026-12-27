"""Allow `python -m mythos_veritas` (same subcommands as cli)."""
import sys

from .cli import main

sys.exit(main())
