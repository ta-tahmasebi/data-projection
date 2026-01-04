import hashlib
import io

import streamlit as st

from data.loader import load_csv
from reducers import REDUCERS
from visualization.plots import plot_2d, plot_3d

st.set_page_config(layout="wide")
st.title("Dimensionality Reduction Visualizer")
st.sidebar.header("Configuration")

uploaded_file = st.sidebar.file_uploader("Upload CSV", type=["csv"])

k = st.sidebar.slider("Target k dimensions", 3, 50, 10)

reduce_method_name = st.sidebar.selectbox(
    "Reducer for k dimensions",
    list(REDUCERS.keys())
)

viz_method_name = st.sidebar.selectbox(
    "Reducer for visualization",
    list(REDUCERS.keys())
)

show_2d = st.sidebar.checkbox("Show 2D plot", True)
show_3d = st.sidebar.checkbox("Show 3D plot", True)

recalc = st.sidebar.button("Recalculate plots")

if uploaded_file is None:
    st.info("Upload a CSV file to begin.")
    st.stop()

file_bytes = uploaded_file.getvalue()
filename = getattr(uploaded_file, "name", "")
_hasher = hashlib.sha256()
_hasher.update(file_bytes)
_hasher.update(b"\0")
_hasher.update(filename.encode("utf-8"))
_hasher.update(b"\0")
_hasher.update(str(len(file_bytes)).encode("utf-8"))
file_hash = _hasher.hexdigest()

if "file_store" not in st.session_state:
    st.session_state["file_store"] = {}
if file_hash not in st.session_state["file_store"]:
    st.session_state["file_store"][file_hash] = file_bytes

_MAX_STORED_FILES = 8
if len(st.session_state["file_store"]) > _MAX_STORED_FILES:
    keys = list(st.session_state["file_store"].keys())
    for old_key in keys[:-_MAX_STORED_FILES]:
        del st.session_state["file_store"][old_key]

# load CSV once for preview (this returns X, y, df as in your loader)
X_preview, y_preview, df_preview = load_csv(io.BytesIO(file_bytes))

st.subheader("Dataset preview")
st.dataframe(df_preview.head())

# Inform user if no label column was detected
if y_preview is None:
    st.info("No label/target column detected in the uploaded CSV. Plots will be generated without labels (uncolored), or plotting functions may use default behavior.")

@st.cache_data(show_spinner=False)
def get_X_k(file_hash: str, reduce_method: str, k_dim: int):
    file_bytes_local = st.session_state["file_store"].get(file_hash)
    if file_bytes_local is None:
        raise RuntimeError("Uploaded file bytes not found in session_state.")
    X, _, _ = load_csv(io.BytesIO(file_bytes_local))
    fn = REDUCERS[reduce_method]
    return fn(X, k_dim)


@st.cache_data(show_spinner=False)
def get_viz(file_hash: str, reduce_method: str, k_dim: int, viz_method: str, dim: int):
    X_k = get_X_k(file_hash, reduce_method, k_dim)
    fn = REDUCERS[viz_method]
    return fn(X_k, dim)


if "plots" not in st.session_state:
    st.session_state.plots = {
        "file_hash": None,
        "reduce_method": None,
        "k": None,
        "viz_method": None,
        "X_k": None,
        "X_2d": None,
        "X_3d": None,
    }

plots_state = st.session_state.plots

# Initial reduction for new upload (only if we haven't computed X_k yet)
if plots_state["file_hash"] != file_hash and plots_state["X_k"] is None:
    with st.spinner(f"Initial reducing to {k} dimensions using {reduce_method_name}..."):
        X_k_init = get_X_k(file_hash, reduce_method_name, k)
    plots_state.update({
        "file_hash": file_hash,
        "reduce_method": reduce_method_name,
        "k": k,
        "viz_method": viz_method_name,
        "X_k": X_k_init,
        "X_2d": get_viz(file_hash, reduce_method_name, k, viz_method_name, 2) if show_2d else None,
        "X_3d": get_viz(file_hash, reduce_method_name, k, viz_method_name, 3) if show_3d else None,
    })

if recalc:
    with st.spinner(f"Reducing to {k} dimensions using {reduce_method_name}..."):
        X_k_new = get_X_k(file_hash, reduce_method_name, k)
    X_2d_new = get_viz(file_hash, reduce_method_name, k, viz_method_name, 2) if show_2d else None
    X_3d_new = get_viz(file_hash, reduce_method_name, k, viz_method_name, 3) if show_3d else None

    plots_state.update({
        "file_hash": file_hash,
        "reduce_method": reduce_method_name,
        "k": k,
        "viz_method": viz_method_name,
        "X_k": X_k_new,
        "X_2d": X_2d_new,
        "X_3d": X_3d_new,
    })

params_changed = (
        plots_state["file_hash"] != file_hash
        or plots_state["reduce_method"] != reduce_method_name
        or plots_state["viz_method"] != viz_method_name
        or plots_state["k"] != k
)

if params_changed:
    st.warning("Displayed plots are from previous parameters. Click **Recalculate plots** in the sidebar to update.")
else:
    st.success(
        f"Plots correspond to: {plots_state['reduce_method']} → {plots_state['viz_method']} (k={plots_state['k']})")

# Helper to safely produce y_plot slices (returns None if no labels)
def _get_y_slice(y, n):
    if y is None:
        return None
    # ensure y is sliceable (list/np.array/pd.Series)
    try:
        return y[:n]
    except Exception:
        # fallback: convert to list then slice
        return list(y)[:n]

cols = st.columns(2) if (show_2d and show_3d) else st.columns(1)

if show_2d:
    col2d = cols[0]
    with col2d:
        if plots_state.get("X_2d") is None:
            st.info("2D projection not computed yet. Click Recalculate plots to generate it.")
        else:
            y_plot = _get_y_slice(y_preview, len(plots_state["X_2d"]))
            fig2d = plot_2d(
                plots_state["X_2d"], y_plot,
                f"{plots_state['reduce_method']} → {plots_state['viz_method']} (2D)"
            )
            st.plotly_chart(fig2d, use_container_width=True)

if show_3d:
    col3d = cols[1] if (show_2d and show_3d) else cols[0]
    with col3d:
        if plots_state.get("X_3d") is None:
            st.info("3D projection not computed yet. Click Recalculate plots to generate it.")
        else:
            y_plot = _get_y_slice(y_preview, len(plots_state["X_3d"]))
            fig3d = plot_3d(
                plots_state["X_3d"], y_plot,
                f"{plots_state['reduce_method']} → {plots_state['viz_method']} (3D)"
            )
            st.plotly_chart(fig3d, use_container_width=True)
