"""Data centers vs other U.S. sectors: electricity and water.

Every input is an `Input` with its primary source and the place in that source
where the number appears. Values marked `derived=True` are computed here from
verified inputs, and the formula is in `note`.
"""
from dataclasses import dataclass

GAL_TO_L = 3.785411784          # U.S. gallon, exact by definition
ACRE_FT_TO_GAL = 325_851.43     # 1 acre-foot = 43,560 ft³ × 7.48052 gal/ft³
HOURS_PER_YEAR = 8766           # 365.25 days, same convention as calc.py
BGAL_D_TO_L_YR = 1e9 * 365.25 * GAL_TO_L


@dataclass(frozen=True)
class Input:
    key: str
    value: float
    unit: str
    what: str
    source: str     # short reference key into REFERENCES
    where: str      # section / table / page in that source
    derived: bool = False
    note: str = ""


INPUTS = [
    # ---- Data center electricity, United States ----
    Input("dc_2014_lbnl16", 70, "TWh", "U.S. data center electricity, 2014 (1.8% of U.S.)",
          "Shehabi2016", "Executive Summary"),
    Input("dc_growth_2000_05", 0.90, "fraction", "Growth in data center electricity 2000–2005 (\"nearly 90%\")",
          "Shehabi2016", "Executive Summary"),
    Input("dc_growth_2005_10", 0.24, "fraction", "Growth 2005–2010", "Shehabi2016", "Executive Summary"),
    Input("dc_growth_2010_14", 0.04, "fraction", "Growth 2010–2014", "Shehabi2016", "Executive Summary"),
    Input("dc_2014", 60, "TWh", "U.S. data center electricity, 2014–2016 (\"about 60 TWh\", revised)",
          "Shehabi2024", "Executive Summary, p. 5"),
    Input("dc_2018", 76, "TWh", "U.S. data center electricity, 2018 (1.9% of U.S.)",
          "Shehabi2024", "Executive Summary, pp. 5–6"),
    Input("dc_2023", 176, "TWh", "U.S. data center electricity, 2023 (4.4% of U.S.)",
          "Shehabi2024", "Executive Summary, p. 6"),
    Input("dc_2028_low", 325, "TWh", "U.S. data center electricity, 2028, low scenario (6.7%)",
          "Shehabi2024", "Executive Summary, p. 6"),
    Input("dc_2028_high", 580, "TWh", "U.S. data center electricity, 2028, high scenario (12.0%)",
          "Shehabi2024", "Executive Summary, p. 6"),
    Input("dc_2023_epri", 152.1, "TWh", "U.S. data center load, 2023 (independent estimate)",
          "EPRI2024", "Table 3 (152,120,846 MWh)"),
    Input("dc_2030_epri_low", 196.3, "TWh", "U.S. data centers 2030, EPRI low (3.7%/yr)", "EPRI2024", "Table 3"),
    Input("dc_2030_epri_higher", 403.9, "TWh", "U.S. data centers 2030, EPRI higher (15%/yr)", "EPRI2024", "Table 3"),
    Input("dc_share_va", 0.2559, "fraction", "Data centers' share of Virginia electricity, 2023", "EPRI2024", "Table 2, p. 13"),
    Input("dc_share_nd", 0.1542, "fraction", "Share of North Dakota electricity, 2023", "EPRI2024", "Table 2"),
    Input("dc_share_ne", 0.1170, "fraction", "Share of Nebraska electricity, 2023", "EPRI2024", "Table 2"),
    Input("dc_share_ia", 0.1143, "fraction", "Share of Iowa electricity, 2023", "EPRI2024", "Table 2"),
    Input("dc_share_or", 0.1139, "fraction", "Share of Oregon electricity, 2023", "EPRI2024", "Table 2"),
    Input("dc_share_az", 0.0743, "fraction", "Share of Arizona electricity, 2023", "EPRI2024", "Table 2"),
    Input("dc_share_tx", 0.0459, "fraction", "Share of Texas electricity, 2023", "EPRI2024", "Table 2"),
    Input("dc_share_ca", 0.0370, "fraction", "Share of California electricity, 2023", "EPRI2024", "Table 2"),
    # ---- Data centers, world ----
    Input("dc_world_2024", 415, "TWh", "World data centers, 2024 (~1.5% of world electricity)",
          "IEA2025", "Executive summary"),
    Input("dc_world_2030", 945, "TWh", "World data centers, 2030, Base Case", "IEA2025", "Executive summary"),
    Input("dc_us_share_world_2024", 0.45, "fraction", "U.S. share of world data center electricity, 2024",
          "IEA2025", "Executive summary"),
    Input("dc_us_growth_2030", 240, "TWh", "Increase in U.S. data center use 2024→2030 (\"around 240 TWh, up 130%\")",
          "IEA2025", "Energy demand from AI, regional outlook"),
    # ---- Other U.S. electricity uses, 2023 ----
    Input("sales_res_2023", 1450.025, "TWh", "Retail sales, residential, 2023", "EIA_EPA_2_2", "Table 2.2"),
    Input("sales_com_2023", 1408.109, "TWh", "Retail sales, commercial, 2023", "EIA_EPA_2_2", "Table 2.2"),
    Input("sales_ind_2023", 1009.256, "TWh", "Retail sales, industrial, 2023", "EIA_EPA_2_2", "Table 2.2"),
    Input("sales_trn_2023", 6.864, "TWh", "Retail sales, transportation, 2023", "EIA_EPA_2_2", "Table 2.2"),
    Input("sales_tot_2023", 3874.253, "TWh", "Retail sales, total, 2023", "EIA_EPA_2_2", "Table 2.2"),
    Input("direct_use_2023", 136.918, "TWh", "Direct use (on-site generation used on site), 2023",
          "EIA_EPA_2_2", "Table 2.2"),
    Input("crypto_low_2023", 25, "TWh", "Bitcoin mining, U.S., low (0.6%)", "EIA2024crypto", "body text"),
    Input("crypto_high_2023", 91, "TWh", "Bitcoin mining, U.S., high (2.3%)", "EIA2024crypto", "body text"),
    Input("home_kwh_2022", 10_791, "kWh/yr", "Average U.S. residential customer, 2022", "EIA_FAQ97", "FAQ answer"),
    Input("gen_2015", 4_078.714, "TWh", "U.S. utility-scale net generation, 2015", "EIA_EPA_1_2", "Table 1.2"),
    # ---- Data center water ----
    Input("dcw_2014", 21.2e9, "L/yr", "U.S. data center direct (on-site) water consumption, 2014",
          "Shehabi2024", "Section 5, text at Figure 5.9, p. 56"),
    Input("dcw_2023", 66e9, "L/yr", "U.S. data center direct water consumption, 2023 (84% hyperscale + colocation)",
          "Shehabi2024", "Section 5, text at Figure 5.9, p. 56"),
    Input("wue_2023", 0.36, "L/kWh", "Average site WUE, U.S. data centers, through 2023 (\"just over 0.36\")",
          "Shehabi2024", "Section 4, Figure 4.7, p. 49"),
    Input("wue_2028_low", 0.45, "L/kWh", "Average site WUE after 2023, low", "Shehabi2024", "Section 4, Figure 4.7, p. 49"),
    Input("wue_2028_high", 0.48, "L/kWh", "Average site WUE after 2023, high", "Shehabi2024", "Section 4, Figure 4.7, p. 49"),
    Input("wue_hyperscale_rep_low", 0.1, "L/kWh", "Reported WUE of some hyperscale facilities, low",
          "Shehabi2024", "Section 4, at Figure 4.4, p. 48"),
    Input("wue_hyperscale_median", 0.2, "L/kWh", "Median WUE LBNL tests for one hyperscale cooling system",
          "Shehabi2024", "Section 4, at Figure 4.5, p. 48"),
    Input("wue_hyperscale_rep_high", 0.3, "L/kWh", "Reported WUE of some hyperscale facilities, high",
          "Shehabi2024", "Section 4, at Figure 4.4, p. 48"),
    # ---- U.S. water use, 2015 (Bgal/d) ----
    Input("w_total_withdraw", 322, "Bgal/d", "All U.S. withdrawals, 2015", "USGS2018", "Circular 1441 summary"),
    Input("w_thermo_withdraw", 133, "Bgal/d", "Thermoelectric withdrawals, 2015", "USGS2018", "Circular 1441 summary"),
    Input("w_thermo_consume", 4.31, "Bgal/d", "Thermoelectric consumptive use, 2015", "USGS2018",
          "Circular 1441; Fact Sheet 2018-3035"),
    Input("w_irr_withdraw", 118, "Bgal/d", "Irrigation withdrawals, 2015", "USGS2018", "Circular 1441 summary"),
    Input("w_irr_consume", 73.2, "Bgal/d", "Irrigation consumptive use, 2015", "USGS2018",
          "Circular 1441; Fact Sheet 2018-3035"),
    Input("w_public_withdraw", 39.0, "Bgal/d", "Public supply withdrawals, 2015", "USGS2018", "Circular 1441 summary"),
    Input("w_industrial_withdraw", 14.8, "Bgal/d", "Self-supplied industrial withdrawals, 2015", "USGS2018",
          "Circular 1441 summary"),
    Input("w_livestock_withdraw", 2.00, "Bgal/d", "Livestock withdrawals, 2015", "USGS2018", "Circular 1441 summary"),
    Input("golf_af_2020", 1_686_269, "acre-ft/yr", "Water applied by U.S. golf facilities, 2020",
          "GCSAA2022", "Table 1, p. 6"),
    Input("golf_af_2024", 1.63e6, "acre-ft/yr", "Water applied by U.S. golf facilities, 2024", "GCSAA2025",
          "news release, 30 Dec 2025"),
    Input("golf_facilities_2020", 14_145, "facilities", "U.S. golf facilities, 2020", "GCSAA2022", "p. 9, Table 9"),
    # ---- Water consumed per MWh generated (median, gal/MWh) ----
    Input("wf_nuclear_tower", 672, "gal/MWh", "Nuclear, cooling tower", "Macknick2012", "Table 2"),
    Input("wf_nuclear_once", 269, "gal/MWh", "Nuclear, once-through", "Macknick2012", "Table 2"),
    Input("wf_coal_tower", 687, "gal/MWh", "Coal (generic), cooling tower", "Macknick2012", "Table 2"),
    Input("wf_ngcc_tower", 205, "gal/MWh", "Natural gas combined cycle, cooling tower", "Macknick2012", "Table 2"),
    Input("wf_ngcc_dry", 2, "gal/MWh", "Natural gas combined cycle, dry cooling", "Macknick2012", "Table 2"),
    Input("wf_pv", 1, "gal/MWh", "Utility-scale PV (washing)", "Macknick2012", "Table 1"),
    Input("wf_wind", 0, "gal/MWh", "Wind", "Macknick2012", "Table 1"),
    # ---- Lei et al. (2025): life-cycle water consumption factors (upstream + point of generation) ----
    # Table S4.1 prints no unit; values match L/kWh (= m³/MWh): gas 0.96 at the plant vs Macknick's 0.78 L/kWh.
    Input("wcf_geothermal", 11.09, "L/kWh", "Geothermal, upstream + at plant (highest U.S. WCF)", "Lei2025", "SI Table S4.1"),
    Input("wcf_hydro", 6.8, "L/kWh", "Hydropower, reservoir evaporation (listed as upstream)", "Lei2025", "SI Table S4.1"),
    Input("wcf_coal", 2.2, "L/kWh", "Coal, upstream + at plant", "Lei2025", "SI Table S4.1"),
    Input("wcf_gas", 1.17, "L/kWh", "Natural gas, upstream + at plant", "Lei2025", "SI Table S4.1"),
    Input("wcf_pv", 0.034, "L/kWh", "Solar PV, upstream + at plant", "Lei2025", "SI Table S4.1"),
    Input("wcf_wind", 0.0148, "L/kWh", "Wind, upstream + at plant (lowest U.S. WCF)", "Lei2025", "SI Table S4.1"),
    # ---- A local case ----
    Input("dalles_2021", 355.1e6, "gal/yr", "Google data centers, The Dalles, Oregon, 2021 (city records)",
          "DCD2022", "article; also Lei2025 §1 (\"355 million gallons\")"),
    Input("dalles_share", 0.29, "fraction", "Share of The Dalles city water consumption, 2021", "DCD2022",
          "article; also Lei2025 §1 (\"29%\")"),
    Input("hydro_gen_2023", 245.002, "TWh", "U.S. conventional hydro generation, 2023", "EIA_EPA_1_2", "Table 1.2"),
    Input("gen_2023", 4183.270, "TWh", "U.S. utility-scale net generation, 2023", "EIA_EPA_1_2", "Table 1.2"),
]
V = {i.key: i.value for i in INPUTS}

