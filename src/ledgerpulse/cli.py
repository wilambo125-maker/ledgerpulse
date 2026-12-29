import argparse
import json


def main() -> None:
    parser = argparse.ArgumentParser(prog="ledgerpulse", description="LedgerPulse CLI")
    sub = parser.add_subparsers(dest="command")
    reconcile = sub.add_parser("reconcile", help="Run dry-run reconciliation")
    reconcile.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    if args.command == "reconcile":
        print(json.dumps({"status": "ok", "dry_run": args.dry_run, "matched": 0}))
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
