from sklearn.manifold import Isomap


def reduce_isomap(X, n_components: int, n_neighbors: int = 5):
    model = Isomap(n_components=n_components, n_neighbors=n_neighbors)
    return model.fit_transform(X)
