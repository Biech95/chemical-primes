"""Chemical Prime Compiler — analyze synthetic routes via irreducible reaction primitives."""

from __future__ import annotations
import json
from dataclasses import dataclass, field
from collections import Counter

from chemical_primer.primes import CPrime, XPrime, CPRIME_DB
from chemical_primer.reactions import REACTIONS, get_reaction_primes
from chemical_primer.platforms import PlatformProfile, get_platform, PLATFORMS


@dataclass
class StepAnalysis:
    name: str
    primes: set = field(default_factory=set)
    missing: set = field(default_factory=set)
    platform: str = ""
    support: str = "native"
    note: str = ""


@dataclass
class RouteReport:
    route_name: str
    platform_name: str
    steps: list = field(default_factory=list)
    transitions: int = 0
    protection_steps: int = 0
    cascade_fusions: int = 0

    @property
    def total_steps(self) -> int:
        return len(self.steps)

    @property
    def native_steps(self) -> int:
        return len([s for s in self.steps if s.support == "native"])

    @property
    def prime_histogram(self) -> dict:
        c = Counter()
        for s in self.steps:
            c.update(s.primes)
        return {p.value: count for p, count in c.most_common()}

    @property
    def native_coverage(self) -> float:
        if not self.steps:
            return 1.0
        return self.native_steps / self.total_steps

    @property
    def summary(self) -> str:
        lines = [
            f"═══ Chemical Prime Report: {self.route_name} ═══",
            f"Platform: {self.platform_name}",
            f"",
            f"Steps: {self.total_steps}",
            f"  Native:     {self.native_steps} ({self.native_coverage*100:.0f}%)",
            f"  Off-platform: {self.total_steps - self.native_steps}",
            f"  Protection steps: {self.protection_steps} ({self.protection_steps/max(self.total_steps,1)*100:.0f}% overhead)",
            f"",
            f"Platform transitions: {self.transitions}",
            f"Cascade fusion opportunities: {self.cascade_fusions}",
            f"",
            f"Prime histogram:",
        ]
        for name, count in self.prime_histogram.items():
            lines.append(f"  {name:<30}: {count}")

        missing = set()
        for s in self.steps:
            missing |= s.missing
        if missing:
            lines.append(f"\nMissing primes needed:")
            for x in missing:
                lines.append(f"  {x.name}: {x.value}")

        return "\n".join(lines)

    def to_dict(self) -> dict:
        return {
            "route": self.route_name,
            "platform": self.platform_name,
            "total_steps": self.total_steps,
            "native_steps": self.native_steps,
            "native_coverage": round(self.native_coverage, 4),
            "protection_overhead": self.protection_steps,
            "transitions": self.transitions,
            "cascade_fusions": self.cascade_fusions,
            "prime_histogram": self.prime_histogram,
            "steps": [
                {"name": s.name, "primes": [p.value for p in s.primes],
                 "missing": [x.value for x in s.missing],
                 "platform": s.platform, "support": s.support, "note": s.note}
                for s in self.steps
            ],
        }

    def to_json(self, indent=2) -> str:
        return json.dumps(self.to_dict(), indent=indent, ensure_ascii=False)


class ChemicalPrimeCompiler:
    def __init__(self, platform: str = "flow"):
        self.platform = get_platform(platform)
        self._platform_key = platform

    def compile(self, route: list, route_name: str = "") -> RouteReport:
        """Compile a synthetic route (list of reaction names or dicts)."""
        steps = []
        for item in route:
            if isinstance(item, str):
                name = item
            elif isinstance(item, dict):
                name = item.get("reaction", item.get("name", "unknown"))
            else:
                continue

            key, fact = get_reaction_primes(name)
            primes = fact[0] if fact else set()
            missing = fact[1] if fact else set()
            note = fact[2] if fact else ""

            support = "native" if primes.issubset(self.platform.native_primes) else "off-platform"

            steps.append(StepAnalysis(
                name=key or name,
                primes=primes,
                missing=missing,
                platform=self._platform_key if support == "native" else "external",
                support=support,
                note=note,
            ))

        # Count protection steps
        protection = sum(1 for s in steps if CPrime.C12 in s.primes)

        # Count transitions (platform switches)
        transitions = 0
        for i in range(1, len(steps)):
            if steps[i].support != steps[i-1].support:
                transitions += 1

        # Find cascade opportunities (consecutive steps sharing primes)
        cascades = 0
        for i in range(1, len(steps)):
            if steps[i].support == "native" and steps[i-1].support == "native":
                if steps[i].primes & steps[i-1].primes:
                    cascades += 1

        return RouteReport(
            route_name=route_name or "route",
            platform_name=self.platform.name,
            steps=steps,
            transitions=transitions,
            protection_steps=protection,
            cascade_fusions=cascades,
        )


def compile(route: list, platform: str = "flow", route_name: str = "") -> RouteReport:
    compiler = ChemicalPrimeCompiler(platform=platform)
    return compiler.compile(route, route_name=route_name)