# Derived inputs, from the verified values above.
GRID_WATER_L_PER_KWH = V["w_thermo_consume"] * BGAL_D_TO_L_YR / (V["gen_2015"] * 1e9)
INPUTS.append(Input(
    "grid_water_avg", GRID_WATER_L_PER_KWH, "L/kWh",
    "Average water consumed per kWh of U.S. generation (thermoelectric cooling only, hydro excluded), 2015",
    "USGS2018 + EIA_EPA_1_2", "derived", derived=True,
    note="4.31 Bgal/d × 365.25 × 3.785 L/gal ÷ 4,078.7 TWh",
))
V["grid_water_avg"] = GRID_WATER_L_PER_KWH

HYDRO_ADD_L_PER_KWH = V["wcf_hydro"] * V["hydro_gen_2023"] / V["gen_2023"]
INPUTS.append(Input(
    "grid_water_hydro_add", HYDRO_ADD_L_PER_KWH, "L/kWh",
    "Added to the U.S. average if hydropower reservoir evaporation is counted (2023 hydro share)",
    "Lei2025 + EIA_EPA_1_2", "derived", derived=True, note="6.8 L/kWh × 245.0 TWh ÷ 4,183.3 TWh",
))
V["grid_water_hydro_add"] = HYDRO_ADD_L_PER_KWH

