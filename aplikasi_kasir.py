from models.katalog_produk import MakananHewan, AksesorisHewan, Kasir

produk_toko = []
kasir = None
jenis_hewan_list = ["Kucing", "Anjing"]


def kelola_produk():
    while True:
        print("\n=== KELOLA PRODUK ===")
        print("1. Tambah Produk")
        print("2. Lihat Produk")
        print("3. Edit Produk")
        print("0. Kembali")
        pilih = input("Pilih menu: ")

        if pilih == "1":
            tambah_produk()
        elif pilih == "2":
            tampil_produk()
        elif pilih == "3":
            edit_produk()
        elif pilih == "0":
            break
        else:
            print("Pilihan tidak valid!")


def tambah_produk():
    print("\nPilih Jenis Produk:")
    print("1. Makanan Hewan")
    print("2. Aksesoris Hewan")
    jenis = input("Pilih: ")

    print("\nPilih Jenis Hewan:")
    for i, jh in enumerate(jenis_hewan_list, 1):
        print(f"{i}. {jh}")
    hewan = jenis_hewan_list[int(input("Pilih jenis hewan: ")) - 1]

    nama = input("Nama Produk: ")
    harga = float(input("Harga: "))
    stok = int(input("Stok: "))

    if jenis == "1":
        jenis_makanan = input("Jenis Makanan (kering/basah/snack): ")
        expired = input("Tanggal Expired (YYYY-MM-DD): ")
        produk = MakananHewan(nama, harga, stok, hewan, jenis_makanan, expired)
    else:
        jenis_aksesoris = input("Jenis Aksesoris (kalung/baju/mainan): ").lower()
        warna = input("Masukkan warna: ").capitalize()

        ukuran = "-"
        if jenis_aksesoris == "baju":
            ukuran_opsi = ["S", "M", "L", "XL"]
            while True:
                ukuran = input(f"Pilih Ukuran {ukuran_opsi}: ").upper()
                if ukuran in ukuran_opsi:
                    break
                print("❌ Ukuran tidak valid!")

        produk = AksesorisHewan(nama, harga, stok, hewan, jenis_aksesoris, warna, ukuran)

    produk_toko.append(produk)
    print("✅ Produk berhasil ditambahkan!")


def tampil_produk():
    if not produk_toko:
        print("❌ Belum ada produk.")
    else:
        for i, p in enumerate(produk_toko, start=1):
            print(f"{i}. {p.info()}")


def edit_produk():
    if not produk_toko:
        print("❌ Belum ada produk.")
        return

    tampil_produk()
    index = int(input("Masukkan nomor produk yang ingin diedit: ")) - 1
    if 0 <= index < len(produk_toko):
        produk = produk_toko[index]
        print(f"Edit produk: {produk.get_nama()}")

        nama_baru = input("Nama baru: ")
        harga_baru = float(input("Harga baru: "))
        stok_baru = int(input("Stok baru: "))

        if isinstance(produk, MakananHewan):
            produk_toko[index] = MakananHewan(
                nama_baru, harga_baru, stok_baru,
                produk.jenis_hewan,
                input("Jenis Makanan (kering/basah/snack): "),
                input("Tanggal Expired (YYYY-MM-DD): ")
            )
        elif isinstance(produk, AksesorisHewan):
            jenis_aksesoris = input("Jenis Aksesoris (kalung/baju/mainan): ").lower()
            warna = input("Warna baru: ")
            ukuran = "-"
            if jenis_aksesoris == "baju":
                ukuran = input("Ukuran baru (S/M/L/XL): ").upper()

            produk_toko[index] = AksesorisHewan(
                nama_baru, harga_baru, stok_baru,
                produk.jenis_hewan, jenis_aksesoris, warna, ukuran
            )
        print("✅ Produk berhasil diedit!")
    else:
        print("Nomor tidak valid!")


def belanja_produk():
    if not produk_toko:
        print("❌ Belum ada produk di toko.")
        return

    while True:
        print("\n=== MENU BELANJA PRODUK ===")
        print("1. Makanan Hewan")
        print("2. Aksesoris Hewan")
        print("0. Selesai Belanja")
        jenis = input("Pilih: ")

        if jenis == "0":
            kasir.tampilkan_struk()
            break

        print("\nPilih Jenis Hewan:")
        for i, jh in enumerate(jenis_hewan_list, 1):
            print(f"{i}. {jh}")
        hewan = jenis_hewan_list[int(input("Pilih jenis hewan: ")) - 1]

        # 🔥 hanya tampilkan produk yang stok > 0
        hasil = [
            p for p in produk_toko
            if p.get_stok() > 0  # stok masih tersedia
            and hewan.lower() in p.info().lower()
            and (
                ("Makanan Hewan" in p.info() and jenis == "1") or
                ("Aksesoris Hewan" in p.info() and jenis == "2")
            )
        ]

        if not hasil:
            print("❌ Produk tidak ditemukan atau stok habis.")
        else:
            print("\nDaftar Produk Tersedia:")
            for i, p in enumerate(hasil, start=1):
                print(f"{i}. {p.info()}")

            try:
                pilih = int(input("Pilih produk: ")) - 1
                if 0 <= pilih < len(hasil):
                    produk_dipilih = hasil[pilih]
                    jumlah_beli = int(input("Masukkan jumlah beli: "))

                    if jumlah_beli <= 0:
                        print("Jumlah beli tidak boleh nol!")
                    elif jumlah_beli > produk_dipilih.get_stok():
                        print("❌ Stok tidak mencukupi!")
                    else:
                        produk_dipilih.set_stok(produk_dipilih.get_stok() - jumlah_beli)
                        kasir.tambah_produk(produk_dipilih, jumlah_beli)

                        # jika stok jadi 0, hapus dari daftar toko
                        if produk_dipilih.get_stok() == 0:
                            produk_toko.remove(produk_dipilih)
                            print("⚠️ Stok produk habis, produk dihapus dari daftar toko.")
                        else:
                            print("✅ Produk berhasil ditambahkan ke keranjang!")
                else:
                    print("Nomor tidak valid!")
            except ValueError:
                print("Input tidak valid, masukkan angka!")

if __name__ == "__main__":
    print("=== 🐾 SELAMAT DATANG DI POOPAW SHOP 🐾 ===")
    nama = input("Masukkan nama kasir: ")
    id_kasir = input("Masukkan ID kasir: ")
    kasir = Kasir(nama, id_kasir)

    while True:
        print("\n=== MENU UTAMA ===")
        print("1. Kelola Produk")
        print("2. Belanja Produk")
        print("0. Keluar")
        menu = input("Pilih menu: ")

        if menu == "1":
            kelola_produk()
        elif menu == "2":
            belanja_produk()
        elif menu == "0":
            print(f"Terima kasih, {kasir.info()}! 👋")
            break
        else:
            print("Pilihan tidak valid!")