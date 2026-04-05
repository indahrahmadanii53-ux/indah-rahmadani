print("======Sistem Deteksi Overthinking ala Gen Z======")

cemas=input("Apakah kamu sering merasa cemas terhadap hal-hal kecil? (ya/tidak): ").lower() == "ya" 
tidur=input("Apakah kamu sering sulit tidur? (ya/tidak): ").lower() =="ya"
berpikir=input("Apakah kamu sering berpikir berulang-ulang terhadap hal-hal yang sudah lalu? (ya/tidak): ").lower() == "ya"
fokus=input("Apakah kamu sulit fokus mengerjakan sesuatu? (ya/tidak): ").lower() == "ya"
lelah=input("Apakah kamu mudah lelah?: ").lower() == "ya"

if cemas and tidur and berpikir:
    hasil="Overthinking Tinggi"
    saran="Coba atur pernapasan dan kurangi overthinking"
    pengingat="Gapapa kok, semua skenario yang ada di kepala kamu pasti akan berlalu"

elif cemas and berpikir:
    hasil="Overthinking Ringan"
    saran="Alihkan pikiran ke aktivitas yang kamu sukai"
    pengingat="Jangan biarkan hal yang belum terjadi merusak ketenangan yang ada"

elif lelah and fokus:
    hasil="Stres"
    saran="Istirahat yang cukup"
    pengingat="Kamu enggak harus selesaikan semuanya hari ini kok"

elif  tidur and lelah:
    hasil="Gangguan Tidur"
    saran="Kurangi penggunaan HP 1 jam sebelum tidur"
    pengingat="istirahat ya jangan paksa tubuh kamu lagi"

elif not (cemas or tidur or berpikir or fokus or lelah):
    hasil="Kondisi Stabil"
    saran="Pertahankan kebiasaan baiknya yaa"
    pengingat="Kamu sudah melakukan yang terbaik"

else:
    hasil="Perlu Evaluasi Lebih Lanjut"
    saran="Pertimbangkan kosultasi profesional"
    pengingat="Tidak apa-apa untuk mencari bantuan"

print("\n=====HASIL ANALISIS=====")
print("Kondisi: ", hasil)
print("Saran: ", saran)
print("pengingat: ", pengingat)

print("\nCATATAN: Ini hanya simulasi, bukan diagnosis oleh profesional.")

    


