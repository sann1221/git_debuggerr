
import random
import time
import tracemalloc

random.seed(42)

NAMA = [
    "Andi", "Budi", "Citra", "Dewi", "Eka", "Fajar",
    "Gita", "Hadi", "Indah", "Joko", "Kiki", "Lina",
    "Mega", "Nina", "Oki", "Putri"
]


# 1. MEMBUAT DATA MAHASISWA
def buat_data(n, persen_duplikat=0.05):
    jumlah_duplikat = int(n * persen_duplikat)
    jumlah_unik = n - jumlah_duplikat

    nim_unik = random.sample(
        range(2023000001, 2023999999),
        jumlah_unik
    )

    data = [
        {
            "nim": str(nim),
            "nama": f"{random.choice(NAMA)} {i+1}"
        }
        for i, nim in enumerate(nim_unik)
    ]

    for asli in random.sample(data, jumlah_duplikat):
        data.append({
            "nim": asli["nim"],
            "nama": asli["nama"] + " (input ulang)"
        })

    random.shuffle(data)
    return data


# 2. ALTERNATIF A: NESTED LOOP
def duplikat_nested_loop(data):
    duplikat = set()
    perbandingan = 0
    n = len(data)

    for i in range(n):
        for j in range(i + 1, n):
            perbandingan += 1

            if data[i]["nim"] == data[j]["nim"]:
                duplikat.add(data[i]["nim"])

    return duplikat, perbandingan


# 3. ALTERNATIF B: HASH SET
def duplikat_hash_set(data):
    sudah_dilihat = set()
    duplikat = set()
    pengecekan = 0

    for mhs in data:
        pengecekan += 1

        if mhs["nim"] in sudah_dilihat:
            duplikat.add(mhs["nim"])
        else:
            sudah_dilihat.add(mhs["nim"])

    return duplikat, pengecekan


# 4. PENGUJIAN PADA 1.000 DATA
data = buat_data(1000)

print("=" * 65)
print("PROGRAM DETEKSI DATA MAHASISWA DUPLIKAT")
print("=" * 65)

print(f"Jumlah data mahasiswa: {len(data)}")


# Mengukur Nested Loop
t0 = time.perf_counter()
dup_a, langkah_a = duplikat_nested_loop(data)
waktu_a = time.perf_counter() - t0


# Mengukur Hash Set
t0 = time.perf_counter()
dup_b, langkah_b = duplikat_hash_set(data)
waktu_b = time.perf_counter() - t0


# Menampilkan hasil perbandingan
print("\n[ALTERNATIF A] NESTED LOOP")
print(f"NIM duplikat ditemukan : {len(dup_a)}")
print(f"Jumlah perbandingan    : {langkah_a:,}")
print(f"Waktu eksekusi         : {waktu_a * 1000:.3f} ms")


print("\n[ALTERNATIF B] HASH SET")
print(f"NIM duplikat ditemukan : {len(dup_b)}")
print(f"Jumlah pengecekan      : {langkah_b:,}")
print(f"Waktu eksekusi         : {waktu_b * 1000:.3f} ms")


print("\nHASIL PERBANDINGAN")
print(f"Hasil kedua algoritma sama? {dup_a == dup_b}")
print("Contoh NIM duplikat:", sorted(dup_a)[:5])


# 5. UJI DENGAN JUMLAH DATA BERBEDA
print("\n" + "=" * 65)
print("PENGUJIAN WAKTU BERDASARKAN JUMLAH DATA")
print("=" * 65)

print(f"{'Jumlah Data':>12} | {'Nested Loop':>14} | {'Hash Set':>12}")
print("-" * 65)

for n in [500, 1000, 2000, 5000, 10000]:
    d = buat_data(n)

    t0 = time.perf_counter()
    duplikat_nested_loop(d)
    waktu_nested = time.perf_counter() - t0

    t0 = time.perf_counter()
    duplikat_hash_set(d)
    waktu_hash = time.perf_counter() - t0

    print(
        f"{n:>12} | "
        f"{waktu_nested * 1000:>11.3f} ms | "
        f"{waktu_hash * 1000:>9.3f} ms"
    )


# 6. MENGUKUR PENGGUNAAN MEMORI HASH SET
print("\n" + "=" * 65)
print("PENGUKURAN PENGGUNAAN MEMORI")
print("=" * 65)

data_memori = buat_data(10000)

tracemalloc.start()
duplikat_hash_set(data_memori)
_, puncak = tracemalloc.get_traced_memory()
tracemalloc.stop()

print(
    f"Memori yang digunakan Hash Set: "
    f"{puncak / 1024:.2f} KB"
)

# Pengembangan program deteksi data mahasiswa duplikat
# Program selesai dikembangkan dan siap diuji