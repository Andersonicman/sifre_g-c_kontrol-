sifre = input('Şifre Giriniz : ')

bs = 0
ks = 0
ss = 0
ös = 0

for i in sifre:
    if i.isupper():
        bs += 1
    elif i.islower():
        ks += 1
    elif i.isdigit():
        ss += 1
    elif not i.isalnum():
        ös += 1

if len(sifre) >= 8 and bs >= 1 and ks >= 1 and ss >= 1 and ös >= 1:
                    print("Şifre kabul edildi.\n"
                    "Şifren 8 karakterden uzun.\n"
                    "Büyük Harf Sayısı : {}\n"
                    "Küçük Harf Sayısı : {}\n"
                    "Rakam Sayısı : {}\n"
                    "Özel Harf Sayısı : {}".format(bs, ks, ss,ös))
else:
    print("Şifre Uygun Değildir!!!")