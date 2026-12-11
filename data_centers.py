"""Power page 2: electricity and water used by U.S. data centers, next to other uses.

All inputs and arithmetic live in power_core/datacenters.py.
"""
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

import dougalien_brand as brand
from power_core import datacenters as DC

V = DC.V
S = DC.national_summary()


def f(n: float, d: int = 0) -> str:
    return f"{n:,.{d}f}"


def p(x: float) -> str:
    return f"{x * 100:.1f}%" if x >= 0.01 else f"{x * 100:.2f}%"


brand.page_header(
    "Data centers: power and water",
    "How much electricity and water do U.S. data centers use now, how much might they use soon, and how does "
    "that compare with homes, farms, power plants and golf courses? Every number has a source you can check.",
)

# ---------------------------------------------------------------- 1. electricity
st.header("1. Electricity: now and next")
c1, c2, c3 = st.columns(3)
c1.metric("Data centers, 2023 (TWh)", f"{V['dc_2023']:.0f}")
c2.metric("Projected 2028 (TWh)", f"{V['dc_2028_low']:.0f}–{V['dc_2028_high']:.0f}")
c3.metric("Homes' worth, 2023", f"{S['dc_homes_millions']:.1f} M")
st.caption(f"2023 is {p(S['dc_share_2023'])} of U.S. electricity use; 2028 is 6.7–12% (Shehabi et al. 2024). "
           "Homes' worth uses the 2022 average of 10,791 kWh per home (EIA).")

hist = go.Figure()
years = [2014, 2018, 2023]
hist.add_trace(go.Scatter(x=years, y=[V["dc_2014"], V["dc_2018"], V["dc_2023"]], mode="lines+markers+text",
                          text=[f"{v:.0f}" for v in (V["dc_2014"], V["dc_2018"], V["dc_2023"])],
                          textposition="top left", line_color=brand.SLATE, name="Estimated (LBNL 2024)"))
hist.add_trace(go.Scatter(x=[2023, 2028, 2028, 2023], y=[V["dc_2023"], V["dc_2028_high"], V["dc_2028_low"], V["dc_2023"]],
                          fill="toself", mode="lines", line_color=brand.RUST, fillcolor="rgba(180,83,42,0.18)",
                          name="Projected range (LBNL 2024)"))
hist.update_layout(height=340, margin=dict(l=10, r=20, t=10, b=30), yaxis_title="TWh per year",
                   legend=dict(orientation="h", y=-0.2))
st.plotly_chart(hist, width="stretch")
st.caption(f"Data centers are not new. LBNL's 2016 report found use nearly doubled in 2000–2005 (+90%), "
           f"grew 24% in 2005–2010 and about 4% in 2010–2014, as efficiency gains offset growth. "
           f"From 2018 to 2023 it grew about {S['dc_cagr_2018_2023']:.0%} a year. "
           f"EPRI's independent estimate for 2023 is lower: {V['dc_2023_epri']:.0f} TWh.")

sectors = [
    ("Residential (all homes)", V["sales_res_2023"]),
    ("Commercial", V["sales_com_2023"]),
    ("Industrial", V["sales_ind_2023"]),
    ("Data centers, 2028 high", V["dc_2028_high"]),
    ("Data centers, 2028 low", V["dc_2028_low"]),
    ("Data centers, 2023", V["dc_2023"]),
    ("Bitcoin mining, 2023 (EIA range midpoint)", (V["crypto_low_2023"] + V["crypto_high_2023"]) / 2),
]
bar = go.Figure(go.Bar(
    y=[n for n, _ in sectors], x=[v for _, v in sectors], orientation="h",
    marker_color=[brand.RUST if n.startswith("Data") else brand.SLATE for n, _ in sectors],
    text=[f"{v:,.0f} TWh" for _, v in sectors], textposition="outside", cliponaxis=False,
    hovertemplate="%{y}: %{text}<extra></extra>",
))
bar.update_layout(height=360, margin=dict(l=10, r=60, t=10, b=30), xaxis_title="TWh per year",
                  yaxis=dict(autorange="reversed"), showlegend=False)
