import csv
from datetime import datetime
def saveresult(message,score):
    time=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("alldata/result.csv","a",newline="") as file:
        writer=csv.writer(file)
        writer.writerow([time,message,score])
