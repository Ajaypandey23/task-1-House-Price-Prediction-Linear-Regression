def load_california_housing_data():
    from sklearn.datasets import fetch_california_housing
    import pandas as pd

    # Fetch the California housing dataset
    california_housing = fetch_california_housing()

    # Create a DataFrame from the dataset
    df = pd.DataFrame(data=california_housing.data, columns=california_housing.feature_names)
    df['target'] = california_housing.target

    return df

def load_data_from_csv(file_path):
    import pandas as pd

    # Load the dataset from a CSV file
    df = pd.read_csv(file_path)

    return df