st.plotly_chart(bar, width="stretch")
st.caption(f"Sectors are 2023 retail sales (EIA Table 2.2); EIA reports data centers inside commercial and industrial sales. U.S. total, retail plus direct use, was "
           f"{S['us_twh_2023']:,.0f} TWh. Data centers in 2023 used about {p(S['dc_vs_residential'])} as much as all homes. "
           f"The 2028 projection adds {S['dc_2028_added_low']:.0f}–{S['dc_2028_added_high']:.0f} TWh, equal to "
           f"{p(S['dc_2028_added_share_low'])}–{p(S['dc_2028_added_share_high'])} of 2023 U.S. use.")

# ---------------------------------------------------------------- 2. location
st.header("2. Location matters: share of each state's electricity")
states = [("Virginia", "va"), ("North Dakota", "nd"), ("Nebraska", "ne"), ("Iowa", "ia"), ("Oregon", "or"),
          ("Arizona", "az"), ("Texas", "tx"), ("California", "ca")]
sfig = go.Figure(go.Bar(
    y=[n for n, _ in states], x=[V[f"dc_share_{k}"] * 100 for _, k in states], orientation="h",
    marker_color=brand.SLATE, text=[f"{V[f'dc_share_{k}'] * 100:.1f}%" for _, k in states],
    textposition="outside", cliponaxis=False, hovertemplate="%{y}: %{text}<extra></extra>",
))
sfig.add_vline(x=S["dc_share_2023"] * 100, line_color=brand.RUST, line_dash="dot")
sfig.add_annotation(x=S["dc_share_2023"] * 100, y=1.0, yref="paper", yanchor="bottom", xanchor="left", showarrow=False,
                    text=f"U.S. average {p(S['dc_share_2023'])}", font=dict(color=brand.RUST))
sfig.update_layout(height=340, margin=dict(l=10, r=50, t=30, b=30), xaxis_title="% of state electricity, 2023",
                   yaxis=dict(autorange="reversed"), showlegend=False)
st.plotly_chart(sfig, width="stretch")
st.caption("EPRI (2024), Table 2. A national average of about 4% hides places where data centers are a quarter of all "
           "electricity use, and many states where they are a few percent.")
st.info(f"**Water is local too.** Google's data centers in The Dalles, Oregon, used {V['dalles_2021'] / 1e6:.0f} million "
        f"gallons in 2021, {V['dalles_share']:.0%} of the city's water (city records reported by The Oregonian; "
        f"cited by Lei et al. 2025). That is only {p(S['dalles_vs_us_dc'])} of all U.S. data center on-site water in 2023, "
        f"and about {S['dalles_golf_courses']:.0f} average golf courses, but it is large for one small city.")

# ---------------------------------------------------------------- 3. water nationally
st.header("3. Water: the national picture")
st.markdown(
    "Water numbers come in two kinds. **Withdrawal** is water taken from a river or aquifer, much of it returned. "
    "**Consumption** is water that evaporates or is otherwise not returned. Compare like with like."
)
golf_bgal_d = S["golf_bgal_d"]
water = [
    ("Irrigation, consumed (2015)", V["w_irr_consume"], "consumed"),
    ("Public supply, withdrawn (2015)", V["w_public_withdraw"], "withdrawn"),
    ("Industry, self-supplied, withdrawn (2015)", V["w_industrial_withdraw"], "withdrawn"),
    ("Thermoelectric power plants, consumed (2015)", V["w_thermo_consume"], "consumed"),
    ("Livestock, withdrawn (2015)", V["w_livestock_withdraw"], "withdrawn"),
    ("Golf courses, applied (2024)", golf_bgal_d, "applied"),
    ("Data centers, 2028 on-site, high (derived)", S["dc_water_2028_direct_high_bgal_d"], "consumed"),
    ("Data centers, power plants serving them (2023, derived)", S["dc_water_indirect_bgal_d"], "consumed"),
    ("Data centers, on-site (2023)", S["dc_water_direct_bgal_d"], "consumed"),
]
colors = {"consumed": brand.RUST, "withdrawn": brand.SLATE, "applied": brand.SAND}
wfig = go.Figure(go.Bar(
    y=[n for n, _, _ in water], x=[v for _, v, _ in water], orientation="h",
    marker_color=[colors[k] for _, _, k in water],
    text=[f"{v:,.3g} Bgal/d" for _, v, _ in water], textposition="outside", cliponaxis=False,
    hovertemplate="%{y}: %{text}<extra></extra>",
))
wfig.update_xaxes(type="log", title="Billion gallons per day (log scale)")
wfig.update_layout(height=430, margin=dict(l=10, r=70, t=10, b=40), yaxis=dict(autorange="reversed"), showlegend=False)
st.plotly_chart(wfig, width="stretch")
st.caption(
    f"Rust = consumed, slate = withdrawn, sand = applied to turf. Data centers consumed about "
    f"{S['dc_water_direct_bgal_yr']:.1f} billion gallons on site in 2023 (LBNL 2024: 66 billion liters), "
    f"{p(S['direct_vs_golf'])} of what U.S. golf courses applied in 2024 and {p(S['direct_vs_thermo_consume'])} of what "
    f"thermoelectric power plants consumed in 2015. The power-plant water for data centers uses "
    f"{S['grid_water_l_kwh']:.2f} L per kWh, the 2015 U.S. thermoelectric consumption divided by all 2015 generation "
    "(hydropower reservoir evaporation excluded). The 2028 on-site value is LBNL's projected WUE (0.48 L/kWh) times "
    "the high 2028 electricity estimate. National water data are for 2015, the latest USGS national compilation."
)

