def fair_price(grade):
    # Beto's rule: grade 5 is worth $45 and grade 10 is worth $120
    a = (120 - 45) / (10 - 5)
    b = 45 - a * 5
    return a * grade + b
