import requests
from datetime import datetime

url="https://date.nager.at/api/v3/PublicHolidays/2026/AT"

def najvec_praznikov():
    najvec=0
    for i in range(2026-2036):
        data=klic(i)
        st_praznikov=0


        for praznik in data:
            day_name=datetime.strptime("2026-01-01","%Y-%m-%d").strftime("%w")
            if int(day_name)<5:
                st_praznikov+=1
        if st_praznikov>najvec:
            najvec=st_praznikov
            

                                                                         

def klic(leto):
    url=f"https://date.nager.at/api/v3/PublicHolidays/{leto}/SI"
    return requests.get(url).json()