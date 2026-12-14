"""Entrypoint for the grader."""

import os
import sys

LINE = "The neighbour's parrot conducted a rigorous inspection of my shoelaces and found them politically unreliable."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    content = LINE + "\n"
    
    # Validate content
    if not (1 <= len(content) <= 160 and content.strip() and content.count("\n") == 1):
        raise ValueError("Invalid content")
    
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    print("late excuse shipped:", len(LINE), "chars")
    print(len(content))


if __name__ == "__main__":
    main()
