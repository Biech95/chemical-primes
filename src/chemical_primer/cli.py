"""CLI: chem-prime."""

import argparse
from chemical_primer.primes import CPRIME_DB, CPrime, XPrime, CORE_PRIMES, STRATEGIC_PRIMES, BOUNDARY_PRIMES
from chemical_primer.platforms import PLATFORMS
from chemical_primer.reactions import REACTIONS
from chemical_primer.compiler import compile


def main():
    parser = argparse.ArgumentParser(prog="chem-prime", description="Chemical Primes: Analyze synthetic routes")
    sub = parser.add_subparsers(dest="command")
    sub.add_parser("primes", help="List the 14 chemical primes")
    sub.add_parser("missing", help="List the 5 missing primes")
    sub.add_parser("platforms", help="List synthesis platforms")
    sub.add_parser("stats", help="Reaction database statistics")

    p_analyze = sub.add_parser("analyze", help="Analyze a route")
    p_analyze.add_argument("reactions", nargs="+", help="Reaction names in sequence")
    p_analyze.add_argument("--platform", default="flow", help="Target platform")

    p_compare = sub.add_parser("compare", help="Compare platforms for a reaction")
    p_compare.add_argument("reaction", help="Reaction name")

    args = parser.parse_args()

    if args.command == "primes":
        cmd_primes()
    elif args.command == "missing":
        cmd_missing()
    elif args.command == "platforms":
        cmd_platforms()
    elif args.command == "stats":
        cmd_stats()
    elif args.command == "analyze":
        cmd_analyze(args)
    elif args.command == "compare":
        cmd_compare(args)
    else:
        parser.print_help()


def cmd_primes():
    print("Chemical Primes — 14 Irreducible Reaction Primitives\n")
    for label, group in [("Bond Formation", {CPrime.C1, CPrime.C2, CPrime.C3, CPrime.C4}),
                         ("Bond Cleavage", {CPrime.C5, CPrime.C6, CPrime.C7}),
                         ("Oxidation State", {CPrime.C8, CPrime.C9}),
                         ("Rearrangement", {CPrime.C10}),
                         ("Exchange", {CPrime.C11}),
                         ("Strategic", {CPrime.C12}),
                         ("Boundary", {CPrime.C13, CPrime.C14})]:
        print(f"  {label}:")
        for p in sorted(group, key=lambda x: x.name):
            info = CPRIME_DB[p]
            print(f"    {p.name:>3}  {p.value:<30} {info.mechanism}")
    print()


def cmd_missing():
    print("Missing Chemical Primes — 5 Unrealized Transformations\n")
    for x in XPrime:
        print(f"  {x.name:>3}  {x.value}")


def cmd_platforms():
    print("Synthesis Platforms\n")
    for key, plat in PLATFORMS.items():
        native = len(plat.native_primes)
        print(f"  {key:<18} {plat.name}")
        print(f"  {'':18} Native primes: {native}/14")
        print(f"  {'':18} Strengths: {plat.strengths}")
        print()


def cmd_stats():
    from collections import Counter
    total = len(REACTIONS)
    c = Counter()
    for _, (primes, _, _) in REACTIONS.items():
        c.update(primes)
    print(f"Reaction database: {total} reactions\n")
    print("Most used primes:")
    for p, count in c.most_common():
        print(f"  {p.name:>3}  {p.value:<30}: {count}")


def cmd_analyze(args):
    report = compile(args.reactions, platform=args.platform, route_name=" → ".join(args.reactions))
    print(report.summary)


def cmd_compare(args):
    from chemical_primer.reactions import get_reaction_primes
    key, fact = get_reaction_primes(args.reaction)
    if not fact:
        print(f"Unknown reaction '{args.reaction}'")
        return
    primes = fact[0]
    print(f"═══ {key} — Platform Comparison ═══")
    print(f"Required primes: {', '.join(p.name for p in primes)}\n")
    for pkey, plat in PLATFORMS.items():
        native = primes.issubset(plat.native_primes)
        tag = "✓ NATIVE" if native else "✗ needs external"
        print(f"  {plat.name:<25} {tag}")


if __name__ == "__main__":
    main()
