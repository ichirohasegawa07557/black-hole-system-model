from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Black Hole System Model Lab", layout="wide")
st.title("Black Hole System Model Lab")

st.write("This project first creates the black hole model itself, then runs orbit and accretion-disk simulations based on that model.")

results = Path("results")
if not results.exists():
    st.warning("Run `python scripts/run_all.py` first.")
    st.stop()

for image_name in [
    "black_hole_model.png",
    "black_hole_potential.png",
    "single_orbit_path.png",
    "single_orbit_timeseries.png",
    "orbit_gallery.png",
    "accretion_disk_final.png",
    "c_orbit_path.png",
    "c_orbit_timeseries.png",
]:
    p = results / image_name
    if p.exists():
        st.subheader(image_name)
        st.image(str(p), use_container_width=True)

for gif_name in ["single_orbit.gif", "accretion_disk.gif"]:
    p = results / gif_name
    if p.exists():
        st.subheader(gif_name)
        st.image(str(p), use_container_width=True)

for csv_name in [
    "black_hole_parameters.csv",
    "orbit_summary.csv",
    "single_orbit.csv",
    "accretion_disk_particles.csv",
    "c_orbit.csv",
]:
    p = results / csv_name
    if p.exists():
        st.subheader(csv_name)
        st.dataframe(pd.read_csv(p).head(30), use_container_width=True)
