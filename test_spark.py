import pandas as pd 
from sklearn.linear_model import LinearRegression

class AnalyseDataAndFitLinearRegression:
    def analyse_and_fit_lrm(self,path ='data/realest.csv'):
        df =pd.read_csv(path)
        filter = df[(df["Bathroom"] > 2) & (df['Bedrooms'] >4)]
        statistics = [
            round(filter.mean(),2),
            round(filter.std(),2),
            round(filter.median(),2),
            round(filter.min(),2),
            round(filter.max(),2)

        ]
        data_frame = df[df['Space']>800].sort_values("Price",ascending=False)
        thresh = df['Lot'].quantile(0.45)
        number_of_observations =  (df[df['Lot']>= thresh].shape[0])
        summary_dict = {
            "statistics":statistics,
            "data_frame": data_frame,
            "number_of_observations":  number_of_observations
        }
        df_clear = df.dropna
        ## time for the actual training f i had the time i wouldve tried implimenting from scratch baybe next time 
