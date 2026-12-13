# GameVault
Toko online item game berbasis Django untuk tugas Praktikum RPL 7–8.

## Fitur
- Registrasi, login, logout.
- Katalog produk, pencarian, filter kategori, detail produk.
- Keranjang belanja berbasis session.
- Checkout simulasi dan riwayat pesanan.
- CRUD produk/kategori melalui Django Admin.
- Database SQLite.

## Menjalankan di Windows
```powershell
py -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_demo
python manage.py runserver
```
Buka http://127.0.0.1:8000/ dan admin di http://127.0.0.1:8000/admin/.

Checkout hanya simulasi, belum memproses uang atau terhubung payment gateway.
