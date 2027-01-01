# gorich
GoRich - Catat bersama (PWA Keuangan Keluarga Lokal Tanpa Server)

## Pengamanan data lokal

Sebelum memperbarui aplikasi, buat backup terenkripsi dan simpan sandinya. Tutup versi lama di semua tab atau perangkat. Perbarui kedua perangkat sebelum bergabung ke ruang baru.

1. Buat PIN atau sandi aplikasi minimal 8 karakter pada perangkat ini. Gunakan sandi panjang dan unik. Sandi lokal berbeda dari kode ruang dan sandi backup.
2. Simpan sandi di tempat aman. Tidak ada server untuk memulihkan sandi. Jangan menghapus data aplikasi jika terjadi kegagalan migrasi.
3. Hubungkan pasangan dengan kode lengkap melalui saluran pribadi. Kode ini berlaku terus, termasuk kode lama yang lebih pendek. Jangan memublikasikan tangkapan layar atau meninggalkan kode di papan klip. Kode baru menggunakan 16 byte acak dalam bentuk 32 digit heksadesimal.
4. Memasukkan kode hanya menyimpan pengaturan ruang. Periksa keberhasilan sinkronisasi setelah bertukar data. Jangan pilih hapus data lokal jika perangkat sudah memiliki transaksi yang diperlukan.

### PWA

Gunakan HTTPS dan satu tab aktif. Saat sandi dibuat, aplikasi memindahkan data lokal ke gorich-encrypted-v1 setelah memeriksa hasil enkripsi. Kunci lokal menggunakan PBKDF2-SHA256 dengan 600.000 iterasi. Setiap penyimpanan menggunakan AES-GCM dengan IV acak baru. Perubahan di tab lain dapat mengunci tab ini untuk mencegah penimpaan.

Tekan tombol gembok untuk mengunci. Aplikasi juga mengunci setelah sekitar satu menit di latar belakang. Jika muncul peringatan gagal menyimpan, jangan tutup tab. Perubahan yang tertunda hanya ada di memori sampai berhasil disimpan. Jangan hapus data situs tanpa backup.

Gunakan file .gorichsync untuk berbagi data antarperangkat. Status sinkron lokal bukan tanda bahwa HP lain telah menerima transaksi.

Uji lokal dengan Chrome dan Playwright Python menggunakan `python test_lock.py`. Pengujian memakai profil sementara dan data simulasi.
