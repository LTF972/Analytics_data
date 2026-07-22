import sys

import yfinance as yf
from pathlib import Path


def _base_dir():
    if getattr(sys, "frozen", False):
        return Path(sys.executable).parent
    return Path(__file__).resolve().parent

def _make_session():
    try:
        from curl_cffi  import requests as curl_requests
        session = curl_requests.Session(impersonate = "chrome")
        session.verify = False
        return session
    except ImportError:
        return None 

def get_data(ticker, period): # get the data for the csv file
    session = _make_session()
    kwargs = {"session" : session, "progress":  False} if session else {"progress": False}
    if period == "" :
        data = yf.download(ticker, period="1y", **kwargs)
    else:
        data = yf.download(ticker, period=period, **kwargs)
    return data

def save_to_csv(data, ticker): # take the value of the variable data and save it in a csv file. it also retunr the path of the file.
    data_dir = _base_dir() / "data"
    data_dir.mkdir(exist_ok=True) # to create the folder for the data if it doesn't exist.
    path = data_dir / f"{ticker}.csv" # to create the path for the csv file.
    data.to_csv(path) # write the data in a file, if the file existe, it's rewrited.
    return path #the function return a path to find the csv file easily.