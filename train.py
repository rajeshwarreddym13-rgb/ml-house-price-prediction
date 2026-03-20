from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
import joblib
from preprocess import load_data

X,y = load_data()
X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2)

models = [LinearRegression(), DecisionTreeRegressor(), RandomForestRegressor()]
best=None;score=0

for m in models:
    m.fit(X_train,y_train)
    s=m.score(X_test,y_test)
    print(s)
    if s>score:
        best=m;score=s

joblib.dump(best,"model.pkl")
