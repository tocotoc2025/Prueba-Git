meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "XD": "Risa sarcastica",
            "FACTO": "Una verdad que duele",
            "PAPEADO/PAPEADA": "Devolver factos"
            }
print(meme_dict.keys())
word = input("Escribe una palabra que no entiendas: ").upper()
if word in meme_dict.keys():
    print ("Significado:",meme_dict[word])
else:
    print ("esta palabra no se encuentra en el diccionario")
