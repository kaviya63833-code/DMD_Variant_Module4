import streamlit as st
import pandas as pd
import os

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="DMD Variant Database",
    page_icon="🧬",
    layout="wide"
)

# --------------------------------------------------
# TITLE
# --------------------------------------------------

st.title("🧬 DMD Variant Database")
st.subheader(
    "BioPerl-Based Rare Disease Variant Database for "
    "Duchenne Muscular Dystrophy"
)

st.write(
    "Module 4 provides a web-based interface for searching, "
    "analyzing, prioritizing and downloading DMD genetic variants."
)

st.divider()

# --------------------------------------------------
# DATA LOADING FUNCTION
# --------------------------------------------------

def load_data(filename):
    possible_paths = [
        filename,
        os.path.join("data", filename),
        os.path.join("data", "module2", filename),
        os.path.join("data", "module3", filename),
        os.path.join("data", "module4", filename)
    ]

    for path in possible_paths:
        if os.path.exists(path):
            try:
                return pd.read_csv(path)
            except Exception:
                return None

    return None


# --------------------------------------------------
# LOAD DATASETS
# --------------------------------------------------

variants = load_data("dmd_variants_clean.csv")
prioritized = load_data("dmd_variants_prioritized.csv")
functional = load_data("dmd_functional_analysis.csv")
high_priority = load_data("dmd_high_priority_variants.csv")
annotation = load_data("dmd_variant_annotation.csv")


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("🧬 DMD Variant Database")

page = st.sidebar.radio(
    "Select Module 4 Feature",
    [
        "🏠 Home",
        "🔎 Variant Search",
        "📊 Variant Statistics",
        "🧬 Functional Analysis",
        "⭐ High-Priority Variants",
        "📥 Download Results"
    ]
)


# ==================================================
# HOME
# ==================================================

if page == "🏠 Home":

    st.header("Welcome to the DMD Variant Database")

    st.markdown("""
    ### Project Overview

    This application provides an integrated web interface for
    Duchenne Muscular Dystrophy (DMD) genetic variant analysis.

    The database supports:

    - Variant searching
    - Variant statistics
    - Functional analysis
    - Variant prioritization
    - High-priority variant identification
    - Result downloading
    """)

    st.info(
        "Module 4: Web Interface and Integrated Variant Dashboard"
    )

    st.success(
        "BioPerl + Python + Streamlit"
    )


# ==================================================
# VARIANT SEARCH
# ==================================================

elif page == "🔎 Variant Search":

    st.header("🔎 DMD Variant Search")

    data = variants

    if data is None:
        st.error("DMD variant dataset could not be found.")
    else:

        st.write(f"Total variants available: **{len(data)}**")

        search = st.text_input(
            "Search Variant ID, Gene, Chromosome or Variant Type"
        )

        filtered = data.copy()

        if search:

            mask = filtered.astype(str).apply(
                lambda row: row.str.contains(
                    search,
                    case=False,
                    na=False
                ).any(),
                axis=1
            )

            filtered = filtered[mask]

        st.write(
            f"Matching variants: **{len(filtered)}**"
        )

        st.dataframe(
            filtered,
            use_container_width=True
        )


# ==================================================
# VARIANT STATISTICS
# ==================================================

elif page == "📊 Variant Statistics":

    st.header("📊 Variant Statistics")

    data = variants

    if data is None:
        st.error("Variant dataset could not be found.")

    else:

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Total Variants",
                len(data)
            )

        if "Gene" in data.columns:

            with col2:
                st.metric(
                    "Genes",
                    data["Gene"].nunique()
                )

        if "Variant_Type" in data.columns:

            with col3:
                st.metric(
                    "Variant Types",
                    data["Variant_Type"].nunique()
                )

        st.divider()

        if "Variant_Type" in data.columns:

            st.subheader("Variant Type Distribution")

            type_counts = (
                data["Variant_Type"]
                .value_counts()
                .reset_index()
            )

            type_counts.columns = [
                "Variant Type",
                "Count"
            ]

            st.bar_chart(
                type_counts.set_index("Variant Type")
            )

            st.dataframe(
                type_counts,
                use_container_width=True
            )

        if "Clinical_Significance" in data.columns:

            st.subheader(
                "Clinical Significance Distribution"
            )

            clinical_counts = (
                data["Clinical_Significance"]
                .value_counts()
                .reset_index()
            )

            clinical_counts.columns = [
                "Clinical Significance",
                "Count"
            ]

            st.bar_chart(
                clinical_counts.set_index(
                    "Clinical Significance"
                )
            )


# ==================================================
# FUNCTIONAL ANALYSIS
# ==================================================

elif page == "🧬 Functional Analysis":

    st.header("🧬 Functional Analysis")

    data = functional

    if data is None:
        st.warning(
            "Functional analysis dataset was not found."
        )

        if annotation is not None:
            st.info(
                "Showing available annotation data instead."
            )
            data = annotation

    if data is not None:

        st.write(
            f"Records available: **{len(data)}**"
        )

        st.dataframe(
            data,
            use_container_width=True
        )

    else:
        st.error(
            "No functional or annotation dataset is available."
        )


# ==================================================
# HIGH PRIORITY VARIANTS
# ==================================================

elif page == "⭐ High-Priority Variants":

    st.header("⭐ High-Priority DMD Variants")

    data = high_priority

    if data is None:
        st.warning(
            "High-priority variant dataset was not found."
        )

        if prioritized is not None:
            data = prioritized

    if data is not None:

        st.write(
            f"High-priority records: **{len(data)}**"
        )

        if "Priority_Category" in data.columns:

            high = data[
                data["Priority_Category"]
                .astype(str)
                .str.upper()
                .eq("HIGH")
            ]

            st.success(
                f"High-priority variants: {len(high)}"
            )

            st.dataframe(
                high,
                use_container_width=True
            )

        else:

            st.dataframe(
                data,
                use_container_width=True
            )

    else:
        st.error(
            "No prioritization dataset is available."
        )


# ==================================================
# DOWNLOAD RESULTS
# ==================================================

elif page == "📥 Download Results":

    st.header("📥 Download Variant Results")

    datasets = {
        "Clean DMD Variants": variants,
        "Prioritized Variants": prioritized,
        "Functional Analysis": functional,
        "High-Priority Variants": high_priority,
        "Variant Annotation": annotation
    }

    for name, data in datasets.items():

        if data is not None:

            st.subheader(name)

            csv_data = data.to_csv(
                index=False
            ).encode("utf-8")

            filename = (
                name.lower()
                .replace(" ", "_")
                + ".csv"
            )

            st.download_button(
                label=f"Download {name}",
                data=csv_data,
                file_name=filename,
                mime="text/csv"
            )

        else:

            st.warning(
                f"{name} dataset is not available."
            )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.sidebar.divider()

st.sidebar.info(
    "DMD Variant Database\n\n"
    "Module 4 Web Interface\n"
    "BioPerl + Python + Streamlit"
)
