import subprocess
from pathlib import Path


def load_data(path):
    """
    Load the raw data from a CSV file.

    Parameters:
    path (str): The path to the CSV file.

    Returns:
    pd.DataFrame: The loaded data as a pandas DataFrame.
    """
    import pandas as pd

    try:
        data = pd.read_csv(path)
        return data
    except FileNotFoundError:
        print(f"File not found at {path}. Please check the path and try again.")
        return None

# exploratory data analysis (EDA) part for that raw data 
def perform_eda(data):
    """
    Perform exploratory data analysis (EDA) on the given DataFrame.

    Parameters:
    data (pd.DataFrame): The DataFrame to analyze.

    Returns:
    None
    """
    import numpy as np
    import matplotlib.pyplot as plt
    import seaborn as sns

    if data is None:
        print("No data provided for EDA.")
        return

    # Display basic information about the dataset
    print("Basic Information:")
    print(data.info())
    
    # Display summary statistics
    print("\nSummary Statistics:")
    print(data.describe())
    
    # Check for missing values
    print("\nMissing Values:")
    print(data.isnull().sum())
    
    # Visualize the distribution of numerical features
    numerical_features = data.select_dtypes(include=[np.number]).columns.tolist()
    
    for feature in numerical_features:
        plt.figure(figsize=(10, 6))
        sns.histplot(data[feature], kde=True)
        plt.title(f'Distribution of {feature}')
        plt.xlabel(feature)
        plt.ylabel('Frequency')
        plt.show()
def preprocess_data(data):
    """
    Preprocess the data by handling missing values and scaling numerical features.

    Parameters:
    data (pd.DataFrame): The DataFrame to preprocess.

    Returns:
    pd.DataFrame: The preprocessed DataFrame.
    """
    import numpy as np
    from sklearn.preprocessing import StandardScaler

    if data is None:
        print("No data provided for preprocessing.")
        return None

    # Handle missing values (e.g., fill with mean for numerical features)
    numerical_features = data.select_dtypes(include=[np.number]).columns.tolist()
    
    for feature in numerical_features:
        mean_value = data[feature].mean()
        data[feature].fillna(mean_value, inplace=True)

    # Scale numerical features
    scaler = StandardScaler()
    data[numerical_features] = scaler.fit_transform(data[numerical_features])

    return data
# Perform PCA for dimensionality reduction
def perform_pca(data, n_components=2):
    """
    Perform Principal Component Analysis (PCA) on the given DataFrame.

    Parameters:
    data (pd.DataFrame): The DataFrame to analyze.
    n_components (int): The number of principal components to keep.

    Returns:
    pd.DataFrame: The transformed DataFrame with principal components.
    """
    import pandas as pd
    from sklearn.decomposition import PCA

    if data is None:
        print("No data provided for PCA.")
        return None

    pca = PCA(n_components=n_components)
    principal_components = pca.fit_transform(data)
    
    # Create a DataFrame with the principal components
    pca_df = pd.DataFrame(data=principal_components, columns=[f'PC{i+1}' for i in range(n_components)])
    
    return pca_df

# display the PCA results
def display_pca_results(pca_df):
    """
    Display the PCA results using a scatter plot.

    Parameters:
    pca_df (pd.DataFrame): The DataFrame containing principal components.

    Returns:
    None
    """
    import matplotlib.pyplot as plt
    import seaborn as sns

    if pca_df is None or pca_df.empty:
        print("No PCA results to display.")
        return

    plt.figure(figsize=(10, 6))
    sns.scatterplot(x='PC1', y='PC2', data=pca_df)
    plt.title('PCA Results')
    plt.xlabel('Principal Component 1')
    plt.ylabel('Principal Component 2')
    plt.show()


def main():
    """Run the terminal-based FASTQ checks on the files in data/raw/."""
    project_root = Path(__file__).resolve().parent.parent
    script = Path(__file__).resolve().parent / "fastq_summary.sh"
    print("FASTQ analizi başlıyor...", flush=True)
    subprocess.run(["bash", str(script)], cwd=project_root, check=True)


if __name__ == "__main__":
    main()
