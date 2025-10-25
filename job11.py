# def time_to_text(total_minutes):
#     heures = total_minutes // 60      #cette commande me donne le quotient (//)
#     minutes = total_minutes % 60      #cette commande me donne le reste (%)
#     print(f"{heures} heures et {minutes} minutes")

# time_to_text(150)   # 2 heures et 40 minutes
# time_to_text(75)    # 1 heures et 15 minutes
# time_to_text(59)    # 0 heures et 59 minutes



def time_to_text (temps_minutes):
    heures = temps_minutes // 60
    minutes = temps_minutes % 60
    print(f"{heures} heures et {minutes} minutes")

time_to_text(150)
time_to_text(842)
time_to_text(45)

