"""Tests for the chemical prime compiler."""

from chemical_primer import compile, CPrime, XPrime
from chemical_primer.primes import CPRIME_DB, CORE_PRIMES
from chemical_primer.reactions import REACTIONS, get_reaction_primes
from chemical_primer.platforms import PLATFORMS, get_platform


def test_14_primes():
    assert len(CPrime) == 14

def test_5_missing():
    assert len(XPrime) == 5

def test_all_primes_have_info():
    for p in CPrime:
        assert p in CPRIME_DB

def test_7_platforms():
    assert len(PLATFORMS) == 7

def test_flow_broadest():
    flow = get_platform("flow")
    for key, plat in PLATFORMS.items():
        assert len(flow.native_primes) >= len(plat.native_primes)

def test_reaction_database_size():
    assert len(REACTIONS) >= 100

def test_suzuki_is_c3():
    key, fact = get_reaction_primes("suzuki")
    assert CPrime.C3 in fact[0]

def test_diels_alder_is_c2():
    key, fact = get_reaction_primes("diels_alder")
    assert CPrime.C2 in fact[0]

def test_grignard_is_c1():
    key, fact = get_reaction_primes("grignard")
    assert CPrime.C1 in fact[0]

def test_ozonolysis_is_c7():
    key, fact = get_reaction_primes("ozonolysis")
    assert CPrime.C7 in fact[0]

def test_nabh4_is_c9():
    key, fact = get_reaction_primes("nabh4")
    assert CPrime.C9 in fact[0]

def test_boc_is_c12():
    key, fact = get_reaction_primes("boc_protection")
    assert CPrime.C12 in fact[0]

def test_ch_activation_needs_x1():
    key, fact = get_reaction_primes("c_h_activation_pd")
    assert XPrime.X1 in fact[1]

def test_ugi_is_multicomponent():
    key, fact = get_reaction_primes("ugi_4cr")
    assert len(fact[0]) >= 3  # Multiple primes

def test_compile_simple_route():
    route = ["grignard", "swern", "wittig", "hydrogenation"]
    report = compile(route, platform="flow", route_name="4-step synthesis")
    assert report.total_steps == 4
    assert report.native_coverage > 0
    print(report.summary)

def test_compile_with_protection():
    route = ["boc_protection", "suzuki", "boc_deprotection", "reductive_amination"]
    report = compile(route, platform="batch_robotic", route_name="Protected coupling")
    assert report.protection_steps == 2
    print(report.summary)

def test_compile_enzymatic_route():
    route = ["nabh4", "reductive_amination", "hydrolysis_ester"]
    report = compile(route, platform="enzymatic")
    print(report.summary)

def test_platform_comparison():
    key, fact = get_reaction_primes("photoredox_coupling")
    primes = fact[0]
    photo = get_platform("photochemical")
    batch = get_platform("batch_robotic")
    assert primes.issubset(photo.native_primes)
    assert not primes.issubset(batch.native_primes)  # C14 not in batch

def test_json_output():
    route = ["suzuki", "hydrogenation"]
    report = compile(route, platform="flow")
    import json
    d = json.loads(report.to_json())
    assert "steps" in d

def test_cascade_detection():
    route = ["grignard", "aldol", "michael"]  # All C1 → cascade potential
    report = compile(route, platform="flow")
    assert report.cascade_fusions >= 1


if __name__ == "__main__":
    import pytest
    pytest.main([__file__, "-v"])
