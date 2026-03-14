import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

data=pd.read_csv('/content/WineQT.csv')

data.head(20)

data.isnull().sum()

data['quality']=data['quality'].apply(lambda x:1 if x>=5 else 0)

print(data['quality'])

X = data.drop('quality', axis=1)
Y = data['quality']

X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.2, stratify=Y,random_state=2)

model = RandomForestClassifier()

model.fit(X_train, Y_train)

X_test_prediction = model.predict(X_test)

accuracy = accuracy_score(Y_test, X_test_prediction)

print("Accuracy:", accuracy)

input_data = (7.4,0.70,1.9,0.67,0.89,0.076,11,34,0.9978,3.51,0.56,9.4)

input_array = np.asarray(input_data)
input_array = input_array.reshape(1,-1)

prediction = model.predict(input_array)

if prediction[0] == 1:
    print("Good Quality Wine")
else:
    print("Bad Quality Wine")

data['quality'].value_counts()

data.corr()

sns.heatmap(data.corr(),annot=True)
