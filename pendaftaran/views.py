from django.shortcuts import render, redirect
from .forms import PendaftaranForm
from .models import PendaftaranMahasiswa

def pendaftaran_view(request):
    if request.method == 'POST':
        form = PendaftaranForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('pendaftaran_sukses')
        else:
            print("ERROR FORM:", form.errors)
    else:
        form = PendaftaranForm()
    
    return render(request, 'pendaftaran/form_pendaftaran.html', {'form': form})

def sukses_view(request):
    return render(request, 'pendaftaran/sukses.html')

def rekap_view(request):
    pendaftar = PendaftaranMahasiswa.objects.all()
    return render(request, 'pendaftaran/rekap.html', {'pendaftar': pendaftar})