# Importing essential libraries
import numpy as np
import pandas as pd
import pickle
import warnings

# Loading the dataset
df = pd.read_csv('./crimenew.csv')






#import pandas as pd
import matplotlib.pyplot as plt

# read-in data
#data = pd.read_csv('./test.csv', sep='\t') #adjust sep to your needs

import seaborn as sns
sns.countplot(df['TYPE'],label="Count")
plt.show()




df.TYPE=df.TYPE.map({  'Murder':0,
                       'violence':1,
                       'ChildAbusing':2,
                       'Offence Against a Person':3,
                       'Mischief':4,
                       'TheftVehicle':5,
                       'Accident':6
                      })

def clean_dataset(df):
    assert isinstance(df, pd.DataFrame), "df needs to be a pd.DataFrame"
    df.dropna(inplace=True)
    indices_to_keep = ~df.isin([np.nan, np.inf, -np.inf]).any(1)
    return df[indices_to_keep].astype(np.float64)


df = clean_dataset(df)

# Replacing the 0 values from ['Glucose','BloodPressure','SkinThickness','Insulin','BMI'] by NaN
df_copy = df.copy(deep=True)
df_copy[['YEAR', 'MONTH', 'DAY','HOUR', 'MINUTE']] = df_copy[
    ['YEAR', 'MONTH', 'DAY', 'HOUR', 'MINUTE']].replace(0, np.NaN)





# Model Building
from sklearn.model_selection import train_test_split
#df.drop(df.columns[np.isnan(df).any()], axis=1)
X = df.drop(columns='TYPE')
y = df['TYPE']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=0)

from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import classification_report
classifier = GradientBoostingClassifier(random_state=0)
classifier.fit(X_train, y_train)

y_pred = classifier.predict(X_test)
print(classification_report(y_test, y_pred))

# Creating a pickle file for the classifier
filename = '../Model/Crime-prediction-rfc-model.pkl'
pickle.dump(classifier, open(filename, 'wb'))

classifier = pickle.load(open(filename, 'rb'))

'''data = np.array([[2003,11,6,11,0]])
my_prediction = classifier.predict(data)

warnings.filterwarnings("ignore", category=DeprecationWarning)
print(my_prediction)

if my_prediction == 0:
    Answer = 'Murder'



    #msg = 'Hello:According to our Calculations, You have DIABETES'
    print(Answer)

else:
    Answer = 'No-Crop-Found'
   # msg = 'Congratulations!!  You DON T have Heart de'
    #print('Congratulations!! You DON T have Heart de')
    #Prescription = 'Nill'
    print(Answer)'''



