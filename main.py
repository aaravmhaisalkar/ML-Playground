import pandas
import sklearn
import numpy as np
from rich import print

#testing path:


FILEPATH = "/Users/aaravmhaisalkar/Documents/Aarav - Coding Work/ML Playground/tested.csv"
TESTING_DATA = pandas.DataFrame(
    {
        "A" : [1,2,3,4,6],
        "B" : [5,5,7,9,4],
        "c" : [3,4,None,3,4]
    }
)

NUMPY_NUMERIC_TYPES = [
    np.int8,
    np.int16,
    np.int32,
    np.int64,
    np.uint8,
    np.uint16,
    np.uint32,
    np.uint64,
    np.float16,
    np.float32,
    np.float64,
    np.longdouble,
]

class DataframeInspector():
    def __init__(self, path) -> None:
        self.filepath = path
        self.file = pandas.read_csv(path)


    def generalInformation(self):
        self.column_names = [column for column in self.file.columns]
        self.row_count = len(self.file)
        self.shape = self.file.shape
        self.memory_usage = float(self.file.memory_usage(deep=True).sum() / (1024 ** 2))
        self.datatypes = [datatype.name for datatype in self.file.dtypes]

        return {
            "column_names" : self.column_names,
            "row_count" :self.row_count,
            "shape": self.shape,
            "memory_usage" : self.memory_usage,
            "datatypes" : self.datatypes

        }


    def columnInspection(self, columnName):
            column = self.file[columnName]

            missing_per_column_count = column.isna().sum().item()
            missing_per_column_percent = (missing_per_column_count/len(self.file))
            duplicated_rows_count = column.duplicated().sum().item()
            duplicated_values = column[column.duplicated()].unique().tolist()

            distinct_values = column.unique().tolist()
            distinct_values_count = len(distinct_values)
            numeric_summary = None

            if column.dtype.type in NUMPY_NUMERIC_TYPES:
                numeric_summary = {
                    "min_value" : column.min().item(),
                    "median_value" : column.median().item(),
                    "mean" : column.mean().item(),
                    "max_value" : column.max().item()
                }
        
            return {
                "datatype" : column.dtypes,
                "missing_values_per_column_count" : missing_per_column_count,
                "missing_values_per_column_percentage": missing_per_column_percent,
                "duplicated_rows_count" : duplicated_rows_count,
                "duplicated_rows_values" : duplicated_values,
                "distinct_values_count" : distinct_values_count,
                "distict_values" : distinct_values,
                "numeric_summary" : numeric_summary
            }

    def overview(self):
        dataInformation = self.generalInformation()
        columns_detailed_review = {}
        for columnName in self.column_names:
            column_details = self.columnInspection(columnName)
            columns_detailed_review[columnName] = column_details

        merged = dataInformation | columns_detailed_review

        return merged

            
inspector = DataframeInspector(FILEPATH)
print(inspector.overview())

        
        


