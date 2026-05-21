import requests

url="https://lms.fas.tc.esn.ac.lk/"
r=requests.get(url)
#print(r.status_code)
print(r.text)