GRID_PRESETS = {  # L/kWh. Plant-only medians from Macknick et al. (2012); life-cycle values from Lei et al. (2025)
    "U.S. average, thermoelectric cooling only (USGS/EIA 2015)": GRID_WATER_L_PER_KWH,
    "Coal, cooling tower": V["wf_coal_tower"] * GAL_TO_L / 1000,
    "Nuclear, cooling tower": V["wf_nuclear_tower"] * GAL_TO_L / 1000,
    "Gas combined cycle, cooling tower": V["wf_ngcc_tower"] * GAL_TO_L / 1000,
    "Gas combined cycle, dry cooling": V["wf_ngcc_dry"] * GAL_TO_L / 1000,
    "U.S. average incl. hydropower reservoirs": GRID_WATER_L_PER_KWH + HYDRO_ADD_L_PER_KWH,
    "Wind or solar PV": V["wf_pv"] * GAL_TO_L / 1000,
    "Geothermal, life cycle (Lei et al. 2025)": V["wcf_geothermal"],
    "Hydropower, reservoir evaporation (Lei et al. 2025)": V["wcf_hydro"],
}

REFERENCES = {
    "Shehabi2016": ("Shehabi, A., Smith, S. J., Sartor, D. A., Brown, R. E., Herrlin, M., Koomey, J. G., Masanet, E. R., "
                    "Horner, N., Azevedo, I. L., & Lintner, W. (2016). United States Data Center Energy Usage Report. "
                    "Lawrence Berkeley National Laboratory, LBNL-1005775.", "https://www.osti.gov/biblio/1372902"),
    "Shehabi2024": ("Shehabi, A., Smith, S. J., Hubbard, A., Newkirk, A., Lei, N., Siddik, M. A. B., Holecek, B., "
                    "Koomey, J., Masanet, E., & Sartor, D. (2024). 2024 United States Data Center Energy Usage Report. "
                    "Lawrence Berkeley National Laboratory, LBNL-2001637.",
                    "https://eta-publications.lbl.gov/publications/2024-lbnl-data-center-energy-usage-report"),
    "EPRI2024": ("EPRI (2024). Powering Intelligence: Analyzing Artificial Intelligence and Data Center Energy "
                 "Consumption. White paper, May 2024.",
                 "https://restservice.epri.com/publicdownload/000000003002028905/0/Product"),
    "IEA2025": ("International Energy Agency (2025). Energy and AI. Paris: IEA.",
                "https://www.iea.org/reports/energy-and-ai"),
    "EIA_EPA_2_2": ("U.S. Energy Information Administration. Electric Power Annual, Table 2.2: Sales and Direct Use of "
                    "Electricity to Ultimate Customers by Sector.",
                    "https://www.eia.gov/electricity/annual/html/epa_02_02.html"),
    "EIA_EPA_1_2": ("U.S. Energy Information Administration. Electric Power Annual, Table 1.2: Net Generation.",
                    "https://www.eia.gov/electricity/annual/html/epa_01_02.html"),
    "EIA2024crypto": ("U.S. Energy Information Administration (2024, Feb 1). Tracking electricity consumption from U.S. "
                      "cryptocurrency mining operations. Today in Energy.",
                      "https://www.eia.gov/todayinenergy/detail.php?id=61364"),
    "EIA_FAQ97": ("U.S. Energy Information Administration. FAQ: How much electricity does an American home use?",
                  "https://www.eia.gov/tools/faqs/faq.php?id=97&t=3"),
    "USGS2018": ("Dieter, C. A., Maupin, M. A., Caldwell, R. R., Harris, M. A., Ivahnenko, T. I., Lovelace, J. K., "
                 "Barber, N. L., & Linsey, K. S. (2018). Estimated use of water in the United States in 2015. "
                 "U.S. Geological Survey Circular 1441.", "https://doi.org/10.3133/cir1441"),
    "GCSAA2022": ("GCSAA (2022). Golf Course Environmental Profile, Phase III, Vol. I: Water Use and Management "
                  "Practices on U.S. Golf Courses (analysis by T. Shaddox & J. B. Unruh).",
                  "https://www.gcsaa.org/docs/default-source/environment/phase-3-water-survey-full-report.pdf"),
    "GCSAA2025": ("GCSAA (2025, Dec 30). Golf courses reduce water usage by 31 percent, according to national survey.",
                  "https://www.gcsaa.org/who-we-are/media/news/2025/12/30/"
                  "golf-courses-reduce-water-usage-by-31-percent-according-to-national-survey"),
    "Lei2025": ("Lei, N., Lu, J., Shehabi, A., & Masanet, E. (2025). The water use of data center workloads: A review "
                "and assessment of key determinants. Resources, Conservation & Recycling (2025), 108310.",
                "https://doi.org/10.1016/j.resconrec.2025.108310"),
    "DCD2022": ("Moss, S. (2022, Dec 19). We now know how much water Google's Oregon data centers use after city drops "
                "lawsuit against journalists. Data Center Dynamics (reporting city records obtained by The Oregonian).",
                "https://www.datacenterdynamics.com/en/news/we-now-know-how-much-water-googles-oregon-data-centers-use-"
                "after-city-drops-lawsuit-against-journalists/"),
    "Macknick2012": ("Macknick, J., Newmark, R., Heath, G., & Hallett, K. C. (2012). Operational water consumption and "
                     "withdrawal factors for electricity generating technologies: a review of existing literature. "
                     "Environmental Research Letters 7: 045802.", "https://doi.org/10.1088/1748-9326/7/4/045802"),
}