# ---------------------------------------------------------------- 4. one facility
st.header("4. One data center in your town")
st.markdown("Pick a size, a cooling choice and the kind of power plants that serve it.")
mw = st.slider("Average electricity draw (MW, IT plus cooling)", 10, 1000, 100, step=10)
cooling = st.selectbox("On-site cooling (water use effectiveness, liters per kWh)", [
    "U.S. average, 2023 (0.36)", "Projected U.S. average after 2023 (0.48)",
    "Efficient hyperscale, reported (0.2)", "Closed-loop or dry cooling (0)", "Custom…",
])
wue = {"U.S. average, 2023 (0.36)": V["wue_2023"], "Projected U.S. average after 2023 (0.48)": V["wue_2028_high"],
       "Efficient hyperscale, reported (0.2)": V["wue_hyperscale_median"], "Closed-loop or dry cooling (0)": 0.0}.get(cooling)
if wue is None:
    wue = st.number_input("WUE (L/kWh)", 0.0, 5.0, 0.36, step=0.05)
grid = st.selectbox("Power plants serving it", list(DC.GRID_PRESETS))
pue = st.slider("PUE (total electricity ÷ IT electricity)", 1.0, 2.0, 1.0, step=0.05,
                help="WUE is defined per kWh of IT electricity, so on-site water = WUE × total ÷ PUE. "
                     "1.0 applies WUE to all electricity, which matches LBNL's national totals and is the upper bound.")
r = DC.facility(mw, wue, DC.GRID_PRESETS[grid], pue)

c1, c2, c3 = st.columns(3)
c1.metric("Electricity (GWh/yr)", f"{r['gwh']:,.0f}")
c2.metric("Water on site (M gal/yr)", f"{r['onsite_mgal']:,.0f}")
c3.metric("Incl. power plants (M gal/yr)", f"{r['total_mgal']:,.0f}")
st.markdown(f"That is the electricity of about **{r['homes']:,.0f} homes**. On-site water equals about "
            f"**{r['onsite_golf']:.1f} average golf courses**; counting the power plants, about "
            f"**{r['total_golf']:.1f}**.")
st.caption("A golf course here is the 2020 U.S. average: 1,686,269 acre-feet over 14,145 facilities, about "
           f"{V['golf_af_2020'] / V['golf_facilities_2020']:.0f} acre-feet each (GCSAA 2022). Power-plant water per MWh is the "
           "median from Macknick et al. (2012), or the life-cycle value from Lei et al. (2025) where named. Whether this much water matters depends on the local supply: the same "
           "volume is small beside a large river and large in a stressed desert basin.")

st.header("5. Same facility, three places")
st.markdown("The facility from step 4 (with the WUE and PUE chosen there), placed in central Iowa, the Phoenix area "
            "and northern Virginia. Each state's power plants are its 2023 in-state mix (EPA eGRID); thermal plants "
            "are assumed to use cooling towers.")
