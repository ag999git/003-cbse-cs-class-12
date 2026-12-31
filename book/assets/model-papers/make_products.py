# Makes Products.dat, the file of Model paper 1, Question 36
import pickle

records = [['P101', 'Cotton Kurta', 899],
           ['P105', 'Sneakers', 2299]]
with open("Products.dat", "wb") as f:
    for rec in records:
        pickle.dump(rec, f)
print(len(records), "records written")