# ---------------- arithmetic ----------------

def us_electricity_2023() -> float:
    """Total U.S. end use, TWh: retail sales + direct use."""
    return V["sales_tot_2023"] + V["direct_use_2023"]


def litres_to_bgal_d(litres_per_year: float) -> float:
    return litres_per_year / BGAL_D_TO_L_YR


def facility(avg_mw: float, wue_l_kwh: float, grid_l_kwh: float, pue: float = 1.0) -> dict:
    """One data center drawing `avg_mw` on average (all load: IT + cooling).

    WUE-site is defined per kWh of IT electricity (Green Grid; Lei et al. 2025, §1), so on-site water is
    WUE × total ÷ PUE. pue=1.0 applies WUE to all electricity, which is how LBNL's fleet figures relate
    (66 billion L ÷ 176 TWh = 0.375 L/kWh vs a stated WUE of 0.36), and is the upper bound.
    """
    kwh = avg_mw * 1e3 * HOURS_PER_YEAR
    onsite_l = kwh / pue * wue_l_kwh
    grid_l = kwh * grid_l_kwh
    golf_l = V["golf_af_2020"] / V["golf_facilities_2020"] * ACRE_FT_TO_GAL * GAL_TO_L
    return {
        "gwh": kwh / 1e6,
        "homes": kwh / V["home_kwh_2022"],
        "onsite_mgal": onsite_l / GAL_TO_L / 1e6,
        "grid_mgal": grid_l / GAL_TO_L / 1e6,
        "total_mgal": (onsite_l + grid_l) / GAL_TO_L / 1e6,
        "onsite_golf": onsite_l / golf_l,
        "total_golf": (onsite_l + grid_l) / golf_l,
    }


