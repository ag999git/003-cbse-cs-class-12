# Makes Stock.dat, the file of Model paper 3, Question 36
import pickle

records = [['F101', 'Nova X14', 'Smart', 15999],
           ['F102', 'Pixie 2', 'Basic', 1499],
           ['F104', 'Comet 5G', 'Smart', 12499]]
with open("Stock.dat", "wb") as f:
    for rec in records:
        pickle.dump(rec, f)
print(len(records), "records written")
