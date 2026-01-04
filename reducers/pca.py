from sklearn.decomposition import PCA


def reduce_pca(X, n_components: int):
    model = PCA(n_components=n_components)
    return model.fit_transform(X)
