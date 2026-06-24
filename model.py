import pandas as pd
from sklearn.linear_model import LinearRegression

class AnalyseDataAndFitLinearRegression:
    def analyse_fit_lrm(self,path= 'data/realest.csv'):

        df= pd.read_csv(path)
        filtered = df[(df["Bathroom"] == 2) & (df["Bedroom"]==4)]["Tax"]
        statistics = [
            round(filtered.mean(),2),
            round(filtered.median(),2),
            round(filtered.std(),2),
            round(filtered.min(),2),
            round(filtered.max(),2)
        ]
        data_frame = (df[df["Space"]> 800].sort_values("Price",ascending=False))
        threshold = df["Lot"].quantile(0.45)
        number_of_observations =    int( df[df["Lot"]>= threshold].shape[0])
        summary_dict ={
            "statistics":statistics,
            "data_frame": data_frame,
           "number_of_observations":number_of_observations
        }
        df_clean = df.dropna()
        

        ##lets start with the mmodel
        predictors =["Bedroom", "Space", "Room", "Lot",
              "Tax", "Bathroom", "Garage", "Condition"]
        x = df_clean[predictors]
        y= df_clean["Price"]

        model = LinearRegression()
        model.fit(x,y)

        model_parameters = {"Intercept":round(model.intercept_,2)}
        for column , coefficient in zip(predictors,model.coef_):
            model_parameters[column] = round(coefficient,2)
            
        prediction_input = pd.DataFrame([{
            "Bedroom": 3, "Space": 1500, "Room": 8,
            "Lot": 40, "Tax": 1000, "Bathroom": 2,
            "Garage": 1, "Condition": 0

        }])
        
        price_prediction = round(model.predict(prediction_input)[0],2)
        regression_dict ={
            "model_parameters":model_parameters,
            "price_prediction":price_prediction
        }
        return{
            "summary_dict":summary_dict,
            "regression_dict":regression_dict
        }
if __name__ == "__main__":
    analyser = AnalyseDataAndFitLinearRegression()
    result = analyser.analyse_fit_lrm()
    print(result)