def national_summary() -> dict:
    us = us_electricity_2023()
    golf_bgal_d = V["golf_af_2024"] * ACRE_FT_TO_GAL / 365.25 / 1e9
    dc_direct = litres_to_bgal_d(V["dcw_2023"])
    dc_indirect_l = V["dc_2023"] * 1e9 * GRID_WATER_L_PER_KWH
    w28_lo = V["dc_2028_low"] * 1e9 * V["wue_2028_low"]
    w28_hi = V["dc_2028_high"] * 1e9 * V["wue_2028_high"]
    return {
        "us_twh_2023": us,
        "dc_share_2023": V["dc_2023"] / us,
        "dc_share_epri_2023": V["dc_2023_epri"] / us,
        "dc_vs_residential": V["dc_2023"] / V["sales_res_2023"],
        "dc_vs_commercial": V["dc_2023"] / V["sales_com_2023"],
        "dc_vs_industrial": V["dc_2023"] / V["sales_ind_2023"],
        "dc_homes_millions": V["dc_2023"] * 1e9 / V["home_kwh_2022"] / 1e6,
        "dc_2028_added_low": V["dc_2028_low"] - V["dc_2023"],
        "dc_2028_added_high": V["dc_2028_high"] - V["dc_2023"],
        "dc_2028_added_share_low": (V["dc_2028_low"] - V["dc_2023"]) / us,
        "dc_2028_added_share_high": (V["dc_2028_high"] - V["dc_2023"]) / us,
        "implied_us_2028_low": V["dc_2028_low"] / 0.067,
        "implied_us_2028_high": V["dc_2028_high"] / 0.120,
        "dc_growth_2014_2023": V["dc_2023"] / V["dc_2014"],
        "dc_cagr_2018_2023": (V["dc_2023"] / V["dc_2018"]) ** (1 / 5) - 1,
        "dc_water_direct_bgal_d": dc_direct,
        "dc_water_direct_bgal_yr": V["dcw_2023"] / GAL_TO_L / 1e9,
        "wue_check": V["dcw_2023"] / (V["dc_2023"] * 1e9),
        "grid_water_l_kwh": GRID_WATER_L_PER_KWH,
        "dc_water_indirect_bgal_d": litres_to_bgal_d(dc_indirect_l),
        "dc_water_total_bgal_d": dc_direct + litres_to_bgal_d(dc_indirect_l),
        "golf_bgal_d": golf_bgal_d,
        "direct_vs_golf": dc_direct / golf_bgal_d,
        "direct_vs_thermo_consume": dc_direct / V["w_thermo_consume"],
        "direct_vs_irr_consume": dc_direct / V["w_irr_consume"],
        "direct_vs_public": dc_direct / V["w_public_withdraw"],
        "total_vs_golf": (dc_direct + litres_to_bgal_d(dc_indirect_l)) / golf_bgal_d,
        "dc_water_2028_direct_low_bl": w28_lo / 1e9,
        "dc_water_2028_direct_high_bl": w28_hi / 1e9,
        "dc_water_2028_direct_high_bgal_d": litres_to_bgal_d(w28_hi),
        "dc_water_2028_indirect_high_bgal_d": litres_to_bgal_d(V["dc_2028_high"] * 1e9 * GRID_WATER_L_PER_KWH),
        "grid_water_with_hydro": GRID_WATER_L_PER_KWH + HYDRO_ADD_L_PER_KWH,
        "dc_water_indirect_hydro_bgal_d": litres_to_bgal_d(V["dc_2023"] * 1e9 * (GRID_WATER_L_PER_KWH + HYDRO_ADD_L_PER_KWH)),
        "dalles_vs_us_dc": V["dalles_2021"] / (V["dcw_2023"] / GAL_TO_L),
        "dalles_golf_courses": V["dalles_2021"] / (V["golf_af_2020"] / V["golf_facilities_2020"] * ACRE_FT_TO_GAL),
        "dc_world_share_us_twh": V["dc_world_2024"] * V["dc_us_share_world_2024"],
    }

# ---------------- worked examples: three states ----------------
# Generation mix: EPA eGRID2023 Summary Tables, Table 4 "State Resource Mix" (data year 2023).
# Retail sales and in-state generation: EIA State Electricity Profiles 2024, Table 1.
STATES = {
    "Iowa": dict(mix=dict(coal=.235, oil=.001, gas=.147, nuclear=0, hydro=.014, biomass=.003, wind=.593, solar=.007),
                 sales_mwh=54_930_422, gen_mwh=70_464_148, dc_share=V["dc_share_ia"]),
    "Arizona": dict(mix=dict(coal=.108, oil=0, gas=.472, nuclear=.282, hydro=.054, biomass=.002, wind=.016, solar=.066),
                    sales_mwh=90_843_288, gen_mwh=116_026_511, dc_share=V["dc_share_az"],
                    reclaimed=("nuclear",)),  # Palo Verde cools with municipal wastewater (APS fact sheet)
    "Virginia": dict(mix=dict(coal=.016, oil=.001, gas=.556, nuclear=.326, hydro=0, biomass=.037, wind=.001, solar=.059),
                     sales_mwh=138_044_772, gen_mwh=102_698_615, dc_share=V["dc_share_va"]),
}
for _st, _d in STATES.items():
    INPUTS.append(Input(f"egrid_{_st.lower()}", sum(_d["mix"].values()), "fraction",
                        f"{_st} 2023 generation mix: " + ", ".join(f"{k} {v:.1%}" for k, v in _d["mix"].items() if v),
                        "eGRID2023", "Summary Tables, Table 4 (sums to ~1; rounding)"))
    INPUTS.append(Input(f"sales_{_st.lower()}_2024", _d["sales_mwh"] / 1e6, "TWh", f"{_st} retail sales, 2024",
                        f"EIA_SEP_{_st}", "Table 1"))
    INPUTS.append(Input(f"gen_{_st.lower()}_2024", _d["gen_mwh"] / 1e6, "TWh", f"{_st} net generation, 2024",
                        f"EIA_SEP_{_st}", "Table 1"))

