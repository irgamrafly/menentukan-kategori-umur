umur = int(input('masukkan umurnya:'))
if umur < 5:
    print('kamu masih anak kecil')
elif umur >=5 and umur <=15:
    print('kamu sudah remaja')
elif umur >=15 and umur <=30:
    print('kamu sudah dewasa')
elif umur >=30 and umur <=50:
    print('kamu orang tua')
elif umur >50:
    print('kamu lansia')