cases = {stn: DC.state_case(stn, mw, wue, pue) for stn in DC.STATES}
clim = DC.climate_summary(mw, wue, pue)
st.dataframe(pd.DataFrame({
    "": ["Data centers' share of state electricity (2023)", "This facility's share of state retail sales (2024)",
         "Wind + solar share of in-state generation", "Power-plant water, L/kWh",
         "Power-plant water, freshwater only, L/kWh", "On-site water, acre-feet/yr",
         "Total water incl. power plants, acre-feet/yr", "State's data centers, total water, acre-feet/yr (approx.)",
         "On-site water in local golf courses (regional median)", "CO₂ from its electricity, thousand tonnes/yr"],
    **{stn: [f"{DC.STATES[stn]['dc_share']:.1%}", f"{c['facility_share_of_sales']:.2%}", f"{c['low_water_share']:.0%}",
             f"{c['grid_l_kwh']:.2f}", f"{c['grid_l_kwh_fresh']:.2f}", f"{c['facility_onsite_af']:,.0f}",
             f"{c['facility_total_af']:,.0f}", f"{c['fleet_total_af']:,.0f}",
             f"{clim[f'fac_golf_{stn}']:.1f} ({DC.STATES[stn]['golf_region']})",
             f"{clim[f'fac_co2_{stn}_kt']:,.0f}"] for stn, c in cases.items()},
}), hide_index=True, width="stretch")
ia, az = cases["Iowa"], cases["Arizona"]
st.markdown(
    f"**Central Iowa (lower water stress).** On-site water is about {ia['facility_onsite_mgd']:.2f} million gallons a "
    f"day, {ia['facility_onsite_mgal'] * 1e6 / V['dmww_2023_gal']:.1%} of what Des Moines Water Works delivered in 2023 "
    f"(about 55 million gallons a day on average, 80–85 on warm days). Its electricity is "
    f"{ia['facility_share_of_sales']:.1%} of Iowa's retail sales, in a state where data centers already use "
    f"{DC.STATES['Iowa']['dc_share']:.0%} of the electricity, so power is the larger local question here.\n\n"
    f"**Phoenix area (higher water stress).** The same facility uses the same water on site, "
    f"{az['facility_onsite_af']:,.0f} acre-feet a year, but in a basin under a declared shortage: Arizona's Colorado River "
    f"supply is cut by {V['az_cut_2026']:,.0f} acre-feet in 2026 (about 18% of its apportionment), and Phoenix gets about "
    f"{V['phx_colorado_share']:.0%} of its drinking water from the Colorado. Arizona's data centers as a whole use roughly "
    f"{az['fleet_total_af']:,.0f} acre-feet a year including power plants, about {az['fleet_total_af'] / V['az_cut_2026']:.1%} "
    f"of that one-year cut. Palo Verde, the state's nuclear plant, cools with treated wastewater, so the freshwater "
    f"power-plant figure is {az['grid_l_kwh_fresh']:.2f} L/kWh, not {az['grid_l_kwh']:.2f}.\n\n"
    f"**Northern Virginia (power stress).** Data centers use {DC.STATES['Virginia']['dc_share']:.0%} of Virginia's "
    f"electricity, and the state sold about {cases['Virginia']['net_import_twh']:.0f} TWh more than it generated in 2024, "
    "so much of the power, and the power plants' water, comes from other states.")
st.caption("Hot, dry climates tend to raise WUE (Lei et al. 2025, §3.3), so the same design would likely use more water "
           "on site in Phoenix than in Iowa. State fleet totals multiply EPRI's 2023 share by EIA's 2024 sales and are "
           "approximate.")

