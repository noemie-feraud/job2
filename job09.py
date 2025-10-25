# def moyenne (note1, note2, note3):
#     return (note1 + note2 + note3) / 3 

# n1 = float(input("Saisissez la première note : "))
# n2 = float(input("Saisissez la deuxième note : "))
# n3 = float(input("Saisissez la troisième note : "))

# moyenne_etudiant = moyenne(n1, n2, n3)

# print(f"\nLa moyenne de l'étudiant est : {moyenne_etudiant:.2f}")
 
# if 15 <= moyenne_etudiant <= 20:
#     print("Très bon élève")

# elif 11 <= moyenne_etudiant <= 14:
#     print("Bon élève")

# elif 8 <= moyenne_etudiant <= 10:
#     print("Élève moyen")

# elif 0 <= moyenne_etudiant <= 7:
#     print("Élève devant faire des efforts")












def moyenne (note1, note2, note3):
    return (note1 + note2 + note3) / 3

n1 = float(input("Saisissez la première note : "))
n2 = float(input("Saisissez la deuxième note : "))
n3 = float(input("Saisissez la troisième note : "))

moyenne_etudiant = moyenne(n1, n2, n3)
print(f"La moyenne de l'étudiant est de {moyenne_etudiant:.2f}")

if 15 <= moyenne_etudiant <= 20:
    print("Très bon élève")

elif 11 <= moyenne_etudiant <= 14:
    print("Bon élève")

elif 8 <= moyenne_etudiant <= 10:
    print("Elève moyen")

elif 0 <= moyenne_etudiant <= 7:
    print("Elève devant faire des efforts")







