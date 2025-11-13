import pandas as pd
import numpy as np
import random

#Kolommen maken en random seed instellen
#Columns_Data_Generator = ["transaction_id","timestamp","amount","origin_account","destination_account","country_origin","country_destination","device_type","time_since_last_transaction","avg_daily_spending","is_fraud"]

np.random.seed(35)
transacties_data = {
    "transaction_id": list(range(50)),
    "amount": np.random.lognormal(5,1,size=50),
    "device_type" : np.random.choice(["mobile", "desktop", "tablet", "other"],size=50, replace=True)
}

#Dataframe maken op basis van mijn dictionary
df = pd.DataFrame.from_dict(transacties_data)

#Bepalen of het fraude is
fraud_labels = []
for number in df["amount"]:
    chance = 0.01            # default
    if number > 500:
        chance = 0.6         # verhoogde kans
    r = np.random.rand()      # random float 0-1
    if r < chance:
        fraud_labels.append("Fraud")
    else:
        fraud_labels.append("No fraud")

df["is_fraud"] = fraud_labels

#Bovenste lijnen van de tabel printen
print(df.head())

#Dataframe opslaan naar csv
## naam_van_dataframe.to_csv("bestandsnaam.csv", index=False)
