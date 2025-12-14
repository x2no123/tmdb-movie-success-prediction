import pandas as pd
import ast
import matplotlib.pyplot as plt


movies = pd.read_csv("tmdb_5000_movies.csv")
credits = pd.read_csv("tmdb_5000_credits.csv")

df = movies.merge(credits, left_on="id", right_on="movie_id", how="left")

df = df.drop_duplicates(subset=["id"]).copy()

def parse_names(x):
    if pd.isna(x):
        return []
    try:
        obj = ast.literal_eval(x)
        return [d.get("name") for d in obj if "name" in d]
    except:
        return []

df["genre_list"] = df["genres"].apply(parse_names)
df["main_genre"] = df["genre_list"].apply(lambda x: x[0] if len(x) > 0 else "Unknown")

genre_stats = df.groupby("main_genre")["vote_average"].agg(["count", "mean", "median"]).sort_values("count", ascending=False)
print("\n[Genre Stats]")
print(genre_stats.head(15))

#---------------------
filtered_df = df[df["vote_count"] >= 50]

plt.figure(figsize=(8,6))
plt.scatter(filtered_df["popularity"], filtered_df["vote_average"], alpha=0.3)
plt.title("Popularity vs Vote Average (vote_count ≥ 50)")
plt.xlabel("Popularity")
plt.ylabel("Vote Average")
plt.tight_layout()
plt.show()

# --------------------
genre_popularity = df.groupby("main_genre")["popularity"].mean().sort_values(ascending=False).head(10)

plt.figure(figsize=(10,6))
genre_popularity.plot(kind="bar")
plt.title("Average Popularity by Genre (Top 10)")
plt.xlabel("Genre")
plt.ylabel("Average Popularity")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

#--------------------
genre_vote_avg = df.groupby("main_genre")["vote_average"].mean().sort_values(ascending=False).head(10)

plt.figure(figsize=(10,6))
genre_vote_avg.plot(kind="bar")
plt.title("Average Vote Average by Genre (Top 10)")
plt.xlabel("Genre")
plt.ylabel("Average Vote Average")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()
