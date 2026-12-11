"""Checks on the data center page's arithmetic. Run: python tests/test_datacenters.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from power_core import datacenters as DC  # noqa: E402

S = DC.national_summary()


def test_share_matches_lbnl():
    # LBNL: 176 TWh is 4.4% of U.S. use; EIA retail + direct use should give the same share.
    assert abs(S["dc_share_2023"] - 0.044) < 0.001


def test_lbnl_2028_shares_imply_one_total():
    # 325 TWh at 6.7% and 580 TWh at 12.0% should imply nearly the same 2028 U.S. total.
    assert abs(S["implied_us_2028_low"] / S["implied_us_2028_high"] - 1) < 0.01


def test_wue_consistent_with_water_total():
    # 66 billion L / 176 TWh should be close to LBNL's stated average WUE (just over 0.36 L/kWh).
    assert 0.35 < S["wue_check"] < 0.40


def test_grid_water_intensity():
    assert abs(DC.GRID_WATER_L_PER_KWH - 1.461) < 0.005


def test_golf_units():
    # 1.63 million acre-feet a year is about 1.45 billion gallons a day.
    assert abs(S["golf_bgal_d"] - 1.454) < 0.005


def test_facility_100mw():
    r = DC.facility(100, 0.36, 0.0)
    assert abs(r["gwh"] - 876.6) < 0.1
    assert abs(r["onsite_mgal"] - 83.37) < 0.1


def test_hydro_adds_about_0_4():
    # 6.8 L/kWh × 245.0 / 4,183.3 TWh
    assert abs(DC.HYDRO_ADD_L_PER_KWH - 0.398) < 0.002


def test_grid_average_inside_lee_thermo_range():
    # Lei et al. (2025, §1) quote Lee et al. (2018): thermoelectric 0.18–2.0 L/kWh.
    assert 0.18 <= DC.GRID_WATER_L_PER_KWH <= 2.0


def test_pue_divides_onsite_water():
    a = DC.facility(100, 0.36, 0.0, pue=1.0)
    b = DC.facility(100, 0.36, 0.0, pue=1.5)
    assert abs(a["onsite_mgal"] / b["onsite_mgal"] - 1.5) < 1e-9


def test_state_grid_water():
    # Iowa: 23.5% coal × 2.60 + 14.7% gas × 0.776 + oil/biomass ≈ 0.736 L/kWh
    assert abs(DC.state_grid_water("Iowa") - 0.736) < 0.005
    # Arizona without Palo Verde (reclaimed water) is below the full figure by 28.2% × 2.544
    full, fresh = DC.state_grid_water("Arizona"), DC.state_grid_water("Arizona", fresh_only=True)
    assert abs((full - fresh) - 0.282 * 2.544) < 0.002


def test_palo_verde_matches_macknick_nuclear_tower():
    # 20 billion gal / 32 TWh ≈ 2.37 L/kWh, inside Macknick's 581–845 gal/MWh (2.20–3.20 L/kWh) range
    lkwh = DC.V["pv_wastewater_gal"] * DC.GAL_TO_L / (DC.V["pv_gen_mwh"] * 1e3)
    assert 2.20 < lkwh < 3.20


def test_usbr_cut_implies_apportionment():
    # 512,000 af is "about 18%" of Arizona's apportionment -> about 2.8 million af
    assert 2.7e6 < DC.V["az_cut_2026"] / 0.18 < 2.9e6


def test_carbon_two_ways_agree():
    c = DC.climate_summary()
    # eGRID 767.2 lb/MWh and EIA 0.81 lb/kWh should give 176 TWh within 6% of each other
    assert abs(c["dc_co2_mt_eia"] / c["dc_co2_mt_egrid"] - 1) < 0.06
    assert 60 < c["dc_co2_mt_egrid"] < 63


def test_et_rise_on_southwest_course():
    c = DC.climate_summary()
    # 135 mm = 0.443 ft × 91.4 acres = 40.5 af
    assert abs(c["sw_course_et_rise_af_low"] - 40.48) < 0.05


def test_every_input_has_a_source():
    for i in DC.INPUTS:
        assert i.where and (i.derived or i.source in DC.REFERENCES), i.key


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
