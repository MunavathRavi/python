import pandas as pd
# import the pandas and
# pandas it repsend the data panel data anaylsis
# pd.DataFrame  = 2d dimenstional
# pd.Series = 1D dimensation
# pd.read_csv =  read data from any databases
# head and tail
# pd.head  =  top   5 rows
# pd.tail = "last" 5 rows
#d.info()
#d.disc
#d.loc(roe_number,colum)
# pd.r
# d = {
#     "name":["ravi","neham","soumith"],
#     "age": [23,34,56]
# }
# df= pd.DataFrame(d)
# print(df)

#d = ["ravi","darling",'neham'],index= [23,34,1]
# df = pd.Series(["ravi","darling",'neham'],index= [23,34,1])
# print(df)
# perdiction
#pdbc: python data bases coneter
#databases  : it store the data in databases
#pdbs it 3 rd party pip install mysql-connector-python
#it used to connect 
# import mysql.connector
# com = mysql.connector.connect(
#       host ="localhost" it's ip addeers/location
#       user = "root"
#       pasaword = "*****"
#       detabases = "d3r"
# )
# cursor = con.cursor()
# cursor.execuct("select * from emp4") to tansfore data in mysal to Python
# print(cursor.fetchall()) fetchal =. to a multipule data in cursor 
# cursor.executemany("inster into empr(%s,%s,%s)"[insert the values])
# conn.cammit() -  
# install -- import(mysql.connector) -- connect 
# ---> corsur -->excute(write a qureys) --> fetchall
# %s =  placeholde or values
# s = pd.Series([1,2,3,4,5])
# print(s)
# print(s[s[ravy>100]])
# print(s.query())

# call api
# get data
# data analysis
import requests
url = "https://fakestoreapi.com/products"
d = requests.get(url)
data = d.json()
df = pd.DataFrame(data)
print(df.iloc[:,0:2])
print(df[df["category"].isin(["jewelery","eletronics"])])
# print(df)
# print(df.head(10))
# print(df.loc[4:15])
# print(df.iloc[2,4])
# f = df.query("category == eletronics")
# j= df[df["category"]== "jewelery"]
# j.loc[2:]
# print(j)