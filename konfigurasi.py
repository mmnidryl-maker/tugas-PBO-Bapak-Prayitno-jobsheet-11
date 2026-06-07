import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
NAMA_DB = 'pengeluaran_harian.db'
DB_PATH = os.path.join(BASE_DIR, NAMA_DB)
KATEGORI_PENGELUARAN = ["makanan", "transportasi", "hiburan", "tagihan", "belanja", "kesehatan", "pendidikan", "lainnya"]
KATEGORI_DEFAULT = "lainnya"