import pandas as pd
from sklearn.model_selection import train_test_split

class DataLoader:
    """
    Data loader class to load and preprocess data for model training.
    """

    def __init__(self, filepath):
        """
        Constructor to initialize the DataLoader with the file path.

        :param filepath: Path to the data file
        :type filepath: str
        """
        self.filepath = filepath
        self.data = None

    def load_data(self):
        """
        Load data from the specified file path.

        :return: Data as a pandas DataFrame
        :rtype: pd.DataFrame
        """
        try:
            self.data = pd.read_csv(self.filepath)
            return self.data
        except FileNotFoundError:
            raise FileNotFoundError(f"The file {self.filepath} does not exist.")
        except pd.errors.EmptyDataError:
            raise ValueError(f"The file {self.filepath} is empty.")
        except pd.errors.ParserError:
            raise ValueError(f"Error parsing the file {self.filepath}.")

    def preprocess_data(self):
        """
        Preprocess the data by handling missing values and encoding categorical variables.

        :return: Preprocessed data as a pandas DataFrame
        :rtype: pd.DataFrame
        """
        if self.data is None:
            raise ValueError("Data has not been loaded. Please call load_data() first.")

        # Fill missing values with the median of the column
        self.data.fillna(self.data.median(), inplace=True)

        # Encode categorical variables (if any)
        categorical_cols = self.data.select_dtypes(include=['object']).columns
        for col in categorical_cols:
            self.data[col] = self.data[col].astype('category').cat.codes

        return self.data

    def split_data(self, test_size=0.2, random_state=42):
        """
        Split the data into training and testing sets.

        :param test_size: Proportion of data to include in the test split
        :type test_size: float
        :param random_state: Seed for random number generation
        :type random_state: int
        :return: Split data as a tuple (X_train, X_test, y_train, y_test)
        :rtype: tuple(pandas.DataFrame, pandas.DataFrame, pandas.Series, pandas.Series)
        """
        if self.data is None:
            raise ValueError("Data has not been loaded. Please call load_data() first.")

        features = self.data.drop(columns=['target'])
        target = self.data['target']

        X_train, X_test, y_train, y_test = train_test_split(
            features, target, test_size=test_size, random_state=random_state
        )

        return X_train, X_test, y_train, y_test