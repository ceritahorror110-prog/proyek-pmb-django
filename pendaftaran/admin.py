from django.contrib import admin
from .models import PendaftaranMahasiswa

@admin.register(PendaftaranMahasiswa)
class PendaftaranAdmin(admin.ModelAdmin):
    list_display = ('nama_lengkap', 'email', 'nomor_hp', 'pilihan_prodi', 'tanggal_daftar')
    search_fields = ('nama_lengkap', 'email')