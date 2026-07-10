import pandas as pd
df = pd.read_csv(r"C:\Users\PC\Desktop\summer\netflix_titles_nov_2019.csv\netflix_titles_nov_2019.csv")
print(df.head())
print(df.info())
print(df.isnull().sum())
print(df['country'].value_counts().head())
movies = df[df['type']=='Movie']
print(movies.head())