st.header("6. Evapotranspiration, carbon and a warming climate")
st.markdown(
    f"**The golf-course unit depends on evapotranspiration (ET).** Turf needs irrigation to replace the water it "
    f"evaporates and transpires, so a golf course in a hot, dry place uses far more. In 2020 the median Southwest course "
    f"applied {V['golf_acre_sw']} acre-feet per irrigated acre, {clim['golf_sw_vs_ne_per_acre']:.1f} times the Northeast's "
    f"{V['golf_acre_ne']} (GCSAA 2022, Table 2). That is why the facility above is worth "
    f"{clim['fac_golf_Iowa']:.1f} local golf courses in Iowa but {clim['fac_golf_Arizona']:.1f} in Arizona. "
    "A data center's on-site water is the same physics: evaporative cooling consumes water by evaporating it.\n\n"
    f"**Warming raises ET.** Reference ET in the Rio Grande region rose {V['eto_rise_low_mm']}–{V['eto_rise_high_mm']} mm "
    f"from 1980 to 2020, and temperature drove {V['eto_temp_share']:.0%} of ET trends on average (Albano et al. 2022). "
    f"If a median Southwest course ({V['golf_irr_acres_sw']} irrigated acres) had to replace all of that, it would need "
    f"{clim['sw_course_et_rise_af_low']:.0f}–{clim['sw_course_et_rise_af_high']:.0f} more acre-feet a year, "
    f"{clim['sw_course_et_rise_share_low']:.0%}–{clim['sw_course_et_rise_share_high']:.0%} of its use (an upper bound). "
    "Warmer air also pushes data center cooling toward higher WUE and PUE (Lei et al. 2025).\n\n"
    f"**Warming shrinks supply.** Colorado River flow falls about {V['colorado_per_degC']:.1%} for each °C of warming, "
    f"mostly through more evaporation as reflective snow disappears (Milly & Dunne 2020): {clim['colorado_loss_2c']:.0%} at 2 °C.\n\n"
    f"**Warming strains power plants.** Warmer rivers and lower summer flows are projected to cut the summer-average capacity of U.S. "
    f"thermoelectric plants by {V['thermo_summer_cap_low']:.1%}–{V['thermo_summer_cap_high']:.0%} in 2031–2060 "
    "(van Vliet et al. 2012).\n\n"
    f"**Carbon.** At the 2023 U.S. average of {V['co2_us_lb_mwh']} lb CO₂/MWh (eGRID), U.S. data centers' 176 TWh caused about "
    f"{clim['dc_co2_mt_egrid']:.0f} million tonnes of CO₂, {clim['dc_co2_share_power']:.1%} of the power sector's 2023 "
    f"emissions and about {clim['dc_co2_share_total']:.1%} of U.S. energy CO₂ (2025 total). The facility above would emit "
    f"{clim['fac_co2_Virginia_kt']:,.0f}–{clim['fac_co2_Arizona_kt']:,.0f} thousand tonnes a year depending on the state; "
    "a wind- or solar-matched supply would cut that toward zero. Those emissions add to the warming that drives the "
    "ET and supply changes above.")
st.caption("ET figures are for the Rio Grande region and Southwest golf; other regions saw smaller or uncertain changes. "
           "Golf-region assignments for Iowa and Arizona are inferred; Virginia uses the U.S. median course.")

with st.expander("Every input, with its source"):
    st.dataframe(pd.DataFrame([{
        "Input": i.what, "Value": f"{i.value:,.4g}", "Unit": i.unit, "Source": i.source, "Where": i.where,
        "Derived": "yes" if i.derived else "",
    } for i in DC.INPUTS]), hide_index=True, width="stretch")

st.header("What this page leaves out")
st.markdown(
    "- **Carbon beyond electricity.** Emissions from building the facility and making chips are not counted.\n"
    "- **Water stress.** The volumes are national or per-facility. Whether a volume matters depends on the local basin.\n"
    "- **Manufacturing.** Chip fabrication and building construction use water and energy not counted here.\n"
    f"- **Hydropower evaporation** is left out of the U.S. average power-plant figure. Counting it at Lei et al.'s "
    f"6.8 L/kWh adds {V['grid_water_hydro_add']:.2f} L/kWh (pick that option in step 4).\n"
    "- **Upstream water** (mining and processing fuel) is left out of the plant-only values; Lei et al. (2025) include it.\n"
    "- **Year mismatch.** National water use is from 2015; data center figures are for 2023."
)
st.header("Sources")
st.markdown("\n".join(f"- **{k}**: {t} [{u.split('//')[1][:60]}]({u})" for k, (t, u) in DC.REFERENCES.items()))
