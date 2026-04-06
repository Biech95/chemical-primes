"""Synthesis platform profiles."""

from dataclasses import dataclass, field
from chemical_primer.primes import CPrime as C


@dataclass
class PlatformProfile:
    name: str
    description: str
    native_primes: set = field(default_factory=set)
    strengths: str = ""
    limitations: str = ""


PLATFORMS = {
    "flow": PlatformProfile(
        name="Continuous Flow",
        description="Vapourtec, Syrris, Corning — precise T/P, unstable intermediates, gas-liquid",
        native_primes={C.C1, C.C2, C.C3, C.C4, C.C5, C.C6, C.C7, C.C8, C.C9, C.C10, C.C11, C.C13},
        strengths="Broadest coverage, precise control, hazardous reactions, scalable",
        limitations="Solid handling (clogging), long residence times difficult",
    ),
    "batch_robotic": PlatformProfile(
        name="Batch Robotic",
        description="Chemspeed, Unchained Labs — parallel screening, complex additions",
        native_primes={C.C1, C.C2, C.C3, C.C5, C.C7, C.C8, C.C9, C.C10, C.C11, C.C13},
        strengths="Flexibility, parallel screening, complex protocols",
        limitations="Lower throughput than flow, not ideal for hazardous/exothermic",
    ),
    "electrochemical": PlatformProfile(
        name="Electrochemical",
        description="ElectraSyn, Ammonite flow — reagent-free ox/red, radical generation",
        native_primes={C.C4, C.C7, C.C8, C.C9, C.C14},
        strengths="No chemical oxidants/reductants needed, radical generation, green",
        limitations="Narrow scope per setup, electrode fouling, scale-up challenging",
    ),
    "photochemical": PlatformProfile(
        name="Photochemical",
        description="Kessil, Penn PhD, flow photoreactors — photoredox, [2+2], energy transfer",
        native_primes={C.C2, C.C4, C.C6, C.C8, C.C10, C.C14},
        strengths="Access to radical intermediates, [2+2], mild conditions",
        limitations="Penetration depth, scaling (surface-to-volume), specialized lamps",
    ),
    "enzymatic": PlatformProfile(
        name="Enzymatic / Biocatalysis",
        description="KREDs, transaminases, lipases, P450s — exquisite stereoselectivity",
        native_primes={C.C1, C.C5, C.C8, C.C9, C.C11},
        strengths="Stereoselective (>99% ee), mild conditions, green",
        limitations="No cycloaddition, no TM coupling, substrate scope limited, aqueous",
    ),
    "solid_phase": PlatformProfile(
        name="Solid-Phase Synthesis",
        description="Peptide/oligonucleotide synthesizers — iterative coupling + deprotection",
        native_primes={C.C1, C.C3, C.C5, C.C11, C.C12, C.C13},
        strengths="Automated iterative synthesis, built-in purification (wash), combinatorial",
        limitations="Limited to compatible chemistry, linker/resin constraints",
    ),
    "microfluidic": PlatformProfile(
        name="Microfluidic",
        description="Dolomite, custom chips — sub-ms mixing, nL volumes, rapid screening",
        native_primes={C.C1, C.C2, C.C5, C.C10, C.C11, C.C13},
        strengths="Ultra-fast mixing, minimal reagent use, massive parallelism",
        limitations="Solid handling, very small scale, custom fabrication",
    ),
}


def get_platform(name: str) -> PlatformProfile:
    if name not in PLATFORMS:
        available = ", ".join(PLATFORMS.keys())
        raise ValueError(f"Unknown platform '{name}'. Available: {available}")
    return PLATFORMS[name]
