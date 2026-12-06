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

-- Bagian 1 no 3: KRS lengkap semester 3 dengan JOIN tiga tabel
SELECT m.nama AS mahasiswa,
       mk.nama AS mata_kuliah,
       mk.sks
FROM krs k
JOIN mahasiswa m ON m.id = k.mahasiswa_id
JOIN matkul mk ON mk.id = k.matkul_id
WHERE k.semester = 3
ORDER BY m.nama, mk.nama;

-- Bagian 1 no 4: total SKS per mahasiswa, hanya yang di atas 8 (6 + B, B = 2)
SELECT m.nama AS mahasiswa,
       SUM(mk.sks) AS total_sks
FROM krs k
JOIN mahasiswa m ON m.id = k.mahasiswa_id
JOIN matkul mk ON mk.id = k.matkul_id
GROUP BY m.id, m.nama
HAVING SUM(mk.sks) > 8
ORDER BY total_sks DESC;