# Plant-only water per kWh by fuel, assuming cooling towers for all thermal plants (Macknick 2012 medians, the
# upper end for plants with once-through cooling). Oil and biomass are rare in these states; they take the coal value.
FUEL_L_KWH = {
    "coal": V["wf_coal_tower"] * GAL_TO_L / 1000, "oil": V["wf_coal_tower"] * GAL_TO_L / 1000,
    "biomass": V["wf_coal_tower"] * GAL_TO_L / 1000, "gas": V["wf_ngcc_tower"] * GAL_TO_L / 1000,
    "nuclear": V["wf_nuclear_tower"] * GAL_TO_L / 1000, "solar": V["wf_pv"] * GAL_TO_L / 1000,
    "wind": V["wf_wind"] * GAL_TO_L / 1000, "hydro": 0.0,
}

LOCAL = [
    Input("dmww_2023_gal", 20_052_489_000, "gal/yr", "Des Moines Water Works, water produced and distributed, 2023 "
          "(600,000 people)", "DMWW2024", "news release"),
    Input("dmww_avg_mgd", 55, "Mgal/d", "Des Moines Water Works, average demand (\"just under 55\")", "DMWW2024",
          "news release"),
    Input("dmww_summer_mgd_high", 85, "Mgal/d", "Des Moines Water Works, warm-month demand, high (80–85)", "DMWW2024",
          "news release"),
    Input("az_cut_2026", 512_000, "acre-ft", "Arizona's 2026 Colorado River reduction (Level 1 shortage), "
          "\"about 18% of its annual apportionment\"", "USBR2025", "news release, 15 Aug 2025"),
    Input("az_cut_2027", 760_000, "acre-ft", "Arizona's 2027 reduction if Lower Basin sharing agreement is implemented",
          "USBR2026", "news release, 21 Aug 2026"),
    Input("pv_wastewater_gal", 20e9, "gal/yr", "Palo Verde nuclear plant: \"recycles more than 20 billion gallons of "
          "wastewater annually\" for cooling; only U.S. nuclear plant not on a body of water", "APS_PV", "fact sheet"),
    Input("pv_gen_mwh", 32e6, "MWh/yr", "Palo Verde generation (\"more than 32 million megawatt-hours annually\")",
          "APS_PV", "fact sheet"),
    Input("phx_colorado_share", 0.40, "fraction", "Share of Phoenix drinking water from the Colorado River",
          "PHX2026", "news release, 31 Jul 2026"),
]
INPUTS.extend(LOCAL)
V.update({i.key: i.value for i in LOCAL})

REFERENCES.update({
    "eGRID2023": ("U.S. EPA (2025). eGRID2023 Summary Tables, Table 4: State Resource Mix.",
                  "https://www.epa.gov/system/files/documents/2025-06/summary_tables_rev2.pdf"),
    "EIA_SEP_Iowa": ("U.S. EIA. Iowa Electricity Profile 2024, Table 1.", "https://www.eia.gov/electricity/state/iowa/"),
    "EIA_SEP_Arizona": ("U.S. EIA. Arizona Electricity Profile 2024, Table 1.",
                        "https://www.eia.gov/electricity/state/arizona/"),
    "EIA_SEP_Virginia": ("U.S. EIA. Virginia Electricity Profile 2024, Table 1.",
                         "https://www.eia.gov/electricity/state/virginia/"),
    "DMWW2024": ("Des Moines Water Works (2024). Des Moines Water Works Produces and Distributes Record 20 Billion "
                 "Gallons. News release.", "https://dmww.com/news_detail_T37_R395.php"),
    "USBR2025": ("U.S. Bureau of Reclamation (2025, Aug 15). Reclamation announces 2026 operating conditions for Lake "
                 "Powell and Lake Mead. News release.", "https://www.usbr.gov/newsroom/news-release/5211"),
    "USBR2026": ("U.S. Department of the Interior / Bureau of Reclamation (2026, Aug 21). Interior Department Finalizes "
                 "Plans for 2027-2028 Colorado River Operations. News release.",
                 "https://www.usbr.gov/newsroom/news-release/5392"),
    "APS_PV": ("Arizona Public Service. Palo Verde Generating Station fact sheet (CS#1803070).",
               "https://www.aps.com/-/media/APS/APSCOM-PDFs/About/Our-Company/Energy-Resources/PV_FactSheet.pdf"),
    "PHX2026": ("City of Phoenix (2026, Jul 31). Phoenix Prepared as Federal Framework Outlines Potential Cuts to "
                "Arizona's Colorado River Supply. News release.",
                "https://www.phoenix.gov/newsroom/water-services-news/"
                "phoenix-prepared-as-federal-framework-outlines-potential-cuts-to.html"),
})

AF_TO_L = ACRE_FT_TO_GAL * GAL_TO_L


def state_grid_water(state: str, hydro: bool = False, fresh_only: bool = False) -> float:
    """L/kWh for a state's 2023 generation mix (plant-only, cooling towers; hydro reservoirs optional).

    fresh_only drops plants that cool with reclaimed wastewater (Palo Verde in Arizona)."""
    mix = STATES[state]["mix"]
    skip = STATES[state].get("reclaimed", ()) if fresh_only else ()
    w = sum(share * FUEL_L_KWH[f] for f, share in mix.items() if f not in skip)
    return w + (mix["hydro"] * V["wcf_hydro"] if hydro else 0.0)


