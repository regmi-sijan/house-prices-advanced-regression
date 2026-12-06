"""Execute an experiment and retain the executed notebook under ignored outputs/."""
import argparse
from pathlib import Path
import nbformat
from nbclient import NotebookClient

parser = argparse.ArgumentParser()
parser.add_argument("experiment", choices=["e1", "e2", "e3"], default="e3", nargs="?")
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
source = root / "notebooks" / f"house_prices_{args.experiment}.ipynb"
output = root / "outputs"
output.mkdir(exist_ok=True)
nb = nbformat.read(source, as_version=4)
nbformat.validate(nb)
client = NotebookClient(nb, timeout=1800, kernel_name="python3",
                        resources={"metadata": {"path": str(root)}})
try:
    client.execute()
finally:
    nbformat.write(nb, output / f"house_prices_{args.experiment}_executed.ipynb")
print(f"Finished {args.experiment}. See {output}")
