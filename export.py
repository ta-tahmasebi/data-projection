from sklearn.datasets import fetch_openml, load_iris, load_wine, load_digits


def download_dataset(name: str, sample: int | None = None, seed: int = 42):
    name = name.lower()

    if name == "mnist":
        print("Downloading MNIST...")
        data = fetch_openml("mnist_784", version=1, as_frame=True)
        df = data.frame
        df = df.rename(columns={"class": "label"})

    elif name == "fashion":
        print("Downloading Fashion-MNIST...")
        data = fetch_openml("Fashion-MNIST", version=1, as_frame=True)
        df = data.frame
        df = df.rename(columns={"class": "label"})

    elif name == "iris":
        print("Loading Iris...")
        data = load_iris(as_frame=True)
        df = data.frame
        df["label"] = data.target

    elif name == "wine":
        print("Loading Wine...")
        data = load_wine(as_frame=True)
        df = data.frame
        df["label"] = data.target

    elif name == "digits":
        print("Loading Digits...")
        data = load_digits(as_frame=True)
        df = data.frame
        df["label"] = data.target

    else:
        raise ValueError(f"Unknown dataset: {name}")

    if sample is not None and sample < len(df):
        df = df.sample(sample, random_state=seed)

    return df


if __name__ == "__main__":
    DATASET = "mnist"  # mnist | fashion | iris | wine | digits
    SAMPLE_SIZE = 2000  # None = full dataset

    df = download_dataset(DATASET, sample=SAMPLE_SIZE)

    out_file = f"{DATASET}_sample.csv"
    df.to_csv(out_file, index=False)

    print(f"Saved {out_file} ({len(df)} rows)")
