# To-Do List Project - By Prashant

kame = []

while True:
    print("\n--- MAZI TO-DO LIST ---")
    print("1. Kam Add Kar")
    print("2. Kami Bagh")
    print("3. Kam Delete Kar")
    print("4. Baher Ja")
    
    paryay = input("Tuz paryay nivad (1-4): ")
    
    if paryay == "1":
        kam = input("Konat kam add karaychay? ")
        kame.append(kam)
        print("Kam add zala!")
        
    elif paryay == "2":
        print("Tuji Kame:")
        for i in kame:
            print("-", i)
            
    elif paryay == "3":
        kam = input("Konat kam delete karaychay? ")
        if kam in kame:
            kame.remove(kam)
            print("Kam delete zala!")
        else:
            print("He kam list madhe nahi!")
            
    elif paryay == "4":
        print("Bye Prashant!")
        break
