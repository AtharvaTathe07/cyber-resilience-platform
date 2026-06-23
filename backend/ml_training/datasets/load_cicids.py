import pandas as pd

class CICIDSLoader:
    def load(self, path):
        df = pd.read_csv(path)

        # normalize columns
        df = df.dropna()

        features = df.select_dtypes(include=['number']).values

        labels = df[' Label'].apply(lambda x: 1 if x != 'BENIGN' else 0).values

        return features, labels
