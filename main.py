import os
from pathlib import Path

# One pan, no poaching: toast, spinach, lacy eggs, then the chilli-oat crumb.

TEXT = """Student Cilbir: Lacy Eggs on Garlic Yogurt (9 min, ~43g protein, ~$1.90)
Serves 1, one pan. 150g Greek yogurt; 1 small garlic clove, grated; 1 tsp lemon juice; 3 eggs; 1 thick slice bread (50g); 80g frozen spinach; 20g rolled oats; 10g butter; 2 tsp oil; 1/2 tsp chilli flakes; 1/2 tsp salt; 1/4 tsp black pepper.
1. Stir yogurt, garlic, lemon and half the salt in a shallow bowl; spread wide: a cool, tangy bed.
2. Toast bread in a dry pan, medium heat, 1 min a side; cut into soldiers.
3. Same pan, 1 tsp oil: cook spinach 2 min until its water steams away; pile on yogurt.
4. Remaining oil, medium-high: crack in eggs, add rest of salt and pepper. Lid 90 sec until whites set, edges lacy, yolks glossy. Slide onto yogurt.
5. Melt butter in hot pan; stir oats and chilli 45 sec until golden, nutty. Scatter over eggs.
Drag soldiers through yolk, yogurt, spinach and crunch. Protein: eggs ~19g + yogurt ~15g + bread/oats/spinach ~9g = ~43g."""


def main() -> None:
    assert 1 <= len(TEXT) <= 1000
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
