def selection_sort_strings(arr):
    n = len(arr)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j].lower() < arr[min_idx].lower(): 
                min_idx = j
        
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

buah = ["Mangga", "Apel", "Jeruk", "Durian", "Anggur"]
hasil = selection_sort_strings(buah)
print(f"Daftar buah terurut: {hasil}")