def state_case(state: str, avg_mw: float = 100, wue: float = 0.36, pue: float = 1.0) -> dict:
    """One facility and the state's whole data center fleet, in one state."""
    d = STATES[state]
    grid = state_grid_water(state)
    f = facility(avg_mw, wue, grid, pue)
    fleet_kwh = d["dc_share"] * d["sales_mwh"] * 1e3      # EPRI 2023 share × EIA 2024 sales (approximate)
    fleet_onsite_l = fleet_kwh / pue * wue
    fleet_grid_l = fleet_kwh * grid
    return {
        "grid_l_kwh": grid,
        "grid_l_kwh_hydro": state_grid_water(state, hydro=True),
        "grid_l_kwh_fresh": state_grid_water(state, fresh_only=True),
        "facility_grid_fresh_af": f["gwh"] * 1e6 * state_grid_water(state, fresh_only=True) / AF_TO_L,
        "low_water_share": d["mix"]["wind"] + d["mix"]["solar"],
        "facility_share_of_sales": f["gwh"] * 1e3 / d["sales_mwh"],
        "facility_onsite_af": f["onsite_mgal"] * 1e6 / ACRE_FT_TO_GAL,
        "facility_grid_af": f["grid_mgal"] * 1e6 / ACRE_FT_TO_GAL,
        "facility_total_af": f["total_mgal"] * 1e6 / ACRE_FT_TO_GAL,
        "facility_onsite_mgal": f["onsite_mgal"],
        "facility_total_mgal": f["total_mgal"],
        "facility_onsite_mgd": f["onsite_mgal"] / 365.25,
        "fleet_twh": fleet_kwh / 1e9,
        "fleet_onsite_af": fleet_onsite_l / AF_TO_L,
        "fleet_grid_af": fleet_grid_l / AF_TO_L,
        "fleet_total_af": (fleet_onsite_l + fleet_grid_l) / AF_TO_L,
        "net_import_twh": (d["sales_mwh"] - d["gen_mwh"]) / 1e6,
    }

# ---------------- carbon, evapotranspiration and a warming climate ----------------
CLIMATE = [
    Input("co2_us_lb_mwh", 767.2, "lb CO2/MWh", "U.S. total output CO2 rate, 2023", "eGRID2023", "Table 3"),
    Input("co2_ia_lb_mwh", 630.2, "lb CO2/MWh", "Iowa total output CO2 rate, 2023", "eGRID2023", "Table 3"),
    Input("co2_az_lb_mwh", 686.7, "lb CO2/MWh", "Arizona total output CO2 rate, 2023", "eGRID2023", "Table 3"),
    Input("co2_va_lb_mwh", 536.9, "lb CO2/MWh", "Virginia total output CO2 rate, 2023", "eGRID2023", "Table 3"),
    Input("co2_us_eia_lb_kwh", 0.81, "lb CO2/kWh", "U.S. average CO2 per kWh generated, 2023 (1,532 MMmt / 4,183 TWh)",
          "EIA_FAQ74", "FAQ answer"),
    Input("co2_power_2023", 1425, "Mt CO2", "U.S. electric power sector CO2, 2023", "EIA2024co2", "Today in Energy"),
    Input("co2_us_total_2025", 4904, "Mt CO2", "U.S. energy-related CO2, 2025 (preliminary)", "EIA_FAQ75", "FAQ answer"),
    Input("co2_res_2025", 886, "Mt CO2", "U.S. residential sector CO2 incl. electricity, 2025 (preliminary)",
          "EIA_FAQ75", "FAQ answer"),
    # Golf water by agronomic region, 2020 medians (GCSAA 2022, Table 2): the golf-course unit depends on ET.
    Input("golf_med_us", 66.3, "acre-ft/facility", "Median applied water per golf facility, U.S., 2020", "GCSAA2022", "Table 2"),
    Input("golf_med_sw", 375.7, "acre-ft/facility", "Median per facility, Southwest region", "GCSAA2022", "Table 2"),
    Input("golf_med_nc", 40.5, "acre-ft/facility", "Median per facility, North Central region", "GCSAA2022", "Table 2"),
    Input("golf_med_ne", 29.0, "acre-ft/facility", "Median per facility, Northeast region", "GCSAA2022", "Table 2"),
    Input("golf_acre_sw", 4.18, "acre-ft/acre", "Median applied water per irrigated acre, Southwest", "GCSAA2022", "Table 2"),
    Input("golf_acre_ne", 0.64, "acre-ft/acre", "Median per irrigated acre, Northeast", "GCSAA2022", "Table 2"),
    Input("golf_acre_nc", 0.77, "acre-ft/acre", "Median per irrigated acre, North Central", "GCSAA2022", "Table 2"),
    Input("golf_irr_acres_sw", 91.4, "acres", "Median irrigated acres per facility, Southwest", "GCSAA2022", "regional sections"),
    # Warming
    Input("eto_rise_low_mm", 135, "mm", "Rise in reference ET, Rio Grande region, 1980–2020, low", "Albano2022", "Abstract"),
    Input("eto_rise_high_mm", 235, "mm", "Rise in reference ET, Rio Grande region, 1980–2020, high", "Albano2022", "Abstract"),
    Input("eto_temp_share", 0.57, "fraction", "Share of observed ETo trends contributed by temperature (average)",
          "Albano2022", "Abstract"),
    Input("colorado_per_degC", 0.093, "fraction/°C", "Loss of mean annual Colorado River flow per °C of warming",
          "MillyDunne2020", "Abstract"),
    Input("thermo_summer_cap_low", 0.044, "fraction", "Summer-average U.S. thermoelectric capacity loss, 2031–2060, low",
          "vanVliet2012", "Abstract"),
    Input("thermo_summer_cap_high", 0.16, "fraction", "Summer-average U.S. thermoelectric capacity loss, 2031–2060, high",
          "vanVliet2012", "Abstract"),
]
INPUTS.extend(CLIMATE)
V.update({i.key: i.value for i in CLIMATE})
STATES["Iowa"]["co2"], STATES["Arizona"]["co2"], STATES["Virginia"]["co2"] = (
    V["co2_ia_lb_mwh"], V["co2_az_lb_mwh"], V["co2_va_lb_mwh"])
