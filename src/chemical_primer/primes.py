"""Chemical Primes — 14 irreducible reaction primitives + 5 missing."""

from enum import Enum, auto
from dataclasses import dataclass


class CPrime(Enum):
    """The 14 chemical primes."""
    # Bond Formation
    C1 = "Nucleophilic Addition"
    C2 = "Concerted Cycloaddition"
    C3 = "TM-Catalyzed Coupling"
    C4 = "Radical Coupling"
    # Bond Cleavage
    C5 = "Heterolytic Cleavage"
    C6 = "Homolytic Cleavage"
    C7 = "Oxidative Cleavage"
    # Oxidation State
    C8 = "Oxidation"
    C9 = "Reduction"
    # Rearrangement
    C10 = "Sigmatropic Rearrangement"
    # Exchange
    C11 = "Substitution"
    # Strategic
    C12 = "Protection/Deprotection"
    # Boundary
    C13 = "Separation"
    C14 = "Activation"


class XPrime(Enum):
    """The 5 missing chemical primes."""
    X1 = "General Selective C-H Functionalization"
    X2 = "Programmable Skeletal Editing"
    X3 = "Topology-Controlled Self-Assembly"
    X4 = "Stereoconvergent Correction"
    X5 = "Programmable Macrocyclization"


BOND_FORMATION = {CPrime.C1, CPrime.C2, CPrime.C3, CPrime.C4}
BOND_CLEAVAGE = {CPrime.C5, CPrime.C6, CPrime.C7}
OXRED = {CPrime.C8, CPrime.C9}
CORE_PRIMES = BOND_FORMATION | BOND_CLEAVAGE | OXRED | {CPrime.C10, CPrime.C11}
STRATEGIC_PRIMES = {CPrime.C12}
BOUNDARY_PRIMES = {CPrime.C13, CPrime.C14}


@dataclass
class CPrimeInfo:
    prime: CPrime
    mechanism: str
    examples: str
    classical_analog: str
    quantum_analog: str

CPRIME_DB = {
    CPrime.C1:  CPrimeInfo(CPrime.C1,  "2e polar, HOMO→LUMO",           "Grignard, aldol, Michael, Wittig",       "P1 (Σ)",     "Q1 (Superposition)"),
    CPrime.C2:  CPrimeInfo(CPrime.C2,  "Pericyclic, orbital-symmetry",   "Diels-Alder, 1,3-dipolar, [2+2]",       "P6 (σ)",     "Q5 (Param. Rotation)"),
    CPrime.C3:  CPrimeInfo(CPrime.C3,  "OA/TM/RE catalytic cycle",       "Suzuki, Heck, Buchwald-Hartwig",         "P11 (×)",    "Q3 (Entanglement)"),
    CPrime.C4:  CPrimeInfo(CPrime.C4,  "1e open-shell",                  "Barton, Minisci, photoredox",            "P8 (∫)",     "Q8 (Ham. Evolution)"),
    CPrime.C5:  CPrimeInfo(CPrime.C5,  "2e ionic cleavage",              "Hydrolysis, E1, retro-aldol",            "P5 (argmax)","Q4 (Controlled)"),
    CPrime.C6:  CPrimeInfo(CPrime.C6,  "1e radical cleavage",            "Thermolysis, photolysis",                "P9 (d/dt)",  "Q10 (Class. Feedback)"),
    CPrime.C7:  CPrimeInfo(CPrime.C7,  "Skeleton-breaking + oxidation",  "Ozonolysis, periodate",                  "P3/P4",      "Q7 (Basis Transform)"),
    CPrime.C8:  CPrimeInfo(CPrime.C8,  "Remove e⁻/H, add O",            "Swern, Dess-Martin, Jones",              "P2 (×c)",    "Q2 (Phase Encoding)"),
    CPrime.C9:  CPrimeInfo(CPrime.C9,  "Add e⁻/H, remove O",            "NaBH₄, hydrogenation, LiAlH₄",          "P2 (×c)",    "Q2 (Phase Encoding)"),
    CPrime.C10: CPrimeInfo(CPrime.C10, "Concerted intramolecular",       "Claisen, Cope, [2,3]-Wittig",            "P12 (1/x)",  "Q6 (Reflection)"),
    CPrime.C11: CPrimeInfo(CPrime.C11, "Concerted/stepwise exchange",    "SN2, SNAr, SEAr",                        "P5 (argmax)","Q4 (Controlled)"),
    CPrime.C12: CPrimeInfo(CPrime.C12, "Temporary masking (composite)",  "Boc, Fmoc, TBS, benzyl",                 "P10 (ξ)",    "Q11 (Reset)"),
    CPrime.C13: CPrimeInfo(CPrime.C13, "Isolate product from mixture",   "Chromatography, crystallization",        "P7 (θ)",     "Q9 (Measurement)"),
    CPrime.C14: CPrimeInfo(CPrime.C14, "Stable → reactive species",      "Photolysis, electrochemistry, plasma",   "P9 (d/dt)",  "Q10 (Class. Feedback)"),
}
