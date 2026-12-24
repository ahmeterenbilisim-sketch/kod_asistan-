sistem_parolasi="fatih1453"
dogrulama_kodu="5532"

girilen_parola=input("parola giriniz")

if girilen_parola==sistem_parolasi:
   
    print("1. asama dogrulandı..")

    girilen_kod=input("telefon kodu giriniz:")

    if(girilen_kod==dogrulama_kodu):
        print("2. asama dogrulandı"),
    else:
        print("2. asama hatası")
else:
    print("erisim engellendi.")
        