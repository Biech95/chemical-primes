"""Reaction-to-prime mapping — named reactions classified by their chemical primes."""

from chemical_primer.primes import CPrime as C, XPrime as X

# Each entry: (primes, missing, note)
REACTIONS = {
    # ── C1: Nucleophilic Addition ──
    "grignard":            ({C.C1},           set(), "RMgX + C=O → alcohol"),
    "aldol":               ({C.C1},           set(), "Enolate + C=O → β-hydroxy carbonyl"),
    "aldol_condensation":  ({C.C1, C.C5},     set(), "Aldol + elimination"),
    "michael":             ({C.C1},           set(), "Conjugate addition to enone"),
    "wittig":              ({C.C1, C.C5},     set(), "Ylide + C=O → alkene + Ph₃P=O"),
    "hwe":                 ({C.C1, C.C5},     set(), "Horner-Wadsworth-Emmons olefination"),
    "mannich":             ({C.C1, C.C5},     set(), "Amine + aldehyde + enolizable C=O"),
    "strecker":            ({C.C1},           set(), "Amine + aldehyde + HCN → α-amino acid"),
    "henry":               ({C.C1},           set(), "Nitroalkane + aldehyde"),
    "reformatsky":         ({C.C1},           set(), "Zinc enolate + C=O"),
    "barbier":             ({C.C1},           set(), "In-situ organometallic + C=O"),
    "mukaiyama_aldol":     ({C.C1},           set(), "TMS-enol ether + C=O (Lewis acid)"),
    "baylis_hillman":      ({C.C1},           set(), "Activated alkene + aldehyde (DABCO)"),
    "knoevenagel":         ({C.C1, C.C5},     set(), "Active methylene + aldehyde → alkene"),
    "cyanation":           ({C.C1},           set(), "CN⁻ + electrophile"),
    "allylation":          ({C.C1},           set(), "Allylmetal + C=O"),

    # ── C2: Concerted Cycloaddition ──
    "diels_alder":         ({C.C2},           set(), "[4+2] cycloaddition"),
    "hetero_diels_alder":  ({C.C2},           set(), "[4+2] with heteroatom"),
    "1_3_dipolar":         ({C.C2},           set(), "Azide/nitrone + dipolarophile"),
    "2_2_photo":           ({C.C2, C.C14},    set(), "[2+2] photocycloaddition"),
    "ene_reaction":        ({C.C2},           set(), "Ene + enophile"),
    "click_azide_alkyne":  ({C.C2, C.C3},     set(), "CuAAC: Cu-catalyzed [3+2]"),
    "retro_diels_alder":   ({C.C2, C.C5},     set(), "Reverse [4+2]"),

    # ── C3: TM-Catalyzed Coupling ──
    "suzuki":              ({C.C3},           set(), "ArB(OH)₂ + ArX → biaryl (Pd)"),
    "heck":                ({C.C3},           set(), "ArX + alkene → substituted alkene (Pd)"),
    "sonogashira":         ({C.C3},           set(), "ArX + terminal alkyne (Pd/Cu)"),
    "stille":              ({C.C3},           set(), "ArSnR₃ + ArX (Pd)"),
    "negishi":             ({C.C3},           set(), "ArZnX + ArX (Pd)"),
    "kumada":              ({C.C3},           set(), "ArMgX + ArX (Pd/Ni)"),
    "buchwald_hartwig":    ({C.C3},           set(), "ArX + amine → ArNR₂ (Pd)"),
    "olefin_metathesis_rcm":({C.C3},          set(), "Ring-closing metathesis (Ru)"),
    "olefin_metathesis_cm": ({C.C3},          set(), "Cross-metathesis (Ru)"),
    "alkyne_metathesis":   ({C.C3},           set(), "Alkyne metathesis (Mo/W)"),
    "c_h_activation_pd":   ({C.C3},           {X.X1}, "Directed C-H functionalization (Pd)"),
    "c_h_borylation":      ({C.C3},           {X.X1}, "Ir-catalyzed C-H borylation"),
    "miyaura_borylation":  ({C.C3},           set(), "ArX + B₂pin₂ → ArBpin (Pd)"),
    "carbonylation":       ({C.C3},           set(), "ArX + CO + nucleophile (Pd)"),
    "tsuji_trost":         ({C.C3, C.C11},    set(), "Allylic substitution (Pd)"),
    "chan_lam":             ({C.C3},           set(), "ArB(OH)₂ + amine (Cu, no ArX)"),
    "ullmann":             ({C.C3},           set(), "ArX + nucleophile (Cu)"),

    # ── C4: Radical Coupling ──
    "barton_decarboxylation": ({C.C4, C.C6},  set(), "Radical from carboxylate"),
    "minisci":             ({C.C4},           set(), "Radical addition to heteroarene"),
    "giese":               ({C.C4},           set(), "Radical addition to alkene"),
    "photoredox_coupling": ({C.C4, C.C14},    set(), "Photoredox-generated radical + partner"),
    "hat":                 ({C.C4},           set(), "Hydrogen atom transfer"),
    "pinacol_coupling":    ({C.C4},           set(), "Reductive coupling of carbonyls"),
    "kolbe_electrolysis":  ({C.C4, C.C14},    set(), "Anodic decarboxylation → radical coupling"),
    "atra":                ({C.C4},           set(), "Atom transfer radical addition"),

    # ── C5: Heterolytic Cleavage ──
    "hydrolysis_ester":    ({C.C5},           set(), "Ester → acid + alcohol"),
    "hydrolysis_amide":    ({C.C5},           set(), "Amide → acid + amine"),
    "saponification":      ({C.C5},           set(), "Base-mediated ester hydrolysis"),
    "e1_elimination":      ({C.C5},           set(), "Unimolecular elimination"),
    "e2_elimination":      ({C.C5},           set(), "Bimolecular elimination"),
    "retro_aldol":         ({C.C5},           set(), "Reverse aldol"),
    "decarboxylation":     ({C.C5},           set(), "Loss of CO₂"),
    "solvolysis":          ({C.C5},           set(), "Solvent-assisted ionization"),

    # ── C6: Homolytic Cleavage ──
    "thermolysis":         ({C.C6},           set(), "Heat-induced bond homolysis"),
    "photolysis":          ({C.C6, C.C14},    set(), "Light-induced bond homolysis"),

    # ── C7: Oxidative Cleavage ──
    "ozonolysis":          ({C.C7},           set(), "O₃ cleaves C=C → carbonyls"),
    "periodate_cleavage":  ({C.C7},           set(), "NaIO₄ cleaves 1,2-diols"),
    "lemieux_johnson":     ({C.C7},           set(), "OsO₄/NaIO₄ tandem"),

    # ── C8: Oxidation ──
    "swern":               ({C.C8},           set(), "Alcohol → aldehyde (DMSO/oxalyl chloride)"),
    "dess_martin":         ({C.C8},           set(), "Alcohol → aldehyde/ketone (DMP)"),
    "jones":               ({C.C8},           set(), "Alcohol → acid (CrO₃)"),
    "tempo":               ({C.C8},           set(), "Selective primary alcohol oxidation"),
    "baeyer_villiger":     ({C.C8, C.C10},    set(), "Ketone → ester (mCPBA)"),
    "epoxidation":         ({C.C8},           set(), "Alkene → epoxide (mCPBA/VO)"),
    "sharpless_epoxidation":({C.C8},          set(), "Asymmetric epoxidation (Ti/DET)"),
    "sharpless_dihydroxylation":({C.C8},      set(), "Alkene → diol (OsO₄ cat.)"),
    "wacker":              ({C.C8, C.C3},     set(), "Alkene → ketone (PdCl₂/CuCl₂)"),
    "anodic_oxidation":    ({C.C8, C.C14},    set(), "Electrochemical oxidation"),

    # ── C9: Reduction ──
    "nabh4":               ({C.C9},           set(), "Ketone/aldehyde → alcohol"),
    "lialh4":              ({C.C9},           set(), "Ester/amide/acid → alcohol/amine"),
    "hydrogenation":       ({C.C9, C.C3},     set(), "H₂/Pd-C or Rh, Ru catalysts"),
    "asymmetric_hydrogenation": ({C.C9, C.C3}, set(), "Noyori/Knowles-type"),
    "birch":               ({C.C9},           set(), "Arene → cyclohexadiene (Li/NH₃)"),
    "luche":               ({C.C9},           set(), "Selective 1,2-reduction (CeCl₃/NaBH₄)"),
    "cbs":                 ({C.C9},           set(), "Asymmetric ketone reduction"),
    "transfer_hydrogenation": ({C.C9, C.C3},  set(), "HCO₂H or iPrOH as H-source"),
    "cathodic_reduction":  ({C.C9, C.C14},    set(), "Electrochemical reduction"),
    "reductive_amination": ({C.C1, C.C9},     set(), "Amine + aldehyde → imine → amine"),

    # ── C10: Sigmatropic Rearrangement ──
    "claisen":             ({C.C10},          set(), "[3,3]-sigmatropic allyl vinyl ether"),
    "cope":                ({C.C10},          set(), "[3,3]-sigmatropic 1,5-diene"),
    "ireland_claisen":     ({C.C10},          set(), "Ester enolate Claisen"),
    "wittig_23":           ({C.C10},          set(), "[2,3]-Wittig rearrangement"),
    "curtius":             ({C.C10, C.C5},    set(), "Acyl azide → isocyanate + N₂"),
    "beckmann":            ({C.C10, C.C5},    set(), "Oxime → amide (acid cat.)"),
    "electrocyclic":       ({C.C10},          set(), "Ring opening/closing, orbital symmetry"),

    # ── C11: Substitution ──
    "sn2":                 ({C.C11},          set(), "Backside attack, inversion"),
    "sn1":                 ({C.C11, C.C5},    set(), "Ionization + nucleophilic capture"),
    "snar":                ({C.C11},          set(), "Aromatic nucleophilic substitution"),
    "friedel_crafts_alkylation": ({C.C11},    set(), "SEAr: R⁺ + arene"),
    "friedel_crafts_acylation":  ({C.C11},    set(), "SEAr: RCO⁺ + arene"),
    "nitration":           ({C.C11},          set(), "SEAr: NO₂⁺ + arene"),
    "halogenation_aromatic":({C.C11},         set(), "SEAr: X⁺ + arene"),
    "mitsunobu":           ({C.C11},          set(), "Alcohol inversion via DIAD/PPh₃"),
    "appel":               ({C.C11},          set(), "Alcohol → halide (PPh₃/CX₄)"),
    "finkelstein":         ({C.C11},          set(), "Halide exchange (NaI/acetone)"),
    "gabriel":             ({C.C11, C.C5},    set(), "Phthalimide alkylation → amine"),

    # ── C12: Protection/Deprotection ──
    "boc_protection":      ({C.C12},          set(), "Amine → Boc-amine (Boc₂O)"),
    "fmoc_protection":     ({C.C12},          set(), "Amine → Fmoc-amine"),
    "tbs_protection":      ({C.C12},          set(), "Alcohol → TBS-ether"),
    "benzyl_protection":   ({C.C12},          set(), "Alcohol → benzyl ether"),
    "acetal_protection":   ({C.C12},          set(), "Aldehyde/ketone → acetal"),
    "boc_deprotection":    ({C.C12, C.C5},    set(), "TFA removes Boc"),
    "fmoc_deprotection":   ({C.C12, C.C5},    set(), "Piperidine removes Fmoc"),
    "hydrogenolysis_deprotection": ({C.C12, C.C9}, set(), "H₂/Pd removes Cbz/Bn"),

    # ── C13: Separation ──
    "column_chromatography": ({C.C13},        set(), "Silica gel purification"),
    "crystallization":     ({C.C13},          set(), "Selective precipitation"),
    "distillation":        ({C.C13},          set(), "Boiling point separation"),
    "extraction":          ({C.C13},          set(), "Liquid-liquid partitioning"),
    "filtration":          ({C.C13},          set(), "Solid-liquid separation"),
    "hplc":                ({C.C13},          set(), "High-performance LC"),
    "chiral_resolution":   ({C.C13},          set(), "Enantiomer separation"),

    # ── Multicomponent Reactions (composite) ──
    "ugi_4cr":             ({C.C1, C.C5, C.C11}, set(), "Amine + aldehyde + acid + isocyanide (4 components)"),
    "passerini":           ({C.C1, C.C11},    set(), "Aldehyde + acid + isocyanide (3 components)"),
    "biginelli":           ({C.C1, C.C2, C.C5}, set(), "Aldehyde + urea + β-ketoester"),
    "hantzsch":            ({C.C1, C.C2, C.C5}, set(), "Aldehyde + 2 β-ketoesters + NH₃"),
    "petasis":             ({C.C1, C.C3},     set(), "Boronic acid + amine + aldehyde"),

    # ── Cascade / Tandem (composite) ──
    "polyene_cyclization": ({C.C2, C.C1},     set(), "Biomimetic terpene cyclization (up to 14 bonds)"),
    "radical_cascade":     ({C.C4},           set(), "Sequential radical cyclizations (5-8 bonds)"),
    "metathesis_cascade":  ({C.C3},           set(), "Sequential ring-closing metathesis"),
}


def get_reaction_primes(name: str):
    """Look up primes for a named reaction."""
    clean = name.lower().replace("-", "_").replace(" ", "_").replace("'", "")
    if clean in REACTIONS:
        return clean, REACTIONS[clean]
    for key, val in REACTIONS.items():
        if clean in key or key in clean:
            return key, val
    return None, None
