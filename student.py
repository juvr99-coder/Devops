from pymongo import MongoClient
Client=MongoClient("mongodb://localhost:27017")
db=Client['stu']
collection=db['studen']
collection.delete_many({})
students=[
    {'name':'alice','age':21,'major':'computer scienece'},
    {'name':'bob','courses':['math','physics']},
    {'name':'charlie','age':23,'address':{"city":"newyork"}},
    {'name':'david','hobbies':["reading","gaming"]}]
collection.insert_many(students)
for i in collection.find():
    print(i)