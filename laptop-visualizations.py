import matplotlib.pyplot as plt
import pandas as pd
df = pd.read_csv('laptops.csv')

avrage_price = df.groupby("brand")["price"].mean()
plt.bar(avrage_price.index,avrage_price.values)
plt.xlabel("brand")
plt.ylabel("avrage price")
plt.title("avrag price per brand")
plt.savefig("exercise_3_1",dpi = 150)
plt.close()


plt.scatter(df["ram_gb"],df["price"])
plt.xlabel("Ram")
plt.ylabel("price")
plt.title("Ram vs price")
max_rated = df.loc[df["rating"].idxmax()]
plt.annotate(
    f"max rated: {max_rated['brand']}",
    xy= (max_rated["ram_gb"],max_rated["price"]),
    xytext=(max_rated["ram_gb"]-6,max_rated["price"]-150),
    arrowprops= dict(facecolor="Black",arrowstyle ="->")
)
plt.savefig("exercise_3_2.png",dpi=150)
plt.close()


Apple = df[df["brand"]== "Apple"]
HP = df[df["brand"]== "HP"]
Asus = df[df["brand"]== "Asus"]
Acer = df[df["brand"]== "Acer"]
Dell = df[df["brand"]== "Dell"]
plt.scatter(Apple["ram_gb"],Apple["price"], label = "Apple")
plt.scatter(HP["ram_gb"],HP["price"], label = "HP")
plt.scatter(Asus["ram_gb"],Asus["price"], label = "Asus")
plt.scatter(Acer["ram_gb"],Acer["price"], label = "Acer")
plt.scatter(Dell["ram_gb"],Dell["price"], label = "Dell")
plt.legend()
plt.savefig("exercise_3_4.png",dpi = 150)
plt.close()


sorted_rating = df["rating"].sort_values().reset_index(drop=True)
plt.plot(sorted_rating)
plt.xlabel("index")
plt.ylabel("rating")
plt.title("indexsorted by rating")
plt.savefig("exercise_3_5.png")