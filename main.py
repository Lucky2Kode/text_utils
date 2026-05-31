from text_format import remove_indexing
from text_parser import parse_entries, group_entries, write_output


def run_remove_indexing():
    remove_indexing("input/skip-prefix-input.txt", "output/skip-prefix-output.txt")


def run_links_parser():
    entries = parse_entries("input/parser-input.txt")
    print(f"Parsed {len(entries)} entries")
    groups = group_entries(entries)
    write_output(groups, "output/parser-output.txt")


if __name__ == "__main__":
    run_remove_indexing()
