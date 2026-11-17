input("Masukkan NIM :")
a = int(input ("Digit A :"))
b = int(input ("Digit B :"))
kondisi1 = a>=5
kondisi2 = b>=5
print ("Kondisi 1:",kondisi1)
print ("Kondisi 2:",kondisi2)
print ("NOT:",not kondisi1)
print ("AND:",kondisi1 and kondisi2)
print ("OR:",kondisi1 or kondisi2)
print ("XOR:", kondisi1^kondisi2)
# mengapa OR dan XOR berbeda ketika kedua kondisi True.?, 
# Karena OR aturan logikanya akan menghasilkan True apabila minimal satu kondisi True, apalagi keduanya dalam kondisi True
# sedangkan XOR, aturan logikanya, akan menghasilkan True apabila kedua kondisi berbeda dan akan menghasilkan alse apabila kedua konsisnya sama