# GCSAA does not publish its state-to-region list in the sources read. Arizona -> Southwest is inferred from GCSAA
# placing the Sonoran Desert there; Iowa -> North Central from GCSAA placing Nebraska and Michigan there. Virginia's
# region could not be confirmed, so it uses the U.S. median.
STATES["Iowa"]["golf"], STATES["Arizona"]["golf"], STATES["Virginia"]["golf"] = (
    V["golf_med_nc"], V["golf_med_sw"], V["golf_med_us"])
STATES["Iowa"]["golf_region"], STATES["Arizona"]["golf_region"], STATES["Virginia"]["golf_region"] = (
    "North Central (inferred)", "Southwest (inferred)", "U.S. median")

REFERENCES.update({
    "EIA_FAQ74": ("U.S. EIA. FAQ: How much carbon dioxide is produced per kilowatthour of U.S. electricity generation?",
                  "https://www.eia.gov/tools/faqs/faq.php?id=74&t=11"),
    "EIA_FAQ75": ("U.S. EIA. FAQ: What are U.S. energy-related carbon dioxide emissions by source and sector?",
                  "https://www.eia.gov/tools/faqs/faq.php?id=75&t=11"),
    "EIA2024co2": ("U.S. EIA (2024, Apr 29). U.S. energy-related CO2 emissions decreased by 3% in 2023. Today in Energy.",
                   "https://www.eia.gov/todayinenergy/detail.php?id=61928"),
    "Albano2022": ("Albano, C. M., Abatzoglou, J. T., McEvoy, D. J., Huntington, J. L., Morton, C. G., Dettinger, M. D., "
                   "& Ott, T. J. (2022). A multidataset assessment of climatic drivers and uncertainties of recent trends "
                   "in evaporative demand across the continental United States. J. Hydrometeorology 23(4): 505–519.",
                   "https://doi.org/10.1175/JHM-D-21-0163.1"),
    "MillyDunne2020": ("Milly, P. C. D., & Dunne, K. A. (2020). Colorado River flow dwindles as warming-driven loss of "
                       "reflective snow energizes evaporation. Science 367: 1252–1255.",
                       "https://doi.org/10.1126/science.aay9187"),
    "vanVliet2012": ("van Vliet, M. T. H., Yearsley, J. R., Ludwig, F., Vögele, S., Lettenmaier, D. P., & Kabat, P. (2012). "
                     "Vulnerability of US and European electricity supply to climate change. Nature Climate Change 2: "
                     "676–681.", "https://doi.org/10.1038/nclimate1546"),
})

LB_TO_T = 0.45359237e-3  # metric tonnes per pound
MM_TO_FT = 1 / 304.8


def co2_tonnes(mwh: float, lb_per_mwh: float) -> float:
    return mwh * lb_per_mwh * LB_TO_T


def climate_summary(avg_mw: float = 100, wue: float = 0.36, pue: float = 1.0) -> dict:
    dc_mwh = V["dc_2023"] * 1e6
    fac_mwh = avg_mw * HOURS_PER_YEAR
    onsite_af = facility(avg_mw, wue, 0.0, pue)["onsite_mgal"] * 1e6 / ACRE_FT_TO_GAL
    # Extra reference ET on one Southwest course, if irrigation tracked ETo one-for-one (upper bound)
    et_lo = V["eto_rise_low_mm"] * MM_TO_FT * V["golf_irr_acres_sw"]
    et_hi = V["eto_rise_high_mm"] * MM_TO_FT * V["golf_irr_acres_sw"]
    out = {
        "dc_co2_mt_egrid": co2_tonnes(dc_mwh, V["co2_us_lb_mwh"]) / 1e6,
        "dc_co2_mt_eia": dc_mwh * 1e3 * V["co2_us_eia_lb_kwh"] * LB_TO_T / 1e6,
        "fac_co2_us_kt": co2_tonnes(fac_mwh, V["co2_us_lb_mwh"]) / 1e3,
        "onsite_af": onsite_af,
        "sw_course_et_rise_af_low": et_lo, "sw_course_et_rise_af_high": et_hi,
        "sw_course_et_rise_share_low": et_lo / V["golf_med_sw"], "sw_course_et_rise_share_high": et_hi / V["golf_med_sw"],
        "golf_sw_vs_ne_per_acre": V["golf_acre_sw"] / V["golf_acre_ne"],
        "colorado_loss_1c": V["colorado_per_degC"], "colorado_loss_2c": 1 - (1 - V["colorado_per_degC"]) ** 2,
    }
    out["dc_co2_share_power"] = out["dc_co2_mt_egrid"] / V["co2_power_2023"]
    out["dc_co2_share_total"] = out["dc_co2_mt_egrid"] / V["co2_us_total_2025"]
    for stn, d in STATES.items():
        out[f"fac_co2_{stn}_kt"] = co2_tonnes(fac_mwh, d["co2"]) / 1e3
        out[f"fac_golf_{stn}"] = onsite_af / d["golf"]
    return out


if __name__ == "__main__":
    for k, v in national_summary().items():
        print(f"{k:36s} {v:,.4g}")
