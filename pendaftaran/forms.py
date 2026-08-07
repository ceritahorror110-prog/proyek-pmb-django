from django import forms
from .models import PendaftaranMahasiswa

class PendaftaranForm(forms.ModelForm):
    class Meta:
        model = PendaftaranMahasiswa
        fields = ['nama_lengkap', 'email', 'nomor_hp', 'pilihan_prodi', 'alamat']
        widgets = {
            'nama_lengkap': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Masukkan nama lengkap', 'required': True}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Masukkan email aktif', 'required': True}),
            'nomor_hp': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Contoh: 08123456789', 'required': True}),
            'pilihan_prodi': forms.Select(attrs={'class': 'form-control', 'required': True}),
            'alamat': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Masukkan alamat lengkap', 'rows': 3, 'required': True}),
        }