# Importing essential libraries
import numpy as np
import pandas as pd
import pickle
import warnings
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report

# Loading the dataset
data = pd.read_csv('./Dataset/Police_Department_Incident_Reports__Historical_2003_to_May_2018-2017-sample-500.csv')
import matplotlib.pyplot as plt

import seaborn as sns

ax = sns.countplot(y=data['Category'], data=data);

for p in ax.patches:
    ax.annotate(f'\n{p.get_height()}', (p.get_x() + 0.2, p.get_height()), ha='center', va='top', color='white')

    plt.show()

ax = sns.countplot(y=data['PdDistrict'], data=data);
for p in ax.patches:
    ax.annotate(f'\n{p.get_height()}', (p.get_x() + 0.2, p.get_height()), ha='center', va='top', color='white')

    plt.show()

print(data.shape)
print(data.describe())

data.isnull().sum()

data['PdDistrict'].fillna(data['PdDistrict'].mode()[0], inplace=True)

data.isnull().any().any()

plt.rcParams['figure.figsize'] = (20, 9)
plt.style.use('dark_background')

sns.countplot(y=data['Category'], palette='gnuplot')
plt.title('Major Crimes ', fontweight=30, fontsize=20)
plt.xticks(rotation=90)
plt.show()

from wordcloud import WordCloud

plt.rcParams['figure.figsize'] = (15, 15)
plt.style.use('fast')

wc = WordCloud(background_color='orange', width=1500, height=1500).generate(str(data['Descript']))
plt.title('Description of the Crime', fontsize=20)
plt.imshow(wc)
plt.axis('off')
plt.show()

plt.rcParams['figure.figsize'] = (20, 9)
plt.style.use('fivethirtyeight')

color = plt.cm.spring(np.linspace(0, 1, 15))
data['PdDistrict'].value_counts().plot.bar(color=color)

plt.title('District with Most Crime', fontsize=30)
plt.xticks(rotation=90)
plt.show()

plt.rcParams['figure.figsize'] = (20, 9)
plt.style.use('Solarize_Light2')

color = plt.cm.ocean(np.linspace(0, 1, 15))
data['Address'].value_counts().head(15).plot.bar(color=color)

plt.title('Top 15 Regions in Crime', fontsize=20)
plt.xticks(rotation=90)
plt.show()

plt.style.use('seaborn')

color = plt.cm.cool(np.linspace(0, 1, 15))
data['DayOfWeek'].value_counts().head(15).plot.bar(color=color, figsize=(15, 8))

plt.title('Crime count on each day', fontsize=20)
plt.xticks(rotation=90)
plt.show()

plt.style.use('seaborn')

color = plt.cm.winter(np.linspace(0, 10, 20))
data['Resolution'].value_counts().plot.bar(color=color, figsize=(15, 8))

plt.title('Resolutions for Crime', fontsize=20)
plt.xticks(rotation=90)
plt.show()

data['Date'] = pd.to_datetime(data['Date'])

data['Month'] = data['Date'].dt.month

plt.style.use('fivethirtyeight')
plt.rcParams['figure.figsize'] = (15, 8)

sns.countplot(data['Month'], palette='autumn', )
plt.title('Crimes in each Months', fontsize=20)
plt.show()

import warnings

warnings.filterwarnings('ignore')

color = plt.cm.twilight(np.linspace(0, 5, 100))
data['Time'].value_counts().head(20).plot.bar(color=color, figsize=(15, 9))
plt.title('Distribution of crime over the day', fontsize=20)
plt.show()

data = data.dropna()  # drop any rows with missing values
data = data.sample(frac=1).reset_index(drop=True)  # shuffle the data
X = data[['X', 'Y', 'Time', 'DayOfWeek', 'PdDistrict']]
X = pd.get_dummies(X)  # one-hot encode categorical features
y = data['Category']

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=0)




from sklearn.neural_network import MLPClassifier

# Train the model
model = MLPClassifier(hidden_layer_sizes=(100, 50), activation='relu', solver='adam', max_iter=500)
model.fit(X_train, y_train)
from sklearn.metrics import accuracy_score

y_pred = model.predict(X_test)
print(classification_report(y_test, y_pred))

clreport = classification_report(y_test, y_pred)

print("Accuracy on training set: {:.2f}".format(model.score(X_train, y_train)))
print("Accuracy on test set: {:.3f}".format(model.score(X_test, y_test)))

Tacc = "Accuracy on training set: {:.2f}".format(model.score(X_train, y_train))
Testacc = "Accuracy on test set: {:.3f}".format(model.score(X_test, y_test))



filename = 'Crime-prediction-rfc-model.pkl'
pickle.dump(model, open(filename, 'wb'))


