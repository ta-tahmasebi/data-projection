import pandas as pd
import plotly.express as px


def plot_2d(X_2d, labels=None, title="2D Projection"):
    df = pd.DataFrame(X_2d, columns=["x", "y"])

    if labels is not None:
        df["label"] = pd.Categorical(labels)
        fig = px.scatter(
            df,
            x="x",
            y="y",
            color="label",
            title=title,
            category_orders={"label": sorted(df["label"].unique())},
        )
    else:
        fig = px.scatter(df, x="x", y="y", title=title)

    fig.update_layout(height=500)
    return fig


def plot_3d(X_3d, labels=None, title="3D Projection"):
    df = pd.DataFrame(X_3d, columns=["x", "y", "z"])

    if labels is not None:
        df["label"] = pd.Categorical(labels)
        fig = px.scatter_3d(
            df,
            x="x",
            y="y",
            z="z",
            color="label",
            title=title,
            category_orders={"label": sorted(df["label"].unique())},
        )
    else:
        fig = px.scatter_3d(df, x="x", y="y", z="z", title=title)

    fig.update_traces(marker=dict(size=2))
    fig.update_layout(height=600)
    return fig
