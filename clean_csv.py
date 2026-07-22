import pandas as pd
def clean_csv(path):
    data = pd.read_csv(path, #get the data from the file.
        skiprows=[1, 2],# erase the second and third line, they are useless.
        header=0,# take the first line as a header.
        index_col=0, # the first column is the index.
        parse_dates=True) #change the date in a date format. 

    data.columns = data.columns.str.lower() # change the columns name to lowercase.
    data.index.name = "date" # change the name of the index to date.
    data["daily_return"] = data["close"].pct_change()# add a column with the variation of the stock daily.
    data.dropna(inplace=True) # erase the lines with missing values.
    data["range"] = data["high"] - data["low"] # add a new column with the range of the stock.
    data.to_csv(path) # rewrite the csv file with the new data.