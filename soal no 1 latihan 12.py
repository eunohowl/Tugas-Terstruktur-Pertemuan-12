def selection_sort_ascending(arr):
    n = len(arr)
    print(f"===== Proses Selection Sort (Ascending) =====")
    print(f"Data Awal: {arr}")

    for i in range(n - 1):
        min_idx = i
        print(f"\n--- Iterasi ke-{i+1} ---")
        print(f"Bagian terurut saat ini: {arr[:i]}, Bagian belum terurut: {arr[i:]}")
        print(f"Mencari elemen terkecil dari {arr[i:]} (mulai dari indeks {i})")

        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
            print(f" Membandingkan {arr[j]} (indeks {j}) dengan elemen terkecil saat ini ({arr[min_idx]} di indeks {min_idx})")

        if min_idx != i:
            print(f" Menemukan elemen terkecil: {arr[min_idx]} di indeks {min_idx}")
            print(f" Menukar {arr[i]} (indeks {i}) dengan {arr[min_idx]} (indeks {min_idx})")
            arr[i], arr[min_idx] = arr[min_idx], arr[i] 
        else:
            print(f" Elemen di indeks {i} ({arr[i]}) sudah yang terkecil di bagian ini. Tidak perlu tukar.")
            
        print(f"Array setelah iterasi ke-{i+1}: {arr}")

    return arr

print("\n Jawaban Soal Nomor 1 ")
data_soal1 = [80, 10, 50, 70, 60, 20]
selection_sort_ascending(data_soal1)