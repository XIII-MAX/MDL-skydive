"""Read Start menu requests from the Windows console and run the native client."""

import subprocess
import sys

from .safety.terminal import ask_line


def main(client: str) -> int:
    while True:
        try:
            task = ask_line("What should Freefall do? ")
        except (EOFError, KeyboardInterrupt):
            return 0
        except OSError as exc:
            print(f"Could not read the Windows console: {exc}", file=sys.stderr)
            return 1
        if not task.replace('"', "").strip():
            continue
        # Let subprocess quote one Windows argv entry. Task text never enters cmd.exe.
        try:
            subprocess.run([client, "--text", task], check=False)
        except KeyboardInterrupt:
            return 0
        except (OSError, ValueError) as exc:
            print(f"Could not start the Windows client: {exc}", file=sys.stderr)
        print()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
