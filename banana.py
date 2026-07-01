import argparse
import json

parser = argparse.ArgumentParser()
parser.add_argument("file")
parser.add_argument("weight", type=float, nargs="+")
args = parser.parse_args()

with open(args.file) as f:
    data = json.load(f)

ingredients = data["ingredients"]
containers = data["containers"]

weight = sum(args.weight)

total_container_weight = sum((c["ending"] - c["starting"] for c in containers))
proportion_used = weight / total_container_weight

for name, amount in ingredients.items():
    total_amount = sum(amount) if isinstance(amount, list) else amount
    used = total_amount * proportion_used
    print(f"{name}: {used:.1f}")