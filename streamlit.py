import pandas as pd

datos= { "producto": ["Manzana", "Pera", "Naranja", "Uva",
                      "Mango"] , 
           "precio": [1.5, 2, 1.2, 3.5, 2.8],
           "cantidad": [10, 5, 8, 4, 6]           
          } 

df= pd.DataFrame(datos)  

df["total"]= df["precio"]*df["cantidad"]

print(df)

print("primercommit a main relajado")

print("segundo commit a main, probando git diff staged")