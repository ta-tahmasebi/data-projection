import umap


def reduce_umap(X, n_components: int):
    model = umap.UMAP(n_components=n_components, random_state=42)
    return model.fit_transform(X)
