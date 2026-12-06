-- Bagian 1 no 1: basis data krs_123140027
-- psql -U web -h localhost -d krs_123140027 -f schema.sql
-- psql -U web -h localhost -d krs_123140027 -f seed.sql

-- Bagian 1 no 2: tambah mahasiswa dan ambil 4 matkul (3 + (7 mod 3) = 4)
INSERT INTO mahasiswa (nim, nama) VALUES ('123140027', 'Atalie Salsabila');

INSERT INTO krs (mahasiswa_id, matkul_id, semester) VALUES
  (4, 1, 3),
  (4, 2, 3),
  (4, 3, 3),
  (4, 4, 3);