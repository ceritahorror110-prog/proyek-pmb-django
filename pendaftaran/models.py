from django.db import models

class PendaftaranMahasiswa(models.Model):
    PRODI_CHOICES = [
        ('', '-- Pilih Program Studi --'),
        ('Teknik Informatika', 'Teknik Informatika'),
        ('Sistem Informasi', 'Sistem Informasi'),
        ('Bisnis Digital', 'Bisnis Digital'),
    ]

    nama_lengkap = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    nomor_hp = models.CharField(max_length=15)
    pilihan_prodi = models.CharField(max_length=50, choices=PRODI_CHOICES)
    alamat = models.TextField()
    tanggal_daftar = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nama_lengkap} - {self.pilihan_prodi}"