import argparse
from app.commands.extract import extract_since

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="app", description="Log pipeline CLi")
    sub = parser.add_subparser(dest = "command",required=True)

    # app exract --since ... --input ...
    p = sub.add_parser("extract", help="extract rows since a date")
    p.add_argument("--since", required=True, help="YYYY-MM-DD")
    p.add_argument("--input", default="data/logs.jsonl")
    p.add_argument("--output", default="output/extracted.jsonl")

    #app stats --input.. 
   # p_stats = sub.add_parser("stats", help="count rows per level")
#    p_stats.add_argument("--input", default="output/extracted.jsonl")

    return parser


def main() -> None:
    args = build_parser().parse_args()
    if args.command == "extract":
        extract_since(args.input, args.since, args.output)

if __name__ == "__main__":
    main()



