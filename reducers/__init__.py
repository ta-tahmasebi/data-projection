from .pca import reduce_pca
from .umap import reduce_umap
from .isomap import reduce_isomap

REDUCERS = {
    "PCA": reduce_pca,
    "UMAP": reduce_umap,
    "ISOMAP": reduce_isomap,
}
