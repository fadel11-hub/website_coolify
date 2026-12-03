# PulseWatch Monitoring

Dashboard monitoring dengan API Node.js dan PostgreSQL.

## Deploy di Coolify

1. Buat resource PostgreSQL di Coolify dan deploy.
2. Buat application dari repository ini dengan build pack Dockerfile.
3. Set exposed port aplikasi ke 80.
4. Tambahkan environment variable:

   DATABASE_URL=postgresql://USER:PASSWORD@HOST:PORT/DATABASE

   Gunakan connection string PostgreSQL dari resource Coolify. Contoh:

   postgresql://pulsewatch:password@postgres:5432/pulsewatch

5. Deploy aplikasi. Tabel monitors dan checks dibuat otomatis saat startup.

## API

- GET /api/health — status API dan database
- GET /api/services — daftar monitor
- GET /api/metrics — ringkasan dashboard
- POST /api/services — tambah monitor dengan JSON { "name": "API", "url": "https://example.com" }
- POST /api/services/:id/check — jalankan pengecekan manual

Jika DATABASE_URL belum diisi, aplikasi menggunakan fallback memory sehingga UI tetap bisa dibuka, tetapi data tidak persisten.

