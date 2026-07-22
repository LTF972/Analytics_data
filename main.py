import get_data
import clean_csv
import dashboard 
def main():
    ticker = input("please enter the ticker of the stock you want to collect the data from : ")
    if ticker == "" :
        print("you have to enter a ticker")
        return
    else : 
        ticker = ticker.upper() # to put the ticker in uppercase.
    period = input("please enter the period of time you want or leave it blank for just 1 year : ")
    data = get_data.get_data(ticker, period=period) # get the date of the stock chossen with the ticker.
    if data.empty:
        print("could not download data, please check the ticker and your connection ")
        return
    path = get_data.save_to_csv(data, ticker) # get a raw csv file and its path.
    clean_csv.clean_csv(path) # get a csv file cleaner and more readable.
    dash = dashboard.StockDashboard(path, ticker)
    dash.show()
if __name__ == "__main__":
    main()
